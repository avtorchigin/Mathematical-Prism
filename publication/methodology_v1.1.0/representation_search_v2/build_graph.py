"""Extend the historical typed representation graph without changing it."""
import json
from pathlib import Path
here=Path(__file__).resolve().parent
old=json.loads((here.parent/'representation_search_v1'/'TRANSFORMATION_REGISTRY.json').read_text(encoding='utf-8'))['transformations']
extra=[]
def edge(i,src,dst,op,work,loss,domain):
    extra.append(dict(id='TR018-%02d'%i,source=src,destination=dst,operation=op,work_units=work,reversible=not loss,applicability_conditions=domain,mathematical_definition=op,information_loss='generally lossy' if loss else 'none on stated domain',preserved_properties='property-specific proof required' if loss else 'full input recoverable',computational_cost='static units %d; real cost depends on input'%work,inverse_transformation=None if loss else 'recover from complete encoded value',verification_requirements='check exact types, bounds, and separately prove any target property'))
for i,b in enumerate((3,4,5,6,7,8,9),1): edge(i,'R017-POSINT','R018-BASE%d'%b,'base%d'%b,2,False,'positive integer, <=4096 bits')
for i,m in enumerate((3,4,5,6,7,8,9),8): edge(i,'R017-POSINT','R018-MOD%d'%m,'mod%d'%m,1,True,'positive integer')
edge(15,'R017-POSINT','R018-FACTORS','factors',5,False,'integer 1..256')
edge(16,'REP-001','R018-RUNS','runs',2,False,'canonical binary digits')
edge(17,'REP-002','R018-DIGITSUM','digitsum',1,True,'canonical decimal digits')
edge(18,'R018-DIGITSUM','R018-MOD3SUM','mod3',1,True,'integer')
edge(19,'R017-SEQ','R018-SUMS','sums',2,False,'integer sequence length >=2, retaining initial value')
edge(20,'R017-SEQ','R018-RATIOS','ratios',3,True,'all denominator terms nonzero')
edge(21,'R017-SEQ','R018-NEWTON','newton',4,False,'integer sequence interpreted as Newton coefficients at integer abscissae')
edge(22,'R018-NEWTON','R018-SYMBOLIC','symbolic',1,False,'Newton coefficients')
edge(23,'R018-RUNS','R018-RUNCOUNT','length',1,True,'binary run lengths')
edge(24,'R018-FACTORS','R018-FACTORCOUNT','factorcount',1,True,'prime factorization')
for i,b in enumerate((3,4,5,6,7,8,9),25): edge(i,'R018-BASE%d'%b,'R018-SUM%d'%b,'digitsum',1,True,'canonical positional digits')
all_edges=old+extra
out={'schema':'ARS-018-1','historical_source':'../representation_search_v1/TRANSFORMATION_REGISTRY.json','note':'Historical REP identifiers remain unchanged. R018 and TR018 identifiers are local additions. Graph paths retain all parameters in node identities.','edges':all_edges}
(here/'REPRESENTATION_GRAPH.json').write_bytes((json.dumps(out,indent=2)+'\n').encode())
print('Edges:',len(all_edges))
