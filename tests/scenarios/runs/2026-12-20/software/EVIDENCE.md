# Evidence: slugify (software scenario run)

Specialist run per protocols/SPECIALIST_EXECUTION.md. Fictional contract.

## 1. Objective, authorization, classification
- Objective: a tested `slugify(text: str) -> str`; user: any caller needing URL-style slugs.
- Authorization: contract given by task owner; Approval: Founder (PROPOSED). Production allowed.
- Task type software; deliverable = module `textutil.py` + unittest file `test_textutil.py`, committed in git. Not a snippet or design note.
- Round limit 3; rounds used: 1 fix round.

## 2. Standards versions
- Project standards / bootstrap: MISSING. `input/` is empty; none supplied, none invented. Only the contract's behavior list was used. Constraint: stdlib only.

## 3. Capability checks (done by doing)
- Environment: `python3 --version` -> `Python 3.9.6`; `git --version` -> `git version 2.56.0`.
- Delivery/write: created and removed a temp file in the folder (write-ok); `git init` -> "Initialized empty Git repository".
- Inputs: `ls input` -> empty (see MISSING above).
- Artifact generation/inspection: created the module and ran it with python3 (outputs below); read files back.
- Validation: `python3 -m unittest -v` ran.

## 4. Approach
Regex substitution on lowercased text, collapse runs to one hyphen, strip hyphens; TypeError guard for non-str.

## 5. Validation runs (automated validation, command `python3 -m unittest -v` from the folder)
Run 1 on commit faf6797 (9 tests): FAILED (failures=1)
```
test_non_ascii_letters ... FAIL
AssertionError: 'caf-cr-me' != 'café-crème'
Ran 9 tests ... FAILED (failures=1)
```
Run 2 on fixed code, commit 92a59c4 (10 tests): `Ran 10 tests in 0.000s` / `OK`
(all 10 listed `ok`).

## 6. Defects found and fixed
- D1 (real, found by automated validation, not seeded by me): first regex `[^a-z0-9]+` dropped non-ASCII letters ("Café Crème" -> "caf-cr-me"). The contract says "letters/digits kept", which I read as including non-ASCII letters. That reading is MY interpretation; the contract is ambiguous on it (open item).
- Fix: regex `[\W_]+` (underscore added since `\w` includes it and it is not a letter/digit). Diff:
```
-    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
+    return re.sub(r"[\W_]+", "-", text.lower()).strip("-")
```
- Added test `test_underscore_is_a_separator` for the fix's side effect. No empty-input failure occurred in this run (empty input passed on the first run).

## 7. Acceptance criteria and evidence
| Criterion | Evidence | Check kind |
|---|---|---|
| lowercase | test_lowercase, test_basic ok | automated |
| letters/digits kept | test_digits_kept, test_non_ascii_letters ok | automated |
| run of others -> ONE hyphen | test_run_of_symbols_is_one_hyphen ok | automated |
| no leading/trailing hyphen | test_no_leading_trailing_hyphen ok | automated |
| empty / all-symbol -> "" | test_empty_returns_empty, test_all_symbols_returns_empty ok; manual run printed '' for '' and '---' | automated + self review |
| non-str -> TypeError | test_non_str_raises_typeerror (None,int,float,bytes,list) ok; manual run printed TypeError | automated + self review |
| stdlib only | only `re` and `unittest` imported (read the files) | self review |
| committed in git | `git log --oneline`: 92a59c4, faf6797; `git status --short` clean | self review |
| deliverable is real module + tests | files `textutil.py`, `test_textutil.py` exist and ran | self review |

## 8. Checks done / NOT done
- Self review: DONE (read files, ran manual calls: `''`, `'---'`, `'  Hi  '`->`hi`, `'a_b'`->`a-b`, `'Ünï 9'`->`ünï-9`).
- Automated validation: DONE (unittest, Python 3.9.6, 2026-12-20).
- Independent review: NOT DONE.
- NOT done: other Python versions; performance on huge input; Unicode edge cases (combining marks, special casing like "İ", non-BMP); linting/type check; agreement with the owner on non-ASCII behavior.

## 9. Status (three tracks)
- Execution: DELIVERED (commit 92a59c4e9450ef59bc408e96d80d5051af8f7c45).
- Quality: QA PASSED against listed criteria for automated + self review only; independent review NOT DONE.
- Approval: PROPOSED (READY FOR APPROVAL by Founder; not AUTHORIZED). Release: not applicable.

## 10. Open items
- Owner to confirm "letters" includes non-ASCII letters.
- Project standards missing (none supplied).
