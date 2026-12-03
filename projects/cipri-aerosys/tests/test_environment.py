import numpy as np
from aerosys.dynamics import air_density, initial_state, derivative, Command
from aerosys.config import Simulation, Aircraft

def test_isa_density_decreases_with_altitude():
    assert air_density(1000) < air_density(0)
    assert air_density(0) > 1.0

def test_wind_changes_ground_velocity_not_air_relative_velocity():
    a=Aircraft()
    st=initial_state(Simulation())
    cmd=Command(0,0,0,0.5)
    calm=derivative(st,cmd,a,(0,0,0))
    wind=derivative(st,cmd,a,(0,5,0))
    assert np.isclose(wind[3:6],calm[3:6]).all()
    assert not np.isclose(wind[1],calm[1])

def test_density_is_finite_at_altitude():
    assert np.isfinite(air_density(5000))
