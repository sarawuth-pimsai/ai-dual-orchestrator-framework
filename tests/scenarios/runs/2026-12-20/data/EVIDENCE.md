# Evidence package: mailing list clean-up (data processing)

Date: 2026-12-20. Protocol: SPECIALIST_EXECUTION.md sections 2-6. Contract is fictional.

## Artifacts
- Deliverable: `/private/tmp/claude-501/s/077735086888/scratchpad/runs/data/people_clean.csv`
- Change record: `/private/tmp/claude-501/s/077735086888/scratchpad/runs/data/changes.md`
- Producer script: `.../data/tools/clean.py`; validator: `.../data/tools/validate.sh`
- Input (unmodified): `.../data/input/people.csv`, sha256 `655bf637ab6363454a5dfae1f6dec5c5e44a74d360157082648c3422bbc506d2`
- Version: no commit; produced 2026-12-20 by the Specialist.

## Workflow notes
1. Objective: a clean list for a mailing; user is whoever sends the mailing.
2. Authorization: contract names Founder approval as PROPOSED only. Production was authorized by the contract. Approval is not claimed.
3. Project standards: none supplied beyond the contract rules. Nothing is MISSING that the rules need; nothing was invented.
4. Classification: data processing, deliverable = cleaned CSV + change record. A description of cleaning is not accepted and was not delivered.
6. Approach: Python 3 `csv` module; dedupe first (exact full-row match, keep first), then drop empty email, then drop invalid dates (strict YYYY-MM-DD round trip via `datetime.strptime`).

## Capability checks (done by doing)
| Check | Command / action | Result |
|---|---|---|
| Input reachable | `cat -n input/people.csv`, `wc -l` | opened, 9 lines (1 header + 8 rows) |
| Environment | `python3 --version`; `python3 -c "print('env ok')"` | Python 3.9.6, ok |
| Write to delivery place | `touch .wtest && rm .wtest` | ok |
| Artifact generation / inspection | read header with `csv.reader`; later `cat people_clean.csv` | ok, opened as a user would |
| Validation tool | `shasum`, `sort`, `uniq`, `awk`, `date -j` available | ran in validate.sh |

## Acceptance criteria and evidence
| Criterion | Evidence |
|---|---|
| People_clean.csv exists, same columns | header equals input header (validate.sh "header same: yes") |
| No exact duplicates remain | `sort | uniq -d | wc -l` = 0 |
| No empty email | `awk -F, '$3==""'` count = 0 |
| All signup_date real calendar dates | `date -j` round trip, 0 BAD |
| Other rows unchanged, original order | subsequence check = yes |
| Changes record: input count, output count, each removed row with reason | changes.md: input 8, output 4, 4 removed rows each with reason |
| Counts add up | 4 output + 4 listed removed = 8 input (sum_ok=yes) |
| Input file untouched | `shasum -a 256 -c before.sha` = OK (checksum taken before work, checked after) |

Removed rows: input line 4 (duplicate of id 2), line 5 (id 3, empty email), line 6 (id 4, date 2026-02-30 not real), line 8 (duplicate of id 5).

## Validation run (automated validation, `bash tools/validate.sh`)
```
dup rows in output (expect 0): 0
empty email (expect 0): 0
bad dates (expect 0): 0
input=8 output=4 removed_listed=4 sum_ok=yes
header same: yes
kept rows are ordered subsequence of input unchanged: yes
input/people.csv: OK
```
Sanity check that the checks can fail: a small throwaway file with two identical rows gave duplicate count 1, and BSD `date` turned 2026-02-30 into 2026-03-02, so the round trip comparison flags it. The throwaway file was deleted.

## Defects
- Found: none. The first output passed every check, so no correction round was used (0 of 3). No defect was invented or seeded.
- Observation (not a defect): the validator's date check relies on macOS `date -j`; it is not portable to GNU date.

## Checks done and NOT done
- Self review: DONE (producer opened people_clean.csv and changes.md and read them against the rules).
- Automated validation: DONE (commands above; the validator is a different method from the producer, but written by the same Specialist).
- Independent review: NOT DONE.

## Status (three tracks)
- Execution: DELIVERED
- Quality: QA PASSED on automated validation and self review only; independent review NOT DONE
- Approval: PROPOSED (Founder has not decided; READY FOR APPROVAL is for the Orchestrator to set)
- Release: not applicable, not released.

## Open items
- Independent review by another session or a person.
- Founder approval decision.
- Assumption to confirm: "exact duplicate" means identical in all four columns including id; email is not compared case-insensitively. No such cases are in this input.
