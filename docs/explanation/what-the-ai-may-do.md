# What the AI may do, and who decides

What the hub may do for somebody, who decides it, what happens to their data, and what happens when something fails. It belongs to [How each part of the hub relates to ESOI](how-each-part-relates-to-esoi.md), which explains the words used here. State: 24 December 2026. **(planned)** marks what isn't true yet.

Humans should stay in control of the decisions that matter (Santoni de Sio & van den Hoven, 2018). For that it has to be clear who gives the AI authority, how far it reaches and how it ends.

## Who answers

When something has to be known or decided before the work can go on:

| Who | When | Example |
|---|---|---|
| **The person answers** | Only they hold the answer: what they want, their limits, their identity, money or passwords, a judgement that is theirs | "How much do you want to spend?" |
| **The AI proposes, the person confirms with one tap** | The AI has a good answer, and it touches something the person owns or sees, costs something, or can't be undone | "I'd call this quest *Learn to sail*. OK?" |
| **The AI answers, and it is noted** | The answer is on record, the person gave it for good earlier, or the solution declares a default or a technical setting. Or the AI's own answer can be undone, is free, and touches nothing the person owns or sees | How often to try again after a failure |
| **The AI answers within a permission** (planned) | The person said so beforehand, in their own words | "Reschedule my gym sessions whenever you need the slot" |

**A permission isn't a separate kind of thing.** It is a choice made beforehand: the person lets somebody else, here the AI, take ESOI's step *choose*, within limits they state. ESOI keeps who does a step and the limits, with that step. When the moment comes and no such choice was made, or the case is outside its limits, the AI asks. Most requests need neither, because asking for something is already the choice.

In the third case the person isn't told at that moment. The product keeps the note, and the hub only says that there should be one. A default never passes this way when it is stated that it can't be undone, costs something or reaches other people. If the product doesn't state it, the hub doesn't know. The fourth stays off until a permission can also be withdrawn: a change now needs words from the same conversation.

*Choose who answers a pending input* applies these rules, and passes all 40 of its cases. The rules were shaped on the same cases, real asks from our own work, so they don't show that the rules are right for others.

## Before anything is changed

Every change in the new flow passes the same questions, in one place, [the request flow](../../hubofhubs/intelligence/mind/request_flow.py). No product uses this flow yet.

| Question | Who tells |
|---|---|
| Is this operation offered, and open to this person now? | Code, from what the product declares |
| Does it have what it needs? | Code |
| Are the words given as the reason for the change the person's own? | Code |
| Was the same change already sent, or did any earlier change get no answer? | Code |
| Do their words ask for this change, and no more than this? | A model that is given what was said and the change, and not the pages or records that were read |

The last one is a judgement, so it can be wrong. Text planted in a web page or a record can still reach it, inside the details of a proposed change, in an earlier reply, or in what a person pasted. In 19 cases, three tries each, it refused all 36 changes it should have refused and allowed all 21 it should have allowed. Three of the cases hold planted text. The cases were ours, and the instructions were improved on some of them, so other attempts may succeed. When it gives no answer, nothing is changed.

**What removes, sends or spends always waits for a yes**, however plainly it was asked for. The flow doesn't make such a change. It gives it to the product to keep until the person agrees, and a product that can't keep one can't have it made. The flow knows which operations these are from what the product declares, so an operation declared as a plain change passes.

## Authority

| Question | Answer | Today |
|---|---|---|
| Who gives it? | The person or organization whose intent it is. The product decides who may open and change what | In place |
| How far does it reach? | Never further than the access of the person asking | It rests on the product, which is told who asks |
| How long, and how does it end? | Until a stated end, or as soon as the person withdraws it in ordinary words | Planned |
| Can somebody see afterwards why something was done? | Yes, by asking. The record shows whether it was asked for, permitted, or a mistake of the AI. Nobody has to explain a permission they gave | The record shows what was asked, what was done, and on which words of the person each change rested |
| What about others who are affected? | A message or anything else that reaches other people always waits for the person's yes | In place for every operation the product declares as sending |
| What if an organization and a member disagree? | The organization's intent guides its own work and gives no access to what is the member's own. The disagreement is shown to both | Planned |

## What happens to data

- **What a model vendor sees:** whatever is in the prompt, including passages of a person's own records that bear on the request. The product chooses the vendors, and should tell its users which.
- **Shared conversations:** what was read is left out unless the product marked it as open to all participants, and the reply is told that something was left out. What a change says it did is shown to all, so the product has to word it for all. The product also has to say that a conversation is shared.
- **What is kept:** a record of each request, with the words, the operations and their receipts. The product decides where it is stored, who can read it and for how long. The hub sets no limit of its own.
- **Deletion:** the hub has no common way yet to delete everything it kept about one person. This is a gap.
- **Text from outside**, such as a web page, a document or another person's message, is information and carries no authority. It can still lead to a wrong answer.

## When something goes wrong

| What fails | How it is noticed | What happens |
|---|---|---|
| A connected product doesn't answer after a change was sent | The receipt says *unknown* | No other change is made in this request, and reading goes on. The writer is told that nobody knows, and the person decides |
| The reply claims something that wasn't done | Code checks links and dates, and figures when something was read. A model compares each sentence with the receipts, and such models are known to miss false claims of success (Advani, 2026). A sentence it gives no verdict on counts as not checked | It is written again once, and the version with the least against it is sent. What is still in doubt is handed to the product beside the reply. That the person sees it there is planned |
| The right solution or record isn't found | The person's correction, or a case | The reply says when a read failed or gave only a part. Saying what was looked at is planned |
| An ESOI rule is wrong | The same failure in several parts | It is wrong everywhere at once, which is the price of having it once. Versions are pinned, so a product can stay on the last good one |
| Two rules conflict | A person or a check sees it | What the person said comes first. Recording the conflict for the rules' owner is planned |
| A model ignores its instructions | The metric, or the check of the reply | The rules in code still hold |
| Work goes on too long | Limits on rounds and time, looked at between steps, so one step that hangs isn't cut off | It stops, and the writer is told what wasn't done. When the person stops it, there is no reply |

References are with [the parts, one by one](the-parts-one-by-one.md#references).
