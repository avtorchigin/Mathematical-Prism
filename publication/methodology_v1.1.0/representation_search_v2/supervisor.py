"""Run the frozen experiment with a wall-clock timeout."""
import os, subprocess, sys, time
from pathlib import Path
p=Path(__file__).resolve().parent; start=time.monotonic()
with (p/'RUN_LOG.txt').open('w',encoding='utf-8') as out:
    child=subprocess.Popen([sys.executable,str(p/'experiment.py')],stdout=out,stderr=subprocess.STDOUT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
    try: result=child.wait(timeout=300)
    except subprocess.TimeoutExpired: child.kill(); child.wait(); result='timeout; checkpoints retained'
    out.write('\nsupervisor=%s seconds=%s\n'%(result,time.monotonic()-start))
if result!=0: raise SystemExit('See RUN_LOG.txt and saved checkpoints')
