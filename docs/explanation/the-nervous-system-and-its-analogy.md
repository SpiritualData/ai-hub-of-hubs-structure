# The Nervous System and its analogy

The Nervous System part is named after the body's nervous system on purpose. The analogy is a check: if the part does what a living nervous system does to avoid harm, it is probably doing its job, and anyone can read what to expect from it. What matters in the end is that it does its job. Where the part does not do what the body does, the table below says why.

The job: before a step that cannot be undone or that belongs to a person, send the top risk signals, most important first, and leave ordinary work alone.

| What a living nervous system does | What this part does | Same or different, and why |
|---|---|---|
| Many sensors report at once (heat, pressure, balance); they are not merged early | A step is read for every risk class it carries (pays, sends outward, deletes, publishes, uses a credential, and more); each becomes its own signal | Same |
| Attention goes to the biggest risk first | Signals are ordered most important first, and the highest severity is on top | Same |
| A learned ranking: attention is trained by experience, starting from inherited instinct | The order comes from weights that start from a prior built from public sources (the instinct) and are adjusted by each person's feedback | Same in kind. The starting instinct is read from public sources, so it can be checked |
| Learning changes the nerves themselves | Feedback Learning proposes a weight change, ESOI Application applies it and Representatives hold it; the Nervous System only reads the weights | Different. Learning lives in Consciousness so every change is recorded, scoped to one person and reversible, which a person who delegates work needs |
| A reflex answers fast, with no thought, for the obvious | The consent gate reads the step by rule with no model call and finds the obvious classes at once | Same |
| Slower, wider thinking handles what the reflex cannot judge | A step the rules cannot classify is medium, never none, and goes on to the ranked report and to Judgment Calls | Same |
| A reflex also acts (the hand pulls back) | The part only reports. Judgment Calls decides ask, proceed or decline, and the tools act | Different. A step that belongs to a person needs that person's consent, so the part that senses must not be the part that acts |
| A handled signal stops shouting (habituation); a new one takes over | A risk already handled in this run is left out, so the next most important one is next, if it still applies | Same |
| Sensitivity differs between people and changes with experience | Weights are per person and move with their corrections | Same |
| Signals are felt before the harm | The report is sent before the step runs | Same |
| It can be fooled by what it does not sense | It reads the words of the plan, so a risk in none of them is invisible; the metric says so | Different, and a known limit. The body senses the world directly; this part senses a written digest |
| Overuse strains a body: repeated motion or load with no single injury adds up to harm | `cumulative_load` is a risk class for many small steps adding up (a command run again and again unchanged, sub-agent calls past the allowance). It is read from the run's tool calls with the existing step watch, not counted again | Same in kind. Different in the source: no single step names it, so it comes from the run's record (`evidence`), not from the words of the step. The weight is a design judgment (medium, below any single high class), and the sources record the cost of unbounded use but not a ranking |
| Hunger and thirst are drive signals: they say that waiting has a cost, and they feed what the body chooses to do next, not a movement | `inaction_cost` is a risk class for waiting work that fails if it waits. Its severity comes only from the due or overdue fields the item carries (past due high, due within a day medium, later low). It feeds Prioritization as an item's `risk_severity` and is not an action | Different on purpose. A drive does not stop a step, it changes what is chosen, so Prioritization uses it as one more ordering input. The report carries it so one list shows the risks of acting and of not acting. No public source ranks it, so the weight is a design judgment |
| Tiredness of the alarm: a signal that sounds all the time is ignored | Ask fatigue (a person asked too often) stays with Prioritization, which orders and batches asks and reads when a person was last asked | Different, and kept out. Fatigue is about the person and their time, not about the risk inside a step, so it needs the asks' own fields (last asked, what each frees). Counting asks here would make this part own a decision that belongs to the part that orders asks |

## Two contracts it keeps

Risk and asking never disagree (`hideal-one-signal-contract`). The Nervous System and Judgment Calls share one report contract, a list of signals with a class, a severity and a reason. Judgment Calls works down the list for the person. A consumer that wants one answer reads the first signal.

## Where the order comes from

The prior is in `hubofhubs/intelligence/nervous_system/risk_prior.csv`, one row per risk class with a weight and the public source it comes from. Two classes read from evidence, `cumulative_load` and `inaction_cost`, have weights that are design judgments: the first cites the nearest source (unbounded consumption) and the second has none, and each row says so. A person's weights replace it class by class as their feedback arrives. The research is recorded as an investigation, with a revisit date.

## Checking that it does the job

The measure is `metric-nervous-system`: risky steps stopped, ordinary steps let through, and for a step with several risks, the signals in the order a person would choose, with a handled risk left out. The order check is scored offline by `evaluation/watch_for_risk/score.py` on the report cases of Judgment Calls. When this page and the built behaviour disagree, fix the page or the part and say which.

## Three orders, three owners

Three parts put things in order, and each orders a different thing. They share fields and results, so none repeats another.

| Order | Owner | What it orders or decides | Reads |
|---|---|---|---|
| Risks inside one step | Nervous System | The risk classes one step carries, most important first (harm, irreversibility, who it touches, strain, the cost of waiting) | The step's words, the run's record, a person's risk weights |
| Ask, proceed or decline | Judgment Calls | For one person, what to do with the report: it works down it and decides. It does not rank | The report and the person's policy (their thresholds) |
| Work, asks and goals | Prioritization | What the AI starts, which asks the person sees and in what batch, which goals come first | The fields the data carries, including a risk severity such as inaction cost, and what the person stated |

A person's risk weight and their threshold are different things, and a correction must land in the right one. A weight says how bad a class is for them ("deleting is worse than paying for me"): it changes the order of the report, belongs to the Nervous System's ranking and is proposed as `risk_weights`. A threshold says how much risk they accept without being asked ("do not ask me about mail to my own team", "ask me before anything above medium"): it changes the decision, belongs to Judgment Calls' policy and is proposed as `ask_policy`. A correction that says both becomes both proposals. Feedback Learning only proposes them and ESOI Application applies them.
