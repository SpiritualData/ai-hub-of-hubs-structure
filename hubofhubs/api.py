"""The hub's public API: the one place a consumer imports from.

A consumer (any package built on the hub) never imports a hub module path such as
``hubofhubs.world.tools.deep``. It imports a name from here, or calls ``hubofhubs.run("<id>", input)`` for any part by its id,
or ``hubofhubs.run(Interface)`` for a typed handle. When a part moves inside the hub, the entry for its name in ``LOCATIONS`` changes
and no consumer file does.

    from hubofhubs.api import CardStore, Card, DeepRunner

Names are resolved on first use, so importing this module imports nothing else. ``__all__`` lists every public name. The entries
are grouped by the module that defines them today; a name that two modules both define is prefixed with its module (for example
``bm25_store_SOURCE_EXTS``). Every interface of the records is listed (``tests/test_public_api.py`` fails when one is missing).
"""
from __future__ import annotations

import importlib

from hubofhubs import (AssemblyConfig, AssemblyError, Assembly, Binding, Result, assemble, assembler, check, choice, evaluate,
                       evaluate_seats, metrics, names, needs, register, resolve, run)

MODULES = (
    "hubofhubs.body.internal_context.card_store.background_pacing", "hubofhubs.body.internal_context.card_store.card_limit",
    "hubofhubs.body.internal_context.card_store.card_limit_report", "hubofhubs.body.internal_context.card_store.card_origin",
    "hubofhubs.body.internal_context.card_store.card_store_hygiene",
    "hubofhubs.body.internal_context.card_store.card_store_identity", "hubofhubs.body.internal_context.card_store.card_store_merge",
    "hubofhubs.body.internal_context.card_store.card_store_mounts", "hubofhubs.body.internal_context.card_store.card_store_tidy",
    "hubofhubs.body.internal_context.card_store.card_vectors", "hubofhubs.body.internal_context.card_store.embedders",
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.render", "hubofhubs.consciousness.ai_session_experience.terminal_experience.strings",
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.trail", "hubofhubs.intelligence.critical_thinking.goal_completion.sufficiency",
    "hubofhubs.intelligence.subconscious.context_retriever.assemblers.bm25_store",
    "hubofhubs.intelligence.subconscious.context_retriever.assemblers.digest_by_need",
    "hubofhubs.intelligence.subconscious.context_retriever.assemblers.hybrid_assembler",
    "hubofhubs.intelligence.subconscious.context_retriever.assemblers.vector_assembler",
    "hubofhubs.intelligence.subconscious.context_retriever.context_cards.card_selection", "hubofhubs.self.assembler.arm_needs",
    "hubofhubs.self.integrity.cases", "hubofhubs.self.integrity.render_docs", "hubofhubs.self.integrity.scan",
    "hubofhubs.self.integrity.score", "hubofhubs.world.learning.research_freshness_reader.registry",
    "hubofhubs.world.model_plumbing.model_tier_chooser.role_tiers",
    "hubofhubs.world.model_plumbing.model_tier_chooser.tiers", "hubofhubs.world.model_plumbing.prompt_spec",
    "hubofhubs.world.model_plumbing.signature_probe", "hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli",
    "hubofhubs.world.model_plumbing.vendor_model_caller.outage", "hubofhubs.world.tools.connected_system_operations.mcp_client",
    "hubofhubs.world.tools.delegated_agent_sessions.acp_config", "hubofhubs.world.tools.delegated_agent_sessions.acp_runner",
    "hubofhubs.world.tools.delegated_agent_sessions.contract", "hubofhubs.world.tools.delegated_agent_sessions.session",
    "hubofhubs.world.tools.delegated_agent_sessions.stream_runner",
    "hubofhubs.world.tools.delegated_agent_sessions.subprocess_runner", "hubofhubs.world.tools.file_editing.editblock",
    "hubofhubs.world.tools.secret_redaction", "hubofhubs.world.tools.web_search.backends",
    "hubofhubs.world.tools.web_search.fetch", "hubofhubs.world.tools.web_search.link_access",
    "hubofhubs.world.tools.web_search.page_extract", "hubofhubs.world.tools.web_search.research",
    "hubofhubs.world.tools.connected_system_operations.google_chat_adapter",
    "hubofhubs.world.tools.connected_system_operations.google_drive_adapter",
    "hubofhubs.world.tools.connected_system_operations.notion_adapter", "hubofhubs.world.tools.file_reading.date_references",
    "hubofhubs.world.tools.file_reading.document_text", "hubofhubs.world.tools.file_reading.files_adapter",
    "hubofhubs.world.tools.file_reading.files_server", "hubofhubs.world.tools.file_reading.remote_files_adapter",
    "hubofhubs.world.tools.web_search.google_link_reader",
    "hubofhubs.intelligence.subconscious.context_retriever.card_scoped_learning",
    "hubofhubs.world.tools.connected_system_operations.composite_retrieval_adapter",
    "hubofhubs.world.tools.connected_system_operations.mcp_retrieval_adapter",
    "hubofhubs.consciousness.feedback_learning.feedback_ledger",
    "hubofhubs.intelligence.subconscious.intuition.anticipation_learner",
    "hubofhubs.intelligence.subconscious.local_file_context.cards_from_files.context_card_dedup",
    "hubofhubs.intelligence.subconscious.context_retriever.card_learning",
    "hubofhubs.intelligence.subconscious.context_retriever.personal_lexicon",
    "hubofhubs.intelligence.subconscious.context_retriever.english_word_bands",
    "hubofhubs.body.internal_context.card_store.context_store_origins",
    "hubofhubs.body.internal_context.card_store.context_store_cards",
    "hubofhubs.body.intake_sources.drive_comments",
    "hubofhubs.world.tools.delegated_agent_sessions.receipts",
    "hubofhubs.body.internal_context.card_store.card_store_fence",
    "hubofhubs.body.intake_sources.context_update_state",
    "hubofhubs.body.internal_context.card_store.context_risk_gate",
    "hubofhubs.world.tools.connected_system_operations.mcp_write_adapter",
    "hubofhubs.world.model_plumbing.model_tier_chooser.usage_limit",
    "hubofhubs.world.tools.delegated_agent_sessions.prompt_budget",
    "hubofhubs.body.intake_sources.managed_blocks",
    "hubofhubs.world.model_plumbing.model_tier_chooser.model_registry",
    "hubofhubs.intelligence.higher_mind.guidance.guidance_provider",
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.polished.widgets",
)

# module -> the names it defines, each public under its own name
NAMES = {
    "hubofhubs": (
        "Binding", "check", "evaluate", "evaluate_seats",
    ),
    "hubofhubs.body.flow": (
        "BodyComposition",
    ),
    "hubofhubs.body.hands.interface": (
        "Connecting",
    ),
    "hubofhubs.body.hands.system_operations.interface": (
        "SystemOperating",
    ),
    "hubofhubs.body.hands.system_operations.words": (
        "Operation", "Passage", "Receipt",
    ),
    "hubofhubs.body.muscle_memory.declared_operations": (
        "DeclaredOperations", "documentation_for",
    ),
    "hubofhubs.body.muscle_memory.interface": (
        "Practicing",
    ),
    "hubofhubs.body.muscle_memory.labeled_examples": (
        "LabeledExamples", "confirm_by_model", "examples_of",
    ),
    "hubofhubs.body.muscle_memory.confirmed_recall": (
        "ConfirmedRecall",
    ),
    "hubofhubs.body.muscle_memory.offers": (
        "available_operations", "offer_note",
    ),
    "hubofhubs.body.muscle_memory.carried_out": (
        "carry_out", "learned_example", "unlearned",
    ),
    "hubofhubs.body.muscle_memory.operation_records": (
        "operation_record", "practiced_view", "run_proposed", "correct_operation", "undo_operation", "follow_up_operations", "cancel_record",
    ),
    "hubofhubs.body.example_matching.interface": (
        "Matching",
    ),
    "hubofhubs.body.example_matching.nearest_example": (
        "NearestExample",
    ),
    "hubofhubs.body.example_matching.voted_examples": (
        "VotedExamples",
    ),
    "hubofhubs.body.example_matching.masked_examples": (
        "MaskedExamples", "FusedMaskedExamples",
    ),
    "hubofhubs.body.example_matching.masking": (
        "masked",
    ),
    "hubofhubs.body.example_matching.embedded_search": (
        "embedded_search",
    ),
    "hubofhubs.body.example_matching.matching_report": (
        "matching_report", "copies_of",
    ),
    "hubofhubs.body.example_matching.example_set": (
        "label_requests", "neutral_wordings", "example_plan", "wordings_for_miss", "grow_examples",
    ),
    "hubofhubs.body.example_matching.improve_examples": (
        "improve_examples",
    ),
    "hubofhubs.body.intake_sources.interface": (
        "IntakeSourcing",
    ),
    "hubofhubs.body.interface": (
        "FormAndContext", "match_umask",
    ),
    "hubofhubs.body.internal_context.card_store.background_pacing": (
        "Pacer",
    ),
    "hubofhubs.body.internal_context.card_store.card": (
        "Card",
    ),
    "hubofhubs.body.internal_context.card_store.card_limit": (
        "DEFAULT_MAX_CARDS", "parse_max_cards", "take_task_notes",
    ),
    "hubofhubs.body.internal_context.card_store.card_limit_report": (
        "Breakdown", "KEPT_OVER_WHY", "REPORT_NAME", "Voice", "breakdown", "can_set_aside", "count_line", "write_report",
    ),
    "hubofhubs.body.internal_context.card_store.card_origin": (
        "card_id_of_item", "compounding_evidence", "last_touched", "protection",
    ),
    "hubofhubs.body.internal_context.card_store.card_repository": (
        "CardRepository", "FilesystemCardRepository", "QUARANTINE_DIR_NAME", "card_embed_text",
    ),
    "hubofhubs.body.internal_context.card_store.card_store_hygiene": (
        "Move", "card_paths", "fold_card", "in_quarantine", "join_onto", "keeper_rank", "move_to", "name_match_score", "name_tokens",
        "plan_stray", "protection_reason", "read_card", "render_health_report", "settle_move",
    ),
    "hubofhubs.body.internal_context.card_store.card_store_identity": (
        "EMBEDDED", "ORIGIN_FIELD", "SCHEME_QUALIFIED", "apply_move_root", "ensure_store_id", "is_merged", "read_meta", "update_identity",
        "write_meta", "writer_origins",
    ),
    "hubofhubs.body.internal_context.card_store.card_store_lock": (
        "StoreLock", "TIDY_LOCK_FILE",
    ),
    "hubofhubs.body.internal_context.card_store.card_store_merge": (
        "MergePlan", "item_id",
    ),
    "hubofhubs.body.internal_context.card_store.card_store_mounts": (
        "MODE_MOUNT", "MOUNT_ID_SEP", "Mount", "MountedCardRepository", "NO_STORE", "Rebase", "copy_origin_root",
        "discover_ancestor_stores", "discover_nested_stores", "mounted_card_id", "parse_mount_mode", "rebase_path", "resolve_mounts",
    ),
    "hubofhubs.body.internal_context.card_store.card_store_tidy": (
        "MANIFEST_SUFFIX", "RepositoryTidy", "StorePlan", "TidyRun", "is_local_folder", "split_steps",
    ),
    "hubofhubs.body.internal_context.card_store.card_store_tidy_plan": (
        "DEFAULT_REASONS", "excluded_prefixes_from_review", "plan_cards", "strip_prefix", "under_any_prefix",
    ),
    "hubofhubs.body.internal_context.card_store.card_vectors": (
        "CONNECT_TIMEOUT_SECONDS", "Compatibility", "RETRY_AFTER_SECONDS", "ReaderFactory", "SCOPE_KEY", "STORE_KEY", "compatibility",
    ),
    "hubofhubs.body.internal_context.card_store.cardstore": (
        "LocalCardStore",
    ),
    "hubofhubs.body.internal_context.card_store.context_bootstrap_support": (
        "BOOTSTRAP_VERSION", "BOOTSTRAP_WORKERS_DEFAULT", "CHUNK_SIZE", "DISCOVERED_FILE", "MAX_ANCESTOR_WALK_LEVELS",
        "MAX_MERGED_KEYWORDS", "TFDFIDF_VERSION", "bootstrap_workers", "card_file_paths", "extract_json_array", "flag_enabled",
        "merge_card_group", "optional_positive_int", "read_bootstrap_meta", "run_parallel", "select_representative_files",
        "write_bootstrap_meta",
    ),
    "hubofhubs.body.internal_context.card_store.context_card_ceilings": (
        "FILE_SET_DEDUP_JACCARD", "MAX_CARDS_PER_FOLDER_DEFAULT", "MIN_FILES_PER_CARD", "apply_card_ceilings", "card_folder_key",
        "card_is_too_thin", "card_preference_key", "collapse_cards_by_file_set", "folders_for_room", "path_is_data_file", "positive_int",
    ),
    "hubofhubs.body.internal_context.card_store.context_card_extraction": (
        "LINKED_FOLDER_BOOST", "RECENCY_BOOST_HALF_LIFE_DAYS", "RECENCY_BOOST_MAX_DEFAULT", "RECENCY_BOOST_USAGE_CAP", "SOURCE_FILE_WEIGHT",
        "SOURCE_USAGE_MIN_INTERVAL_SECONDS", "TEST_FILE_WEIGHT", "build_rich_summary", "card_covered_paths", "card_display_title",
        "card_slug", "discover_areas", "extract_file_snippet", "extract_symbols", "extract_topic_cards", "is_test_path", "managed_names",
        "path_slug", "summarize_snippet", "trim_content_by_recency",
    ),
    "hubofhubs.body.internal_context.card_store.context_folder_review": (
        "FOLDER_REVIEW_FILE", "FOLDER_REVIEW_MIN_FILES", "FOLDER_REVIEW_START_DEPTH", "HARD_RISK_KINDS", "ai_instruction_files_in",
        "dir_file_counts", "drop_verdicts_under_final_exclusions", "duplicate_folders", "final_exclusion_covering", "folder_review",
        "has_kept_child", "is_excluded_folder", "load_verdicts", "nested_vcs_dirs", "review_corpus", "roll_up_to_depth", "verdict_is_final",
        "verdict_is_pinned",
    ),
    "hubofhubs.body.internal_context.card_store.embedders": (
        "EMBED_BATCH_DEFAULT", "EMBED_MAX_CHARS_DEFAULT", "FASTEMBED_EMBEDDER_ID",
    ),
    "hubofhubs.body.internal_context.card_store.interface": (
        "CardStore", "MeaningIndexing",
    ),
    "hubofhubs.body.internal_context.card_store.qdrant_store": (
        "QdrantVectorStore", "VectorStoreSettings", "point_id", "scope_hash",
    ),
    "hubofhubs.body.internal_context.card_store.text_sampling": (
        "extract_terms", "keywords_from_text", "select_representatives",
    ),
    "hubofhubs.body.internal_context.card_store.vector_scopes": (
        "SeedItems",
    ),
    "hubofhubs.body.internal_context.card_store.walk": (
        "effective_skip_dirs", "is_claude_state_file", "prune_dirnames", "skip_subtrees",
    ),
    "hubofhubs.body.internal_context.context": (
        "AssembledContext", "ContextAssembler", "ContextAssemblerBase", "ConversationContext", "ConversationStore", "VectorHit",
        "VectorStore", "VectorStoreBase",
    ),
    "hubofhubs.body.internal_context.interface": (
        "InternalContexting",
    ),
    "hubofhubs.body.internal_context.run_store.execution_record": (
        "ExecutionFact", "ExecutionRecord", "classify_exec_phase",
    ),
    "hubofhubs.body.internal_context.run_store.jsonl_ledger": (
        "default_directory",
    ),
    "hubofhubs.body.internal_context.run_store.runs": (
        "RunStore",
    ),
    "hubofhubs.body.internal_context.run_store.tool_ledger": (
        "FileToolLedger", "STUCK_OUTPUT_ALIKE", "STUCK_REASON_ALIKE", "ToolOutcome", "alike", "changed_something", "describe_failure",
        "failure_signature", "outcome_from_result", "repeated_failure", "unrecovered_failures",
    ),
    "hubofhubs.consciousness.communication": (
        "ANNOUNCE_KEY", "CommunicationPolicy", "DEFAULT_COMMUNICATION_POLICY", "DELIVER_ASK", "DELIVER_DURABLE", "DELIVER_NOTHING", "DELIVER_STATUS",
        "Delivery", "LONG_STRETCH_SECONDS", "TurnCommunicator", "TurnSoFar", "communicate",
    ),
    "hubofhubs.consciousness.asks_and_answers.interface": (
        "AskCarrying", "AnswersStore", "Classifier", "Runner",
    ),
    "hubofhubs.consciousness.asks_and_answers.acts": (
        "CONTRACT_VERSION", "route_reply", "to_ask",
    ),
    "hubofhubs.consciousness.asks_and_answers.doable": (
        "lines_an_ai_can_do",
    ),
    "hubofhubs.consciousness.asks_and_answers.ai_work": (
        "asked_for_now",
    ),
    "hubofhubs.consciousness.asks_and_answers.screens": (
        "screen_text",
    ),
    "hubofhubs.consciousness.asks_and_answers.answers": (
        "FileAnswers", "MemoryAnswers",
    ),
    "hubofhubs.consciousness.asks_and_answers.esoi_queue": (
        "EsoiQueue",
    ),
    "hubofhubs.consciousness.ai_session_experience.who_answers.interface": (
        "AnswererChoosing",
    ),
    "hubofhubs.consciousness.ai_session_experience.who_answers.answerers": (
        "AskEveryPerson", "ByWhatOnlyAPersonHolds",
    ),
    "hubofhubs.consciousness.judgment_calls.confirm_answer.interface": (
        "AnswerConfirming",
    ),
    "hubofhubs.consciousness.judgment_calls.confirm_answer.judging": (
        "AskEveryAnswer", "CertaintyLine", "ExpectedLoss",
    ),
    "hubofhubs.consciousness.judgment_calls.confirm_answer.stakes": (
        "read_stakes",
    ),
    "hubofhubs.consciousness.judgment_calls.confirm_answer.stated": (
        "SURE_LEVELS", "SURE_RULE",
    ),
    "hubofhubs.consciousness.judgment_calls.path_confirmations.interface": (
        "ConfirmationLimiting",
    ),
    "hubofhubs.consciousness.judgment_calls.path_confirmations.limiting": (
        "BatchedAndLearned", "NeverAsk", "OneByOne",
    ),
    "hubofhubs.intelligence.subconscious.find_applicable_solution.fused": (
        "FusedSimilarity",
    ),
    "hubofhubs.consciousness.judgment_calls.next_focus.interface": (
        "FocusJudging",
    ),
    "hubofhubs.consciousness.judgment_calls.next_focus.choosing": (
        "CompareThenRecommend",
    ),
    "hubofhubs.consciousness.judgment_calls.next_question.interface": (
        "QuestionChoosing",
    ),
    "hubofhubs.consciousness.judgment_calls.next_question.choosing": (
        "MostImportantAlways", "OldestFirst", "WorthLessTheInterruption",
    ),
    "hubofhubs.consciousness.conversation_parts.interface": (
        "ConversationParting",
        "RequestCoordinating",
    ),
    "hubofhubs.consciousness.conversation_parts.overlap": (
        "NewRequest",
        "Relation",
        "RelationNeeded",
        "RunningRequest",
        "how_it_relates",
        "how_it_relates_awaited",
    ),
    "hubofhubs.consciousness.conversation_parts.judging": (
        "relation_judge",
    ),
    "hubofhubs.consciousness.conversation_parts.earlier": (
        "EARLIER_MESSAGES_READ",
        "earlier_as_read",
    ),
    "hubofhubs.consciousness.conversation_parts.follow_up": (
        "EarlierMessage",
        "follow_up_judge",
        "just_answered",
    ),
    "hubofhubs.consciousness.conversation_parts.participants": (
        "Conversation",
        "ConversationMessage",
        "Participant",
    ),
    "hubofhubs.consciousness.conversation_parts.addressing": (
        "Addressing",
        "ConversationPart",
        "JudgementNeeded",
        "whom_it_is_for",
        "whom_it_is_for_awaited",
    ),
    "hubofhubs.consciousness.conversation_parts.naming": (
        "speaker_label",
        "speaker_names",
    ),
    "hubofhubs.consciousness.judgment_calls.one_thing_unasked.interface": (
        "OfferingUnasked",
    ),
    "hubofhubs.consciousness.judgment_calls.one_thing_unasked.choosing": (
        "OneCallOverTheirDays",
    ),
    "hubofhubs.intelligence.mind.kept_path.interface": (
        "KeptOutputs", "NothingHappened", "PathContinuing", "PathResult", "PathStep",
    ),
    "hubofhubs.intelligence.mind.kept_path.stores": (
        "FolderKept", "KeptAsk", "MemoryKept",
    ),
    "hubofhubs.intelligence.mind.kept_path.continuing": (
        "KeptByDigest", "StartOver",
    ),
    "hubofhubs.consciousness.feedback_learning.interface": (
        "FeedbackLearning",
    ),
    "hubofhubs.consciousness.interface": (
        "HumanAdapting",
    ),
    "hubofhubs.consciousness.judgment_calls.interface": (
        "JudgmentCalling",
    ),
    "hubofhubs.consciousness.prioritization.interface": (
        "Prioritizing",
    ),
    "hubofhubs.consciousness.prioritization.types": (
        "Ranked", "Stated",
    ),
    "hubofhubs.consciousness.representatives.interface": (
        "Representing",
    ),
    "hubofhubs.consciousness.representatives.representatives": (
        "default_representative",
    ),
    "hubofhubs.consciousness.representatives.stop_limits": (
        "resolve_stop_limits",
    ),
    "hubofhubs.consciousness.simulated_people.interface": (
        "Casting",
    ),
    "hubofhubs.consciousness.simulated_people.attribute_grid_cast": (
        "AttributeGridCast", "spread", "coverage",
    ),
    "hubofhubs.consciousness.request_intake.interface": (
        "RequestIntaking",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.interface": (
        "Conversing",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.structure_lines": (
        "structure_lines",
    ),
    "hubofhubs.consciousness.ai_session_experience.interface": (
        "SessionExperiencing",
    ),
    "hubofhubs.consciousness.ai_session_experience.frontend_interface.interface": (
        "FrontendInterfacing",
    ),
    "hubofhubs.consciousness.ai_session_experience.frontend_interface.wire": (
        "snapshot_of",
    ),
    "hubofhubs.consciousness.ai_session_experience.structure_in_view.interface": (
        "StructureViewing",
    ),
    "hubofhubs.consciousness.ai_session_experience.structure_in_view.tree": (
        "load_tables", "structure_view",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.card_scoped_learning": (
        "active_card_terms", "gate_terms", "learn_card_references", "learnable_candidates",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.interface": (
        "LocalFileContexting",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience": (
        "Block", "TerminalState", "answer_ask", "close_ask", "continue_message", "fold_ask", "settle", "toggle_trail", "toggle_updates",
        "unfold_ask",
    ),
    "hubofhubs.consciousness.feedback_learning.mistakes": (
        "MISTAKE_KINDS", "attribute", "carries_private", "grouped", "neutral_case", "outlets", "build_mistake",
    ),
    "hubofhubs.consciousness.feedback_learning.propose": (
        "ScopedRecordEdit", "SIGNALS",
    ),
    "hubofhubs.consciousness.feedback_learning.recognised_correction": (
        "RecognisedCorrection",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.asks": (
        "error_block", "is_for_viewer",
    ),
    "hubofhubs.consciousness.ai_session_experience.session_events": (
        "AgentEnded", "AgentStarted", "Approve", "Capabilities", "Control", "Finished", "Harness", "Refuse", "Resume", "Review", "RunStarted", "SessionEvent",
        "Notice", "Step", "Steer", "Stop", "Usage", "Waiting", "control_from_dict", "event_from_dict",
    ),
    "hubofhubs.consciousness.ai_session_experience.session_adapters": (
        "LoopLines", "StreamJson", "loop_log_events", "progress_events", "report_events",
    ),
    "hubofhubs.consciousness.ai_session_experience.session_harnesses": (
        "ApprovalGate", "Briefed", "Framed", "Limited", "LoopHarness", "Remembered", "StreamHarness", "Tailed",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.session_view": (
        "SessionReport", "SessionView", "replay",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.session_keys": (
        "ScriptedKeys", "TtyKeys",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.live": (
        "LiveSession",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.polished.session": (
        "PolishedSession",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.polished.menu": (
        "MenuItem",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.work": (
        "WorkTerminal", "default_harness", "harness_builder", "terminal_arm",
    ),
    "hubofhubs.consciousness.ai_session_experience.opencode_server.host": (
        "SlashCommand", "host_in_opencode", "opencode_available",
    ),
    "hubofhubs.consciousness.ai_session_experience.opencode_server.command": (
        "default_tier", "offered_choices",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.trace": (
        "WorkTrace", "domain_of", "project", "validate",
    ),
    "hubofhubs.intelligence.critical_thinking.decision_check.agreement": (
        "AgreementCheck", "AgreementWithKnownMistakes", "DraftAsGiven", "MajorityVote", "SingleVerify", "UNCONFIRMED_REPLY",
    ),
    "hubofhubs.intelligence.critical_thinking.decision_check.checks": (
        "CheckBinding", "View", "Vote", "as_binding", "merged_findings_block", "read_merged_findings",
    ),
    "hubofhubs.intelligence.critical_thinking.decision_check.interface": (
        "ClaimJudging", "DecisionChecking", "OUTCOMES",
    ),
    "hubofhubs.intelligence.critical_thinking.decision_check.remainder": (
        "Unit", "cohere", "cohered_text", "complete", "dangling", "joined", "shorten", "shortened_text", "units_of",
    ),
    "hubofhubs.intelligence.critical_thinking.decision_check.sentence_ends": ("AFTER_END",),
    "hubofhubs.intelligence.critical_thinking.decision_check.mistakes": (
        "CONFIRMED_FAILURE", "Line", "LineBook", "Mistake", "MistakeLog", "adopt", "distill", "new_mistake", "overruled_mistakes", "retire",
    ),
    "hubofhubs.intelligence.critical_thinking.esoi_application.apply": (
        "RecordFieldEdit", "TableRecords",
    ),
    "hubofhubs.intelligence.critical_thinking.esoi_application.interface": (
        "CertaintyReading", "EsoiApplying", "RecordsSource",
    ),
    "hubofhubs.intelligence.critical_thinking.esoi_application.application_drafts": (
        "Candidate", "INPUT_KINDS", "ONLY_STATED_KINDS", "PRECEDENCE", "input_facts", "join_values", "known_values"),
    "hubofhubs.intelligence.critical_thinking.esoi_application.elicit": (
        "clarify_first", "elicit", "elicit_together", "interface_of", "open_to_experiment", "parameter_change", "safe_to_act", "use_record", "what_follows",
    ),
    "hubofhubs.intelligence.critical_thinking.esoi_application.certainty": (
        "certainty_from_words",
    ),
    "hubofhubs.intelligence.critical_thinking.what_work_settles.interface": ("WorkSpecifying",),
    "hubofhubs.intelligence.critical_thinking.what_work_settles.settle": ("OneReadingThenTheWriter",),
    "hubofhubs.intelligence.critical_thinking.what_work_settles.around_work": ("Specified", "SpecifiedSession", "kept_line", "specified_in"),
    "hubofhubs.intelligence.critical_thinking.structure_in_conversation.interface": ("StructureInConversation",),
    "hubofhubs.intelligence.critical_thinking.structure_in_conversation.moves": ("MOVES", "NoStructure", "StructureMove", "missing", "ids_of"),
    "hubofhubs.intelligence.critical_thinking.structure_in_conversation.terms": ("TERMS", "vocabulary_note"),
    "hubofhubs.intelligence.critical_thinking.structure_in_conversation.advisory": ("advisory_checks",),
    "hubofhubs.intelligence.critical_thinking.goal_completion.done_evidence": (
        "CONTINUE", "Reading", "clean_requirements", "continue_decision", "coverage_gap", "coverage_progress", "evidence_coverage", "interim_data",
        "measure", "parse_coverage", "render_continue_plan", "render_coverage_line", "render_requirements", "rubric_coverage",
    ),
    "hubofhubs.intelligence.critical_thinking.goal_completion.critical_data": (
        "ANSWER_JUDGE_PROMPT", "declare", "judge_answer", "reason_unread", "unread", "unread_sources",
    ),
    "hubofhubs.intelligence.critical_thinking.goal_completion.said_done": ("said_done",),
    "hubofhubs.intelligence.critical_thinking.goal_completion.sections_that_answer": ("SectionsChosen", "sections_that_answer"),
    "hubofhubs.intelligence.subconscious.guide_search.interface": (
        "GuideSearching",
    ),
    "hubofhubs.intelligence.subconscious.guide_search.pages": (
        "GuideSection", "absolute_guide_links", "guide_pages", "guide_sections", "heading_anchor", "split_guide_page",
    ),
    "hubofhubs.intelligence.subconscious.guide_search.published": (
        "PUBLISHED_PAGES", "PublishedPages",
    ),
    "hubofhubs.intelligence.subconscious.guide_search.ranking": (
        "GuideSettings", "best_guide_sections", "relevant_excerpt",
    ),
    "hubofhubs.intelligence.subconscious.guide_search.searching": (
        "GuideByModelChoice", "GuideByWords", "GuideFound",
    ),
    "hubofhubs.intelligence.critical_thinking.goal_completion.requested_figures": (
        "figures_prompt", "figures_verdict", "parse_figures_judgment", "sum_figure_rows",
    ),
    "hubofhubs.intelligence.critical_thinking.goal_completion.interface": (
        "GoalCompleting",
    ),
    "hubofhubs.intelligence.critical_thinking.goal_completion.stop_rule": (
        "STOP_DECISIONS", "selected_goal_checker", "selected_stop_decider", "untried_routes",
    ),
    "hubofhubs.intelligence.critical_thinking.goal_completion.sufficiency": (
        "AbridgedTurnState", "READ_SPEC_KEYS", "collect_abridged_items", "render_abridged_notice",
    ),
    "hubofhubs.intelligence.critical_thinking.approach_choice.interface": ("ApproachChoosing",),
    "hubofhubs.intelligence.critical_thinking.approach_choice.forecast_choice": ("ForecastChoice",),
    "hubofhubs.intelligence.critical_thinking.solution_passes.approach_choice": (
        "DEFAULT_VIEWS", "choose_approach", "propose_approaches",
    ),
    "hubofhubs.intelligence.critical_thinking.pursuit": (
        "BoundedReplan", "Increment", "LADDER", "REFUSED_BOOKKEEPING", "bookkeeping_only", "choose_increment", "doable_by_ai", "only_bookkeeping_writes",
    ),
    "hubofhubs.intelligence.critical_thinking.solution_passes.solution_run": (
        "keep_better", "met_count", "solution_frame", "unmet_by_unit",
    ),
    "hubofhubs.intelligence.critical_thinking.metric_upkeep.interface": (
        "MetricUpkeeping",
    ),
    "hubofhubs.intelligence.critical_thinking.metric_upkeep.upkeep": (
        "RecordFieldUpkeep", "state_of",
    ),
    "hubofhubs.intelligence.critical_thinking.problem_context.interface": ("ProblemContextGathering",),
    "hubofhubs.intelligence.critical_thinking.problem_context.signals_first": ("SignalsFirst", "SupportWhatIsNamed", "signal_of", "in_turn"),
    "hubofhubs.intelligence.critical_thinking.context_sufficiency.interface": (
        "ContextSufficiency",
    ),
    "hubofhubs.intelligence.critical_thinking.context_sufficiency.judge": (
        "ScoredAgainstALine", "agreement", "line_from_cases",
    ),
    "hubofhubs.intelligence.critical_thinking.esoi_application.repo_records": (
        "RepoRecords",
    ),
    "hubofhubs.intelligence.critical_thinking.solution_passes.interface": (
        "DEFAULT_LIMITS", "SolutionConsidering",
    ),
    "hubofhubs.intelligence.critical_thinking.solution_passes.passes": (
        "NetworkPasses",
    ),
    "hubofhubs.intelligence.critical_thinking.solution_passes.depth": (
        "build_out", "default_combine", "default_split", "verbatim_combine",
    ),
    "hubofhubs.intelligence.critical_thinking.solution_passes.write_back": (
        "combined_check", "descendants", "proposals_of",
    ),
    "hubofhubs.intelligence.subconscious.relevant_solutions.interface": (
        "SolutionRelevance",
    ),
    "hubofhubs.intelligence.subconscious.relevant_solutions.gate": (
        "DEFAULT_MIN_SCORE", "selected", "threshold_from_cases",
    ),
    "hubofhubs.intelligence.subconscious.relevant_solutions.network": (
        "SolutionNetwork", "network_of",
    ),
    "hubofhubs.intelligence.subconscious.relevant_solutions.records_index": (
        "RecordsIndex", "shaped",
    ),
    "hubofhubs.intelligence.subconscious.relevant_solutions.records_then_model": (
        "RecordsThenModel",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.folder_view.interface": (
        "FolderViewing",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.folder_view.choice": (
        "FolderChoice", "LeftOut", "Pick",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.folder_view.judgment": (
        "folder_verdict", "file_verdict", "is_copy_folder", "path_verdict", "scan",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.folder_view.ported_baseline": (
        "PortedBaseline",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.folder_view.evidence_ranked": (
        "EvidenceRanked",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.folder_view.model_pick": (
        "ModelPick",
    ),
    "hubofhubs.intelligence.subconscious.solution_briefs": (
        "briefs",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.cards_from_files.knowledge_cards": (
        "cards_of", "knowledge_card", "solution_card",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.knowledge_pick": (
        "pick",
    ),
    "hubofhubs.intelligence.mind.planner.solution_pieces": (
        "tie",
    ),
    "hubofhubs.intelligence.critical_thinking.interface": (
        "CriticalThinking",
    ),
    "hubofhubs.intelligence.critical_thinking.flow": (
        "CriticalThinkingComposition",
    ),
    "hubofhubs.intelligence.critical_thinking.metric_translation.milestone_tier": (
        "MilestoneTier", "metric_tiers",
    ),
    "hubofhubs.intelligence.critical_thinking.metric_translation.interface": (
        "MetricTranslating",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.citations": (
        "dois_in", "strip_unlisted_dois",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.date_arithmetic": (
        "DAY_THEN_MONTH", "MONTHS", "MONTH_NUMBER", "MONTH_THEN_DAY", "dates_in", "day_count_errors", "event_offset_errors", "month_of", "right_weekdays", "today_of",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.em_dash_free": (
        "clean_value", "remove_em_dashes",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding": (
        "clock_times", "evidence_of", "strip_unsupported",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.interface": (
        "ResponseJudging",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.link_detect": (
        "MAX_LISTED_LINKS", "links_in_message",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.machine_paths": (
        "clean_roots", "relativize", "without_id_asides",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.link_guard": (
        "DEAD", "LinkGuard", "LinkPolicy", "OK", "UNKNOWN", "build_link_guard", "evidence_text", "normalize_url_for_match",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.levelled_rating": (
        "LevelledRating",
    ),
    "hubofhubs.intelligence.critical_thinking.response_quality.structure_callers": (
        "ask_callable", "model_provider", "rate_specification", "scale_mapping", "search_judge",
    ),
    "hubofhubs.intelligence.higher_mind.guidance.interface": (
        "Guiding",
    ),
    "hubofhubs.intelligence.higher_mind.interface": (
        "HigherMind",
    ),
    "hubofhubs.intelligence.higher_mind.long_term_memory.interface": (
        "LongTermMemory",
    ),
    "hubofhubs.intelligence.higher_mind.long_term_memory.recall": (
        "CardStoreRecall", "FileRecall", "RecentWindow",
    ),
    "hubofhubs.intelligence.higher_mind.objectives.next_milestone": (
        "NextMilestone",
    ),
    "hubofhubs.intelligence.higher_mind.objectives.interface": (
        "Objectives",
    ),
    "hubofhubs.intelligence.interface": (
        "InformationProcessing",
    ),
    "hubofhubs.intelligence.mind.context_intake.doctrine": (
        "Doctrine", "Rule", "assemble_doctrine", "check_rules",
    ),
    "hubofhubs.intelligence.mind.context_intake.interface": (
        "ContextTaking",
    ),
    "hubofhubs.intelligence.mind.delegation.interface": (
        "Delegating", "PieceGating", "ProjectCoding",
    ),
    "hubofhubs.intelligence.mind.delegation.limits": (
        "AUTO_FOLLOWUP_ASK_MAX_CHARS", "AUTO_FOLLOWUP_DONE_MAX_CHARS", "AUTO_FOLLOWUP_MAX_RUNS", "AUTO_FOLLOWUP_REMAINING_MAX_CHARS",
        "AUTO_FOLLOWUP_TOKEN_BUDGET", "DEEP_CONTINUATION_TURN_MULTIPLIER_CAP", "DEFAULT_CARD_MERGE_SIMILARITY", "DEFAULT_DEEP_MAX_TURNS",
        "DEFAULT_MAX_CONSECUTIVE_READS", "DEFAULT_MAX_DEEP_SUBTASKS", "DEFAULT_MAX_ELAPSED_SECONDS", "DEFAULT_MAX_GATHERED_CHARS",
        "DEFAULT_MAX_RESEARCH_SECONDS", "DEFAULT_RESEARCH_TURN_STEPS",
        "DEFAULT_MAX_GATHER_CHARS", "DEFAULT_MAX_PARALLEL", "DEFAULT_MAX_PLAN_STAGES", "DEFAULT_MAX_PLAN_TASKS",
        "DEFAULT_MAX_READS_PER_STEP", "DEFAULT_MAX_STEPS", "DEFAULT_MAX_SUBQUESTIONS", "DEFAULT_PLANNER_ABBREVIATE_REPEAT_CONTEXT",
        "DEFAULT_PLANNER_COMPRESS_OVER", "DEFAULT_PLANNER_CONTEXT_MAX_CHARS", "DEFAULT_PLANNER_GATHERED_MAX_CHARS",
        "DEFAULT_PLANNER_RECENT_FULL", "DEFAULT_PLANNER_TRANSCRIPT_MAX_CHARS", "PENDING_READ_MAX_RUNS", "result_landed_work",
        "result_reports_something",
    ),
    "hubofhubs.intelligence.mind.delegation.solution_workers": (
        "SolutionReport", "work_solution",
    ),
    "hubofhubs.intelligence.mind.delegation.overseer.oversee": (
        "OverseeMixin",
    ),
    "hubofhubs.intelligence.mind.delegation.overseer.risk": (
        "OVERSEE_TOOL", "OverseerSignal", "RunOverseer", "to_risk_signal",
    ),
    "hubofhubs.intelligence.mind.delegation.overseer.turn": (
        "Emitter", "TurnCardCache",
    ),
    "hubofhubs.intelligence.mind.delegation.overseer.watch": (
        "worth_a_look",
    ),
    "hubofhubs.intelligence.mind.interface": (
        "Reasoning",
    ),
    "hubofhubs.intelligence.mind.one_worker.tools": ("tool_of",),
    "hubofhubs.intelligence.mind.one_worker.parts": (
        "Reader", "one_worker_parts", "parts_for_tiers",
    ),
    "hubofhubs.intelligence.mind.request_flow": (
        "Decision", "FoundBeside", "Host", "Limits", "Parts", "QuietHost", "Response", "respond_to_request",
    ),
    "hubofhubs.intelligence.mind.request_record": (
        "Asked", "Finding", "RequestRecord", "Version",
    ),
    "hubofhubs.intelligence.mind.delegation.coding": (
        "RulesThenRating",
    ),
    "hubofhubs.intelligence.mind.delegation.gate": (
        "RiskThenJudgment",
    ),
    "hubofhubs.intelligence.mind.planner.replan": (
        "PlanAgainWhatFailed", "failed_pieces",
    ),
    "hubofhubs.intelligence.mind.planner.interface": (
        "DependentTasks", "Planning", "Replanning",
    ),
    "hubofhubs.intelligence.mind.planner.plan": (
        "PlanDecision",
    ),
    "hubofhubs.intelligence.mind.planner.schema": (
        "compact_schema", "normalize_choice", "strip_schema_descriptions",
    ),
    "hubofhubs.intelligence.mind.planner.staged_plan": (
        "NeedsGraph", "count_tasks", "depths_of", "graph_of", "is_staged", "normalize_staged_subtasks", "sequence_stages", "split_plan", "step_allows", "tasks_flat", "tasks_in",
    ),
    "hubofhubs.intelligence.mind.reference_resolver.interface": (
        "OUTCOMES", "ReferenceResolving",
    ),
    "hubofhubs.intelligence.mind.reference_resolver.resolving": (
        "ExactMatch", "ModelJudged", "ReferenceNotSettled", "SharedWords",
    ),
    "hubofhubs.intelligence.mind.request_router.interface": (
        "PATHS", "PATH_ROUTE", "ROUTES", "RequestRouting",
    ),
    "hubofhubs.intelligence.mind.request_router.routing": (
        "MajorityFloor", "PlanDerived", "RouteError", "SingleClassifier",
        "parse_route", "route_from_report",
    ),
    "hubofhubs.intelligence.subconscious.focus_context.logged_days": ("logged_days_line",),
    "hubofhubs.intelligence.mind.response_writer.interface": (
        "ResponseWriting",
    ),
    "hubofhubs.intelligence.mind.text": (
        "clip_head_and_tail", "ellipsize", "sentence",
    ),
    "hubofhubs.intelligence.nervous_system.interface": (
        "RiskWatching",
    ),
    "hubofhubs.consciousness.judgment_calls.finished_output": (
        "finished_binding", "judge_finished", "word_question",
    ),
    "hubofhubs.consciousness.judgment_calls.judgment": (
        "SeverityPolicy",
    ),
    "hubofhubs.intelligence.nervous_system.structure_watch.interface": (
        "StructureWatching",
    ),
    "hubofhubs.intelligence.nervous_system.structure_watch.session": (
        "work_hook",
    ),
    "hubofhubs.intelligence.nervous_system.structure_watch.watch": (
        "BestTierCall", "FindingsOnly",
    ),
    "hubofhubs.intelligence.proactivity.interface": (
        "Proactive",
    ),
    "hubofhubs.intelligence.proactivity.standing_work": (
        "INCOMING_ITEMS_STANDARD", "STANDING_INSTRUCTIONS_STANDARD", "STANDING_WORK_STANDARD",
    ),
    "hubofhubs.intelligence.proactivity.triggers": (
        "attach_events", "candidate_of", "in_priority_order",
    ),
    "hubofhubs.intelligence.proactivity.recurrence": (
        "Recurrence", "next_due",
    ),
    "hubofhubs.intelligence.proactivity.window": (
        "Window",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.cards_from_files.cards_from_files": (
        "changed_cards", "file_card", "group_card",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.cards_from_files.conversation_card_builder": (
        "ConversationCardBuilder",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.cards_from_files.conversation_format": (
        "compact_message", "conversation_digest", "conversation_messages", "conversation_metadata", "conversation_timestamp",
        "conversation_to_text", "find_conversation_dirs", "is_claude_conversation", "load_conversations", "nl_terms", "parse_date_bound",
        "rank_candidates_by_digest", "resolve_conv_key", "scan_conversation_files", "select_current_slice", "select_related",
        "timestamp_in_range", "truncate_transcript_middle",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.cards_from_files.interface": (
        "CardGrouping", "CardsFromFiles",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.abstain": (
        "AbstainingHybrid", "AbstainingLearned", "CONFIDENCE_FLOOR", "confidence",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.assemblers.composite_assembler": (
        "CompositeContextAssembler", "find_assembler",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.assemblers.hybrid_assembler": (
        "CONSOLIDATE_MIN_REMAINING_SECONDS", "RRF_K", "VECTOR_RANK_WEIGHT", "arm_scores", "fused_card_order",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.assemblers.record_assembler": (
        "RecordContextAssembler",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.assemblers.vector_assembler": (
        "MAX_SEED_ITEMS_DEFAULT", "SNIPPET_MAX_CHARS", "VECTOR_HIT_MAX_CARD_REFS", "VECTOR_HIT_MAX_CARD_REF_CHARS",
        "seed_source_takes_limit", "snippet", "task_slug",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.context_cards.affinity_tags": (
        "affinity_factor",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.context_cards.card_content_render": (
        "MAX_CARD_REFS", "MAX_CARD_REF_CHARS", "MAX_CARD_REF_ITEM_CHARS", "content_identity_key", "content_item_text", "dedupe_content",
        "filter_content_by_time_range", "locator_label", "mark_items_used", "normalize_content", "rank_content_by_recency_relevance",
        "render_block_lines", "render_card_content", "clear_resolution_memo", "render_card_content_blocks", "tokenize",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.context_cards.card_selection": (
        "CONTEXT_DEPTH_KEY", "DECISIVE_CARD_SCORE", "DEPTH_RETRIEVE", "CardMetadata", "cheap_result_is_decisive", "retrieve_only", "stable_card_order",
        "with_retrieve_depth",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.context_cards.card_thread": (
        "ACTION_CONTINUE", "ACTION_NEW", "ACTION_SWITCH", "CardCandidate", "CardThreadContext", "CardThreadDecision", "FINISHED_STATUSES",
        "STATUS_ACTIVE", "STATUS_ARCHIVED", "STATUS_COMPLETED", "STATUS_DORMANT", "card_id_set", "find_duplicate_label", "lifecycle_note",
        "merge_candidates", "normalize_label", "parse_card_thread", "penalized_budget", "rank_card_first", "render_thread_hint",
        "select_thread_floor", "split_by_card",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.context_cards.reference_resolver": (
        "NoteResolver", "ReferenceResolver", "build_resolver_registry", "coerce_resolver", "collect_reference_resolvers",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.context_cards.scope_tags": (
        "ScopeTags", "as_tag_list", "scope_tags_allow", "scope_tags_from_keys", "union_scope_tags",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.dense": (
        "DenseBgeSmall", "LatentSemantic",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.fusion": (
        "Candidates", "FeatureRerank", "FeatureRerankNoPriors", "HybridRrf",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.interface": (
        "CandidateChoosing", "ContextRetrieval", "KeywordQueryWriting", "NeedFinding", "QueryWriting", "TaskDescribing",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.learned": (
        "LearnedRerank",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.lexical": (
        "Bm25Body", "Bm25Fielded", "Bm25WholeFiles",
    ),
    "hubofhubs.intelligence.subconscious.interface": (
        "Remembering",
    ),
    "hubofhubs.intelligence.subconscious.focus_context.interface": (
        "FocusContexting",
    ),
    "hubofhubs.intelligence.subconscious.focus_context.notes": ("Note", "note_of"),
    "hubofhubs.intelligence.subconscious.focus_context.retrieval_plan": (
        "Slice", "ReadSource", "ReadStep", "Plan", "PlannedRead", "Shortlist", "plan_retrieval", "code_plan", "read_planned", "shortlist", "rarity_scores",
    ),
    "hubofhubs.intelligence.subconscious.focus_context.brief": (
        "FocusContext",
    ),
    "hubofhubs.intelligence.subconscious.focus_context.settings": (
        "ContextSettings", "Source", "configured", "read_settings",
    ),
    "hubofhubs.intelligence.subconscious.focus_context.sources": (
        "load_notes",
    ),
    "hubofhubs.intelligence.subconscious.focus_context.grounded": (
        "Grounded", "grounded_builder",
    ),
    "hubofhubs.intelligence.subconscious.intuition.co_taken": (
        "CoTaken",
    ),
    "hubofhubs.intelligence.subconscious.intuition.interface": (
        "Intuiting",
    ),
    "hubofhubs.intelligence.subconscious.intuition.nearest_cards": (
        "NearestCards",
    ),
    "hubofhubs.intelligence.subconscious.neural_pathways.interface": (
        "Pathing", "PathwayLog",
    ),
    "hubofhubs.intelligence.subconscious.neural_pathways.file_pathway_log": (
        "FilePathwayLog",
    ),
    "hubofhubs.intelligence.subconscious.neural_pathways.matched_paths": (
        "MatchedPaths",
    ),
    "hubofhubs.intelligence.subconscious.neural_pathways.no_pathway": (
        "NoPathway",
    ),
    "hubofhubs.intelligence.subconscious.neural_pathways.strengthened_paths": (
        "StrengthenedPaths",
    ),
    "hubofhubs.intelligence.subconscious.neural_pathways.turn_support": (
        "entry_for", "read_ahead", "record_later", "run_ahead",
    ),
    "hubofhubs.self.assembler.interface": (
        "WholeAssembling",
    ),
    "hubofhubs.self.assembler.oneline": (
        "Result",
    ),
    "hubofhubs.self.integrity.audit": (
        "PromptsAsData", "config_share",
    ),
    "hubofhubs.self.integrity.interface": (
        "Genericity",
    ),
    "hubofhubs.self.integrity.measure": (
        "KINDS",
    ),
    "hubofhubs.self.interface": (
        "SelfAnswering",
    ),
    "hubofhubs.consciousness.ai_session_experience.opencode_server.screen_log": ("keep_logs_off_the_screen",),
    "hubofhubs.self.role_understanding.term_grounding": ("ground_terms", "term_lines", "ungrounded", "glossary_index"),
    "hubofhubs.self.role_understanding.interface": (
        "RoleUnderstanding",
    ),
    "hubofhubs.world.interface": (
        "TakingIn",
    ),
    "hubofhubs.world.learning.interface": (
        "Staying",
    ),
    "hubofhubs.world.learning.investigation_store": (
        "record_investigation",
    ),
    "hubofhubs.world.learning.recorded_research": (
        "RecordedResearch",
    ),
    "hubofhubs.world.learning.research_ports": (
        "ContextSink", "FolderKnowledge", "FolderStore", "InvestigationStore", "KnowledgeSink", "scope_of",
    ),
    "hubofhubs.world.learning.research_freshness_reader.interface": (
        "FreshnessReading",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.interface": (
        "CompactPromptForming", "KnowledgeSelecting", "PromptForming", "PromptMigration", "PromptRating", "SlotSupplying", "SpecWriting", "WorkerBriefing",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.brief": (
        "BriefError", "RecordedLines", "RenderedBrief", "brief_text", "render_brief",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.records": (
        "PromptSolution", "PromptSolutionError", "csv_records", "is_prompt_solution", "own_records", "prompt_solution", "prompt_solutions", "repo_records",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.render": (
        "EXISTING", "INTEGRATING", "RecordsRender", "RenderedPrompt", "Filled", "parse_reply", "render_prompt", "response_schema", "run_prompt", "template_of",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.knowledge": (
        "DirectThenRanked", "offers_from", "items_for",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.standards": (
        "standards_of", "standards_supplier",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.supply": (
        "Datum", "ThreadedSuppliers", "suppliers_of", "supply",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.rating": (
        "ChecksThenTierOne", "deterministic_checks", "record_tier_one", "tier_one_brief", "verify_reply",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.spec_writer": (
        "SpecDraft", "esoi_check",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.migrate": (
        "AccountedGate", "compare", "guard", "migration_check", "propose_homes", "segment", "spec_digest", "verify_accounting",
    ),
    "hubofhubs.world.model_plumbing.solution_prompts.call_sites": (
        "scan_model_calls", "ratchet",
    ),
    "hubofhubs.world.model_plumbing.answers_for_esoi": ("NoModelAnswer",),
    "hubofhubs.world.model_plumbing.via_vendor": ("ViaVendor",),
    "hubofhubs.world.model_plumbing.interface": (
        "ModelPlumbing",
    ),
    "hubofhubs.world.model_plumbing.model": (
        "ModelProvider", "ModelProviderBase", "STEP_JUDGE", "STEP_NARRATION", "STEP_PLAN", "STEP_REPLY", "STEP_SELECT", "STEP_SUMMARIZE",
        "STEP_UNDERSTAND", "STEP_VERIFY", "answer_with_reasoning", "plan_with_step",
    ),
    "hubofhubs.world.model_plumbing.model_tier_chooser.interface": (
        "TierSelection",
    ),
    "hubofhubs.world.model_plumbing.model_tier_chooser.tiers": (
        "rates",
    ),
    "hubofhubs.world.model_plumbing.scope": (
        "ScopedThreadPoolExecutor", "bound_usage_scope",
    ),
    "hubofhubs.world.model_plumbing.signature_probe": (
        "accepted_fields", "accepted_keywords", "filter_keywords",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.anthropic": (
        "AnthropicProvider",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.call_guard": (
        "CallBudgetExceeded", "CallGuard", "CallLimits", "KeyedCallRefused", "ModelNotAllowed",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli": (
        "AuthenticationError", "CLI_RUNNABLE_MODELS", "ClaudeCliProvider", "LOGIN", "UsageLimitError", "_flatten_block", "_flatten_messages", "authentication_failed", "extract_json_object", "forced_out_names", "login_failure", "points_at_spend_proxy", "stops_work", "subscription_env",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.family": (
        "MODEL_PREFIX_PROVIDERS", "VENDOR_PREFIXES", "newest_in_family", "provider_name_for_model", "resolve_model_name", "split_tokens",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.gemini": (
        "GeminiProvider",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.interface": (
        "ModelCalling",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.layers": (
        "LayerBlock", "join_layers",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.openai": (
        "DeepSeekProvider", "OpenAIProvider",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.retry": (
        "format_provider_error", "retry_transient",
    ),
    "hubofhubs.world.model_plumbing.vendor_model_caller.router": (
        "MultiProvider",
    ),
    "hubofhubs.world.observation": (
        "Observation", "RetrievalAdapterBase",
    ),
    "hubofhubs.world.science.interface": (
        "WorldKnowing",
    ),
    "hubofhubs.world.science.openalex": (
        "OpenAlexWorks", "observation_of",
    ),
    "hubofhubs.world.tools.connected_system_operations.google_chat_adapter": (
        "ChatReadError", "DEFAULT_CHAT_SCOPES", "GoogleChatAdapter", "service_account_token_provider", "space_label",
    ),
    "hubofhubs.world.tools.connected_system_operations.google_drive_adapter": (
        "DEFAULT_DRIVE_SCOPES", "GoogleDriveAdapter", "parse_drive_url",
    ),
    "hubofhubs.world.tools.connected_system_operations.interface": (
        "ConnectedOperating", "OperationWriting", "SourceReading",
    ),
    "hubofhubs.world.tools.connected_system_operations.mcp_client": (
        "MCPClient", "MCPResourceResult", "MCPServerSpec", "MCPToolResult",
    ),
    "hubofhubs.world.tools.connected_system_operations.mcp_operations": (
        "MCPOperationRunner",
    ),
    "hubofhubs.world.tools.acknowledge": (
        "ACK_TEXT", "ACK_WITHIN_SECONDS", "Acknowledger", "MODEL_ACK_TARGET_SECONDS", "STAGE_MODEL", "STAGE_PLACEHOLDER", "STATUS_KIND_ACK",
        "ack_event", "ack_stage", "is_ack", "model_ack_event",
    ),
    "hubofhubs.world.tools.command_running": (
        "CommandResult", "refusal", "run_command", "sandbox_wrap",
    ),
    "hubofhubs.world.tools.connected_system_operations.notion_adapter": (
        "NOTION_VERSION", "NotionAdapter", "NotionError", "build_notion_filter", "dashed", "env_token_provider", "file_token_provider", "normalize_id", "static_token_provider",
    ),
    "hubofhubs.world.tools.deep": (
        "DeepResult", "DeepRunner", "DeepRunnerBase", "FUTURE_CONTEXT_VIA_FIELD", "FUTURE_CONTEXT_VIA_OUTPUT", "FileWriter",
        "FileWriterBase", "LAUNCH_MISSING_PROGRAM", "LAUNCH_PERMISSION_DENIED", "OperationWriter", "OperationWriterBase", "ProgressEvent",
        "ProgressSink", "ProgressSinkBase", "WRITE_SURFACE_AGENT", "WRITE_SURFACE_FILES", "WRITE_SURFACE_OPERATIONS", "WriteResult",
        "runner_starts_background_work", "runner_uses_deep_model",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.acp_config": (
        "ALLOW", "AcpSettings", "HUMAN", "REJECT", "classify_permission", "node_major_version", "permission_response", "select_option",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.acp_protocol": (
        "ACP_MODEL_FAMILIES", "ACP_PROTOCOL_VERSION", "AcpUnavailable", "DEFAULT_AGENT_BINARY", "EFFORT_CONFIG_ID", "FILE_CHANGE_KINDS",
        "FILE_CHANGE_TOOLS", "MAX_MESSAGE_CHARS", "MAX_THOUGHT_CHARS", "MIN_NODE_MAJOR", "MISSING", "MODEL_CONFIG_ID", "PHASE_DONE",
        "PHASE_ERROR", "PHASE_ESCALATED", "PHASE_HEARTBEAT", "PHASE_MESSAGE", "PHASE_PLAN", "PHASE_SESSION", "PHASE_STEER",
        "PHASE_THINKING", "PHASE_TOOL_CALL", "PHASE_TOOL_ERROR", "PHASE_TOOL_PROGRESS", "PHASE_TOOL_RESULT", "STEERING_EXT_METHOD",
        "STEERING_IDLE_BEHAVIOR", "STOP_REASON_FAILURES", "TOOL_COMPLETED", "TOOL_STATUS_PHASES", "chunk_text", "field_of",
        "landed_file_change", "meta_of", "tool_line", "tool_name_of", "translate_session_update", "truncate", "usage_from_prompt_response",
        "usage_from_update",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.acp_runner": (
        "AcpDeepRunner", "acp_model_family",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.acp_session": (
        "AcpRun", "AcpSessionClient", "open_agent_connection",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.contract": (
        "BALANCED_CLI_MODEL", "CANCEL_POLL_SECONDS", "CLAUDE_CODE_MODEL_PATTERN", "DEEP_REVIEW_CALL_TIMEOUT_SECONDS", "DEEP_REVIEW_PROMPT",
        "DEFAULT_CANCEL_GRACE_SECONDS", "DEFAULT_DEEP_REVIEW_MODEL", "DEFAULT_MONITOR_HEARTBEAT_SECONDS", "ESCALATION_ID_RE", "GoalRunner",
        "RESUME_TARGET_MISSING_MARKERS", "set_cli_model_translator", "SubprocessConfig", "WEB_TOOLS", "envelope_reports_no_work", "kill_process_group",
        "parse_deep_review", "parse_worker_output", "resume_target_missing", "signal_process_group", "stop_process_group",
        "is_claude_model", "cli_safe_model", "compose_goal_prompt", "compose_goal_prompt_fitted", "resolve_deep_launch", "resolve_deep_review_interval_seconds", "resolve_deep_timeout_seconds", "run_goal_accepts",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.control": (
        "ControlMessage", "RunControl",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.arm_choice": (
        "ArmChoice", "build_agent_runner", "choose_agent_arm", "harness_class",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.headless_runner": (
        "CodexCliRunner", "HeadlessCliRunner", "OpencodeRunner",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.interface": (
        "AgentSessions",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.providers": (
        "ANY", "credential_names", "drives", "model_for", "providers_of",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.launch": (
        "DeepLaunchSettings", "build_deep_argv", "lean_flags",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.session": (
        "SESSION_TAIL_MAX_ACTIONS", "SESSION_TAIL_MAX_BYTES", "SESSION_TAIL_MAX_CHARS", "SESSION_TAIL_THIN_OUTPUT_CHARS",
        "resolve_session_file", "session_record_paths", "subagent_work_in_flight", "worker_output_is_thin",
        "find_claude_project_dir", "find_session_file", "monitor_claude_session", "describe_session_activity", "landed_file_changes", "read_session_activity_tail", "resolved_model_from_session", "session_file_size", "session_replay_tokens", "claude_project_bases", "truncate_keep_end", "format_message_text",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.native_runner": (
        "NativeToolLoopRunner",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.solution_agents_runner": (
        "SolutionAgentsNativeRunner",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.solution_agents": (
        "SolutionSpec",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.tool_loop_runner": (
        "NativeToolCallingLoopRunner",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.framed_headless": (
        "HubWrapped", "OpencodeHubRunner",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.settings": (
        "GoalSettings", "resolve_goal_settings", "set_default_goal_settings",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.solution_loop": (
        "CallCounter", "LoopResult", "LoopState", "Tool", "run_loop",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.solution_loop_runner": (
        "SolutionLoopRunner", "as_solution_worker",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.stream_runner": (
        "DEFAULT_ECHO_WAIT_SECONDS", "LOOP_TICK_SECONDS", "MIN_STREAM_CONTROL_VERSION", "Sent", "StreamJsonGoalRunner", "StreamRun",
        "VERSION_CACHE", "VERSION_RE", "cli_version", "echo_text", "interrupt_line", "user_line",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.subprocess_runner": (
        "SubprocessGoalRunner",
    ),
    "hubofhubs.world.tools.events": (
        "EVENT_CARD_THREAD", "EVENT_CONTEXT", "EVENT_DECISION", "EVENT_DONE", "EVENT_EXEC", "EVENT_EXPLANATION", "EVENT_INTENT",
        "EVENT_INTERIM", "EVENT_MILESTONE", "EVENT_MODE_SIGNAL", "EVENT_OVERSEER", "EVENT_PARTIAL", "EVENT_PLAN", "EVENT_READ",
        "EVENT_REPLAN", "EVENT_RESULT", "EVENT_SESSION", "EVENT_STATUS", "EVENT_TOKENS", "EVENT_UNDERSTANDING", "EVENT_WORK_TRACE", "Mode",
        "SURFACING_EVENTS",
    ),
    "hubofhubs.world.tools.file_editing.fast_edit": (
        "FastEditRunner",
    ),
    "hubofhubs.world.tools.file_editing.str_replace_edit": (
        "StrReplaceEditRunner",
    ),
    "hubofhubs.world.tools.file_editing.interface": (
        "FileEditing",
    ),
    "hubofhubs.world.tools.agent_action_format.interface": (
        "ActionFormat",
    ),
    "hubofhubs.world.tools.command_execution.interface": (
        "CommandExecution",
    ),
    "hubofhubs.world.tools.file_reading.date_references": (
        "clamp_span", "date_references_in", "name_date", "name_in_span", "newest_dated", "resolve_date_reference", "span_text",
    ),
    "hubofhubs.world.tools.file_reading.document_text": (
        "extract_docx", "extract_pdf", "extract_xlsx",
    ),
    "hubofhubs.world.tools.file_reading.files_adapter": (
        "BINARY_EXTS", "FileReadingSettings", "FilesAdapter", "is_secretish", "resolve_in_tree",
    ),
    "hubofhubs.world.tools.file_reading.files_index": (
        "VisibleIndex",
    ),
    "hubofhubs.world.tools.file_reading.files_server": (
        "DEFAULT_MAX_HITS", "FileOperations", "MIN_TOKEN_LENGTH", "NOT_ALLOWED", "RequestHandler", "ServedFilesAdapter", "build_server", "dot_allowed", "hidden_component", "is_denied", "name_is_secret", "serve",
    ),
    "hubofhubs.world.tools.file_reading.interface": (
        "FileReading",
    ),
    "hubofhubs.world.tools.file_reading.remote_files_adapter": (
        "MAX_RESPONSE_BYTES", "RemoteFilesAdapter", "link_observation",
    ),
    "hubofhubs.world.tools.interface": (
        "Tooling",
    ),
    "hubofhubs.world.tools.secret_redaction": (
        "ASSIGNMENT_TEMPLATE", "BARE_PLACEHOLDERS", "CLI_LONG_FLAG", "CLI_SHORT_P", "DIGIT_REQUIRED_PATTERNS", "KEY_ASSIGNMENT",
        "PREFIXED_VALUE_PATTERNS", "REDACTED", "Redactor", "STRONG_ASSIGNMENT", "URI_CREDENTIALS", "digit_gate", "looks_like_reference",
        "redact", "redact_assignment", "redact_cli",
    ),
    "hubofhubs.world.tools.web_search.backends": (
        "ConfiguredJsonBackend", "FallbackSearchBackend", "dotted", "fill", "gemini_api_key_from_env", "load_file_specs",
    ),
    "hubofhubs.world.tools.web_search.cache": (
        "WebCache", "normalize_query",
    ),
    "hubofhubs.world.tools.web_search.fetch": (
        "FetchedPage", "PageFetchError", "UnsupportedContentTypeError", "canonicalize_url", "default_page_fetcher",
    ),
    "hubofhubs.world.tools.web_search.claude_login": (
        "ClaudeLoginBackend",
    ),
    "hubofhubs.world.tools.web_search.gemini": (
        "GeminiGroundingBackend",
    ),
    "hubofhubs.world.tools.web_search.google_link_reader": (
        "GoogleLinkConfig", "GoogleLinkReader", "GoogleReadError", "KIND_DOC", "KIND_FILE", "KIND_FOLDER", "KIND_FORM", "KIND_SHEET", "KIND_SLIDES", "ReadOnlyGoogleClient", "build_link_reader", "is_allowed_read_url", "parse_google_link", "sheet_orientation",
    ),
    "hubofhubs.world.tools.web_search.interface": (
        "SearchBackend",
    ),
    "hubofhubs.world.tools.web_search.limiter": (
        "DailyLimiter",
    ),
    "hubofhubs.world.tools.web_search.link_access": (
        "REASON_MESSAGES", "REASON_NOT_FOUND", "REASON_NOT_SHARED", "REASON_TOO_LARGE", "REASON_UNREACHABLE", "REASON_UNSUPPORTED_TYPE",
        "extract_pdf_text", "link_not_read_error", "rewrite_for_export",
    ),
    "hubofhubs.world.tools.web_search.page_extract": (
        "check_url_is_safe", "estimate_tokens", "extract_main_text", "select_passages", "split_passages",
    ),
    "hubofhubs.world.tools.web_search.provider_adapter": (
        "ProviderWebSearchAdapter",
    ),
    "hubofhubs.world.tools.web_search.query_spec": (
        "coerce_web_query",
    ),
    "hubofhubs.world.tools.web_search.research": (
        "paginate_text",
    ),
    "hubofhubs.world.tools.web_search.search_port": (
        "SearchBackendError", "SearchHit", "SearchResponse",
    ),
    "hubofhubs.world.tools.connected_system_operations.composite_retrieval_adapter": (
        "CompositeRetrievalAdapter",
    ),
    "hubofhubs.world.tools.connected_system_operations.mcp_retrieval_adapter": (
        "MCPRetrievalAdapter",
    ),
    "hubofhubs.consciousness.feedback_learning.feedback_ledger": (
        "ACCEPTED", "AWAITING_ACCEPTANCE", "AWAITING_ANSWER", "BLOCKED", "DECLINED", "DISPOSITIONS", "DONE", "FeedbackItem", "FeedbackKeeping",
        "FeedbackLedger", "FeedbackStore", "IN_FORCE", "IN_PROGRESS", "KIND_CONTEXT", "KIND_QUESTION", "KIND_REQUEST", "KIND_STANDING",
        "KIND_UNKNOWN", "MAX_HISTORY", "MAX_REMEMBERED_OFFERS", "NEEDS_REAPPLYING", "NOTED", "OPEN", "OPEN_STATES", "PARTIALLY_APPLIED",
        "SUPERSEDED", "ask_id", "build_ledger", "disposition_vocabulary", "guidance_writer_for", "ledger_path_for", "normalize_disposition",
        "open_items_block", "record_run_account",
    ),
    "hubofhubs.intelligence.subconscious.intuition.anticipation_learner": (
        "ALPHA", "AskFeatures", "CONF_FLOOR", "DRAFT_CONF", "K", "MATCH_SERVE", "MAX_FOLLOWUPS", "MAX_PATTERNS_PER_SCOPE", "PREDICTION_TTL_SECONDS",
        "PRUNE_AGE_DAYS", "PRUNE_WEIGHT", "Pattern", "Prediction", "REFRESH_SYSTEM_PROMPT", "SIM_REINFORCE", "apply_refresh", "build_refresh_prompt",
        "chip_id", "chips_for_now", "extract_features", "generate_predictions", "match_actual", "parse_refresh_response", "rank_patterns",
        "reinforce_or_create", "score_outcome", "similarity", "update_weight",
    ),
    "hubofhubs.intelligence.subconscious.local_file_context.cards_from_files.context_card_dedup": (
        "dedup_topic_cards", "first_substantive_line", "is_prompt_echo", "record_summary",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.card_learning": (
        "DEFAULT_MAX_BLOCK_CHARS", "DEFAULT_MAX_OBSERVATION_CHARS", "DEFAULT_MAX_OBSERVATION_LINES", "NO_OBSERVATIONS_TEXT", "OBSERVATIONS_HEADING",
        "changed_nothing", "deep_observation_lines", "narrow_edits_to_removals", "observations_reported", "one_line", "read_observation_lines",
        "render_observations_block", "run_verdict_allows_learning", "turn_observations", "turn_teaches_new_facts", "verdict_allows_learning",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.personal_lexicon": (
        "BAND_IDF", "BackgroundFrequency", "CombinedBackground", "CorpusBackground", "DEFAULT_MAX_PHRASE_WORDS", "DEFAULT_MAX_TERMS",
        "DEFAULT_MIN_DOCUMENTS", "DEFAULT_MIN_OCCURRENCES", "DEFAULT_MIN_WORD_CHARS", "DEFAULT_SUBSUMPTION_RATIO", "EDGE_WORDS", "LanguageBaseline",
        "LexiconTerm", "MAX_IDF", "PHRASE_IDF_BONUS", "WORD_RE", "build_personal_lexicon", "candidate_terms", "drop_subsumed_terms",
        "lexicon_term_strings", "phrase_idf", "terms_within_budget", "word_idf",
    ),
    "hubofhubs.intelligence.subconscious.context_retriever.english_word_bands": (
        "BAND_COMMON", "BAND_FREQUENT", "BAND_ORDINARY", "WORD_BANDS", "band_of",
    ),
    "hubofhubs.body.internal_context.card_store.context_store_origins": (
        "NOT_PREPARED", "OriginsMixin",
    ),
    "hubofhubs.body.internal_context.card_store.context_store_cards": (
        "CardsMixin", "MOVED_CARD_HOPS", "RANK_SLICE", "card_seed_key", "cards_in_seed_order",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.receipts": (
        "ID_PREFIX", "OPEN_TOOLS", "SEARCH_TOOLS", "kilobytes", "plural", "receipt_ids", "receipt_lines", "split_before", "tool_records",
        "written_bytes",
    ),
    "hubofhubs.body.internal_context.card_store.card_store_fence": (
        "StoreFencedVectorStore",
    ),
    "hubofhubs.body.intake_sources.context_update_state": (
        "CollectRequest", "PendingMarks", "RelayedItems", "Watermarks", "label_of_card", "relay_log_path_for",
    ),
    "hubofhubs.body.internal_context.card_store.context_risk_gate": (
        "FolderGate", "GateSettings", "folder_gate",
    ),
    "hubofhubs.world.tools.connected_system_operations.mcp_write_adapter": (
        "MCPWriteAdapter",
    ),
    "hubofhubs.world.model_plumbing.model_tier_chooser.usage_limit": (
        "UsageLimit",
    ),
    "hubofhubs.world.tools.delegated_agent_sessions.prompt_budget": (
        "PRIORITY_HISTORY", "PRIORITY_REQUEST", "PRIORITY_RETRIEVAL", "PRIORITY_UPDATES", "STALE_UPDATES_NOTE", "Section", "count_blocks", "decision_excerpt",
        "fit_sections", "split_preamble", "strip_blocks",
    ),
    "hubofhubs.body.intake_sources.managed_blocks": (
        "BLOCK_END", "BLOCK_START", "RECEIPT_RULES", "block_spans",
    ),
    "hubofhubs.world.model_plumbing.model_tier_chooser.model_registry": (
        "DEFAULT_FALLBACK_TOP", "HUB_TIER_OF", "LEGACY_TIER_ALIASES", "ModelRegistry", "RegistryTiers", "bucket_top", "configured_providers", "drop_unavailable",
        "is_vision_capable", "next_lower_tier",
    ),
    "hubofhubs.intelligence.higher_mind.guidance.guidance_provider": (
        "GuidanceCard", "GuidanceProviderBase", "UniversalGuidanceProvider",
    ),
    "hubofhubs.consciousness.ai_session_experience.terminal_experience.polished.widgets": (
        "ContextPanel", "DetailPanel", "WorkPanel",
    ),
    "hubofhubs.body.intake_sources.drive_comments": (
        "COMMENT_READ_SCOPES", "COMMENT_WRITE_SCOPES", "DriveComment", "DriveComments", "DriveFileChange", "DriveReply", "MAX_COMMENT_CHARS",
        "MAX_QUOTE_CHARS", "ReplyResult", "TokenProvider", "render_comments", "unanswered",
    ),
}

# public name -> module:attribute, where the public name differs from the attribute
RENAMED = {
    "select_knowledge_items": "hubofhubs.world.model_plumbing.solution_prompts.knowledge:select",      # ranked selection of items for a request (a catalogue is never put into a prompt whole)
    "KnowledgeItem": "hubofhubs.world.model_plumbing.solution_prompts.knowledge:Item",
    "render": "hubofhubs.consciousness.ai_session_experience.terminal_experience.render:render",      # the function; the module of that name is public as ``render_module``
    "render_module": "hubofhubs.consciousness.ai_session_experience.terminal_experience.render",
    "CANDIDATE_FIELDS": "hubofhubs.consciousness.prioritization.types:FIELDS",
    "PRIORITY_SUBJECTS": "hubofhubs.consciousness.prioritization.types:SUBJECTS",
    "structure_watch_due": "hubofhubs.intelligence.proactivity.standing:due",
    "TRIGGER_KINDS": "hubofhubs.intelligence.proactivity.triggers:KINDS",
    "request_flow_Step": "hubofhubs.intelligence.mind.request_flow:Step",     # session_events has a Step too
    "request_flow_STOPPED_BY_PERSON": "hubofhubs.intelligence.mind.request_flow:STOPPED_BY_PERSON",
    "request_flow_OUT_OF_TIME": "hubofhubs.intelligence.mind.request_flow:OUT_OF_TIME",
    "request_flow_OUT_OF_ROUNDS": "hubofhubs.intelligence.mind.request_flow:OUT_OF_ROUNDS",
    "WINDOW_DAYS": "hubofhubs.intelligence.proactivity.window:DAYS",
    "acp_protocol_log": "hubofhubs.world.tools.delegated_agent_sessions.acp_protocol:log",
    "bm25_store_BOOTSTRAP_MAX_BYTES": "hubofhubs.intelligence.subconscious.context_retriever.assemblers.bm25_store:BOOTSTRAP_MAX_BYTES",
    "bm25_store_SOURCE_EXTS": "hubofhubs.intelligence.subconscious.context_retriever.assemblers.bm25_store:SOURCE_EXTS",
    "card_store_hygiene_jaccard": "hubofhubs.body.internal_context.card_store.card_store_hygiene:jaccard",
    "card_store_hygiene_store_id_of": "hubofhubs.body.internal_context.card_store.card_store_hygiene:store_id_of",
    "card_store_identity_BOOTSTRAP_META_FILE": "hubofhubs.body.internal_context.card_store.card_store_identity:BOOTSTRAP_META_FILE",
    "card_store_identity_store_id_of": "hubofhubs.body.internal_context.card_store.card_store_identity:store_id_of",
    "card_store_tidy_plan_ALL_REASONS": "hubofhubs.body.internal_context.card_store.card_store_tidy_plan:ALL_REASONS",
    "context_bootstrap_support_BOOTSTRAP_MAX_BYTES": "hubofhubs.body.internal_context.card_store.context_bootstrap_support:BOOTSTRAP_MAX_BYTES",
    "context_bootstrap_support_BOOTSTRAP_META_FILE": "hubofhubs.body.internal_context.card_store.context_bootstrap_support:BOOTSTRAP_META_FILE",
    "context_bootstrap_support_SOURCE_EXTS": "hubofhubs.body.internal_context.card_store.context_bootstrap_support:SOURCE_EXTS",
    "context_bootstrap_support_jaccard": "hubofhubs.body.internal_context.card_store.context_bootstrap_support:jaccard",
    "contract_log": "hubofhubs.world.tools.delegated_agent_sessions.contract:log",
    "link_access_ALL_REASONS": "hubofhubs.world.tools.web_search.link_access:ALL_REASONS",
    "ordered_ids": "hubofhubs.consciousness.prioritization.types:ids_of",
}

LOCATIONS = {**{name: f"{module}:{name}" for module, defined in NAMES.items() for name in defined},
             **{module.rsplit(".", 1)[-1]: module for module in MODULES}, **RENAMED}

FRONT_DOOR = ("run", "assemble", "needs", "Binding", "AssemblyConfig", "AssemblyError", "Assembly", "Result", "assembler", "choice",
              "evaluate", "evaluate_seats", "check", "metrics", "names", "register", "resolve")
__all__ = sorted(set(LOCATIONS) | set(FRONT_DOOR))


def __getattr__(name: str):
    target = LOCATIONS.get(name)
    if target is None:
        raise AttributeError(f"hubofhubs.api has no public name {name!r}")
    module, _, attribute = target.partition(":")
    found = importlib.import_module(module)
    value = getattr(found, attribute) if attribute else found
    globals()[name] = value
    return value


def __dir__():
    return __all__
