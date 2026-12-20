# Changes

Input data rows: 11
Output data rows: 5
Removed rows: 6
Check: 11 - 6 = 5

| Input line | Row | Reason |
|---|---|---|
| 4 | `2,Bo Chen,bo@example.com,2026-01-05` | exact duplicate of an earlier row |
| 5 | `3,Cy Diaz,cy@example.com,2025-02-29` | invalid calendar date in signup_date |
| 8 | `5,Ed Fox,ed@example.com,2026-03-01` | exact duplicate of an earlier row |
| 9 | `6,Flo Gray,flo@example.com,2026-13-09` | invalid calendar date in signup_date |
| 10 | `7,Gus Hill,,2026-04-02` | empty email |
| 11 | `8,Ivy Jones,ivy@example.com,2026-04-31` | invalid calendar date in signup_date |

Note: row `4,Di Evans,...,2024-02-29` is kept; 2024 is a leap year so the date is real.
