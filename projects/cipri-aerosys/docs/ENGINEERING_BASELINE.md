# Engineering baseline — AEROSYS 2.0.0

## Scope
AEROSYS is an offline, research-oriented fixed-wing simulation software package.
The model is nonlinear and six-degree-of-freedom in its rigid-body state, but
its aerodynamic coefficients and control gains are illustrative. This release
improves environmental modelling and reproducible analysis; it does not claim
validated aircraft fidelity.

## Implemented engineering features
- Quaternion attitude and body FRD / local NED frame convention.
- Rigid-body translational and rotational equations with inertia coupling.
- RK4 integration with quaternion renormalisation.
- ISA-like tropospheric density approximation (0–11 km intended range).
- Constant NED wind and seeded stochastic gust perturbations.
- Approximate lift/drag/side-force and post-stall lift degradation.
- First-order control-surface and throttle actuator lag.
- Seeded virtual sensors and waypoint autopilot.
- Telemetry export, mission metrics and reproducible plots.
- GPS noise sweep, Monte Carlo campaigns and time-step sensitivity study.

## Assumptions and limitations
The model omits compressibility, detailed propeller slipstream, engine spool
physics, ground effect, terrain, icing, structural flexibility, detailed
turbulence spectra, sensor bias/drift, navigation filtering, and validated
aircraft-specific aerodynamic tables. The post-stall treatment is a numerical
approximation, not a validated stall model. The wind/gust implementation is
spatially uniform and sampled per integration step; it is not a Dryden or
Von Kármán turbulence model.

## Reproducibility
Configuration is stored in YAML. Random generators are seeded. Every experiment
writes machine-readable CSV/JSON outputs. Record the Git commit, configuration,
Python and dependency versions when reporting results.

## Safety
This is not certified, safety-critical, flightworthy or operational software.
Never connect it to real aircraft, autopilots, actuators, navigation equipment,
or any system that can influence a real vehicle.
