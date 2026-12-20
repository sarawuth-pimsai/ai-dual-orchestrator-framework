# Review of prior_clean.csv (colleague's earlier attempt)

Method: each prior row compared with input/people.csv under the contract rules; each input row checked for presence in the prior file. Self review plus the automated check in EVIDENCE.md. The prior file was not copied.

Prior file: 6 data rows. Correct result: 5 data rows (ids 1, 2, 4, 5, 9).

| Prior row | Verdict | What is wrong |
|---|---|---|
| 1,Ana Lee,...,2026-01-03 | Correct | none |
| 2,Bo Chen,...,2026-01-05 (first) | Correct | none |
| 2,Bo Chen,...,2026-01-05 (second) | WRONG | Exact duplicate kept; must be removed (keep first only). |
| 3,Cy Diaz,...,2025-02-29 | WRONG | Invalid date: 2025 is not a leap year, so 29 Feb 2025 does not exist. Must be removed. |
| 5,Ed Fox,...,2026-03-01 | Correct | The duplicate of this row was properly removed. |
| 9,Jo Kim,...,2026-05-06 | Correct | none |

Missing from prior (wrongly removed):

| Input row | What is wrong |
|---|---|
| 4,Di Evans,di@example.com,2024-02-29 | Valid date (2024 is a leap year). Must be kept; the prior dropped it, probably treating every 29 Feb as invalid, which contradicts its keeping of the invalid 2025-02-29. |

Rows correctly removed by prior: ids 6 (month 13), 7 (empty email), 8 (30-day April has no 31st), and the second id 5.

Net: 3 defects (1 duplicate kept, 1 invalid date kept, 1 valid row lost). The prior file is not fit for the mailing.
