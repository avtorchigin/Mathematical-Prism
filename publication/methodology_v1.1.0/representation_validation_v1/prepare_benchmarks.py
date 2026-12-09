"""Generate labeled, disjoint partitions; search never imports this module."""
import json, math
from pathlib import Path
p=Path(__file__).resolve().parent
def T(n): return n//2 if n%2==0 else n+bin(n).count('1')
def pow3(n):
    while n>1 and n%3==0: n//=3
    return n==1
tasks=[('I01','power of three',pow3),('I02','binary popcount equals two',lambda n:bin(n).count('1')==2),('I03','divisible by five',lambda n:n%5==0),('I04','divisible by seven',lambda n:n%7==0),('I05','perfect square',lambda n:math.isqrt(n)**2==n),('I06','binary length equals two',lambda n:len(bin(n))-2==2),('D01','original T(n) strictly increases',lambda n:T(n)>n),('D02','original T(n) is even',lambda n:T(n)%2==0)]
data={'discovery':{},'counterexample':{},'final':{}}
registry=[]
for ident,desc,fn in tasks:
    if ident=='I06':
        # The property has only two positive integers; use a documented full-domain finite control instead.
        fn=lambda n:(len(bin(n))-2)%2==0; desc='binary length is even'
    yes=[]; no=[]; n=1
    while len(yes)<12 or len(no)<12:
        label=fn(n)
        if label and len(yes)<12: yes.append(n)
        if not label and len(no)<12: no.append(n)
        n+=1
        if n>1000000: raise RuntimeError('dataset generation limit')
    for i,split in enumerate(data):
        xs=yes[4*i:4*i+4]+no[4*i:4*i+4]; data[split][ident]={'root':'R017-POSINT','x':xs,'y':[True]*4+[False]*4}
    registry.append({'id':ident,'family':'dynamics' if ident[0]=='D' else 'integer','target':desc,'scope':'positive integers','status':'known or elementary property; no novelty claim'})
sequence_specs=[('S01','first two terms equal'),('S02','arithmetic sequence; exposed control'),('S03','constant sequence'),('S04','positive geometric ratio two recurrence')]
for ident,desc in sequence_specs:
    registry.append({'id':ident,'family':'recurrence' if ident=='S04' else 'sequence','target':desc,'scope':'integer tuples of length five','status':'registered finite benchmark; general proof only when supplied'})
    for i,split in enumerate(data):
        pos=[]; neg=[]
        for a in range(1+10*i,5+10*i):
            if ident=='S01': v=(a,a,a+2,a+3,a+4); w=(a,a+1,a+2,a+3,a+4)
            elif ident=='S02': v=tuple(a+2*j for j in range(5)); w=tuple(a+2*j+(j==4) for j in range(5))
            elif ident=='S03': v=(a,)*5; w=(a,a,a,a,a+1)
            else: v=tuple(a*(2**j) for j in range(5)); w=tuple(a*(2**j)+(j==4) for j in range(5))
            pos.append(v); neg.append(w)
        data[split][ident]={'root':'R017-SEQ','x':pos+neg,'y':[True]*4+[False]*4}
for name,obj in data.items(): (p/(name.upper()+'.json')).write_bytes((json.dumps(obj,indent=2)+'\n').encode())
(p/'BENCHMARK_REGISTRY.json').write_bytes((json.dumps({'tasks':registry,'selection':'same researcher after graph review; not independently blind'},indent=2)+'\n').encode())
print('Prepared',len(registry),'tasks')
