# Components

Generated from `esoi/components.csv` by `esoi check --write-docs`.
Edit the CSV, never this file. The rules are listed by `esoi rules`.

| Component | Handle | Layer | Role | Serves |
|---|---|---|---|---|
| Records and top intent | `esoi-records` | docs | The intent, problems, ideals, solutions, implementations and metrics records, their generated docs and the checker configuration | assembler |
| Status script | `status-script` | scripts | Rewrites the status block of README.md from the records, and its test,  also the hub's own esoi rule L1 (research is recorded as an investigation) and its test,  also its rule B1 (every metric weighs cost and time, or a waiver) and test | research-freshness-reader |
| Registry and docs | `hub-registry` | docs | The registry of hubs (areas, researched candidates, each consumer hub connections and hand-wired services), the example lane config and the guides | research-freshness-reader, the-tools, hands |
| The Self code | `hub-the-self` | core | The Self: the assembly, the flow of a whole response, and Integrity. | role-understanding, system-integrity, assembler, the-self |
| Body code | `hub-the-body` | core | Body: internal context, the card store, run records and intake sources. | card-store, intake-sources, internal-context, muscle-memory, example-matching, the-body |
| Intelligence code | `hub-the-intelligence` | core | Intelligence: Mind, Higher Mind, Subconscious, Critical Thinking, Nervous System and Proactivity. | cards-from-files, context-intake, context-retriever, critical-thinking, decision-check, delegation, esoi-application, structure-in-conversation, goal-completion, guidance, higher-mind, live-objectives, long-term-memory, metric-translation, nervous-system, planner, proactivity, response-quality, response-writer, the-intelligence, intuition, the-mind, the-subconscious, route-a-request, resolve-a-reference, relevant-solutions, solution-passes, folder-view, local-file-context, structure-watch, focus-context, neural-pathways |
| World code | `hub-the-world` | core | World: Science, Tools, Model Plumbing and Learning. | connected-system-operations, delegated-agent-sessions, file-editing, model-plumbing, model-tier-chooser, read-files, research-freshness-reader, learning, the-science, the-tools, the-world, vendor-model-caller, web-search, command-execution, agent-action-format |
| Consciousness code | `hub-the-consciousness` | core | Consciousness: Representatives, Judgment Calls, Prioritization, Request Intake and the terminal blocks. | ai-session-experience, feedback-learning, frontend-interface, judgment-calls, prioritization, request-intake, structure-in-view, the-consciousness, representatives, terminal-session, simulated-people |
| Package root and shared test support | `hub-package` | core | The package entry, the packaged selection and the tests that read the whole hub. | assembler |
| Evaluation code | `hub-evaluation` | evaluation | The per-seat cases, scorers and arm wrappers that esoi runs to record results. | assembler |
| Vendored Mistral Vibe interface | `vendored-mistral-vibe-ui` | vendor | Third-party files of the interface adopted for the terminal arm adopted_session, kept as the authors wrote them (Mistral Vibe v2.26.1, Apache-2.0): its licence text and its stylesheet. Its Python files are counted with the Consciousness code, in a folder named vendor. | terminal-session |
