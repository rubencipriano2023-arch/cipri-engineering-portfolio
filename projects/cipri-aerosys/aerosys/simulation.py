"""Mission execution, metrics and plotting."""
from pathlib import Path
import csv,json,math,copy
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .dynamics import initial_state,rk4
from .math3d import from_euler
from .control import Autopilot
from .sensors import Sensors

def run(config):
    a,s,m=config.aircraft,config.simulation,config.mission
    st=initial_state(s); ap=Autopilot(a,s,m.waypoints_ne_m); sensors=Sensors(s)
    rows=[]; steps=math.ceil(s.duration_s/s.dt_s); complete=False
    for k in range(steps+1):
        t=min(k*s.dt_s,s.duration_s); z=sensors.read(st)
        # GPS position and air-data measurements feed the outer guidance loops.
        control_state=copy.copy(st)
        control_state.pn=z.north
        control_state.pe=z.east
        control_state.pd=-z.altitude
        roll_true,pitch_true,_=st.euler
        control_state.quat=from_euler(roll_true,pitch_true,z.heading)
        control_state.u=control_state.u+(z.speed-control_state.speed)*0.02
        cmd,done,idx=ap.command(control_state,s.dt_s)
        roll,pitch,yaw=st.euler
        rows.append({
            "time_s":t,"north_m":st.pn,"east_m":st.pe,"altitude_m":st.altitude,
            "u_mps":st.u,"v_mps":st.v,"w_mps":st.w,"airspeed_mps":st.speed,
            "roll_deg":math.degrees(roll),"pitch_deg":math.degrees(pitch),
            "heading_deg":math.degrees(yaw),"p_radps":st.p,"q_radps":st.q,"r_radps":st.r,
            "gps_north_m":z.north,"gps_east_m":z.east,
            "measured_altitude_m":z.altitude,"measured_airspeed_mps":z.speed,
            "aileron_command_deg":math.degrees(cmd.aileron),
            "elevator_command_deg":math.degrees(cmd.elevator),
            "rudder_command_deg":math.degrees(cmd.rudder),
            "throttle_command":cmd.throttle,"waypoint_index":idx,
            "mission_complete":bool(done)})
        complete=complete or done
        if k<steps and not done: st=rk4(st,cmd,a,s.dt_s)
        elif done: break
    return rows

def metrics(rows,points):
    n=np.array([r["north_m"] for r in rows]); e=np.array([r["east_m"] for r in rows])
    h=np.array([r["altitude_m"] for r in rows]); v=np.array([r["airspeed_mps"] for r in rows])
    target=np.array(points[-1]); err=float(np.linalg.norm([n[-1]-target[0],e[-1]-target[1]]))
    return {"sample_count":len(rows),"simulated_time_s":float(rows[-1]["time_s"]),
        "mission_complete":bool(rows[-1]["mission_complete"]),
        "final_waypoint_error_m":err,
        "ground_track_length_m":float(np.sum(np.hypot(np.diff(n),np.diff(e)))),
        "altitude_mean_m":float(h.mean()),"altitude_min_m":float(h.min()),
        "altitude_max_m":float(h.max()),"airspeed_mean_mps":float(v.mean()),
        "airspeed_min_mps":float(v.min()),"airspeed_max_mps":float(v.max()),
        "max_abs_roll_deg":float(np.max(np.abs([r["roll_deg"] for r in rows]))),
        "max_abs_pitch_deg":float(np.max(np.abs([r["pitch_deg"] for r in rows])))}

def export(rows,outdir,points):
    out=Path(outdir); out.mkdir(parents=True,exist_ok=True)
    with (out/"telemetry.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    n=np.array([r["north_m"] for r in rows]); e=np.array([r["east_m"] for r in rows])
    h=np.array([r["altitude_m"] for r in rows]); v=np.array([r["airspeed_mps"] for r in rows])
    t=np.array([r["time_s"] for r in rows]); wp=np.array(points)
    fig,ax=plt.subplots(figsize=(8,7)); ax.plot(e,n,label="Ground track")
    ax.plot(wp[:,1],wp[:,0],"--o",label="Waypoints"); ax.scatter(e[0],n[0],marker="s",label="Start")
    ax.scatter(e[-1],n[-1],marker="x",label="End"); ax.set(xlabel="East (m)",ylabel="North (m)",title="AEROSYS — Ground Track")
    ax.axis("equal"); ax.grid(True); ax.legend(); fig.tight_layout(); fig.savefig(out/"trajectory.png",dpi=160); plt.close(fig)
    fig,axs=plt.subplots(3,1,figsize=(10,8),sharex=True)
    axs[0].plot(t,h); axs[0].set_ylabel("Altitude (m)")
    axs[1].plot(t,v); axs[1].set_ylabel("Airspeed (m/s)")
    axs[2].plot(t,[r["roll_deg"] for r in rows],label="Roll")
    axs[2].plot(t,[r["pitch_deg"] for r in rows],label="Pitch")
    axs[2].set_ylabel("Attitude (deg)"); axs[2].set_xlabel("Time (s)"); axs[2].legend()
    for ax in axs: ax.grid(True)
    fig.tight_layout(); fig.savefig(out/"flight_profile.png",dpi=160); plt.close(fig)
    result=metrics(rows,points); (out/"summary.json").write_text(json.dumps(result,indent=2))
    return result
