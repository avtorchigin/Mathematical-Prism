"""Frozen bounded exact expression search using the historical typed interpreter."""
import collections,json,os,platform,sys,time
from pathlib import Path
R=Path(__file__).resolve().parent;OUT=Path(os.environ['MP_OUTPUT'])
sys.path.insert(0,str(R.parent/'research_engine_v2_2'))
import candidate_generator as cg
from representations import encode
def save(name,obj):
    raw=(json.dumps(obj,indent=2,allow_nan=False)+'\n').encode()
    if len(raw)>64*1024**2:raise RuntimeError('output cap')
    (OUT/name).write_bytes(raw)
def powof(n,b):
    while n>1 and n%b==0:n//=b
    return n==1
def target(n):return {'EXB-001':powof(n,2),'EXB-002':powof(n,3),'EXB-003':n%3==0}
def operations(node):
    c=collections.Counter()
    def go(t):
        c[t[0]]+=1
        for a in t[1:]:
            if isinstance(a,tuple) and a and isinstance(a[0],str):go(a)
    go(node);return dict(sorted(c.items()))
def main():
    start=time.monotonic();ncall=0;rows=[];enc_ns={};eval_ns={};anchors=[('eq',('count',1),('const',1)),('and',('eq',('count',1),('const',1)),('eq',('count',2),('const',0)))];training=list(range(1,97));holdout=list(range(97,257));adv=sorted(set(range(257,1025))|{b**k+d for b in (2,3) for k in range(1,13) for d in (-1,0,1) if b**k+d>0});alln=sorted(set(training+holdout+adv));labels={n:target(n) for n in alln};selected={}
    for base in (2,3,10):
        candidates=cg.generate(base);ids=[]
        for a in anchors:
            i=cg.identifier(a)
            if i in candidates and i not in ids:ids.append(i)
        for i in sorted(candidates):
            if len(ids)==184:break
            if i not in ids:ids.append(i)
        if len(ids)!=184:raise RuntimeError('candidate count')
        selected[str(base)]=ids;t=time.perf_counter_ns();digits={n:encode(n,base) for n in alln};enc_ns[str(base)]=time.perf_counter_ns()-t;eval_ns[str(base)]=0
        for ident in ids:
            tree=candidates[ident];train=[];t=time.perf_counter_ns()
            for n in training:
                if ncall>=1000000:save('partial.json',{'reason':'evaluation cap','calls':ncall,'candidates':rows});return
                train.append(cg.evaluate(tree,n,digits[n]));ncall+=1
            eval_ns[str(base)]+=time.perf_counter_ns()-t
            tests={}
            for key in ('EXB-001','EXB-002','EXB-003'):
                mismatches=[n for n,v in zip(training,train) if v!=labels[n][key]];d={'training_mismatches':len(mismatches),'first_training_mismatch':mismatches[0] if mismatches else None,'holdout_mismatches':None,'adversarial_mismatches':None,'first_holdout_counterexample':None,'first_adversarial_counterexample':None}
                if not mismatches:
                    for name,nums in (('holdout',holdout),('adversarial',adv)):
                        bad=[];t=time.perf_counter_ns()
                        for n in nums:
                            if ncall>=1000000:save('partial.json',{'reason':'evaluation cap','calls':ncall,'candidates':rows});return
                            v=cg.evaluate(tree,n,digits[n]);ncall+=1
                            if v!=labels[n][key]:bad.append(n)
                        eval_ns[str(base)]+=time.perf_counter_ns()-t;d[name+'_mismatches']=len(bad);d['first_'+name+'_counterexample']=bad[0] if bad else None
                tests[key]=d
            rows.append({'base':base,'candidate_id':ident,'ast':tree,'nodes':cg.complexity(tree),'depth':cg.depth(tree),'primitive_counts':operations(tree),'tests':tests})
        save('partial.json',{'completed_bases':list(selected),'calls':ncall,'candidates':rows})
    summaries=[]
    for base in (2,3,10):
        for key in ('EXB-001','EXB-002','EXB-003'):
            fits=[r for r in rows if r['base']==base and r['tests'][key]['training_mismatches']==0];fits.sort(key=lambda r:(r['nodes'],r['depth'],r['candidate_id']));summaries.append({'base':base,'benchmark':key,'training_fit_count':len(fits),'shortest_training_fit_id':fits[0]['candidate_id'] if fits else None,'shortest_training_fit_ast':fits[0]['ast'] if fits else None,'nodes':fits[0]['nodes'] if fits else None,'depth':fits[0]['depth'] if fits else None,'shortest_fit_tests':fits[0]['tests'][key] if fits else None,'verified_status':'finite only; individual proofs require exact AST match'})
    save('results.json',{'run_id':'SC-001','training':{'start':1,'end':96},'holdout':{'start':97,'end':256},'adversarial_numbers':adv,'base_candidate_ids':selected,'candidates':rows,'summaries':summaries,'interpreter_calls':ncall,'encoding_time_ns':enc_ns,'evaluation_time_ns':eval_ns,'encoded_objects_per_base':len(alln),'worker_seconds':time.monotonic()-start,'python':sys.version,'platform':platform.platform(),'training_labels_checked_per_candidate':3,'bitcoin':'not accessed'})
if __name__=='__main__':main()
