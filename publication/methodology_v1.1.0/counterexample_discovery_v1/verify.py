"""Independent finite audit of candidate errors, data separation and trajectories."""
import json,math
from pathlib import Path
R=Path(__file__).resolve().parent;x=json.loads((R/'run_CEG-001/results.json').read_text(encoding='utf-8'))
def digs(b,n):
    a=[]
    while n:a.append(n%b);n//=b
    return a
def target(b,n):
    t=1
    while t<n:t*=b
    return t==n
def evaluate(c,ds):
    name,k,v=c
    if name=='residue':return sum(ds)%k==v
    if name=='sum':return sum(ds)==v
    if name=='ones':return sum(i==1 for i in ds)==v
    if name=='nonzero':return sum(i!=0 for i in ds)==v
    raise ValueError(name)
sets={k:{tuple(z) for z in x[k]} for k in ('discovery','exhaustive','structured_random','holdout')}
assert all(not sets[a]&sets[b] for i,a in enumerate(sets) for b in list(sets)[i+1:])
checks=0
for r in x['registry']:
    for domain,key in [('discovery','discovery_errors'),('exhaustive','counterexample_exhaustive_errors'),('structured_random','structured_random_errors')]:
        failures=[(b,n) for b,n in x[domain] if evaluate(r['ast'],digs(b,n))!=target(b,n)];assert len(failures)==r[key];checks+=len(x[domain])
        if domain=='exhaustive':assert (list(failures[0]) if failures else None)==r['first_exhaustive_counterexample']
for key in ('baseline','cegis'):
    q=x[key];bad=[(b,n) for b,n in x['holdout'] if evaluate(q['ast'],digs(b,n))!=target(b,n)];assert len(bad)==q['errors'];checks+=len(x['holdout'])
def verify_trace(o):
    seq=o['trajectory'];assert len(seq)==o['steps']+1
    for a,b in zip(seq,seq[1:]):assert b==(a//2 if a%2==0 else a+bin(a).count('1'))
    assert (o['outcome']=='A1' and seq[-1] in (1,2)) or (o['outcome']=='A2' and seq[-1] in (5,7,10)) or (o['outcome']=='unknown' and o['steps']==300)
    return len(seq)-1
steps=sum(verify_trace(v['left'])+verify_trace(v['right']) for v in x['torchigin_symmetry'])+sum(verify_trace(v['result']) for v in x['torchigin_prefix']);assert steps==x['torchigin_transition_count']
print(json.dumps({'status':'passed','candidate_object_checks':checks,'registry_candidates':len(x['registry']),'trajectory_transitions_checked':steps,'pairwise_disjoint_sets':True,'limitations':'No formal proof checker or independent verification of every complexity/timing value.'},indent=2))
