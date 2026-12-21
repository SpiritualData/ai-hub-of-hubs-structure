"""The composition arm of ``prepare-information-for-the-mind``. It reads the system's context only through Internal Context: ``prepare`` is what the Subconscious hands
the Mind (the cards Internal Context returns for the request, what Intuition offers unasked, the steps Neural Pathways offers (``pathway``: reads and tool calls similar
earlier requests took when they met their goal, offered only, never run) and the pieces the Context Retriever picks, within a token budget,
from everything Internal Context can read, plus any files the caller adds); ``recall`` is the cards the Context Retriever picks from the kept cards, then the
cards Internal Context finds by the query's words; ``learn`` fills the kept cards from a folder's files through the selected card builder, which is built on
first use, so recall alone never asks for what building cards needs (a model). ``prepare`` also places each name the request holds (``terms``): from the hub's
glossary and the consumer's, then from the files readable from ``folder`` and the folders around it."""
from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation
from esoi import Lazy

from hubofhubs.self.role_understanding.term_grounding import ground_terms

from hubofhubs.body.internal_context.card_store.card import Card
from hubofhubs.intelligence.subconscious.local_file_context.cards_from_files.interface import CardsFromFiles
from hubofhubs.body.internal_context.interface import InternalContexting
from hubofhubs.intelligence.subconscious.context_retriever.interface import ContextRetrieval
from hubofhubs.intelligence.subconscious.local_file_context.interface import LocalFileContexting
from hubofhubs.intelligence.subconscious.intuition.interface import Intuiting
from hubofhubs.intelligence.subconscious.neural_pathways.interface import Pathing
from hubofhubs.intelligence.subconscious.solution_briefs import RETRIEVED, briefs
from hubofhubs.intelligence.subconscious.relevant_solutions.interface import SolutionRelevance
from hubofhubs.intelligence.subconscious.relevant_solutions.network import network_of
from hubofhubs.self.steps import DONE, listing, skipped, support, take


@implementation("prepare-information-for-the-mind", "subconscious")
class CardRecall:
    """Recall built from the hub's parts, read through Internal Context: the cards the selected Context Retriever picks from the kept cards come first,
    then the cards Internal Context finds by the query's words, each card once."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, internal: InternalContexting, builder: Lazy[CardsFromFiles], intuition: Lazy[Intuiting], retriever: Lazy[ContextRetrieval],
                 relevance: Lazy[SolutionRelevance] = None, local_files: Lazy[LocalFileContexting] = None, folder: str = "",
                 glossary: Sequence[Mapping[str, Any]] = (), pathways: Lazy[Pathing] = None):
        self.folder, self.glossary = folder, tuple(glossary)
        self.internal = internal
        self.builder = builder
        self.intuition = intuition
        self.retriever = retriever
        self.relevance = relevance
        self.local_files = local_files
        self.pathways = pathways

    def prepare(self, request: str, files: Optional[Mapping[str, str]] = None, budget_tokens: int = 4000, records: Any = None,
                knowledge: str = RETRIEVED, limit: int = 5, depth: int = 3, folder: str = "") -> Mapping[str, Any]:
        """What the Mind is handed for a request: the recalled cards, what Intuition offers (a pending step while it has no arm) and the pieces the Context
        Retriever picks from what Internal Context returns and the files given. With the consumer's ESOI ``records``, also ``solutions``: the solutions the
        request concerns (Relevant Solutions), each with its generated prompt and the knowledge that bears on it, and the scopes above and the dependents of
        each. With a working ``folder``, also ``folder_view``: the files of the folder to show first and the folders left out, with the reason of each (Local File Context).
        Every step is reported, none is made up."""
        held = take(self.internal, "give-the-ai-a-systems-internal-context", method="corpus")
        corpus = {**(held.output or {}), **(files or {})}
        offered = take(self.intuition, "surface-useful-information-unasked", request=request)
        pieces = take(self.retriever, "retrieve-context-within-a-token-budget", query=request, files=corpus, budget_tokens=budget_tokens) if corpus else skipped(
            "retrieve-context-within-a-token-budget", "Internal Context holds nothing to read yet")
        paths = support(self.pathways, "offer-steps-that-similar-requests-needed", request=request) if self.pathways is not None else skipped("offer-steps-that-similar-requests-needed", "the consumer passed no log of earlier requests")
        log = [held, offered, paths, pieces]
        out = {"cards": list(self.recall(request)), "offered": offered.output or [], "pathway": list(paths.output or []), "pieces": list(pieces.output or []),
               "terms": ground_terms(request, folder or self.folder, self.glossary)}      # each name the request holds, placed from the glossary or the readable files, never guessed
        if records is not None and self.relevance is not None:
            found = take(self.relevance, "find-relevant-solutions", request=request, records=records, limit=limit, depth=depth)
            log.append(found)
            if found.status == DONE:
                offered_ids = [str(o.get("id") or o.get("card_id") or "") for o in (offered.output or []) if isinstance(o, Mapping)]
                out["solutions"] = briefs(network_of(records), (found.output or {}).get("solutions") or [], request, knowledge,
                                          self.knowledge_retriever(), offered_ids, self.internal.keep)
        if folder and self.local_files is not None:
            viewed = take(self.local_files, "provide-local-file-context", goal=request, root=folder, budget_chars=max(1, budget_tokens) * 4)
            log.append(viewed)
            if viewed.status == DONE and viewed.output.get("folder_view") is not None:
                out["folder_view"] = viewed.output["folder_view"].to_dict()
        return {**out, "steps": listing(log)}

    def knowledge_retriever(self) -> Any:
        """The selected Context Retriever, or None when it cannot be built here (the records' own rank order is used then)."""
        try:
            return self.retriever.retrieve and self.retriever
        except Exception:      # noqa: BLE001  a retriever that cannot be built is the ranked fallback, never a failed request
            return None

    def learn(self, root: str, files: Sequence[str]) -> int:
        """Fill the kept cards from files the consumer already keeps: the selected builder proposes the cards, Internal Context keeps them.
        Returns how many cards were added."""
        proposed = self.builder.build(root, list(files), {})
        return self.internal.keep([Card(id=row["id"], text=row.get("text") or row.get("summary", ""), source=row.get("source", ""),
                                        tags=tuple(row.get("tags") or ())) for row in proposed])

    def recall(self, query: str, limit: int = 5) -> Sequence[Card]:
        found: List[Card] = []
        cards = list(self.internal.read("", limit=10 ** 6))
        by_id = {card.id: card for card in cards}
        for hit in (self.retriever.retrieve(query, {card.id: card.text for card in cards}) if cards else ()):
            card = by_id.get(hit.file)
            if card is not None and card.id not in [c.id for c in found]:
                found.append(card)
        for card in self.internal.read(query, limit=limit):
            if card.id not in [c.id for c in found]:
                found.append(card)
        return found[:limit]
