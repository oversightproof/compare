# Ask for an export of review records

For when you need to show how people reviewed what an AI system produced, and someone else runs the
system that holds the records. Send them the request, check what comes back, then fill in the
worksheet.

## The request

Fill in the blanks in [square brackets].

> **Subject: an export of review records from [system]**
>
> Hello [name],
>
> Please send me an export of the records in [system] from [start date] to [end date]. I need it by
> [due date], to show how people reviewed what the AI produced.
>
> **Please include**
>
> - Every item the AI handled in that period, not only the ones a person reviewed.
> - The items that went through with no person involved, marked as such. Please do not leave them
>   out, and do not leave the reviewer blank without saying why.
> - For each decision: its ID, the item's ID, who decided, what they decided, and when.
> - Whether the reviewer edited, overrode or stopped what the AI proposed, and any second reviewer,
>   if the system records it.
> - Whether each item was AI-assisted, and whether it was a high-risk use. If one answer is true of
>   every item, just tell me.
>
> **Format**
>
> - A CSV, JSON or JSONL file, or a SQL dump, with a name for every column.
> - Dates with the year first and a 24-hour clock, such as 2026-03-03T09:11:00Z. A date such as
>   03/09/2026 can be read two ways.
> - The time zone the times are in, and whether the clocks changed during the period.
>
> **Please never send** message bodies, passwords, keys or other secrets, or personal data I have
> not asked for. An ID for each reviewer is enough. I do not need names.
>
> Please also tell me how many rows the export has and the date you ran it.
>
> Thank you,
> [your name]

## The readiness check

Go through this before you use the export. The names in parentheses are the field names in the
[snapshot contract](../docs/v1/snapshot_contract.md), the input format OversightProof reads. Your
export can use other names, as long as you know which column is which.

- [ ] **Every item is there.** The export holds the items no person reviewed as well as the ones
      someone did. With only the reviewed items, review looks complete when it may not be.
- [ ] **Items with no person are marked.** You can tell "nobody reviewed this" from "the reviewer
      was not recorded".
- [ ] **Every decision has five things:** its own ID (`decision_id`), the item (`item_id`), the
      person who decided (`reviewer_id`), the decision (`outcome`) and the time (`decided_at`).
- [ ] **Every item says whether it was AI-assisted** (`ai_assisted`) **and high-risk**
      (`high_risk_use`). An item without these can be left out of the coverage figure.
- [ ] **What the reviewer did is there, if the system records it:** whether they edited the AI's
      proposal (`edited`), overrode it (`override`) or stopped it (`stop_invoked`), and any second
      reviewer (`verifier_ids`). A missing field is read as "not recorded", never as "no".
- [ ] **Dates are all in one format,** year first, with a 24-hour clock.
- [ ] **The time zone is stated.**
- [ ] **Every column has a name, and no decision ID appears twice.**
- [ ] **The row count matches** the number the sender gave you.
- [ ] **Nothing extra came with it:** no message bodies, no secrets, no personal data you did not
      ask for. If any did, delete the file and ask for a new export.

## The worksheet

Someone who knows the system should fill this in. Only they can know the answers.

**1. Which column names the person who decided?** Not the person who asked, or who was assigned.

Column: ____________________

**2. What does each status word mean?** List every word the export uses, and tick every
box that fits. A word such as 'edited then sent' is both approved and changed.

| Word in the export | Approved | Rejected | Changed | Escalated | Not yet decided |
| --- | --- | --- | --- | --- | --- |
| ____________ | ☐ | ☐ | ☐ | ☐ | ☐ |
| ____________ | ☐ | ☐ | ☐ | ☐ | ☐ |
| ____________ | ☐ | ☐ | ☐ | ☐ | ☐ |
| ____________ | ☐ | ☐ | ☐ | ☐ | ☐ |

**3. Which words mean that no person was involved?** Include system accounts that appear where a
reviewer's name would.

Words: ____________________

**4. Is one row one decision?** ☐ Yes ☐ No

If not, what is one row? ____________________

The request and the worksheet: Copyright 2026 Oversight Proof LLC. You may copy, change and use this text for any purpose, without credit.

The readiness check: Copyright 2026 Oversight Proof LLC. Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Credit: OversightProof, https://www.oversightproof.com. The license does not cover our name or logo.
