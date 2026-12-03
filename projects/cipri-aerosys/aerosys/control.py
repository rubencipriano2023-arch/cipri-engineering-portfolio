"""Cascaded PID controller for simulation experiments; not an operational autopilot."""
from dataclasses import dataclass
import math
import numpy as np
from .guidance import waypoint_reference, angle_error

@dataclass
class PID:
    kp: float; ki: float; kd: float; lo: float; hi: float
    integral_limit: float = 10.0
    integral: float = 0.0
    previous: float | None = None
    def update(self,error,dt):
        derivative=0 if self.previous is None else (error-self.previous)/dt
        candidate=float(np.clip(self.integral+error*dt,-self.integral_limit,self.integral_limit))
        raw=self.kp*error+self.ki*candidate+self.kd*derivative
        out=float(np.clip(raw,self.lo,self.hi))
        if out==raw or (out>=self.hi and error<0) or (out<=self.lo and error>0):
            self.integral=candidate
        self.previous=error
        return out

class Autopilot:
    def __init__(self,a,s,points):
        self.s=s; self.points=points; self.index=0
        b=math.radians(a.max_bank_deg); pitch=math.radians(a.max_pitch_deg)
        surface=math.radians(a.max_surface_deg)
        self.heading=PID(1.35,0.005,0.18,-b,b,2)
        self.altitude=PID(0.018,0.00015,0.025,-pitch,pitch,100)
        self.speed=PID(0.06,0.005,0,-0.45,0.50,10)
        self.roll=PID(2.2,0.02,0.35,-surface,surface,0.5)
        self.pitch=PID(-0.9,-0.01,-0.08,-surface,surface,0.5)
    def command(self,st,dt):
        roll,pitch,yaw=st.euler
        href,self.index,done=waypoint_reference(st.pn,st.pe,self.points,self.index,self.s.waypoint_radius_m)
        bank=self.heading.update(angle_error(href,yaw),dt)
        pitchref=self.altitude.update(self.s.target_altitude_m-st.altitude,dt)
        da=self.roll.update(bank-roll,dt)
        de=self.pitch.update(pitchref-pitch,dt)
        dr=float(np.clip(-0.15*st.v/max(st.speed,1),-math.radians(8),math.radians(8)))
        throttle=float(np.clip(0.50+self.speed.update(self.s.target_speed_mps-st.speed,dt),0.05,1.0))
        from .dynamics import Command
        return Command(da,de,dr,throttle),done,self.index
