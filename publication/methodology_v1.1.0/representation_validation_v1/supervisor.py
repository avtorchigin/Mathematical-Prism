"""Run frozen search with timeout, retaining per-task checkpoints."""
import os,subprocess,sys,time
from pathlib import Path
p=Path(__file__).resolve().parent; start=time.monotonic()
with (p/'RUN_LOG.txt').open('w',encoding='utf-8') as out:
    process=subprocess.Popen([sys.executable,str(p/'search.py')],stdout=out,stderr=subprocess.STDOUT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
    try: result=process.wait(timeout=300)
    except subprocess.TimeoutExpired: process.kill(); process.wait(); result='timeout; checkpoints retained'
    out.write('\nsupervisor=%s seconds=%s\n'%(result,time.monotonic()-start))
if result!=0: raise SystemExit('See RUN_LOG.txt')
