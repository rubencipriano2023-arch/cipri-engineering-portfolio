# Mathematical model

## Frames and state
The model uses body FRD and local NED coordinates. Position is expressed in
NED; translational velocity and angular rates are body-axis quantities; attitude
is represented by a unit quaternion rotating body vectors into NED.

## Rigid-body equations
For body-relative air velocity `v`, angular velocity `omega`, body force `F`,
mass `m`, and gravity expressed in body coordinates `g_b`:

`v_dot = F/m + g_b - omega x v`

For inertia tensor `I` and moment `M`:

`omega_dot = I^-1 (M - omega x (I omega))`

Position rate includes the NED wind vector transformed into body coordinates
and then back to NED. Quaternion kinematics use the standard body-rate
differential equation. Integration uses classical fourth-order Runge-Kutta,
followed by quaternion normalization.

## Atmosphere and aerodynamic approximation
Air density is estimated with a tropospheric lapse-rate approximation:
`T = T0 - L h + delta_T`, `rho = p/(R T)`, with pressure derived from the
hydrostatic ISA power law. Dynamic pressure is `qbar = 0.5 rho V^2`.
Lift, drag and side force use coefficient equations and stability derivatives.
A heuristic lift reduction and drag rise are applied above a nominal 14-degree
absolute angle of attack. This is a numerical guard/qualitative approximation,
not a validated stall model.

## Environment
The YAML environment defines a constant NED wind and a seeded independent
gust perturbation sampled at each integration interval. This is not a
spatially-correlated atmospheric turbulence model.

## Control and sensors
Waypoint line-of-sight guidance feeds cascaded PID loops. First-order actuator
lag is represented in the state. Virtual sensor noise is generated from a
reproducible random seed. There is no state estimator or sensor bias model.

## Parameter provenance
Aircraft geometry, inertias, aerodynamic derivatives, propulsion and controller
gains are illustrative placeholders. They must be sourced, measured, identified
or independently validated before any aircraft-specific scientific claim.
