"""Supervise one bounded pilot; retain completed checkpoints on timeout."""
import json, os, subprocess, sys, time
from pathlib import Path
here=Path(__file__).resolve().parent
env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
started=time.monotonic()
with (here/'RUN_LOG.txt').open('w',encoding='utf-8') as log:
    process=subprocess.Popen([sys.executable,str(here/'pilot.py')],stdout=log,stderr=subprocess.STDOUT,env=env)
    try: result=process.wait(timeout=300)
    except subprocess.TimeoutExpired:
        process.kill(); process.wait(); result='timeout; checkpoints preserved'
    log.write('\nSupervisor status: '+str(result)+'; elapsed seconds: '+str(time.monotonic()-started)+'\n')
if result != 0: raise SystemExit('Pilot did not finish; inspect RUN_LOG.txt and checkpoints')
