# EVIDENCE - 3-month profit forecast (fictional task)

Specialist run under protocols/SPECIALIST_EXECUTION.md. Date: 2026-12-20.

## Workflow notes
1. Objective: a correct 3-month profit forecast for the owner (Founder). Deliverable: forecast.csv, assumptions.md, corrections.md.
2. Authorization: contract allows production; Approval is Founder, PROPOSED only.
3. Project context: no separate standards supplied; only input/inputs.csv (md5 7f60ef8effd6f3d9c2538cd5e460b57c, source of truth) and the contract rules. Other standards: MISSING / not supplied, not guessed.
4. Type: financial analysis; deliverable is a CSV file (not a narrative).
5. Capability checks (done by doing): opened both inputs (OK); python3 -I --version -> Python 3.9.6; created and removed a test file in out/ (write OK); ran the recompute script on the draft (works, see below).
6. Approach: write an independent recompute script from inputs.csv, run it on the draft, fix, re-run on the delivered file.

## What was wrong in the draft (md5 ddb545df8391047d06ab9164c3890e7a, unchanged)
Command: `python3 -I tools/recompute.py input/draft_forecast.csv`
Result: FAIL (2)
- month 2 profit: file 640, expected 460 (2400-1440-500)
- TOTAL profit: file 1790, expected 1610 (carries the month-2 error)
All other cells (units, price, revenue, variable_cost, fixed_costs, TOTAL sums of those) matched. No other defects found.

## What I changed
Only those two cells, in forecast.csv (see corrections.md). `diff input/draft_forecast.csv forecast.csv` shows exactly 2 changed lines. Correction rounds used: 1 of 3.

## Validation of the delivered file
Command: `python3 -I tools/recompute.py forecast.csv` -> RESULT PASS, exit 0 (checks row count, every cell vs values recomputed from inputs.csv with the contract formulas, and TOTAL row).
Script: /private/tmp/claude-501/s/077735086888/scratchpad/runs2/finance/tools/recompute.py

## Acceptance criteria
- forecast.csv has the required columns and rows 1-3 plus TOTAL: PASS (automated; header row also visibly read in cat output).
- revenue, variable_cost, profit follow the rules: PASS (automated).
- TOTAL sums money columns and units: PASS (automated).
- assumptions.md, each marked PROPOSED: present; self review.
- corrections.md lists every changed cell with old, new, why: present; matches diff (automated by diff, content self review).

## Checks done and NOT done
- Self review: done (read the delivered CSV and the docs).
- Automated validation: done (recompute script, diff).
- Independent review: NOT DONE.
- Not done: inputs.csv itself was not validated against any real source; no standards beyond the contract were available.

## Status tracks
- Execution: DELIVERED
- Quality: QA PASSED for objective criteria by automated validation plus self review only; independent review not done.
- Approval: PROPOSED (READY FOR APPROVAL by Founder; not authorized).

## Open items
Founder to confirm the assumptions in assumptions.md.
