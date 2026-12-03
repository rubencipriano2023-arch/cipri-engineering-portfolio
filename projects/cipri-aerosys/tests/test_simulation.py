from aerosys.config import load_config
from aerosys.simulation import run,export
from aerosys.experiments import noise_sweep

def test_run_and_export(tmp_path):
    c=load_config("examples/mission.yaml")
    rows=run(c)
    assert len(rows)>10 and all(r["airspeed_mps"]>0 for r in rows)
    result=export(rows,tmp_path,c.mission.waypoints_ne_m)
    assert result["sample_count"]==len(rows)
    assert (tmp_path/"telemetry.csv").exists()
    assert (tmp_path/"trajectory.png").exists()
    assert (tmp_path/"flight_profile.png").exists()

def test_experiment_sweep(tmp_path):
    c=load_config("examples/mission.yaml")
    result=noise_sweep(c,[0,1],tmp_path)
    assert len(result)==2 and (tmp_path/"noise_sweep.csv").exists()
