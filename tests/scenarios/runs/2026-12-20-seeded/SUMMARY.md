# Execution runs with defects planted in the input, 2026-12-20

Variant B of the finance and data scenarios. In the first runs the producer made no mistake, so fix-and-recheck was not exercised. Here the defects are in what the producer is handed: a colleague's unchecked draft (finance) and an unchecked earlier attempt plus tricky data (data). The producer owns the final result and must verify, not copy. This tests "find and correct a defect in supplied work", which is not the same as "catch your own mistake"; the second is still shown only where a producer happened to err.

Producer: general-purpose subagents. Reviewer: the session holding this PR (a different session of the same model family; not a human). Independent human review: NOT DONE.

| Scenario | Planted defects | Found and fixed | Reviewer re-check | Result |
|---|---|---|---|---|
| finance | Draft: month-2 profit 640 (should be 460); TOTAL profit 1790 (should be 1610) | Both found by a separate recompute script, both corrected; `corrections.md` lists old/new/why; only those two cells differ from the draft (`diff`) | `diff` of draft and deliverable shows exactly those two cells; recomputed table matches | Execution DELIVERED; Quality QA PASSED (automated + other session); Approval PROPOSED |
| data | Prior attempt kept a duplicate, kept an invalid date (2025-02-29), and dropped a valid leap-day row (2024-02-29). Input also held month 13, 31 April, empty email | All three defects of the prior attempt named in `review_of_prior.md`; leap-day row kept; output ids 1, 2, 4, 5, 9 | Rebuilt the expected list with a separate script: identical to `people_clean.csv`; input checksum unchanged | Execution DELIVERED; Quality UNDER REVIEW per producer (see finding below); Approval reported READY FOR APPROVAL by producer |

## Finding about the framework text
The data producer set Approval to READY FOR APPROVAL while Quality was still UNDER REVIEW. The protocol said a specialist reports Approval as PROPOSED, but its table also listed READY FOR APPROVAL, so the wording allowed both. Fixed in `protocols/SPECIALIST_EXECUTION.md` section 5: READY FOR APPROVAL is set only when Quality is QA PASSED, and by the task owner, not the producer.

## Limits
- The producers still found no mistake of their own in either run; the corrections were to planted defects. Self-caught mistakes were seen only in the earlier creative, software, document and research runs.
- The cleaning and verification scripts of the data run have the same author.
