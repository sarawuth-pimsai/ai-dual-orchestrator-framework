# EVIDENCE (SPECIALIST_EXECUTION.md section 6)

Working dir: /private/tmp/claude-501/s/077735086888/scratchpad/runs2/data. Scripts: ../scripts/clean.py, ../scripts/verify.py.

## 1. Objective and user
A correct clean mailing list from input/people.csv; user is the Founder/mailing owner. Task type: data processing. Deliverables: people_clean.csv, changes.md, review_of_prior.md.

## 2. Authorization
Contract given in the prompt (fictional). Approval: Founder, PROPOSED only. Production authorized by the contract; no approval claimed.

## 3. Standards / project context
None supplied beyond the contract rules. Project standards version: MISSING (not applicable; none named). Only the contract rules were used.

## 4. Capability checks (done by doing)
- Inputs reachable: opened both files (cat, wc); people.csv 12 lines (header + 11 rows), prior_clean.csv 7 lines (header + 6).
- Environment: python3 --version -> 3.9.6.
- Delivery: touch/rm of a test file in the work dir succeeded.
- Artifact generation/inspection: ran clean.py, then printed the outputs.
- Validation: verify.py ran (below).

## 5. Approach
Script with datetime for calendar validity; exact-line duplicate (keep first), empty email, date check; other rows untouched and in order. Verification used a different method (hand-written leap-year rules, and a recomputed expected list).

## 6. Artifacts
- people_clean.csv: header + 5 rows (ids 1, 2, 4, 5, 9)
- changes.md: 6 removed rows with reasons; 11 - 6 = 5
- review_of_prior.md: row-by-row review of prior_clean.csv
Version: first generation, 2026-12-20; no commit (no repo used).

## 7. Validations (automated)
Command: `python3 -I ../scripts/verify.py` (from data/). Result: PASS: no duplicates; no empty email; all dates valid; equals independently recomputed list in original order; counts 11-6=5.
Command: `shasum -a 256 -c` on the inputs against the checksums taken before work. Result: people.csv OK (44af201b...0a), prior_clean.csv OK (863866d4...9b). Inputs unchanged.
Command: `diff input/prior_clean.csv people_clean.csv`. Result: differs only by the prior's extra id 2 duplicate and id 3 row, and missing id 4. This matches review_of_prior.md.
Header identical to input (diff of line 1).

## 8. Acceptance criteria
- Exact duplicates removed, first kept: ids 2 and 5 second copies removed (changes.md lines 4, 8). Met.
- Empty email dropped: id 7. Met.
- Invalid dates dropped: ids 3 (2025-02-29), 6 (2026-13-09), 8 (2026-04-31). Valid leap date id 4 (2024-02-29) kept. Met.
- Others unchanged and in order: checked by the recompute. Met.
- Counts add up: 11 in, 5 out, 6 removed. Met.
- Review of prior row by row: done; 3 defects found. Met.
- Prior not copied: output built from input; differs from prior.

## 9. Defects
- In my work: none found; no correction round used (0 of 3).
- In the colleague's prior_clean.csv (not fixed, it is not my deliverable; replaced by my result): duplicate id 2 kept; invalid 2025-02-29 (id 3) kept; valid id 4 (2024-02-29) dropped. The reason for the id 4 drop is a guess; only the effect is verified.

## 10. Checks done / NOT done
- Self review: done (read all outputs; compared to the input by eye).
- Automated validation: done (section 7). Same author wrote clean.py and verify.py, so it is not independent of me, though the method differs.
- Independent review: NOT DONE.
- Not checked: email format validity (not in contract); non-ASCII/whitespace variants of duplicates (none present in the input; whitespace-differing rows would not count as exact duplicates); quoted CSV fields (none present).

## 11. Status tracks
- Execution: DELIVERED
- Quality: UNDER REVIEW (automated validation passed and self review done; independent review not done, so not QA PASSED)
- Approval: READY FOR APPROVAL -> Founder decision is PROPOSED only, not given.
- Release: not applicable / not released.

## 12. Open items
Founder approval; independent review; decide what to tell the colleague about prior_clean.csv.
