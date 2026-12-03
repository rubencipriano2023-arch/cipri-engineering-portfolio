# Software architecture

## Layering
- Configuration: immutable dataclasses loaded and validated from YAML.
- Mathematics: quaternion operations and body-to-NED transformations.
- Environment: ISA-like density, NED wind and seeded gust inputs.
- Plant: rigid-body 6-DOF equations, aerodynamic loads and actuator lag.
- Guidance/control: waypoint line-of-sight and cascaded PID loops.
- Sensors: seeded virtual GPS, altitude, airspeed and heading measurements.
- Simulation: deterministic time stepping, telemetry, metrics and plots.
- Experiments: parameter sweeps, Monte Carlo and integration-step studies.
- CLI: `simulate`, `experiment` and `convergence` entry points.

## State and conventions
The state contains NED position, body-axis air-relative velocity, body angular
rates, quaternion attitude, control-surface states and throttle state.
Quaternion convention is `[w, x, y, z]`, body-to-NED. Body axes use forward,
right, down (FRD); local navigation axes use north, east, down (NED).

## Data flow
YAML -> typed configuration -> initial state -> sensors -> guidance/controller
-> actuator commands -> RK4 plant integration -> telemetry -> CSV/JSON/PNG.
The environment is passed explicitly into the plant integration to keep the
model deterministic and testable.

## Extension points
Replace illustrative aerodynamic derivatives with documented lookup tables;
replace the simplified wind process with a validated turbulence model; add
sensor bias and an estimator; introduce a reference-model adapter; and separate
controller interfaces from the simulated plant.
