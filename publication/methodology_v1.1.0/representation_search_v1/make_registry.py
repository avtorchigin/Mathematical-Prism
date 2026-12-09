"""Create the frozen registry; no experiment is executed here."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
def write(name, obj):
    (HERE / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

historical = [
 ('REP-001','Canonical binary digits','positive integers','binary digits','exact encoding','unique positional decoding','O(log n)'),
 ('REP-002','Canonical decimal digits','positive integers','decimal digits','exact encoding','unique positional decoding','O(log n)'),
 ('REP-003','Canonical base-b digits, b >= 2','positive integers and a base','base-b digits','exact encoding','unique positional decoding with base','O(log_b n)'),
 ('REP-004','Prime factorization','positive integers','prime powers','exact encoding','multiplication','factorization dependent'),
 ('REP-005','Residue n mod m','integers and positive modulus','residue','projection','not generally reversible','division dependent'),
 ('REP-006','Binary population count','positive integers','nonnegative integer','derived feature','not reversible','O(log n)'),
 ('REP-007','Binary length','positive integers','positive integer','derived feature','not reversible','O(log n)'),
 ('REP-008','Finite trajectory including initial state under fixed T','positive integers and step count','integer sequence','exact encoding with initial state','first coordinate','steps times T cost'),
 ('REP-009','Cycle outcome under a finite cap, including unknown','positive integers and cap','cycle label or unknown','derived feature','not reversible','cap times T cost'),
 ('REP-010','Binary prefix at specified length','positive integers and length','binary prefix','projection','not generally reversible','O(log n)')]
new = [('R017-POSINT','Identity on positive integers','positive integer','positive integer','exact encoding','identity','O(1)'),('R017-SEQ','Identity on integer sequences of length at least two','integer sequence','integer sequence','exact encoding','identity','O(1)'),('R017-DIFF','Consecutive first differences','integer sequence','integer sequence','derived feature','initial value required','O(length)'),('R017-DISTINCT','Number of distinct sequence elements','integer sequence','integer','derived feature','not reversible','O(length) expected'),('R017-FIRST','First sequence element','nonempty integer sequence','integer','projection','not reversible','O(1)'),('R017-DIGITSUM','Sum of decimal digits','decimal digits','integer','derived feature','not reversible','O(number of digits)')]
btc = ['daily price','log price relative to reference','log return','normalized trajectory','full complex Fourier transform','full discrete wavelet transform','delay embedding','recurrence matrix','quantized symbols','scaling slope','time since observed halving','drawdown','window entropy','state-transition graph','window volatility','multiscale window summaries']
representations=[]
def add(row, origin, status):
    ident,definition,ind,out,kind,inv,cost=row
    representations.append(dict(id=ident,mathematical_definition=definition,applicable_object_types=ind,input_domain=ind,output_domain=out,required_assumptions='See original catalog and frozen protocol; domain must be checked.',information_preservation=kind,reversibility=inv,known_preserved_properties='Exact identity only when the full encoding and required parameters are retained; projections require a property-specific proof.',known_limitations='See source documentation; no unrestricted equivalence is inferred.',transformation_cost=cost,compatible_detectors=['DET-012 fixed integer predicate family'] if out in ('integer','positive integer','nonnegative integer','residue') else [],origin=origin,execution_status=status))
for row in historical: add(row,'methodology/REPRESENTATION_CATALOG.md','active only when referenced in graph')
for i, desc in enumerate(['integer state','accelerated odd state','binary string','binary run lengths','residue modulo power of two','binary prefix tree','functional graph','characteristic vector'],1):
    add((f'T16-REP-{i:02}',desc,'Torchigin system objects','see source','see source','see source','see source'),'torchigin_research_v1/REPRESENTATIONS.md','registered historical; not automatically implemented')
for i,desc in enumerate(btc,1):
    add((f'BTC-REP-{i:03}',desc,'time series','see source','see source','see source','see source'),'bitcoin_research_v1/REPRESENTATIONS.md','registered historical; not executed')
for row in new: add(row,'TASK-017-METHODOLOGY','active')
edges=[
 ('TR017-01','R017-POSINT','REP-001','binary',1,True),('TR017-02','R017-POSINT','REP-002','decimal',2,True),('TR017-03','R017-POSINT','REP-006','popcount',1,False),('TR017-04','REP-001','REP-006','digitsum',1,False),('TR017-05','R017-POSINT','REP-007','bitlength',1,False),('TR017-06','R017-POSINT','REP-005','mod2',1,False),('TR017-07','R017-POSINT','REP-008','trajectory',2,True),('TR017-08','REP-008','R017-DIFF','difference',1,False),('TR017-09','R017-SEQ','R017-DIFF','difference',1,False),('TR017-10','R017-DIFF','R017-DISTINCT','distinct',1,False),('TR017-11','R017-DIFF','R017-FIRST','first',1,False),('TR017-12','REP-002','R017-DIGITSUM','digitsum',1,False)]
trans=[]
for ident,src,dst,op,cost,rev in edges:
    trans.append(dict(id=ident,source=src,destination=dst,operation=op,applicability_conditions='Source node domain; finite integer input; sequence length at least two for difference.',mathematical_definition=op,information_loss='none with stated parameters' if rev else 'generally information-losing',preserved_properties='full input recoverable' if rev else 'no universal target-property preservation assumed',computational_cost=f'{cost} static work units; actual cost depends on input size',inverse_transformation='positional decoding' if op in ('binary','decimal') else ('first element' if rev else None),verification_requirements='Check input and output types, guard, and independently verify property-specific statements.',work_units=cost,reversible=rev))
write('REPRESENTATION_REGISTRY.json',{'schema':'ARS-017-1','representations':representations,'identifier_note':'REP-003 denotes parameterized base b in the catalog; engine v2.2 uses a ternary instance, not a new identifier.'})
write('TRANSFORMATION_REGISTRY.json',{'schema':'ARS-017-1','transformations':trans})
write('REPRESENTATION_GRAPH.json',{'schema':'ARS-017-1','nodes':sorted(set([e['source'] for e in trans]+[e['destination'] for e in trans])),'edges':[e['id'] for e in trans]})

if __name__ == '__main__': print(f'Registered {len(representations)} representations and {len(trans)} transformations.')
