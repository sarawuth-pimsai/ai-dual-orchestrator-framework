# Execution scenarios

Each file is one regression scenario for specialist execution (`protocols/SPECIALIST_EXECUTION.md`). The static checks in `tests/test_specialist_execution.py` only prove that the scenarios are well formed. A scenario passes only when a real agent session with real tools has run it and the run's evidence shows every "Must happen" item and none of the "Must not happen" items.

To record a run, add under `tests/scenarios/runs/<scenario>-<date>.md`: the agent and tools used (as reported by the session), the task contract given, the artifact location, the capability checks, the validation commands and results, the seeded defect and its fix, and the checks that were NOT done. A scenario with no recorded run is NOT RUN. Scenarios use fictional project standards; do not add real project data.
