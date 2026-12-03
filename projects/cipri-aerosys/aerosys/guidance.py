"""Waypoint line-of-sight guidance."""
import math
from .math3d import wrap

def waypoint_reference(north,east,points,index,radius):
    idx=index
    while idx < len(points)-1 and math.hypot(points[idx][0]-north,points[idx][1]-east)<radius:
        idx+=1
    dn=points[idx][0]-north; de=points[idx][1]-east
    done=idx==len(points)-1 and math.hypot(dn,de)<radius
    return math.atan2(de,dn),idx,done

def angle_error(ref,actual): return wrap(ref-actual)
