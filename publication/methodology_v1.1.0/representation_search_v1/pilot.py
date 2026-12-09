"""Frozen bounded representation search; run only through supervisor.py."""
import heapq, importlib.util, json, os, platform, sys, time
from pathlib import Path
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('historical_encodings',HERE.parent/'research_engine_v2_2'/'representations.py')
enc=importlib.util.module_from_spec(spec); spec.loader.exec_module(enc)
edges=json.loads((HERE/'TRANSFORMATION_REGISTRY.json').read_text(encoding='utf-8'))['transformations']
edge_by_id={e['id']:e for e in edges}
predicates=['=0','=1','=2','<0','>0']
def T(n): return n//2 if n%2==0 else n+n.bit_count()
def calc(op,x):
    if op=='binary': return enc.encode(x,2)
    if op=='decimal': return enc.encode(x,10)
    if op=='popcount': return x.bit_count()
    if op=='digitsum': return sum(x)
    if op=='bitlength': return x.bit_length()
    if op=='mod2': return x%2
    if op=='trajectory': return (x,T(x))
    if op=='difference': return tuple(x[i+1]-x[i] for i in range(len(x)-1))
    if op=='distinct': return len(set(x))
    if op=='first': return x[0]
    raise ValueError(op)
def valid(node,x):
    if node=='R017-POSINT': return type(x)==int and x>0 and x.bit_length()<=4096
    if node in ('REP-001','REP-002'):
        b=2 if node=='REP-001' else 10
        return isinstance(x,tuple) and len(x)>0 and x[0]>0 and all(type(d)==int and 0<=d<b for d in x)
    if node in ('REP-008','R017-SEQ','R017-DIFF'): return isinstance(x,tuple) and len(x)>=(1 if node=='R017-DIFF' else 2) and all(type(v)==int for v in x)
    return type(x)==int
def apply(root,path,x):
    node=root
    if not valid(node,x): raise ValueError('invalid root')
    for eid in path:
        e=edge_by_id[eid]
        if e['source']!=node: raise ValueError('incompatible composition')
        x=calc(e['operation'],x); node=e['destination']
        if not valid(node,x): raise ValueError('invalid output')
    return x,node
def check(p,x):
    return {'=0':lambda:x==0,'=1':lambda:x==1,'=2':lambda:x==2,'<0':lambda:x<0,'>0':lambda:x>0}[p]()
def datasets(task,final=False):
    if task=='B017-SEQ':
        xs=[tuple(a+20*final+j*b+(c if j==4 else 0) for j in range(5)) for a in range(4) for b in (1,2) for c in range(4)]
        return xs,[all(x[i+2]-2*x[i+1]+x[i]==0 for i in range(3)) for x in xs], 'R017-SEQ'
    xs=list(range(65,257)) if final else list(range(1,65))
    ys=[(n & (n-1))==0 for n in xs] if task=='B017-INT' else [T(n)<n for n in xs]
    return xs,ys,'R017-POSINT'
def paths(root,strategy):
    frontier=[(0,(),root,(root,))]; visited=[]
    while frontier and len(visited)<20:
        cost,path,node,nodes=heapq.heappop(frontier); visited.append((path,node,cost))
        if strategy=='S0' or len(path)>= (1 if strategy=='S1' else 3): continue
        for e in edges:
            if e['source']!=node or e['destination'] in nodes: continue
            nxt=path+(e['id'],); priority=len(nxt) if strategy in ('S1','S2') else sum(edge_by_id[x]['work_units'] for x in nxt)
            heapq.heappush(frontier,(priority,nxt,e['destination'],nodes+(e['destination'],)))
    return visited
def dump(name,obj):
    data=(json.dumps(obj,indent=2,ensure_ascii=False)+'\n').encode('utf-8')
    if len(data)>16*1024*1024: raise RuntimeError('serialized file budget exceeded')
    tmp=HERE/(name+'.partial'); tmp.write_bytes(data); os.replace(tmp,HERE/name)
def main():
    begun=time.monotonic(); count=0; pathcount=0; histories=[]; summary=[]
    for task in ('B017-INT','B017-SEQ','B017-DYN'):
      X,Y,root=datasets(task); F,Z,_=datasets(task,True)
      for strategy in ('S0','S1','S2','S3'):
        perfect=[]; pths=paths(root,strategy); pathcount+=len(pths)
        if pathcount>10000: raise RuntimeError('path budget exceeded')
        for path,node,cost in pths:
            start=time.perf_counter_ns()
            try: transformed=[apply(root,path,x)[0] for x in X]; guard='passed'
            except (TypeError,ValueError,IndexError) as exc:
                histories.append(dict(task=task,strategy=strategy,path=path,node=node,guard='rejected: '+str(exc))); continue
            transform_ns=time.perf_counter_ns()-start
            tests={}; eval_ns=0
            if all(type(v)==int for v in transformed):
              for pred in predicates:
                start=time.perf_counter_ns(); mismatch=sum(check(pred,v)!=y for v,y in zip(transformed,Y)); eval_ns+=time.perf_counter_ns()-start
                count+=len(X)
                if count>1000000: raise RuntimeError('expression budget exceeded')
                tests[pred]=mismatch
                if mismatch==0: perfect.append((3,len(path),path,pred,node))
            histories.append(dict(task=task,strategy=strategy,path=path,node=node,guard=guard,work_units=cost,information_preserved=all(edge_by_id[x]['reversible'] for x in path),property_preservation='requires separate proof',development_errors=tests,transform_ns=transform_ns,detector_ns=eval_ns))
        perfect.sort(); selected=perfect[0] if perfect else None; audits=[]
        for item in perfect:
            _,_,path,pred,node=item; start=time.perf_counter_ns(); values=[apply(root,path,x)[0] for x in F]; trans_ns=time.perf_counter_ns()-start
            start=time.perf_counter_ns(); errors=sum(check(pred,v)!=y for v,y in zip(values,Z)); det_ns=time.perf_counter_ns()-start
            count+=len(F)
            if count>1000000: raise RuntimeError('expression budget exceeded')
            audits.append(dict(path=path,predicate=pred,node=node,final_errors=errors,final_count=len(F),transform_ns=trans_ns,detector_ns=det_ns))
        summary.append(dict(task=task,strategy=strategy,visited=len(pths),selected=selected,development_perfect=len(perfect),final_audits=audits))
      dump('SEARCH_HISTORY.json',{'run':'ARS-017-001','completed_through':task,'records':histories})
      dump('RESULTS.json',{'run':'ARS-017-001','completed_through':task,'results':summary,'expression_evaluations':count,'path_visits':pathcount,'wall_seconds':time.monotonic()-begun,'python':sys.version,'platform':platform.platform(),'cached_objects_only':True})
    print('Completed',count,'predicate-object evaluations and',pathcount,'path visits.')
if __name__=='__main__': main()
