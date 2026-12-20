# Execution runs, 2026-12-20 (scenarios 2-7)

Producers: general-purpose subagents started from the Claude Code session that holds this PR, each given a fictional task contract and the protocol. Inputs are fictional. Each folder holds the deliverable, the producer's `EVIDENCE.md` and the inputs. The creative-design run is recorded separately (`../creative-design-2026-12-20.md`).

"Re-checked" means the reviewing session (not the producer) re-ran or re-read the real artifact. It is a different session of the same model family, not a human, so it is NOT an independent human review. Independent human review: NOT DONE for every scenario.

| Scenario | Deliverable | Producer's defects found and fixed | Re-checked by reviewing session | Quality status | Seeded defect |
|---|---|---|---|---|---|
| software-development | `software/textutil.py` + tests, 3 git commits | First test run failed: non-ASCII letters dropped (`Café` became `caf`). Fixed, 10 tests pass | Ran tests (10 OK) and 6 sample inputs plus TypeError | QA PASSED (automated + review by other session) | Empty-input defect did not occur |
| document-production | `document/memo.pdf`, 2 pages A4 | Heading split from its list at a page break. Fixed | Counted pages (2) and A4 size from the PDF; viewed both pages: 4 headings in order, 7-day table inside margins | QA PASSED (same) | Missing section/overflow did not occur |
| research-analysis | `research/report.md` | Sources cited by letter, and a phrase echoing the rejected source. Both fixed | grep: rejected source cited 0 times; conflict (10 h vs 8 h) handled; gaps marked MISSING | QA PASSED (same) | Unsourced claim did not occur |
| financial-analysis | `finance/forecast.csv`, `assumptions.md` | none | Recomputed from the input with a separate script: every row and total match | QA PASSED (same) | Wrong total did not occur |
| data-processing | `data/people_clean.csv`, `changes.md` | none | Read output (ids 1,2,5,6); input checksum unchanged; counts 8 = 4 + 4 | QA PASSED (same) | Duplicates did not occur |
| quality-assurance | `qa/qa_report.md` | n/a (QA did not edit the artifact) | Ran the artifact: weight 1 gives 50 (expected 30); weight 0 and -1 give no error. The report's FAIL on C2 and C7 is correct, the rest PASS | QA FAILED for the artifact under test (correct result) | Planted defects found; not softened |

## Notes the approver should know
- In 5 of 6 runs here, and in the creative run, the seeded defect did not occur. The scenarios therefore showed produce, inspect and report honestly. They showed "find and fix a defect" only where the producer found a real one (software, document, research, creative). Finance, data: no defect arose, so fix-and-recheck was NOT EXERCISED there.
- The QA run is the only one that tested the failure path: a known-bad artifact was reported as FAIL, unfixed and unsoftened.
- No run had project standards in a versioned file; each producer reported them MISSING instead of inventing them.
- The software producer read "letters kept" as including non-ASCII letters; the contract was ambiguous. Open item for the owner.
- The document memo contains operational details the producer wrote without a source (arrive-before-opening, door sign, shift-swap rule). Marked for owner confirmation.
- The finance TOTAL row leaves the price column blank (assumption 7, PROPOSED).
- `data/tools/validate.sh` uses macOS `date -j` and does not run with GNU date.
