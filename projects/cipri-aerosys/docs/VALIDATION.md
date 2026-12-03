# Verification and validation

## Software verification performed for 2.0.0
- Unit tests for quaternion mathematics, guidance, PID and dynamics.
- ISA density and wind-frame tests.
- Seeded Monte Carlo repeatability and convergence output tests.
- Full baseline mission simulation and output export.
- Smoke execution of noise sweep, Monte Carlo and time-step convergence
  workflows on a short-duration test configuration.
- GitHub Actions workflow runs the test suite.

## Evidence included
`outputs/baseline/` contains the reference mission telemetry, summary and plots.
`docs/BASELINE_RUN.md` records its configuration and summary metrics.

## Validation status
The implementation has not been validated against flight-test data, wind-tunnel
measurements, an independently validated simulator, or aircraft-specific
parameter identification. The heuristic stall treatment and stochastic gust
process are not validated physical models. Test success is software verification,
not physical validation or safety assurance.

## Required next validation gates
1. Independent review of equations, frame conventions and units.
2. Dimensional and limiting-case checks for all force/moment terms.
3. Static trim and small-perturbation stability analysis.
4. Integration convergence on fixed open-loop test cases.
5. Comparison against a documented reference model with matching assumptions.
6. Parameter provenance, uncertainty quantification and peer review.
7. Only then consider claims about predictive fidelity, within the validated
   envelope and uncertainty bounds.

Never connect this software to real aircraft, autopilots, actuators or operational
navigation systems.
