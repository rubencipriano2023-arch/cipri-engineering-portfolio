"""Research-grade 6-DOF rigid-body model with simple atmosphere and wind.

Frames: body FRD and local NED. Quaternion [w,x,y,z] rotates body to NED.
Aerodynamic coefficients remain illustrative and require identification.
"""
from dataclasses import dataclass
import math
import numpy as np
from .math3d import from_euler, to_dcm, to_euler, normalize

G = 9.80665
RHO0 = 1.225
T0 = 288.15
LAPSE = 0.0065
R_AIR = 287.05287

@dataclass
class State:
    pn: float; pe: float; pd: float
    u: float; v: float; w: float
    p: float; q: float; r: float
    quat: np.ndarray
    da: float = 0.0; de: float = 0.0; dr: float = 0.0; throttle: float = 0.5
    @property
    def altitude(self): return -self.pd
    @property
    def speed(self): return float(np.linalg.norm([self.u, self.v, self.w]))
    @property
    def euler(self): return to_euler(self.quat)

@dataclass(frozen=True)
class Command:
    aileron: float; elevator: float; rudder: float; throttle: float

def air_density(altitude_m, temperature_offset_k=0.0):
    """ISA troposphere approximation, clamped to its intended altitude range."""
    h = float(np.clip(altitude_m, -500.0, 11000.0))
    temp = T0 - LAPSE*h + temperature_offset_k
    if temp <= 0:
        raise ValueError("Atmospheric temperature must be positive")
    pressure = 101325.0 * (temp / (T0 + temperature_offset_k)) ** (G/(R_AIR*LAPSE))
    return pressure / (R_AIR*temp)

def initial_state(s):
    return State(s.initial_north_m, s.initial_east_m, -s.initial_altitude_m,
                 s.initial_speed_mps, 0, 0, 0, 0, 0,
                 from_euler(math.radians(s.initial_roll_deg),
                            math.radians(s.initial_pitch_deg),
                            math.radians(s.initial_heading_deg)))

def loads(st, cmd, a, rho=RHO0):
    u,v,w = st.u,st.v,st.w
    speed=max(st.speed,0.1)
    alpha=math.atan2(w,max(abs(u),0.1))
    beta=math.asin(float(np.clip(v/speed,-0.99,0.99)))
    qbar=0.5*rho*speed**2
    phat=st.p*a.span_m/(2*speed); qhat=st.q*a.chord_m/(2*speed); rhat=st.r*a.span_m/(2*speed)
    # Smooth post-stall lift loss avoids unbounded linear lift extrapolation.
    alpha_deg=abs(math.degrees(alpha))
    cl_linear=a.cl0+a.cl_alpha*alpha
    stall_factor=1.0 if alpha_deg <= 14.0 else max(0.25, 1.0-0.045*(alpha_deg-14.0))
    cl=float(np.clip(cl_linear*stall_factor,-0.6,1.6))
    cd=a.cd0+a.induced_drag_k*cl*cl
    if alpha_deg > 14.0:
        cd += 0.012*(alpha_deg-14.0)**2
    lift=qbar*a.wing_area_m2*cl
    drag=qbar*a.wing_area_m2*cd
    side=qbar*a.wing_area_m2*a.cy_beta*beta
    fx=-drag*math.cos(alpha)+lift*math.sin(alpha)+cmd.throttle*a.max_thrust_n
    fy=side
    fz=-drag*math.sin(alpha)-lift*math.cos(alpha)
    coeff=np.array([
        a.cl_beta*beta+a.cl_p*phat+a.cl_da*st.da,
        a.cm0+a.cm_alpha*alpha+a.cm_q*qhat+a.cm_de*st.de,
        a.cn_beta*beta+a.cn_r*rhat+a.cn_da*st.da+a.cn_dr*st.dr
    ])
    moments=qbar*a.wing_area_m2*np.array([a.span_m, a.chord_m, a.span_m])*coeff
    return np.array([fx,fy,fz]), moments

def pack(s):
    return np.array([s.pn,s.pe,s.pd,s.u,s.v,s.w,s.p,s.q,s.r,*s.quat,
                     s.da,s.de,s.dr,s.throttle],dtype=float)

def unpack(x):
    return State(*map(float,x[:9]),normalize(x[9:13]),*map(float,x[13:17]))

def derivative(st, cmd, a, wind_ned=(0.0,0.0,0.0), temperature_offset_k=0.0):
    c=to_dcm(st.quat)
    vel_air=np.array([st.u,st.v,st.w]); omega=np.array([st.p,st.q,st.r])
    wind_body=c.T@np.asarray(wind_ned,dtype=float)
    rho=air_density(st.altitude,temperature_offset_k)
    force,moment=loads(st,cmd,a,rho)
    gravity_body=c.T@np.array([0.,0.,G])
    accel=force/a.mass_kg+gravity_body-np.cross(omega,vel_air)
    inertia=np.array([[a.ixx,0,-a.ixz],[0,a.iyy,0],[-a.ixz,0,a.izz]])
    angacc=np.linalg.solve(inertia,moment-np.cross(omega,inertia@omega))
    qw,qx,qy,qz=normalize(st.quat); p,q,r=omega
    qdot=0.5*np.array([-qx*p-qy*q-qz*r, qw*p+qy*r-qz*q,
                       qw*q+qz*p-qx*r, qw*r+qx*q-qy*p])
    posdot=c@(vel_air+wind_body)
    tau=max(a.actuator_tau_s,1e-3)
    actuators=np.array([(cmd.aileron-st.da)/tau,(cmd.elevator-st.de)/tau,
                        (cmd.rudder-st.dr)/tau,(cmd.throttle-st.throttle)/tau])
    return np.r_[posdot,accel,angacc,qdot,actuators]

def rk4(st,cmd,a,dt,wind_ned=(0.0,0.0,0.0),temperature_offset_k=0.0):
    x=pack(st)
    f=lambda z: derivative(unpack(z),cmd,a,wind_ned,temperature_offset_k)
    k1=f(x); k2=f(x+dt*k1/2); k3=f(x+dt*k2/2); k4=f(x+dt*k3)
    xn=x+dt*(k1+2*k2+2*k3+k4)/6
    xn[9:13]=normalize(xn[9:13])
    lim=math.radians(a.max_surface_deg)
    xn[13:16]=np.clip(xn[13:16],-lim,lim); xn[16]=np.clip(xn[16],0,1)
    return unpack(xn)
