# CIPRI AEROSYS 2.0.0 — Fixed-Wing Research Simulation

A modular, offline research software project for studying simplified fixed-wing
aircraft dynamics, waypoint tracking and environmental sensitivity.

> **Research boundary:** this is not certified or flightworthy software. Its
> aerodynamic coefficients and controller gains are illustrative and it has
> not been validated against flight-test data or an independently validated
> reference model. Never connect it to real aircraft, autopilots, actuators or
> operational systems.

## Capabilities

- Nonlinear six-degree-of-freedom rigid-body state and inertia coupling.
- Quaternion attitude; body FRD and local North-East-Down frames.
- RK4 integration and quaternion normalization.
- ISA-like atmospheric density approximation.
- Constant NED wind and seeded stochastic gust perturbations.
- Approximate aerodynamic forces, induced drag and post-stall lift degradation.
- First-order actuator dynamics and cascaded PID waypoint guidance.
- Seeded virtual GPS, altitude, airspeed and heading sensors.
- CSV telemetry, JSON metrics, trajectory and profile plots.
- GPS-noise sweeps, Monte Carlo trials and time-step sensitivity analysis.
- Unit/integration tests and GitHub Actions CI.

## Install on macOS / Apple Silicon

Python 3.10+ is required.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```

## Run

```bash
aerosys simulate --config examples/mission.yaml --out outputs
aerosys experiment --config examples/mission.yaml --out experiment-results --runs 30
aerosys convergence --config examples/mission.yaml --out convergence-results
```

Alternative if the console script is unavailable:

```bash
python -m aerosys.cli simulate --config examples/mission.yaml --out outputs
```

## Project structure

- `aerosys/` — dynamics, atmosphere, guidance, control, sensors, experiments, CLI
- `examples/` — versioned YAML mission configuration
- `tests/` — automated software verification
- `docs/` — architecture, mathematical model, validation, research protocol
- `.github/workflows/` — continuous integration

## Research workflow

1. Establish a baseline with `simulate`.
2. Run GPS-noise and Monte Carlo campaigns with `experiment`.
3. Compare integration time steps with `convergence`.
4. Archive configuration, outputs, dependency versions and Git commit.
5. Discuss uncertainty and limitations in any technical report or portfolio case study.

See `docs/RESEARCH_PROTOCOL.md`, `docs/ENGINEERING_BASELINE.md` and
`docs/VALIDATION.md`.

## Known limitations

No aircraft-specific coefficient identification, validated stall/spin model,
compressibility, detailed propulsion, ground effect, terrain, sensor bias/drift,
EKF, high-fidelity turbulence spectrum, structural flexibility or certification
evidence. The simple controller is for offline experiments only.
