# Changes

Input rows (excluding header): 8
Output rows (excluding header): 4
Removed rows: 4
Check: 8 - 4 = 4

| Input line | Row | Reason |
|---|---|---|
| 4 | `2,Bo Chen,bo@example.com,2026-01-05` | exact duplicate of an earlier row |
| 5 | `3,Cy Diaz,,2026-02-11` | empty email |
| 6 | `4,Di Evans,di@example.com,2026-02-30` | invalid calendar date in signup_date |
| 8 | `5,Ed Fox,ed@example.com,2026-03-01` | exact duplicate of an earlier row |

All other rows kept unchanged, in original order.
