"""Operational frozen search: reads discovery and counterexamples only."""
import importlib.util, json, os, random, sys, time
from pathlib import Path
p=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('task018',p.parent/'representation_search_v2'/'experiment.py'); engine=importlib.util.module_from_spec(spec); spec.loader.exec_module(engine)
discovery=json.loads((p/'DISCOVERY.json').read_text(encoding='utf-8')); adversarial=json.loads((p/'COUNTEREXAMPLE.json').read_text(encoding='utf-8'))
edges=engine.edges
def convert(x): return tuple(x) if isinstance(x,list) else x
def save(obj):
    b=(json.dumps(obj,indent=2)+'\n').encode();
    if len(b)>64*1024*1024: raise RuntimeError('output cap')
    tmp=p/'SEARCH_HISTORY.partial'; tmp.write_bytes(b); os.replace(tmp,p/'SEARCH_HISTORY.json')
def run(task,method,seed):
    d=discovery[task]; c=adversarial[task]; root=d['root']; xs=list(map(convert,d['x'])); ys=d['y']; cx=list(map(convert,c['x'])); cy=c['y']; rng=random.Random(seed)
    frontier=[((),root,(root,),0,0.5)]; hist=[]; trans=0; pred=0; ce_pred=0; ce_trans=0; accepted=None; start=time.perf_counter_ns(); cpu=time.process_time_ns()
    while frontier and len(hist)<(1 if method=='original' else 50000 if method=='exhaustive' else 12):
        idx=rng.randrange(len(frontier)) if method=='random' else min(range(len(frontier)),key=lambda i:(-frontier[i][4],frontier[i][3],frontier[i][0])) if method=='adaptive' else 0
        path,node,nodes,cost,parent=frontier.pop(idx); needed=len(path)*len(xs)
        if trans+ce_trans+needed>5000 or pred+ce_pred+5*len(xs)>5000: break
        # Charge a conservative full path batch even if a guard terminates early.
        trans+=needed
        try: vals=[engine.apply(root,path,x)[0] for x in xs]; error=None
        except (ValueError,TypeError,IndexError,ZeroDivisionError) as e: vals=[]; error=str(e)
        tests={}; best=.5; good=[]
        if vals and all(type(v)==int for v in vals):
            scores=[]
            for predicate in engine.old.predicates:
                s,err=engine.score(predicate,vals,ys); pred+=len(xs); scores.append(s); tests[predicate]={'errors':err,'balanced_accuracy':s}
                if err==0: good.append(predicate)
            best=max(scores)
        tried=[]
        for predicate in good:
            batch=len(path)*len(cx)
            if trans+ce_trans+batch>5000 or pred+ce_pred+len(cx)>5000: break
            ce_trans+=batch
            try: cv=[engine.apply(root,path,x)[0] for x in cx]; mismatch=sum(engine.old.check(predicate,v)!=y for v,y in zip(cv,cy)); ce_pred+=len(cx)
            except (ValueError,TypeError,IndexError,ZeroDivisionError): mismatch=None
            tried.append({'predicate':predicate,'counterexample_mismatches':mismatch})
            if mismatch==0: accepted={'path':path,'node':node,'predicate':predicate,'visit':len(hist)+1,'work_units':cost}; break
        hist.append({'path':path,'node':node,'error':error,'predicates':tests,'counterexample_checks':tried,'work_units':cost,'best_balanced_accuracy':best})
        if accepted or error is not None or len(path)>=4 or method=='original':
            if accepted: break
            continue
        children=[e for e in edges if e['source']==node and e['destination'] not in nodes]
        children.sort(key=lambda e:(e['work_units'],e['id']) if method=='beam' else (e['id'],))
        if method=='beam': children=children[:3]
        for e in children: frontier.append((path+(e['id'],),e['destination'],nodes+(e['destination'],),cost+e['work_units'],best))
    return {'task':task,'strategy':method,'seed':seed,'history':hist,'accepted':accepted,'discovery_transformation_budget_units':trans,'counterexample_transformation_budget_units':ce_trans,'discovery_predicate_evaluations':pred,'counterexample_predicate_evaluations':ce_pred,'search_wall_ns':time.perf_counter_ns()-start,'search_cpu_ns':time.process_time_ns()-cpu,'frontier_remaining':len(frontier)}
def main():
    records=[]
    for task in sorted(discovery):
        for method in ('original','bfs','random','beam','adaptive','exhaustive'):
            for seed in (range(1901,1911) if method=='random' else (1901,)):
                records.append(run(task,method,seed))
        save({'records':records,'completed_through':task,'python':sys.version,'algorithm':'ARS-019-001'})
    print('Completed runs:',len(records),'paths:',sum(len(r['history']) for r in records))
if __name__=='__main__': main()
