"""Frozen, supervised graph-search comparison; no external data required."""
import importlib.util, json, os, platform, random, sys, time
from collections import deque
from fractions import Fraction
from pathlib import Path
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('task017',HERE.parent/'representation_search_v1'/'pilot.py'); old=importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
edges=json.loads((HERE/'REPRESENTATION_GRAPH.json').read_text(encoding='utf-8'))['edges']; lookup={e['id']:e for e in edges}
START=time.monotonic(); total_paths=0; total_eval=0
def data(task,final=False):
    if task=='B018-SEQ':
        xs=[tuple(a+20*final+j*b+(c if j==4 else 0) for j in range(5)) for a in range(4) for b in (1,2) for c in (0,1)]
        return xs,[all(x[i+2]-2*x[i+1]+x[i]==0 for i in range(3)) for x in xs],'R017-SEQ'
    xs=list(range(65,257)) if final else list(range(1,65))
    if task=='B018-INT': ys=[n&(n-1)==0 for n in xs]
    elif task=='B018-DIV': ys=[n%3==0 for n in xs]
    else: ys=[old.T(n)<n for n in xs]
    return xs,ys,'R017-POSINT'
def transform(op,x):
    if op.startswith('base'): return old.enc.encode(x,int(op[4:]))
    if op.startswith('mod') and op!='mod2': return x%int(op[3:])
    if op=='factors':
        if not 1<=x<=256: raise ValueError('factor bound')
        out=[]; n=x; d=2
        while d*d<=n:
            while n%d==0: out.append(d); n//=d
            d+=1
        if n>1: out.append(n)
        return tuple(out)
    if op=='runs':
        out=[]; prev=None
        for digit in x:
            if digit!=prev: out.append(1); prev=digit
            else: out[-1]+=1
        return tuple(out)
    if op=='sums':
        out=[]; s=0
        for v in x: s+=v; out.append(s)
        return tuple(out)
    if op=='ratios':
        if any(v==0 for v in x[:-1]): raise ValueError('zero denominator')
        return tuple(Fraction(b,a) for a,b in zip(x,x[1:]))
    if op=='newton':
        y=list(x); out=[]
        while y: out.append(y[0]); y=[b-a for a,b in zip(y,y[1:])]
        return tuple(out)
    if op=='symbolic': return tuple(x)
    if op in ('length','factorcount'): return len(x)
    return old.calc(op,x)
def apply(root,path,x):
    node=root; seen={node}
    for eid in path:
        e=lookup[eid]
        if e['source']!=node or e['destination'] in seen: raise ValueError('type or cycle')
        x=transform(e['operation'],x); node=e['destination']; seen.add(node)
    return x,node
def score(pred,values,labels):
    pp=[old.check(pred,v) for v in values]
    tp=sum(p and y for p,y in zip(pp,labels)); tn=sum(not p and not y for p,y in zip(pp,labels)); pos=sum(labels); neg=len(labels)-pos
    return (tp/pos+tn/neg)/2, len(labels)-tp-tn
def dump(name,obj):
    b=(json.dumps(obj,indent=2)+'\n').encode()
    if len(b)>64*1024*1024: raise RuntimeError('output file cap')
    tmp=HERE/(name+'.partial'); tmp.write_bytes(b); os.replace(tmp,HERE/name)
def run(task,strategy,seed):
    global total_paths,total_eval
    xs,ys,root=data(task); final,fy,_=data(task,True); rng=random.Random(seed)
    frontier=[((),root,(root,),0,0.5)]; hist=[]; matches=[]; start=time.perf_counter_ns()
    while frontier and (strategy=='exhaustive' or len(hist)<12):
        if strategy in ('bfs','exhaustive','beam'): index=0
        elif strategy=='random': index=rng.randrange(len(frontier))
        else: index=min(range(len(frontier)),key=lambda i:(-frontier[i][4],frontier[i][3],frontier[i][0]))
        path,node,nodes,cost,parent=frontier.pop(index); total_paths+=1
        if total_paths>50000: raise RuntimeError('path cap')
        t0=time.perf_counter_ns()
        try: vals=[apply(root,path,x)[0] for x in xs]; error=None
        except (ValueError,TypeError,IndexError,ZeroDivisionError) as e: vals=[]; error=str(e)
        transform_ns=time.perf_counter_ns()-t0; preds={}; best=.5; t0=time.perf_counter_ns()
        if vals and all(type(v)==int for v in vals):
            scores=[]
            for p in old.predicates:
                s,err=score(p,vals,ys); scores.append(s); preds[p]={'balanced_accuracy':s,'errors':err}; total_eval+=len(xs)
                if total_eval>5000000: raise RuntimeError('evaluation cap')
                if err==0: matches.append((len(hist)+1,path,p,node,cost))
            best=max(scores)
        detect_ns=time.perf_counter_ns()-t0
        hist.append(dict(path=path,node=node,work_units=cost,guard_error=error,lossless=all(lookup[e]['reversible'] for e in path),predicates=preds,best_balanced_accuracy=best,transform_ns=transform_ns,detector_ns=detect_ns))
        if error is not None or len(path)>=4: continue
        children=[e for e in edges if e['source']==node and e['destination'] not in nodes]
        children.sort(key=lambda e:(e['work_units'],e['id']) if strategy=='beam' else (e['id'],))
        if strategy=='beam': children=children[:3]
        for e in children: frontier.append((path+(e['id'],),e['destination'],nodes+(e['destination'],),cost+e['work_units'],best))
    elapsed=time.perf_counter_ns()-start; audits=[]
    for visit,path,pred,node,cost in matches:
        try: v=[apply(root,path,x)[0] for x in final]; err=sum(old.check(pred,a)!=b for a,b in zip(v,fy)); total_eval+=len(final)
        except (ValueError,TypeError,IndexError,ZeroDivisionError) as e: err=None
        if total_eval>5000000: raise RuntimeError('evaluation cap')
        audits.append(dict(visit=visit,path=path,predicate=pred,node=node,work_units=cost,heldout_errors=err,heldout_count=len(final)))
    first=next((x for x in audits if x['heldout_errors']==0),None)
    return dict(task=task,strategy=strategy,seed=seed,paths=hist,audits=audits,first_valid=first,search_ns=elapsed,frontier_remaining=len(frontier),expression_nodes=3)
def main():
    records=[]
    for task in ('B018-INT','B018-DIV','B018-SEQ','B018-DYN'):
        for method in ('exhaustive','bfs','random','beam','adaptive'):
            for seed in (range(1101,1111) if method=='random' else (1101,)):
                records.append(run(task,method,seed))
                dump('SEARCH_HISTORY.json',{'run':'ARS-018-001','records':records,'path_visits':total_paths,'expression_evaluations':total_eval,'elapsed_seconds':time.monotonic()-START,'python':sys.version,'platform':platform.platform()})
    print('Completed paths:',total_paths,'predicate evaluations:',total_eval,'seconds:',time.monotonic()-START)
if __name__=='__main__': main()
