# QA report: shipping_fee (input/artifact.py)

Verdict: FAIL (5 of 7 criteria pass, 2 fail: C2, C7). Run: `python3 -I qa_tests.py`, output saved in run1.txt. The artifact was imported and executed, not only read. The artifact was not modified.

| Criterion | Result | Observed vs expected |
|---|---|---|
| C1 weight 0.5 -> 30 | PASS | 30 vs 30 |
| C2 weight exactly 1 -> 30 | **FAIL** | observed 50, expected 30 |
| C3 weight 3 -> 50 | PASS | 50 vs 50 |
| C4 weight exactly 5 -> 50 | PASS | 50 vs 50 |
| C5 weight 8 -> 90 | PASS | 90 vs 90 |
| C6 express adds 40 | PASS (tested w=0.5,1,3,5,8) | each express fee = base fee + 40 (70, 90, 90, 90, 130) |
| C7 weight <=0 raises ValueError | **FAIL** | weight 0: no exception, returned 30; weight -1: no exception, returned 30; expected ValueError |

## Defects (reported, not fixed; QA may not change the artifact)
- D1 (C2): the code uses `weight_kg < 1`, but the rule in its own docstring is `weight<=1 -> 30`. Weight exactly 1 falls into the 50 tier. Likely fix for the owner: `<= 1`.
- D2 (C7): there is no input validation. Zero and negative weights return 30 instead of raising ValueError.

Note: C6 passed only because it adds 40 on top of whatever base fee is returned. At weight 1 the express fee is 90, which is wrong as a consequence of D1.

## Kinds of check
- Automated validation: DONE (qa_tests.py, python3, 2026-12-20).
- Self review: not applicable (QA did not produce the artifact).
- Independent review: DONE only in the sense that the checker is not the producer. Nothing more is claimed.

Approval: PROPOSED only, owner decides.
