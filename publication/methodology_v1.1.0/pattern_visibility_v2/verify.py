"""Independent checks of decisions, counts, paired differences and selected pipeline."""
import json,math
from pathlib import Path
R=Path(__file__).resolve().parent;x=json.loads((R/'run_PVM-002/results.json').read_text(encoding='utf-8'));checks=0
for row in x['validation']:
    for cell in row['cells']:
        s=row['scores'][cell['method']];assert sum(v>cell['threshold'] for v in s['positive'])==cell['detected'];assert sum(v>cell['threshold'] for v in s['negative'])==cell['false_positives'];checks+=2
    alt='symbol' if row['task']=='SYN-001' else 'signed_log'
    for k in (1,8):
        a='raw:'+str(k);b=alt+':'+str(k);thresholds={c['method']:c['threshold'] for c in row['cells']}
        for label in ('positive','negative'):
            d=sum((u>thresholds[a])-(v>thresholds[b]) for u,v in zip(row['scores'][a][label],row['scores'][b][label]))/400
            assert abs(d-row['paired_raw_minus_alternative'][str(k)][label]['difference'])<1e-14;checks+=1
for row in x['complementarity']:
    selected='raw' if row['calibration_recall']['raw']>=row['calibration_recall']['signed_log'] else 'signed_log';assert row['best_individual']==selected
    for metric in row['metrics']:
        method=metric['method'];target=metric['target']
        if method not in ('raw','signed_log','combined','raw_budget'):continue
        null='01' if target=='p' else '10';p=sum(z['decisions'][target][method] for z in row['evaluation']['11']);f=sum(z['decisions'][target][method] for z in row['evaluation'][null]);assert p==metric['detected'] and f==metric['false_positives'];checks+=2
assert x['bitcoin']=='not accessed' and len(x['validation'])==16 and len(x['complementarity'])==8
print(json.dumps({'status':'passed','arithmetic_checks':checks,'validation_conditions':16,'complementarity_conditions':8,'limit':'Did not independently regenerate random sequences, recompute scores or audit all confidence intervals.'},indent=2))
