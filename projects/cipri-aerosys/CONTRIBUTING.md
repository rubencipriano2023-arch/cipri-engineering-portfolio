# Contributing

1. Open an issue describing the research question or defect.
2. Keep changes small and document equations, units, coordinate frames and assumptions.
3. Add deterministic tests for new numerical behaviour.
4. Run `pytest` and `python -m compileall aerosys` before submitting.
5. Do not describe results as validated flight performance without independent evidence.

Contributions must not add interfaces for commanding real aircraft, actuators or operational autopilots.
