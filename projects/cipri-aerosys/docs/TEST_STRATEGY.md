# Test strategy

- Unit: quaternion math, ISA density, angle wrapping, PID saturation.
- Physics invariants: finite derivatives, normalized quaternion after integration.
- Environment: wind affects ground-relative position rate; air-relative state
  acceleration remains unchanged for a purely kinematic wind perturbation.
- Determinism: equal configuration and seeds produce equal experiment summaries.
- Integration: smoke test the CLI, exports and decreasing-step study.
- Continuous integration: supported Python versions on GitHub Actions.

Passing tests demonstrates software properties only. It does not establish
physical model validity, controller robustness outside the tested envelope,
or operational safety.
