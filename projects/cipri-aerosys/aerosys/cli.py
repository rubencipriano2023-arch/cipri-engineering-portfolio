"""AEROSYS command-line interface."""
import argparse,json
from .config import load_config
from .simulation import run,export
from .experiments import noise_sweep,monte_carlo,timestep_convergence

def main():
    parser=argparse.ArgumentParser(prog="aerosys",description="CIPRI AEROSYS research simulator")
    subs=parser.add_subparsers(dest="action",required=True)
    p=subs.add_parser("simulate"); p.add_argument("--config",required=True); p.add_argument("--out",default="outputs")
    e=subs.add_parser("experiment"); e.add_argument("--config",required=True); e.add_argument("--out",default="experiment-results")
    e.add_argument("--runs",type=int,default=30)
    c=subs.add_parser("convergence"); c.add_argument("--config",required=True); c.add_argument("--out",default="convergence-results")
    args=parser.parse_args(); cfg=load_config(args.config)
    if args.action=="simulate":
        result=export(run(cfg),args.out,cfg.mission.waypoints_ne_m)
    elif args.action=="experiment":
        result={"gps_noise_sweep":noise_sweep(cfg,[0,0.5,1,2,4],args.out),
                "monte_carlo":monte_carlo(cfg,args.runs,args.out)}
    else:
        result=timestep_convergence(cfg,[0.02,0.01,0.005],args.out)
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()
