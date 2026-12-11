"""Independent scalar reconstruction; no torch, runner or controller imports."""
import hashlib
import json
import math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'results/census.json';data=json.loads(p.read_text())
assert len(data['rows'])==120
counts={'source':0,'time_scaled':0};steps=0
for row in data['rows']:
    hz=row['hz'];initial=row['initial'];profile=row['profile']
    for arm in counts:
        previous=initial;slopes=[];error=distance=0
        trace=row['arms'][arm]['trace'];assert len(trace)==8*hz
        for i,point in enumerate(trace):
            t=i/hz
            if profile=='stop':target=0
            elif profile=='cruise':target=1.5
            elif profile=='step_up':target=0 if t<4 else 1.5
            elif profile=='step_down':target=1.5 if t<4 else 0
            elif profile=='alternating':target=1.5*(int(t)%2)
            elif profile=='ramp':target=1.5*t/8
            else:raise AssertionError(profile)
            up,down=(0.4,0.5) if arm=='source' else (2/hz,2.5/hz)
            command=max(0,min(1.5,min(previous+up,max(previous-down,target))))
            assert math.isclose(command,point['command'],abs_tol=1e-12)
            assert point['target']==target and point['time']==t
            slopes.append((command-previous)*hz);previous=command
            error+=abs(target-command)/hz;distance+=command/hz;steps+=1
        m=row['arms'][arm]
        assert math.isclose(m['tracking_error_integral'],error,abs_tol=1e-10)
        assert math.isclose(m['command_distance_proxy'],distance,abs_tol=1e-10)
        assert math.isclose(m['positive_slew'],max([0]+slopes),abs_tol=1e-10)
        assert math.isclose(m['negative_slew'],min([0]+slopes),abs_tol=1e-10)
        violations=sum(s>2+1e-9 or s< -2.5-1e-9 for s in slopes)
        assert violations==m['violating_steps'];counts[arm]+=bool(violations)
for arm in counts:assert counts[arm]==data['summary'][arm]['conditions_with_bound_violations']
proof={'state':'pass','conditions':120,'command_steps_reconstructed':steps,'census_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'counts':counts,'scope':'Scalar reconstruction of authored command inputs and finite-difference metrics, not physical acceleration or robot safety.'}
(ROOT/'results/validation.json').write_text(json.dumps(proof,indent=2)+'\n')
print(json.dumps(proof,indent=2))
