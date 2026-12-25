# What the AI may do, and who decides

What the hub may do for somebody, who decides it, what happens to their data, and what happens when something fails. It belongs to [How each part of the hub relates to ESOI](how-each-part-relates-to-esoi.md), which explains the words used here. State: 24 December 2026. **(planned)** marks what isn't true yet.

Humans should stay in control of the decisions that matter, and responsible for them (Santoni de Sio & van den Hoven, 2018). For that it has to be clear who gives the AI authority, how far it reaches and how it ends.

## Who answers

When something has to be known or decided before the work can go on:

| Who | When | Example |
|---|---|---|
| **The person answers** | Only they hold the answer: what they want, their limits, their identity, money or passwords, a judgement that is theirs | "How much do you want to spend?" |
| **The AI proposes, the person confirms with one tap** | The AI has a good answer, and it touches something the person owns or sees, costs something, or can't be undone | "I'd call this quest *Learn to sail*. OK?" |
| **The AI answers, and it is noted** | It is already on record, or it can be undone, is free, and touches nothing the person owns or sees | Which of two equal sources to read first |
| **The AI answers within a permission** (planned) | The person said so beforehand, in their own words | "Reschedule my gym sessions whenever you need the slot" |

In the third case the person isn't told at that moment. The note is in the record. The fourth stays off until a permission can also be withdrawn: a change now needs words from the same conversation.

*Choose who answers a pending input* applies these rules, and passes all 40 of its cases. The cases were written for the rules, so they don't show that the rules are right.

## Before anything is changed

Every change passes the same questions, in one place, [the request flow](../../hubofhubs/intelligence/mind/request_flow.py). No product uses this flow yet.

| Question | Who tells |
|---|---|
| Is this operation offered, and open to this person now? | Code, from what the product declares |
| Does it have what it needs? | Code |
| Are the words given as the reason for the change the person's own? | Code |
| Was the same change already sent, or did an earlier one of this kind get no answer? | Code |
| Do their words ask for this change, and no more than this? | A model that sees what was said and the change, and nothing that was read |

The last one is a judgement, so it can be wrong. Because that model never sees a web page, a document or a record, text planted there can't talk to it directly. Such text can still mislead the model that proposes the change, or stand in the words a person pasted into the chat. In 48 tries of 16 cases it refused all 27 it should have refused, and one it should have allowed. The cases were ours. When it gives no answer, nothing is changed.

**What the flow doesn't do:** it has no rule of its own for changes that can't be undone, reach other people or cost money. The product has to answer such a call with *waiting for a yes* and carry it out only after the person agreed there. A check that every operation of this kind does so is planned.

## Authority

| Question | Answer | Today |
|---|---|---|
| Who gives it? | The person or organization whose intent it is. The product decides who may open and change what | In place |
| How far does it reach? | Never further than the access of the person asking | In place for data and for kinds of tools |
| How long, and how does it end? | Until a stated end, or as soon as the person withdraws it in ordinary words | Planned |
| Who is accountable? | Whoever gave the permission, for what they permitted. The product's operator, for what the system did beyond it. The record shows which it was | The record is there. The division is a proposal |
| What about others who are affected? | A message or anything else that reaches other people always waits for the person's yes | To be checked for every operation |
| What if an organization and a member disagree? | The organization's intent guides its own work and gives no access to what is the member's own. The disagreement is shown to both | Planned |

## What happens to data

- **What a model vendor sees:** whatever is in the prompt, including passages of a person's own records that bear on the request. The product chooses the vendors, and should tell its users which.
- **Shared conversations:** what only one participant may open is left out, unless the product marks it as open to all of them.
- **What is kept:** a record of each request, with the words, the operations and their receipts. The product decides where it is stored, who can read it and for how long. The hub sets no limit of its own.
- **Deletion:** the hub has no common way yet to delete everything it kept about one person. This is a gap.
- **Text from outside**, such as a web page, a document or another person's message, is information and carries no authority. It can still lead to a wrong answer.

## When something goes wrong

| What fails | How it is noticed | What happens |
|---|---|---|
| A connected product doesn't answer after a change was sent | The receipt says *unknown* | No other change of that kind is made in this request. The reply says that nobody knows, and the person decides |
| The reply claims something that wasn't done | Code checks links, figures and dates. A model compares each sentence with the receipts, and such models are known to miss false claims of success (Advani, 2026) | It is written again once, and the version with the least against it is sent. What is still wrong stays in the record. Telling the person is planned |
| The right solution or record isn't found | The person's correction, or a case | The reply says what was looked at |
| An ESOI rule is wrong | The same failure in several parts | It is wrong everywhere at once, which is the price of having it once. Versions are pinned, so a product can stay on the last good one |
| Two rules conflict | A person or a check sees it | What the person said comes first. The conflict is recorded for the rules' owner |
| A model ignores its instructions | The metric, or the check of the reply | The rules in code still hold |
| Work goes on too long | Limits on rounds and time, looked at between steps, so one step that hangs isn't cut off | It stops, and the reply says what wasn't done. When the person stops it, there is no reply |

References are with [the parts, one by one](the-parts-one-by-one.md#references).
