"""Replay scalar candidates with independent integer operations after search."""
import json,time
from pathlib import Path
p=Path(__file__).resolve().parent
edge={e['id']:e for e in json.loads((p.parent/'representation_search_v2'/'REPRESENTATION_GRAPH.json').read_text(encoding='utf-8'))['edges']}
records=json.loads((p/'SEARCH_HISTORY.json').read_text(encoding='utf-8'))['records']
d=json.loads((p/'DISCOVERY.json').read_text(encoding='utf-8')); c=json.loads((p/'COUNTEREXAMPLE.json').read_text(encoding='utf-8')); f=json.loads((p/'FINAL.json').read_text(encoding='utf-8'))
def digits(n,b):
    out=[]
    while n: out.insert(0,n%b); n//=b
    return tuple(out)
def value(path,root,x):
    node=root; seen={node}; x=tuple(x) if isinstance(x,list) else x
    for ident in path:
        e=edge[ident]; assert e['source']==node and e['destination'] not in seen; op=e['operation']
        if op in ('binary','decimal') or op.startswith('base'): x=digits(x,2 if op=='binary' else 10 if op=='decimal' else int(op[4:]))
        elif op=='popcount': x=bin(x).count('1')
        elif op=='digitsum': x=sum(x)
        elif op=='bitlength': x=len(bin(x))-2
        elif op.startswith('mod'): x%=int(op[3:])
        elif op=='trajectory': x=(x,x//2 if x%2==0 else x+bin(x).count('1'))
        elif op=='difference': x=tuple(b-a for a,b in zip(x,x[1:]))
        elif op=='distinct': x=len(set(x))
        elif op=='first': x=x[0]
        elif op=='factors':
            if not 1<=x<=256: raise ValueError('factor bound')
            factors=[]; k=2
            while k<=x:
                if x%k==0: factors.append(k); x//=k
                else: k+=1
            x=tuple(factors)
        elif op=='runs':
            runs=[]; prior=None
            for bit in x:
                if bit!=prior: runs.append(1); prior=bit
                else: runs[-1]+=1
            x=tuple(runs)
        elif op in ('length','factorcount'): x=len(x)
        else: raise ValueError('unsupported independent scalar path: '+op)
        node=e['destination']; seen.add(node)
    return x
def predicate(s,x): return x==int(s[1:]) if s[0]=='=' else x<int(s[1:]) if s[0]=='<' else x>int(s[1:])
def mismatches(path,pred,part): return [x for x,y in zip(part['x'],part['y']) if predicate(pred,value(path,part['root'],x))!=y]
start=time.perf_counter_ns(); cpu=time.process_time_ns(); checked=0; transformations=0; final_checks=0; final_transformations=0; out=[]
for r in records:
    task=r['task']; calc_trans=0; calc_ce_trans=0; calc_pred=0; calc_ce=0
    for h in r['history']:
        path=h['path']; calc_trans+=len(path)*len(d[task]['x'])
        for pred,stats in h['predicates'].items():
            found=mismatches(path,pred,d[task]); assert len(found)==stats['errors']; checked+=len(d[task]['x']); transformations+=len(path)*len(d[task]['x']); calc_pred+=len(d[task]['x'])
        for q in h['counterexample_checks']:
            calc_ce_trans+=len(path)*len(c[task]['x'])
            if q['counterexample_mismatches'] is not None:
                found=mismatches(path,q['predicate'],c[task]); assert len(found)==q['counterexample_mismatches']; checked+=len(c[task]['x']); transformations+=len(path)*len(c[task]['x']); calc_ce+=len(c[task]['x'])
    assert calc_trans==r['discovery_transformation_budget_units'] and calc_ce_trans==r['counterexample_transformation_budget_units'] and calc_pred==r['discovery_predicate_evaluations'] and calc_ce==r['counterexample_predicate_evaluations']
    a=r['accepted']; failure=[]
    if a:
        try: failure=mismatches(a['path'],a['predicate'],f[task]); final_checks+=len(f[task]['x']); final_transformations+=len(a['path'])*len(f[task]['x'])
        except (ValueError,TypeError,IndexError,ZeroDivisionError) as exc: failure=['guard: '+str(exc)]
    out.append({'task':task,'strategy':r['strategy'],'seed':r['seed'],'accepted':a,'final_errors':len(failure) if a else None,'counterexamples':failure})
result={'status':'pass','verified_discovery_and_counterexample_predicate_object_evaluations':checked,'verification_replay_transformation_applications':transformations,'independent_final_predicate_object_evaluations':final_checks,'independent_final_transformation_applications':final_transformations,'wall_ns':time.perf_counter_ns()-start,'cpu_ns':time.process_time_ns()-cpu,'results':out,'scope':'independent arithmetic replay, counts, final tests; not a universal proof or an independently selected benchmark'}
(p/'VERIFICATION.json').write_bytes((json.dumps(result,indent=2)+'\n').encode()); print('Verified',checked,'candidate evaluations; final checks',final_checks)
