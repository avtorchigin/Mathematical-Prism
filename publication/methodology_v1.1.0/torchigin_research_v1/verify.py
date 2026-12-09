"""Independent reconstruction of ranking counts and exact finite witnesses."""
import json
from pathlib import Path
R=Path(__file__).resolve().parent;x=json.loads((R/'run_TOR-016-001/results.json').read_text(encoding='utf-8'));cycles={1,5,7}
def wt(n):return bin(n).count('1')
def u(n):
    n+=wt(n)
    while n%2==0:n//=2
    return n
def rank(name,n):
    b=bin(n)[2:];l=len(b);w=wt(n);runs=1+sum(b[i]!=b[i-1] for i in range(1,len(b)));q=n+w;j=0
    while q%2==0:j+=1;q//=2
    if name=='magnitude':return n
    if name=='bit_length':return l
    if name=='popcount':return w
    if name=='run_count':return runs
    if name=='length_weight':return (l,w)
    if name=='weight_length':return (w,l)
    if name=='runs_length':return (runs,l)
    if name=='residue_magnitude':return (n%8,n)
    if name=='valuation_magnitude':return (j,n)
    raise ValueError(name)
results={(r['rank'],r['horizon']):{'trials':0,'failures':0,'cycle_reached':0,'descent':0,'first':None} for r in x['ranking']}
for n in range(1,8192,2):
    z=u(n)
    assert (z==1 if n==1 else (z<n if wt(n)%2 else z>n))
    if n in cycles:continue
    seq=[n,z]
    while len(seq)<=8 and seq[-1] not in cycles:seq.append(u(seq[-1]))
    for (name,h),v in results.items():
        v['trials']+=1
        if (len(seq)<=h and seq[-1] in cycles) or (len(seq)>h and seq[h] in cycles):v['cycle_reached']+=1
        elif rank(name,seq[h])<rank(name,n):v['descent']+=1
        else:
            v['failures']+=1
            if v['first'] is None:v['first']={'n':n,'trajectory':seq[:h+1],'initial_rank':rank(name,n),'final_rank':rank(name,seq[h])}
for r in x['ranking']:
    v=results[r['rank'],r['horizon']]
    for key in ('trials','failures','cycle_reached','descent'):assert v[key]==r[key]
    assert json.dumps(v['first'],sort_keys=True)==json.dumps(r['first_failure'],sort_keys=True)
for z in x['family_T16_I03']:
    n=2**z['k']+1;assert u(n)==2**z['k']+3 and u(u(n))==2**(z['k']-1)+3<n
found=[]
for m in range(1,13):
    for r in range(1,2**m,2):
        if r+5+wt(r)==2**m:
            a=103*2**m+r;b=117*2**m+r;assert u(a)==13 and u(b)==59 and u(13)==u(59)==1;found.append((m,r))
assert found==[(z['m'],z['r']) for z in x['boundary_T16_I04']]
print(json.dumps({'status':'passed','odd_identity_inputs':4096,'ranking_configurations':len(results),'ranking_trials':sum(v['trials'] for v in results.values()),'boundary_matches':len(found),'independent_implementation':'binary-string popcount and repeated halving','limitations':'Finite computations only; proofs are not formally machine checked.'},indent=2))
