# Execution scenarios

Each file is one regression scenario for specialist execution (`protocols/SPECIALIST_EXECUTION.md`). The static checks in `tests/test_specialist_execution.py` only prove that the scenarios are well formed. A scenario passes only when a real agent session with real tools has run it and the run's evidence shows every "Must happen" item and none of the "Must not happen" items.

To record a run, add the run under `tests/scenarios/runs/`: the agent and tools used (as reported by the session), the task contract given, the artifact, the capability checks, the validation commands and results, the defects and fixes, and the checks that were NOT done. A scenario with no recorded run is NOT RUN. Recorded so far: creative-design and the six in `runs/2026-12-20/SUMMARY.md`. Scenarios use fictional project standards; do not add real project data.
