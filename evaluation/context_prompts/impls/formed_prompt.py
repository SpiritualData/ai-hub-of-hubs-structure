"""CURRENT: each context prompt formed from its solution's record by the Solution Prompts path, through the arms' own entry points."""
from hubofhubs.intelligence.subconscious.context_retriever.assemblers.bm25_store import FormedKeywordQueries
from hubofhubs.intelligence.subconscious.context_retriever.assemblers.digest_by_need import FormedPrompt
from hubofhubs.intelligence.subconscious.context_retriever.assemblers.vector_assembler import FormedChoice, FormedDescription, FormedQueries


class Arm:
    def __call__(self, kind, args, ask):
        if kind == "queries":
            return FormedQueries().write(args["task"], args["count"], ask)
        if kind == "keywords":
            return FormedKeywordQueries().write(args["task"], args["count"], ask)
        if kind == "choose":
            return FormedChoice().choose(args["task"], args["candidates"], ask)
        if kind == "describe":
            return FormedDescription().describe(args["task"], args["region"], ask)
        return FormedPrompt().find(args["values"], ask).values.get("findings")


def build(meter):  # noqa: ARG001
    from context_prompts.score import adapt
    return adapt(Arm, meter)
