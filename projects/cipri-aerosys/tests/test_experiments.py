from aerosys.config import load_config
from aerosys.experiments import monte_carlo, timestep_convergence

def test_monte_carlo_is_reproducible(tmp_path):
    cfg=load_config("examples/mission.yaml")
    a=monte_carlo(cfg,2,tmp_path/"a",seed=44)
    b=monte_carlo(cfg,2,tmp_path/"b",seed=44)
    assert a == b
    assert (tmp_path/"a"/"monte_carlo.csv").exists()

def test_convergence_writes_results(tmp_path):
    cfg=load_config("examples/mission.yaml")
    rows=timestep_convergence(cfg,[0.02],tmp_path)
    assert len(rows)==1
    assert (tmp_path/"timestep_convergence.csv").exists()
