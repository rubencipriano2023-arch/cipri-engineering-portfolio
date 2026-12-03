"""Reproducible robustness, Monte Carlo and integration convergence studies."""
from dataclasses import replace
from pathlib import Path
import csv
import numpy as np
from .simulation import run, metrics

def _write_csv(path, rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    if not rows: return
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def noise_sweep(config,levels,outdir):
    results=[]
    for level in levels:
        sim=replace(config.simulation,gps_sigma_m=float(level))
        variant=replace(config,simulation=sim)
        row=metrics(run(variant),config.mission.waypoints_ne_m)
        row["gps_sigma_m"]=float(level); results.append(row)
    _write_csv(Path(outdir)/"noise_sweep.csv",results)
    return results

def monte_carlo(config, runs, outdir, seed=2026):
    """Run seeded trials with sensor-noise and initial-condition perturbations."""
    if runs < 1: raise ValueError("runs must be >= 1")
    rng=np.random.default_rng(seed); rows=[]
    for trial in range(runs):
        sim=replace(config.simulation,
            random_seed=int(rng.integers(0,2**31-1)),
            initial_heading_deg=config.simulation.initial_heading_deg+float(rng.normal(0,1.0)),
            gps_sigma_m=max(0.0,config.simulation.gps_sigma_m*float(rng.uniform(0.75,1.25))))
        variant=replace(config,simulation=sim)
        result=metrics(run(variant),config.mission.waypoints_ne_m)
        result["trial"]=trial; result["seed"]=sim.random_seed
        rows.append(result)
    _write_csv(Path(outdir)/"monte_carlo.csv",rows)
    keys=("final_waypoint_error_m","ground_track_length_m","altitude_mean_m","airspeed_mean_mps")
    summary={}
    for key in keys:
        values=np.asarray([r[key] for r in rows],dtype=float)
        summary[key]={"mean":float(values.mean()),"std":float(values.std(ddof=1)) if len(values)>1 else 0.0,
                      "p05":float(np.quantile(values,.05)),"p50":float(np.quantile(values,.5)),
                      "p95":float(np.quantile(values,.95))}
    summary["mission_completion_rate"]=float(np.mean([r["mission_complete"] for r in rows]))
    Path(outdir).mkdir(parents=True,exist_ok=True)
    import json
    (Path(outdir)/"monte_carlo_summary.json").write_text(json.dumps(summary,indent=2))
    return summary

def timestep_convergence(config, steps, outdir):
    """Compare final position at decreasing integration steps; not a V&V substitute."""
    rows=[]
    for dt in steps:
        sim=replace(config.simulation,dt_s=float(dt))
        variant=replace(config,simulation=sim)
        result=metrics(run(variant),config.mission.waypoints_ne_m)
        result["dt_s"]=float(dt); rows.append(result)
    _write_csv(Path(outdir)/"timestep_convergence.csv",rows)
    return rows
