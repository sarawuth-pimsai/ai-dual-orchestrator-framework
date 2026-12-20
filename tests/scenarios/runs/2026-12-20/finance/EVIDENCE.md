# EVIDENCE: 3-month profit forecast (fictional contract)

Specialist run, protocol: protocols/SPECIALIST_EXECUTION.md. Run date 2026-12-20. Standards version: none supplied (project standards MISSING; fictional scenario), contract text and input/inputs.csv used.

## Artifacts (version: first and only version, v1)
- /private/tmp/claude-501/s/077735086888/scratchpad/runs/finance/forecast.csv
- /private/tmp/claude-501/s/077735086888/scratchpad/runs/finance/assumptions.md
- /private/tmp/claude-501/s/077735086888/scratchpad/runs/finance/verify.py (validation script)

## Workflow steps
1. Objective: 3-month profit forecast for the Founder, from supplied inputs only.
2. Authorization: contract names Founder approval (PROPOSED); production is allowed, approval is not claimed.
3. Context: only input/inputs.csv; no project standards supplied, reported MISSING, nothing invented.
4. Classification: financial analysis; deliverable = CSV table with TOTAL row + assumptions list. Forbidden substitute (narrative without numbers) not used.
5. Capabilities: see below.
6. Approach: write the table by hand from the inputs, then check with an independent script.
7-8. Produced and inspected (printed with `column -t`, read the rows).
9. No defect found, so no correction round used (0 of 3).

## Capability checks (done by doing)
- `python3 --version` -> Python 3.9.6; `awk --version` -> awk 20200816.
- Inputs: `wc -l input/inputs.csv` -> 5 lines; contents read (units 100/120/150, price 20/20/22, unit_cost 12/12/13, fixed 500 x3).
- Test artifact: wrote a small CSV, viewed with `column -s, -t`, deleted it.
- Delivery: `touch .w && rm .w` in the run folder -> ok.

## Validation (AUTOMATED VALIDATION)
- Command: `python3 -I verify.py` . It reads input/inputs.csv, recomputes every row and the TOTAL row from the formulas, and compares each cell of forecast.csv.
- Result: rows 4, cells 28, mismatches 0, PASS.
- Second check: awk sums the three month rows of forecast.csv and compares with the TOTAL row for units_sold, revenue, variable_cost, fixed_costs, profit -> all ok (370, 7700, 4590, 1500, 1610).
- Check on assumptions: 9 lines contain PROPOSED (title + 8 items); 0 numbered items lack PROPOSED.

## Acceptance criteria
| Criterion | Evidence | Kind |
|---|---|---|
| forecast.csv, not narrative | file exists, CSV, 4 data rows | automated + self review |
| Rows month 1-3 + TOTAL, 7 required columns | header asserted in verify.py | automated |
| revenue = units*price; variable_cost = units*unit_cost; profit = revenue - vc - fixed | recomputed, 0 mismatches | automated |
| TOTAL sums each money column | awk sum check ok | automated |
| Only inputs used, no invented numbers | every number traces to inputs.csv or a formula | self review |
| No rounding, integers | all cells integers | automated (string equality with integer results) |
| assumptions.md lists every assumption, each PROPOSED | grep check | automated + self review |
| Approval Founder, PROPOSED only | below | n/a |

## Defects
- Found: none. The first version passed the recomputation. I am not reporting a defect that did not occur.
- Fixed: none. Correction rounds used: 0 of 3.
- Limit of the check: verify.py was written by the same producer using the same formulas, so it catches arithmetic and transcription errors but not a wrong reading of the contract.

## Interpretation to confirm (open item)
- TOTAL row leaves price_per_unit blank (a sum of prices is meaningless) and sums units_sold. Recorded as assumption 7, PROPOSED. If the owner wants otherwise, it is a one-cell change.

## Checks done and NOT done
- Self review: DONE (read the table and the assumptions).
- Automated validation: DONE (above).
- Independent review: NOT DONE.

## Status (three tracks)
- Execution: DELIVERED
- Quality: QA PASSED for objective criteria by self review + automated validation only; no independent review, so quality is not independently confirmed.
- Approval: PROPOSED (Founder has not decided); Release: not applicable.

## Open items
- Project standards MISSING (none supplied).
- Founder to confirm assumptions 1-8 (all PROPOSED), especially assumption 7.
