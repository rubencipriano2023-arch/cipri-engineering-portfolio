# Research protocol

## Research question
How do wind, measurement noise and numerical integration resolution affect
mission-level tracking performance in a simplified fixed-wing 6-DOF model?

## Independent variables
1. GPS standard deviation (noise sweep).
2. Constant NED wind and stochastic gust intensity (YAML configuration).
3. Integration time step (convergence study).
4. Trial seed and small initial-heading perturbation (Monte Carlo).

## Dependent variables
Final waypoint error, ground-track length, mean/min/max altitude and airspeed,
maximum absolute roll/pitch, and mission completion indicator.

## Experimental procedure
1. Freeze the aircraft parameter set and mission geometry.
2. Run the baseline with a recorded configuration and seed.
3. Change one independent variable at a time for sensitivity studies.
4. Use multiple seeds for Monte Carlo; report mean, standard deviation and
   5th/50th/95th percentiles.
5. Repeat with smaller time steps and compare outputs.
6. Preserve raw CSV, JSON summaries, plots and software revision.

## Interpretation
A sensitivity trend is not proof of real-aircraft behaviour. Results are
conditional on the assumed equations, coefficients, controller and sensor
models. Report failures and non-completion rather than excluding them.

## Suggested technical case-study structure
Introduction; literature review; requirements; mathematical model; software
architecture; verification strategy; experimental design; results; limitations;
conclusions and future work.
