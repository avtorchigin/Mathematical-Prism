"""Independent arithmetic replay of every recorded scalar predicate and audit."""
import json
from fractions import Fraction
from pathlib import Path
p=Path(__file__).resolve().parent
edges={e['id']:e for e in json.loads((p/'REPRESENTATION_GRAPH.json').read_text(encoding='utf-8'))['edges']}
records=json.loads((p/'SEARCH_HISTORY.json').read_text(encoding='utf-8'))
def examples(task,final):
    if task=='B018-SEQ':
        xs=[tuple(a+20*final+i*d+(int(i==4)*c) for i in range(5)) for a in range(4) for d in (1,2) for c in (0,1)]
        return xs,[len({b-a for a,b in zip(x,x[1:])})==1 for x in xs],'R017-SEQ'
    xs=range(65,257) if final else range(1,65)
    return list(xs),[n in {2**i for i in range(10)} if task=='B018-INT' else (n%3==0 if task=='B018-DIV' else n%2==0) for n in xs],'R017-POSINT'
def encode(n,b):
    out=[]
    while n: out.insert(0,n%b); n//=b
    return tuple(out)
def value(path,root,x):
    node=root; seen={node}
    for eid in path:
        e=edges[eid]; assert e['source']==node and e['destination'] not in seen; op=e['operation']
        if op in ('binary','decimal') or op.startswith('base'): x=encode(x,2 if op=='binary' else 10 if op=='decimal' else int(op[4:]))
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
            z=[]; d=2
            while d<=x:
                if x%d==0: z.append(d); x//=d
                else: d+=1
            x=tuple(z)
        elif op=='runs':
            z=[]; last=None
            for v in x:
                if v!=last: z.append(1); last=v
                else: z[-1]+=1
            x=tuple(z)
        elif op=='sums': x=tuple(sum(x[:i+1]) for i in range(len(x)))
        elif op=='ratios': x=tuple(Fraction(b,a) for a,b in zip(x,x[1:]))
        elif op=='newton':
            z=[]; row=x
            while row: z.append(row[0]); row=tuple(b-a for a,b in zip(row,row[1:]))
            x=tuple(z)
        elif op=='symbolic': x=tuple(x)
        elif op in ('length','factorcount'): x=len(x)
        else: raise AssertionError(op)
        node=e['destination']; seen.add(node)
    return x
def pred(p,x): return x<int(p[1:]) if p[0]=='<' else x>int(p[1:]) if p[0]=='>' else x==int(p[1:])
checked=0; paths=0
for r in records['records']:
    xs,ys,root=examples(r['task'],False)
    for h in r['paths']:
        paths+=1; assert len(h['path'])<=4
        for pp,stats in h['predicates'].items():
            got=[pred(pp,value(h['path'],root,x)) for x in xs]
            assert sum(a!=b for a,b in zip(got,ys))==stats['errors']; checked+=len(xs)
    xs,ys,root=examples(r['task'],True)
    for a in r['audits']:
        if a['heldout_errors'] is not None:
            assert sum(pred(a['predicate'],value(a['path'],root,x))!=y for x,y in zip(xs,ys))==a['heldout_errors']; checked+=len(xs)
assert paths==records['path_visits'] and checked==records['expression_evaluations']
result={'status':'pass','checked_paths':paths,'checked_predicate_object_evaluations':checked,'scope':'independent arithmetic replay, not exhaustive mathematical proof or independent peer review'}
(p/'VERIFICATION.json').write_bytes((json.dumps(result,indent=2)+'\n').encode())
print(json.dumps(result))
