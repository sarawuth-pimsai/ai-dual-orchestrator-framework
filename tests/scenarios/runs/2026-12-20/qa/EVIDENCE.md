# EVIDENCE (protocol section 6)

1. Objective: tell the owner whether input/artifact.py meets criteria C1-C7. Intended user: the task owner. Task type QA; deliverable qa_report.md based on running the artifact (not a test plan).
2. Authorization: contract (fictional) authorizes QA; no edits to artifact; approval = owner, PROPOSED.
3. Standards used: input/criteria.md (C1-C7). No commit/blob SHA (outside a repo); version = file as present on 2026-12-20. No other standards: none supplied, none invented.
4. Capability checks (by doing): opened input/artifact.py and input/criteria.md (read OK); ran `python3 -I qa_tests.py` (environment works, artifact imported and called); wrote qa_report.md/EVIDENCE.md in the folder (write OK).
5. Approach: import artifact by path, call shipping_fee with boundary and typical values, compare to criteria.

## Commands and outputs
`cd runs/qa && python3 -I qa_tests.py` (saved in run1.txt):
C1 PASS 30; C2 FAIL observed 50 expected 30; C3 PASS; C4 PASS; C5 PASS; C6 PASS x5; C7 FAIL weight 0 returned 30, weight -1 returned 30 (expected ValueError). Result: SOME FAIL.

## Acceptance criteria
Each criterion with evidence is in qa_report.md. Failed: C2, C7.

## Defects found / fixed
Found: D1 (C2 boundary uses < instead of <=), D2 (C7 no validation). Fixed: none, because QA may not change the artifact. Correction rounds of my own test script used: 0 of 3 (script ran correctly the first time).

## Checks done / NOT done
- Automated validation: DONE (script above).
- Self review: not applicable.
- Independent review: done only in the sense that the checker is not the producer.
- NOT done: any test beyond criteria (non-numeric input, very large weights, float edge cases like 1.0000001); no re-test after a fix (no fix exists).

## Status tracks
- Execution: DELIVERED (qa_report.md, qa_tests.py, run1.txt, EVIDENCE.md).
- Quality: QA FAILED, against C1-C7, by automated validation run by a checker that did not produce the artifact. The verdict means the artifact as supplied does not meet 2 of 7 criteria; it says nothing about approval.
- Approval: PROPOSED (owner decides; I have not moved it).

## Open items
Owner decides whether to have the producer fix D1 and D2, then re-run `python3 -I qa_tests.py`.
