import numpy as np
from aerosys.config import Aircraft
from aerosys.dynamics import State,Command,initial_state,derivative,rk4
from aerosys.config import Simulation

def test_derivative_finite_and_correct_shape():
    a=Aircraft(); s=Simulation(); st=initial_state(s)
    d=derivative(st,Command(0,0,0,.5),a)
    assert d.shape==(17,) and np.all(np.isfinite(d))

def test_rk4_normalizes_quaternion():
    a=Aircraft(); st=initial_state(Simulation())
    nxt=rk4(st,Command(.01,-.01,0,.6),a,.01)
    assert np.isclose(np.linalg.norm(nxt.quat),1,atol=1e-10)

def test_forward_motion():
    a=Aircraft(); st=initial_state(Simulation())
    nxt=rk4(st,Command(0,0,0,.5),a,.01)
    assert nxt.pn>st.pn
