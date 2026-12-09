"""Frozen bounded original-map/odd-return diagnostic."""
import json,os,platform,sys,time
from pathlib import Path
R=Path(__file__).resolve().parent;OUT=Path(os.environ['MP_OUTPUT']);counts={'rank_evaluations':0,'U_calls':0,'induced_T_transitions':0,'direct_T_transitions':0}
def save(name,obj):
    raw=(json.dumps(obj,indent=2,allow_nan=False)+'\n').encode()
    if len(raw)>64*1024**2:raise ValueError('serialization cap')
    (OUT/name).write_bytes(raw)
def v2(n):return (n&-n).bit_length()-1
def odd(n):return n>>v2(n)
def U(n):
    if n<1 or n%2==0:raise ValueError('positive odd state required')
    q=n+n.bit_count();v=v2(q)
    if counts['induced_T_transitions']+counts['direct_T_transitions']+1+v>10000000:raise RuntimeError('transition cap')
    counts['U_calls']+=1;counts['induced_T_transitions']+=1+v
    return q>>v
def T(n):
    if counts['induced_T_transitions']+counts['direct_T_transitions']+1>10000000:raise RuntimeError('transition cap')
    counts['direct_T_transitions']+=1;return n//2 if n%2==0 else n+n.bit_count()
def runs(n):
    s=bin(n)[2:];return 1+sum(a!=b for a,b in zip(s,s[1:]))
def rank(name,n):
    counts['rank_evaluations']+=1
    if counts['rank_evaluations']>5000000:raise RuntimeError('rank cap')
    length=n.bit_length();weight=n.bit_count();rr=runs(n)
    return {'magnitude':n,'bit_length':length,'popcount':weight,'run_count':rr,'length_weight':(length,weight),'weight_length':(weight,length),'runs_length':(rr,length),'residue_magnitude':(n%8,n),'valuation_magnitude':(v2(n+weight),n)}[name]
def main():
    start=time.monotonic();names=['magnitude','bit_length','popcount','run_count','length_weight','weight_length','runs_length','residue_magnitude','valuation_magnitude'];horizons=(1,2,4,8);ranking={(s,h):{'id':f'T16-R{j+1:02}-H{h}','rank':s,'horizon':h,'trials':0,'cycle_reached':0,'descent':0,'failures':0,'first_failure':None} for j,s in enumerate(names) for h in horizons};identity={'tested':0,'violations':[]};cycle={1,5,7}
    for n in range(1,8192,2):
        first=U(n);identity['tested']+=1
        if (n==1 and first!=1) or (n>1 and ((n.bit_count()%2==1 and first>=n) or (n.bit_count()%2==0 and first<=n))):identity['violations'].append({'n':n,'U':first})
        if n in cycle:continue
        trajectory=[n,first]
        while len(trajectory)<=8 and trajectory[-1] not in cycle:trajectory.append(U(trajectory[-1]))
        for name in names:
            for h in horizons:
                z=ranking[name,h];z['trials']+=1
                if len(trajectory)<=h and trajectory[-1] in cycle:z['cycle_reached']+=1;continue
                if trajectory[h] in cycle:z['cycle_reached']+=1;continue
                old=rank(name,n);new=rank(name,trajectory[h])
                if new<old:z['descent']+=1
                else:
                    z['failures']+=1
                    if z['first_failure'] is None:z['first_failure']={'n':n,'trajectory':trajectory[:h+1],'initial_rank':old,'final_rank':new}
        if n%1024==511:save('partial.json',{'last_odd_n':n,'counts':counts,'ranking':list(ranking.values()),'identity':identity})
    family=[]
    for k in range(3,25):
        n=2**k+1;one=U(n);two=U(one);family.append({'k':k,'n':n,'U':one,'U2':two,'matches_formula':one==2**k+3 and two==2**(k-1)+3 and two<n})
    boundary=[];boundary_tests=0
    for m in range(1,13):
        for r in range(1,2**m,2):
            boundary_tests+=1
            if r+5+r.bit_count()==2**m:
                a=103*2**m+r;b=117*2**m+r;ta=T(a);tb=T(b);ua=U(a);ub=U(b);u13=U(ua);u59=U(ub)
                boundary.append({'m':m,'r':r,'left':a,'right':b,'T_left':ta,'T_right':tb,'U_left':ua,'U_right':ub,'U2_left':u13,'U2_right':u59,'identity_holds':ta==104*2**m and tb==118*2**m and ua==13 and ub==59 and u13==1 and u59==1})
    save('results.json',{'run_id':'TOR-016-001','ranking':list(ranking.values()),'identity_T16_I02':identity,'family_T16_I03':family,'boundary_tested':boundary_tests,'boundary_T16_I04':boundary,'counts':counts,'worker_seconds':time.monotonic()-start,'python':sys.version,'platform':platform.platform(),'formal_status':'not machine checked'})
if __name__=='__main__':main()
