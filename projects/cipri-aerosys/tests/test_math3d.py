import numpy as np
from aerosys.math3d import from_euler,to_euler,to_dcm,normalize

def test_quaternion_unit():
    assert np.isclose(np.linalg.norm(normalize([2,0,0,0])),1)

def test_euler_roundtrip():
    angles=(0.2,-0.1,1.1)
    assert np.allclose(to_euler(from_euler(*angles)),angles,atol=1e-9)

def test_rotation_matrix_orthogonal():
    c=to_dcm(from_euler(.3,.2,-.4))
    assert np.allclose(c@c.T,np.eye(3),atol=1e-9)
