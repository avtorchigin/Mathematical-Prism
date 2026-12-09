"""Independent checks of registered path computations and recorded error counts."""
import json
from pathlib import Path
here=Path(__file__).resolve().parent
edges={e['id']:e for e in json.loads((here/'TRANSFORMATION_REGISTRY.json').read_text(encoding='utf-8'))['transformations']}
hist=json.loads((here/'SEARCH_HISTORY.json').read_text(encoding='utf-8'))['records']
results=json.loads((here/'RESULTS.json').read_text(encoding='utf-8'))
def data(task,final):
    if task=='B017-SEQ':
        xs=[tuple((a+(20 if final else 0))+j*d+(p if j==4 else 0) for j in range(5)) for a in range(4) for d in (1,2) for p in range(4)]
        ys=[len({x[i+1]-x[i] for i in range(4)})==1 for x in xs]; return xs,ys,'R017-SEQ'
    xs=list(range(65,257)) if final else list(range(1,65))
    ys=[(n in {1<<k for k in range(10)}) if task=='B017-INT' else n%2==0 for n in xs]
    return xs,ys,'R017-POSINT'
def execute(root,path,x):
    node=root; seen={node}
    for eid in path:
        e=edges[eid]; assert e['source']==node and e['destination'] not in seen
        op=e['operation']
        if op=='binary': x=tuple(int(c) for c in format(x,'b'))
        elif op=='decimal': x=tuple(int(c) for c in str(x))
        elif op=='popcount': x=format(x,'b').count('1')
        elif op=='digitsum': x=sum(x)
        elif op=='bitlength': x=len(format(x,'b'))
        elif op=='mod2': x=x%2
        elif op=='trajectory': x=(x, x//2 if x%2==0 else x+format(x,'b').count('1'))
        elif op=='difference': x=tuple(b-a for a,b in zip(x,x[1:]))
        elif op=='distinct': x=len(set(x))
        elif op=='first': x=x[0]
        else: raise AssertionError(op)
        node=e['destination']; seen.add(node)
    return x
def predicate(p,x):
    if p=='<0': return x<0
    if p=='>0': return x>0
    return x==int(p[1:])
checked=0
for r in hist:
    assert r['guard']=='passed' and len(r['path'])<=3
    xs,ys,root=data(r['task'],False)
    for pred,err in r['development_errors'].items():
        assert sum(predicate(pred,execute(root,r['path'],x))!=y for x,y in zip(xs,ys))==err
        checked+=len(xs)
for group in results['results']:
    xs,ys,root=data(group['task'],True)
    for a in group['final_audits']:
        assert sum(predicate(a['predicate'],execute(root,a['path'],x))!=y for x,y in zip(xs,ys))==a['final_errors']
        checked+=len(xs)
assert checked==results['expression_evaluations']
assert len(hist)==results['path_visits'] and checked<=1000000
out={'status':'pass','independently_checked_predicate_object_evaluations':checked,'checked_paths':len(hist),'scope':'Counts and typed graph paths; no external proof checker or independent peer review.'}
(here/'VERIFICATION.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
