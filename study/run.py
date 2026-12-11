"""Execute the released controller on the registered authored command census."""
import hashlib
import itertools
import json
import platform
from pathlib import Path
import torch
from vendor.pd_controller import PDController

ROOT=Path(__file__).resolve().parents[1]
PROFILES=('stop','cruise','step_up','step_down','alternating','ramp')

def desired(profile,t):
    if profile=='stop':return 0.0
    if profile=='cruise':return 1.5
    if profile=='step_up':return 0.0 if t<4 else 1.5
    if profile=='step_down':return 1.5 if t<4 else 0.0
    if profile=='alternating':return 1.5 if int(t)%2 else 0.0
    if profile=='ramp':return 1.5*t/8
    raise ValueError(profile)

def metrics(trace,initial,hz):
    previous=initial;slopes=[]
    for point in trace:
        slopes.append((point['command']-previous)*hz)
        previous=point['command']
    return {'positive_slew':max([0]+slopes),'negative_slew':min([0]+slopes),'violating_steps':sum(s>2+1e-9 or s< -2.5-1e-9 for s in slopes),'tracking_error_integral':sum(abs(p['target']-p['command'])/hz for p in trace),'command_distance_proxy':sum(p['command']/hz for p in trace)}

def main():
    target=ROOT/'results/census.json'
    if target.exists():raise SystemExit('First outcomes already exist; preserve them.')
    rows=[]
    for hz,initial,profile in itertools.product((1,4,5,20),(0,0.4,0.8,1.2,1.5),PROFILES):
        source=PDController(speed_waypoint_index=0,heading_waypoint_index=0)
        waypoint=lambda value:torch.tensor([[[value,0.0]]],dtype=torch.float64)
        source(waypoint(initial),dt=1.0)
        previous=initial;traces={'source':[],'time_scaled':[]}
        for tick in range(8*hz):
            t=tick/hz;value=desired(profile,t)
            original=float(source(waypoint(value),dt=1.0)[0][0])
            candidate=min(previous+2/hz,max(previous-2.5/hz,value))
            candidate=min(1.5,max(0,candidate));previous=candidate
            for arm,command in (('source',original),('time_scaled',candidate)):
                traces[arm].append({'time':t,'target':value,'command':command})
        rows.append({'id':f'{hz}-{initial}-{profile}','hz':hz,'initial':initial,'profile':profile,'arms':{arm:{'trace':trace,**metrics(trace,initial,hz)} for arm,trace in traces.items()}})
    output={'scope':'120 authored command-only conditions; no robot physics or visual navigation','python':platform.python_version(),'torch':torch.__version__,'source_revision':'3f5e733a18e0db58ca1214372cb14df11aa1c240','controller_sha256':hashlib.sha256((ROOT/'study/vendor/pd_controller.py').read_bytes()).hexdigest(),'rows':rows,'summary':{arm:{'conditions_with_bound_violations':sum(row['arms'][arm]['violating_steps']>0 for row in rows),'conditions':len(rows)} for arm in ('source','time_scaled')}}
    target.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output['summary'],indent=2))

if __name__=='__main__':main()
