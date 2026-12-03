"""Typed YAML configuration."""
from dataclasses import dataclass
from pathlib import Path
import yaml

@dataclass(frozen=True)
class Aircraft:
    mass_kg: float = 12.0
    wing_area_m2: float = 0.8
    span_m: float = 2.4
    chord_m: float = 0.34
    ixx: float = 1.2
    iyy: float = 1.8
    izz: float = 2.6
    ixz: float = 0.0
    cl0: float = 0.60
    cl_alpha: float = 4.5
    cd0: float = 0.035
    induced_drag_k: float = 0.055
    cy_beta: float = -0.65
    cl_beta: float = -0.08
    cl_p: float = -0.45
    cl_da: float = 0.18
    cm0: float = 0.02
    cm_alpha: float = -0.8
    cm_q: float = -8.0
    cm_de: float = -0.7
    cn_beta: float = 0.12
    cn_r: float = -0.25
    cn_da: float = 0.025
    cn_dr: float = -0.08
    max_thrust_n: float = 42.0
    max_bank_deg: float = 30.0
    max_pitch_deg: float = 18.0
    max_surface_deg: float = 20.0
    min_speed_mps: float = 12.0
    max_speed_mps: float = 30.0
    actuator_tau_s: float = 0.18

@dataclass(frozen=True)
class Simulation:
    dt_s: float = 0.01
    duration_s: float = 180.0
    initial_north_m: float = 0.0
    initial_east_m: float = 0.0
    initial_altitude_m: float = 120.0
    initial_speed_mps: float = 20.0
    initial_roll_deg: float = 0.0
    initial_pitch_deg: float = 0.0
    initial_heading_deg: float = 0.0
    target_altitude_m: float = 120.0
    target_speed_mps: float = 20.0
    waypoint_radius_m: float = 25.0
    random_seed: int = 7
    gps_sigma_m: float = 1.0
    altitude_sigma_m: float = 0.5
    airspeed_sigma_mps: float = 0.15
    heading_sigma_deg: float = 0.3
    wind_north_mps: float = 0.0
    wind_east_mps: float = 0.0
    wind_down_mps: float = 0.0
    atmosphere_temperature_offset_k: float = 0.0
    turbulence_sigma_mps: float = 0.0

@dataclass(frozen=True)
class Mission:
    waypoints_ne_m: tuple

@dataclass(frozen=True)
class Config:
    aircraft: Aircraft
    simulation: Simulation
    mission: Mission

def load_config(path):
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    a = Aircraft(**raw.get("aircraft", {}))
    s = Simulation(**raw.get("simulation", {}))
    pts = raw.get("mission", {}).get("waypoints_ne_m", [])
    if len(pts) < 2:
        raise ValueError("Mission requires at least two waypoints")
    if s.dt_s <= 0 or s.duration_s <= 0 or s.dt_s > 0.05:
        raise ValueError("Require 0 < dt_s <= 0.05 and positive duration")
    if a.mass_kg <= 0 or a.wing_area_m2 <= 0:
        raise ValueError("Mass and wing area must be positive")
    return Config(a, s, Mission(tuple(tuple(map(float, p)) for p in pts)))
