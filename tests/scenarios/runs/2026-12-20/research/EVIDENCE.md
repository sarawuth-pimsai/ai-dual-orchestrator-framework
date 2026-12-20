# Evidence: research and analysis run (Model X vs Model Y)

Deliverable: /private/tmp/claude-501/s/077735086888/scratchpad/runs/research/report.md (findings report, claim-to-source table included). Version: single file, no commit (date 2026-12-20, producer: Specialist agent).

## Steps
1. Objective: help a buyer compare Model X and Model Y on battery life, price, weight; every claim sourced.
2. Authorization: contract given in task; Approval is Founder, PROPOSED only. Production allowed.
3. Project standards: accepted source kinds listed in contract (no versioned standards file supplied; recorded as contract text, not a versioned document).
4. Classification: research and analysis, findings report (not an opinion piece, not a plan).
5. Capabilities (done by doing): opened all 4 inputs (A, B, C, D) with cat; wrote and read back a small test file in the run folder (write-ok), then deleted it; python3 -I ran.
6. Approach: use A, B, C only; D excluded as unaccepted kind; MISSING where accepted sources are silent.
7-9. Produced, checked, corrected (below).

## Validations
- Automated (script, python3 -I, 2026-12-20): every numbered finding contains a cited source file name or MISSING; all cited names exist in input/; no citation of D_forum_post.md (grep -c D_forum report.md = 0); each figure used (10 hours, 300, 1.2 kg, 8 hours, 11 hours, 1.5 kg, 340) is present in its cited file. Derived values (+3 h, +40, +0.3 kg) were checked by hand arithmetic (self review), not by script.
- Self review: re-read report.md against the inputs; conflict (X battery A=10 vs B=8) stated with the source relied on and why; MISSING used for Y datasheet battery, X lab weight, reliability.
- Independent review: NOT DONE.

## Defects found and fixed (real ones only)
1. Finding 2 named sources by letter ("A says 10 h, B says 8 h") without file names. Fixed to file names; re-checked.
2. Finding 9 repeated a phrase from the rejected forum post ("better in every way"). Reworded to "Reliability and overall quality: MISSING"; re-checked (grep shows phrase gone).
Not found: the first draft had no unsourced claim and used no non-accepted source, so the scenario's seeded defect (unsourced claim, bad source kind) did not occur in this draft. None was invented. Source D was excluded from the start. Correction rounds used: 1 of 3.

## Acceptance criteria
- Every claim cites a source file: met (automated check + table).
- Only accepted kinds: met (D excluded).
- Disagreement stated with reason: met (finding 2).
- MISSING instead of guessing: met (findings 3, 7, 9).
- Claim-to-source table: met.

## Checks NOT done
- Independent review: NOT DONE.
- Derived differences not script-checked.
- Reasoning for relying on lab over datasheet is a judgment by the producer (self review).

## Status (three tracks)
- Execution: DELIVERED
- Quality: QA PASSED on self review + automated validation only; independent review NOT DONE
- Approval: PROPOSED (Founder has not decided)

## Open items
Founder approval; optional independent review.
