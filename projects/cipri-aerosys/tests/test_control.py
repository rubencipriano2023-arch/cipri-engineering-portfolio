import math
from aerosys.control import PID
from aerosys.guidance import waypoint_reference,angle_error

def test_waypoint_bearing_and_index():
    h,i,done=waypoint_reference(0,0,((0,0),(100,0)),0,10)
    assert abs(h)<1e-9 and i==1 and not done

def test_angle_wrap_shortest_path():
    assert abs(math.degrees(angle_error(math.radians(-179),math.radians(179)))-2)<1e-6

def test_pid_saturation():
    p=PID(10,0,0,-1,1)
    assert p.update(10,.1)==1
