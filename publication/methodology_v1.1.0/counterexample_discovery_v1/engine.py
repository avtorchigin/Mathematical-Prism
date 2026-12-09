"""Frozen finite CEGIS-style search; no dynamic source evaluation."""
import hashlib,json,os,platform,random,sys,time
from pathlib import Path
R=Path(__file__).resolve().parent;OUT=Path(os.environ['MP_OUTPUT']);LIMIT=5000000
def save(name,obj):
    raw=(json.dumps(obj,indent=2,allow_nan=False)+'\n').encode()
    if len(raw)>128*1024**2:raise ValueError('serialization cap')
    (OUT/name).write_bytes(raw)
def canonical(b,n):
    ds=[]
    while n:ds.append(n%b);n//=b
    return tuple(reversed(ds))
def ground(b,n):
    while n>1 and n%b==0:n//=b
    return n==1
def candidate(c,ds):
    kind,k,v=c
    if kind=='residue':return sum(ds)%k==v
    if kind=='sum':return sum(ds)==v
    if kind=='ones':return ds.count(1)==v
    if kind=='nonzero':return sum(x!=0 for x in ds)==v
    raise ValueError(kind)
def ident(c):return 'CEG15-'+hashlib.sha256(json.dumps(c,separators=(',',':')).encode()).hexdigest()
def T(n):return n//2 if n%2==0 else n+n.bit_count()
def trace(n):
    seq=[n]
    for i in range(301):
        if n in (1,2):return {'outcome':'A1','steps':i,'trajectory':seq}
        if n in (5,7,10):return {'outcome':'A2','steps':i,'trajectory':seq}
        if i==300:break
        n=T(n);seq.append(n)
    return {'outcome':'unknown','steps':300,'trajectory':seq}
def main():
    start=time.monotonic();rng=random.Random(15015);D=[(b,n) for n in range(1,13) for b in range(2,6)];E=sorted(set([(b,n) for n in range(13,513) for b in range(2,9)]+[(b,n) for n in range(1,13) for b in range(6,9)]),key=lambda p:(p[1],p[0]));S={(b,b**k+d) for b in range(2,9) for k in range(1,16) for d in (-1,0,1) if b**k+d>512};S|={(b,2**80+d) for b in range(2,9) for d in (-1,0,1)};S|={(rng.randint(2,8),rng.randrange(10**6,10**12+1)) for _ in range(1000)};S=sorted(S-set(E)-set(D),key=lambda p:(p[1],p[0]));H=[(b,n) for n in range(1,1025) for b in range(9,13)];assert not (set(D)&set(E) or set(D)&set(S) or set(D)&set(H) or set(E)&set(H) or set(S)&set(H) or set(E)&set(S))
    cases=D+E+S;t=time.perf_counter_ns();encoded=[canonical(b,n) for b,n in cases];encode_ns=time.perf_counter_ns()-t;truth=[ground(*p) for p in cases];counts=[];matrix=[];calls=0
    grammar=[('residue',k,v) for k in range(2,13) for v in range(4)]+[(feature,None,v) for feature in ('sum','ones','nonzero') for v in range(4)]
    for c in grammar:
        if calls+len(cases)>LIMIT:save('partial.json',{'state':'expression budget','calls':calls,'candidates':counts});return
        t=time.perf_counter_ns();mismatch=[i for i,(ds,label) in enumerate(zip(encoded,truth)) if candidate(c,ds)!=label];elapsed=time.perf_counter_ns()-t;calls+=len(cases);matrix.append(set(mismatch));di=[i for i in mismatch if i<len(D)];ei=[i-len(D) for i in mismatch if len(D)<=i<len(D)+len(E)];si=[i-len(D)-len(E) for i in mismatch if i>=len(D)+len(E)];counts.append({'id':ident(c),'ast':c,'nodes':5 if c[0]=='residue' else 3,'depth':3 if c[0]=='residue' else 2,'discovery_errors':len(di),'counterexample_exhaustive_errors':len(ei),'first_exhaustive_counterexample':E[ei[0]] if ei else None,'exhaustive_mismatch_indices':ei,'structured_random_errors':len(si),'structured_random_mismatch_indices':si,'evaluation_ns':elapsed})
    save('partial.json',{'state':'matrix_complete','calls':calls,'candidates':counts,'discovery':D,'exhaustive':E,'structured_random':S})
    eligible=[i for i,c in enumerate(counts) if c['discovery_errors']==0];baseline=eligible[0] if eligible else None;remaining=list(eligible);history=[];exposed=[];choice=None
    for iteration in range(1,21):
        if not remaining:break
        choice=remaining[0];bad=sorted(i for i in matrix[choice] if i>=len(D));first=bad[0] if bad else None
        entry={'iteration':iteration,'candidate_id':counts[choice]['id'],'ast':grammar[choice],'counterexample':cases[first] if first is not None else None,'counterexample_pool':'exhaustive' if first is not None and first<len(D)+len(E) else ('structured_random' if first is not None else None),'eligible_before':len(remaining)}
        if first is None:entry['status']='finite_pool_survivor';history.append(entry);break
        exposed.append(first);before=remaining;remaining=[j for j in before if first not in matrix[j]];entry['rejected_ids']=[counts[j]['id'] for j in before if j not in remaining];entry['status']='refuted';history.append(entry);choice=None
    def evaluate_final(i):
        nonlocal calls
        if i is None:return None
        errors=[];positive=negative=tp=tn=0;t=time.perf_counter_ns();dt=0
        for b,n in H:
            if calls>=LIMIT:raise RuntimeError('expression budget')
            q=time.perf_counter_ns();ds=canonical(b,n);dt+=time.perf_counter_ns()-q;v=candidate(grammar[i],ds);label=ground(b,n);calls+=1
            if label:positive+=1;tp+=int(v)
            else:negative+=1;tn+=int(not v)
            if v!=label:errors.append((b,n))
        return {'candidate_id':counts[i]['id'],'ast':grammar[i],'size':len(H),'errors':len(errors),'first_errors':errors[:30],'accuracy':1-len(errors)/len(H),'positives':positive,'true_positives':tp,'negatives':negative,'true_negatives':tn,'elapsed_ns':time.perf_counter_ns()-t,'encoding_ns':dt}
    base_result=evaluate_final(baseline);cegis_result=evaluate_final(choice)
    symmetry=[];prefix=[]
    for m in range(6):
        for r in range(1<<m):symmetry.append({'m':m,'suffix':r,'left':trace(103*(1<<m)+r),'right':trace(117*(1<<m)+r)})
    for p in (65,66,98,104,118):
        for m in range(5):
            for r in range(1<<m):
                z=trace(p*(1<<m)+r);expected='A2' if p in (65,66) or r>0 else 'A1';prefix.append({'p':p,'m':m,'suffix':r,'expected':expected,'result':z})
    result={'run_id':'CEG-001','discovery':D,'exhaustive':E,'structured_random':S,'holdout':H,'dataset_hashes':{k:hashlib.sha256(json.dumps(v,separators=(',',':')).encode()).hexdigest() for k,v in [('D',D),('E',E),('S',S),('H',H)]},'registry':counts,'history':history,'baseline':base_result,'cegis':cegis_result,'exposed_counterexamples':[cases[i] for i in exposed],'matrix_expression_evaluations':len(grammar)*len(cases),'expression_evaluations':calls,'encoding_ns':encode_ns,'worker_seconds':time.monotonic()-start,'torchigin_symmetry':symmetry,'torchigin_prefix':prefix,'torchigin_transition_count':sum(x['left']['steps']+x['right']['steps'] for x in symmetry)+sum(x['result']['steps'] for x in prefix),'seed':15015,'python':sys.version,'platform':platform.platform(),'formal_status':'no formal verifier'};save('results.json',result)
if __name__=='__main__':main()
