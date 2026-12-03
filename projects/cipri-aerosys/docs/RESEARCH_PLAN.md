# Research plan

**Working title:** Design and Experimental Evaluation of a Modular Software-in-
the-Loop Framework for Autonomous Fixed-Wing Aircraft.

**Objective:** build a reproducible software platform for investigating
fixed-wing dynamics, waypoint guidance, feedback control and sensor uncertainty.

Research questions:
1. How does GPS noise influence waypoint tracking?
2. How do integration time step and control update rate affect results?
3. How do bank limits and actuator lag affect trajectory and mission completion?
4. How sensitive are results to controller gains and aerodynamic parameters?

Current metrics: mission completion, final waypoint error, ground-track length,
altitude and airspeed statistics, maximum absolute roll and pitch.

Protocol: freeze configuration and software revision; vary one factor at a time;
repeat across random seeds; export telemetry; compute statistics and uncertainty;
record all assumptions and limitations.

Future milestones: Monte Carlo studies, cross-track error, time-step convergence,
wind/turbulence, sensor fusion, actuator failures and comparison with a
documented reference model.

For a public engineering portfolio, publish the code, reproducible experiment
configuration, test evidence, plots and an honest discussion of limitations.
Do not present simulation data as flight-test evidence.
