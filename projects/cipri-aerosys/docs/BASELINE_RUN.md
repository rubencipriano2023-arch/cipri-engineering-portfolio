# Baseline run — AEROSYS 2.0.0\n\nConfiguration: `examples/mission.yaml`; deterministic seed: 7; integration step: 0.01 s.\n\nThe run completed the software mission termination condition. This is not a claim of aircraft performance or model validation.\n\n```json\n{
  "sample_count": 5779,
  "simulated_time_s": 57.78,
  "mission_complete": true,
  "final_waypoint_error_m": 90.504399713343,
  "ground_track_length_m": 1248.4519462289998,
  "altitude_mean_m": 140.36115115462007,
  "altitude_min_m": 119.9997894427214,
  "altitude_max_m": 151.76646882382713,
  "airspeed_mean_mps": 21.639996867832593,
  "airspeed_min_mps": 19.583757675956353,
  "airspeed_max_mps": 23.294433813632633,
  "max_abs_roll_deg": 30.072892026198424,
  "max_abs_pitch_deg": 9.892779331547946
}\n```\n\nThe termination condition is waypoint-radius capture using the simulated navigation measurement. The final geometric error can therefore be near the configured capture radius. The model coefficients and controller remain illustrative.\n