"""Quaternion utilities. Quaternion convention: [w, x, y, z], body to NED."""
import math
import numpy as np

def normalize(q):
    q = np.asarray(q, dtype=float)
    n = np.linalg.norm(q)
    if n < 1e-12:
        raise ValueError("Invalid zero quaternion")
    return q/n

def multiply(a, b):
    aw, ax, ay, az = a
    bw, bx, by, bz = b
    return np.array([aw*bw-ax*bx-ay*by-az*bz,
                     aw*bx+ax*bw+ay*bz-az*by,
                     aw*by-ax*bz+ay*bw+az*bx,
                     aw*bz+ax*by-ay*bx+az*bw])

def to_dcm(q):
    w, x, y, z = normalize(q)
    return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
                     [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
                     [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])

def from_euler(roll, pitch, yaw):
    cr, sr = math.cos(roll/2), math.sin(roll/2)
    cp, sp = math.cos(pitch/2), math.sin(pitch/2)
    cy, sy = math.cos(yaw/2), math.sin(yaw/2)
    return normalize(np.array([cr*cp*cy+sr*sp*sy, sr*cp*cy-cr*sp*sy,
                               cr*sp*cy+sr*cp*sy, cr*cp*sy-sr*sp*cy]))

def to_euler(q):
    w, x, y, z = normalize(q)
    roll = math.atan2(2*(w*x+y*z), 1-2*(x*x+y*y))
    s = 2*(w*y-z*x)
    pitch = math.copysign(math.pi/2, s) if abs(s) >= 1 else math.asin(s)
    yaw = math.atan2(2*(w*z+x*y), 1-2*(y*y+z*z))
    return roll, pitch, yaw

def wrap(a):
    return (a+math.pi) % (2*math.pi)-math.pi
