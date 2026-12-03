"""Seeded virtual sensor measurements."""
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class Measurement:
    north: float; east: float; altitude: float; speed: float; heading: float

class Sensors:
    def __init__(self,s):
        self.rng=np.random.default_rng(s.random_seed)
        self.gps=s.gps_sigma_m; self.alt=s.altitude_sigma_m
        self.speed=s.airspeed_sigma_mps; self.heading=np.deg2rad(s.heading_sigma_deg)
    def read(self,st):
        n=self.rng.normal
        return Measurement(st.pn+n(0,self.gps),st.pe+n(0,self.gps),
            st.altitude+n(0,self.alt),st.speed+n(0,self.speed),
            st.euler[2]+n(0,self.heading))
