"""Frozen TASK-013 synthetic-only independent validation and complementarity."""
import json,math,os,platform,sys,time
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent;OUT=Path(os.environ['MP_OUTPUT'])
sys.path.insert(0,str(R.parent/'pattern_visibility_v1'))
from generators import periodic,arch_pair
from detectors import represent,score
def save(name,obj):
    raw=(json.dumps(obj,indent=2,allow_nan=False)+'\n').encode()
    if len(raw)>128*1024**2:raise ValueError('serialization cap')
    (OUT/name).write_bytes(raw)
def ci(k,n):
    z=1.959963984540054;p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [max(0,c-h),min(1,c+h)]
def paired(a,b):
    d=np.asarray(a,dtype=float)-np.asarray(b,dtype=float);m=float(d.mean());se=math.sqrt(max(0,float(np.mean(d*d))-m*m)/len(d));return {'difference':m,'approx_95':[max(-1,m-1.95996398454*se),min(1,m+1.95996398454*se)],'n':len(d),'discordant_a_only':int(np.sum(d==1)),'discordant_b_only':int(np.sum(d==-1))}
def methods(task):
    reps=['raw','symbol'] if task=='SYN-001' else ['raw','signed_log'];base=4 if task=='SYN-001' else 1
    return [(rep,k,list(range(base,base+k))) for rep in reps for k in (1,8)]
def old_validation():
    old=json.loads((R.parent/'pattern_visibility_v1/run_PVM-001/results.json').read_text(encoding='utf-8'));ths={q['condition']:q['thresholds'] for q in old['calibration']};rng=np.random.default_rng(130031);out=[];times={};count=0
    for task in ('SYN-001','SYN-003'):
      for n in (128,512):
       for sigma in (.5,1.0):
        for strength in ((.4,.8) if task=='SYN-001' else (.25,.65)):
         key=f'{task}|N={n}|noise={sigma}|strength={strength}';ms=methods(task);arr={f'{a}:{k}':{'positive':[],'negative':[]} for a,k,_ in ms};timing={f'{a}:{k}':0 for a,k,_ in ms};rep_time={a:0 for a,_,_ in ms}
         for i in range(400):
            if task=='SYN-001':pos=periodic(rng,n,sigma,strength,True);neg=periodic(rng,n,sigma,strength,False);count+=2
            else:pos,neg=arch_pair(rng,n,sigma,strength);count+=2
            for label,x in (('positive',pos),('negative',neg)):
              for rep in rep_time:
                t=time.perf_counter_ns();y=represent(x,rep);rep_time[rep]+=time.perf_counter_ns()-t
                for rr,k,lags in ms:
                    if rr!=rep:continue
                    t=time.perf_counter_ns();s=score(y,lags,task=='SYN-003');timing[f'{rep}:{k}']+=time.perf_counter_ns()-t;arr[f'{rep}:{k}'][label].append(float(s))
         cells=[]
         for rep,k,_ in ms:
            m=f'{rep}:{k}';threshold=ths[key][m];pos=[s>threshold for s in arr[m]['positive']];neg=[s>threshold for s in arr[m]['negative']];tp=sum(pos);fp=sum(neg)
            cells.append({'method':m,'threshold':threshold,'detected':tp,'false_positives':fp,'n':400,'detection':tp/400,'detection_ci':ci(tp,400),'fpr':fp/400,'fpr_ci':ci(fp,400)})
         alternative='symbol' if task=='SYN-001' else 'signed_log';differences={}
         for k in (1,8):
            a=f'raw:{k}';b=f'{alternative}:{k}';differences[str(k)]={label:paired([s>ths[key][a] for s in arr[a][label]],[s>ths[key][b] for s in arr[b][label]]) for label in ('positive','negative')}
         out.append({'condition':key,'task':task,'n':n,'noise':sigma,'strength':strength,'cells':cells,'paired_raw_minus_alternative':differences,'scores':arr,'representation_ns':rep_time,'detector_ns':timing,'representation_calls_per_rep':800,'detector_calls_per_method':800});save('partial-validation.json',out)
    return out,count
def syn009(rng,n,sigma,a,P,V):
    z=rng.normal(size=n);noise=rng.normal(size=n);phi=rng.uniform(0,2*np.pi);u=np.empty(n);h=1.0
    for t in range(n):u[t]=math.sqrt(h)*z[t];h=1-V*a+V*a*u[t]*u[t]
    return u+P*a*np.sin(2*np.pi*np.arange(n)/16+phi)+sigma*noise
def corr(a,b):
    a=a-a.mean();b=b-b.mean();den=math.sqrt(float(np.dot(a,a)*np.dot(b,b)));return abs(float(np.dot(a,b))/den) if den else 0.
def features(x):
    y=np.sign(x)*np.log1p(abs(x));r={}
    for rep,z in (('raw',x),('signed_log',y)):
        v=z-z.mean();ft=np.fft.rfft(v);power=abs(ft)**2;r[rep+'_pA']=float(power[len(z)//16]/(np.sum(power[1:]) or 1));mag=abs(z);r[rep+'_vA']=corr(mag[:-1],mag[1:])
    r['raw_pB']=corr(x[:-16],x[16:]);mag=abs(x);r['raw_vB']=corr(mag[:-2],mag[2:]);return r
def complementarity():
    calrng=np.random.default_rng(130032);evrng=np.random.default_rng(130033);results=[];count=0
    for n in (128,512):
     for sigma in (.5,1.0):
      for a in (.3,.7):
       t=time.monotonic();cal={};evaluation={};classes=('00','10','01','11')
       for cl in classes:
        cal[cl]=[features(syn009(calrng,n,sigma,a,int(cl[0]),int(cl[1]))) for _ in range(800)];count+=800
       thresholds={}
       for target,null in (('p','01'),('v','10')):
        for rep in ('raw','signed_log'):
         key=rep+'_'+target+'A';values=[q[key] for q in cal[null]];thresholds[key+'_individual']=float(np.quantile(values,.975,method='higher'));thresholds[key+'_branch']=float(np.quantile(values,.9875,method='higher'))
        key='raw_'+target+'B';thresholds[key+'_branch']=float(np.quantile([q[key] for q in cal[null]],.9875,method='higher'))
       def predictions(f):
        out={}
        for target in ('p','v'):
         r='raw_'+target+'A';s='signed_log_'+target+'A';b='raw_'+target+'B'
         out[target]={'raw':f[r]>thresholds[r+'_individual'],'signed_log':f[s]>thresholds[s+'_individual'],'combined':f[r]>thresholds[r+'_branch'] or f[s]>thresholds[s+'_branch'],'raw_budget':f[r]>thresholds[r+'_branch'] or f[b]>thresholds[b+'_branch']}
        return out
       def recall(cl,rep):return sum(predictions(v)[t][rep] for v in cal[cl] for t in ('p','v'))/(len(cal[cl])*2)
       cal_scores={r:recall('11',r) for r in ('raw','signed_log')};selected=max(('raw','signed_log'),key=lambda r:(cal_scores[r],r=='raw'))
       for cl in classes:
        evaluation[cl]=[]
        for _ in range(400):
            f=features(syn009(evrng,n,sigma,a,int(cl[0]),int(cl[1])));evaluation[cl].append({'features':f,'decisions':predictions(f)})
        count+=400
       metrics=[]
       for target,null in (('p','01'),('v','10')):
        for method in ('raw','signed_log','combined','raw_budget'):
            pos=[q['decisions'][target][method] for q in evaluation['11']];neg=[q['decisions'][target][method] for q in evaluation[null]];tp=sum(pos);fp=sum(neg)
            metrics.append({'target':target,'method':method,'detected':tp,'power':tp/400,'power_ci':ci(tp,400),'false_positives':fp,'fpr':fp/400,'fpr_ci':ci(fp,400)})
        for other in (selected,'raw_budget'):
            one=[q['decisions'][target]['combined'] for q in evaluation['11']];two=[q['decisions'][target][other] for q in evaluation['11']];metrics.append({'target':target,'method':'combined_minus_'+other,**paired(one,two)})
       anyfalse={}
       for method in ('raw','signed_log','combined','raw_budget'):
        k=sum(any(q['decisions'][t][method] for t in ('p','v')) for q in evaluation['00']);anyfalse[method]={'count':k,'rate':k/400,'ci':ci(k,400)}
       results.append({'n':n,'noise':sigma,'strength':a,'thresholds':thresholds,'calibration_recall':cal_scores,'best_individual':selected,'metrics':metrics,'any_false_on_00':anyfalse,'evaluation':evaluation,'elapsed_seconds_with_generation':time.monotonic()-t});save('partial-complementarity.json',results)
    return results,count
def main():
    start=time.monotonic();v,n1=old_validation();c,n2=complementarity();save('results.json',{'run_id':'PVM-002','validation':v,'complementarity':c,'generation_units_recorded':n1+n2,'generation_units_conservative':16000+n2,'worker_seconds':time.monotonic()-start,'seeds':[130031,130032,130033],'platform':platform.platform(),'python':sys.version,'numpy':np.__version__,'bitcoin':'not accessed'})
if __name__=='__main__':main()
