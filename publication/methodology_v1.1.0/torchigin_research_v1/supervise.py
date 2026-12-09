"""One supervised foreground run with monitored memory and output targets."""
import json,os,subprocess,sys,time
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R.parent/'bitcoin_research_v1'))
from supervisor import working_set
out=R/'run_TOR-016-001';out.mkdir(exist_ok=False);start=time.monotonic();peak=0;reason=None
with (out/'worker.log').open('wb') as log:
    p=subprocess.Popen([sys.executable,str(R/'experiment.py')],stdout=log,stderr=subprocess.STDOUT,env={**os.environ,'MP_OUTPUT':str(out)})
    while p.poll() is None:
        rss=working_set(p);peak=max(peak,rss or 0);size=sum(q.stat().st_size for q in out.rglob('*') if q.is_file())
        if rss is None:reason='memory sampling unavailable'
        elif rss>2*1024**3:reason='memory target'
        elif size>512*1024**2:reason='output target'
        elif time.monotonic()-start>600:reason='timeout'
        if reason:p.terminate();p.wait(timeout=10);break
        time.sleep(.2)
res={'state':'interrupted' if reason else ('completed' if p.returncode==0 else 'failed'),'reason':reason,'exit_code':p.returncode,'seconds':time.monotonic()-start,'sampled_peak_working_set_bytes':peak,'output_bytes_before_summary':sum(q.stat().st_size for q in out.rglob('*') if q.is_file())}
(out/'supervisor.json').write_text(json.dumps(res,indent=2)+'\n',encoding='utf-8');print(json.dumps(res))
