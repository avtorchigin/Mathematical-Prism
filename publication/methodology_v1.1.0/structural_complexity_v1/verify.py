"""Independent Python interpreter and exact target audit of every recorded fit."""
import json,math
from pathlib import Path
R=Path(__file__).resolve().parent;x=json.loads((R/'run_SC-001/results.json').read_text(encoding='utf-8'))
def digits(n,b):
    out=[]
    while n:out.insert(0,n%b);n//=b
    return out
def ev(t,n,d):
    op,*a=t
    if op=='n':return n
    if op=='const':return tuple(a[0]) if isinstance(a[0],list) else a[0]
    if op=='digit':return d[-1-a[0]] if a[0]<len(d) else 0
    if op=='count':return sum(v==a[0] for v in d)
    if op=='sum':return sum(d)
    if op=='prefix':return tuple(d[:a[0]])
    if op=='suffix':return tuple(d[-a[0]:])
    v=[ev(z,n,d) for z in a]
    if op=='add':return v[0]+v[1]
    if op=='sub':return v[0]-v[1]
    if op=='mul':return v[0]*v[1]
    if op=='mod':return v[0]%v[1]
    if op=='eq':return v[0]==v[1]
    if op=='lt':return v[0]<v[1]
    if op=='le':return v[0]<=v[1]
    if op=='gt':return v[0]>v[1]
    if op=='ge':return v[0]>=v[1]
    if op=='and':return all(v)
    if op=='or':return any(v)
    if op=='not':return not v[0]
    raise ValueError(op)
def truth(n,key):
    if key=='EXB-003':return n%3==0
    b=2 if key=='EXB-001' else 3
    return n in {b**k for k in range(n.bit_length()+1)}
checked=0;fits=0
for r in x['candidates']:
    for key,test in r['tests'].items():
        bad=sum(ev(r['ast'],n,digits(n,r['base']))!=truth(n,key) for n in range(1,97));assert bad==test['training_mismatches'];checked+=96
        if bad==0:
            fits+=1
            for name,nums in [('holdout',range(97,257)),('adversarial',x['adversarial_numbers'])]:
                failures=[n for n in nums if ev(r['ast'],n,digits(n,r['base']))!=truth(n,key)];assert len(failures)==test[name+'_mismatches'];assert (failures[0] if failures else None)==test['first_'+name+'_counterexample'];checked+=len(nums)
assert len(x['candidates'])==552 and x['interpreter_calls']<=1000000
print(json.dumps({'status':'passed','candidate_target_object_checks':checked,'training_fits_checked':fits,'all_552_candidates_and_all_recorded_counterexamples_checked':True,'universal_proofs':'not machine-checked; verified separately as mathematical arguments'},indent=2))
