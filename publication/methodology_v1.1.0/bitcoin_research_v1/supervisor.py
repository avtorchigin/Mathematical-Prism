"""Supervise one cooperative worker under persistent resource reservations."""
import argparse
import ctypes
import json
import os
import subprocess
import time
from pathlib import Path
from budget import Budget, LIMITS

def working_set(process):
    if os.name != 'nt':
        try:
            fields=Path(f'/proc/{process.pid}/status').read_text().splitlines()
            return int(next(x.split()[1] for x in fields if x.startswith('VmRSS:')))*1024
        except (OSError,StopIteration,ValueError): return None
    from ctypes import wintypes
    class Counters(ctypes.Structure):
        _fields_=[('cb',wintypes.DWORD),('faults',wintypes.DWORD),('peak',ctypes.c_size_t),('current',ctypes.c_size_t),('q1',ctypes.c_size_t),('q2',ctypes.c_size_t),('q3',ctypes.c_size_t),('q4',ctypes.c_size_t),('page',ctypes.c_size_t),('peakpage',ctypes.c_size_t)]
    counters=Counters(); counters.cb=ctypes.sizeof(counters)
    psapi=ctypes.windll.psapi; psapi.GetProcessMemoryInfo.argtypes=[ctypes.c_void_p,ctypes.c_void_p,wintypes.DWORD]
    return counters.peak if psapi.GetProcessMemoryInfo(int(process._handle),ctypes.byref(counters),counters.cb) else None

def supervise(ledger, run_id, output, reservation, command):
    output=Path(output); output.mkdir(parents=True,exist_ok=False)
    ledger.reserve(run_id,reservation)
    start=time.monotonic(); peak=0; reason=None
    # Worker has a private output directory and must enforce its candidate reservation cooperatively.
    with (output/'worker.log').open('xb') as log:
        proc=subprocess.Popen(command,stdout=log,stderr=subprocess.STDOUT,env={**os.environ,'MP_OUTPUT':str(output.resolve()),'MP_CANDIDATE_BUDGET':str(reservation.get('candidates',0)),'MP_SURROGATE_BUDGET':str(reservation.get('surrogates',0))})
        while proc.poll() is None:
            elapsed=time.monotonic()-start
            size=sum(p.stat().st_size for p in output.rglob('*') if p.is_file())
            rss=working_set(proc)
            if rss is None: reason='memory_monitor_unavailable'
            else: peak=max(peak,rss)
            if elapsed>=reservation.get('seconds',0): reason='wall_clock_limit'
            if size>reservation.get('output_bytes',0): reason='output_limit'
            if peak>LIMITS['memory_bytes']: reason='memory_limit'
            if reason:
                proc.terminate()
                try: proc.wait(timeout=2)
                except subprocess.TimeoutExpired: proc.kill(); proc.wait()
                break
            time.sleep(.05)
    elapsed=time.monotonic()-start
    size=sum(p.stat().st_size for p in output.rglob('*') if p.is_file())
    if elapsed>reservation.get('seconds',0): reason=reason or 'wall_clock_limit'
    if size>reservation.get('output_bytes',0): reason=reason or 'output_limit'
    if peak>LIMITS['memory_bytes']: reason=reason or 'memory_limit'
    result={'run_id':run_id,'state':'interrupted' if reason else ('complete' if proc.returncode==0 else 'failed'),'reason':reason,'returncode':proc.returncode,'seconds':elapsed,'peak_working_set_bytes':peak,'output_bytes_before_summary':size,'candidate_charge':reservation.get('candidates',0),'surrogate_charge':reservation.get('surrogates',0)}
    raw=(json.dumps(result,indent=2)+'\n').encode()
    if size+len(raw)<=reservation.get('output_bytes',0): (output/'supervisor.json').write_bytes(raw)
    # On a limit, failure, crash, or ambiguous accounting, retain the entire reservation.
    if result['state']=='complete' and elapsed<=reservation.get('seconds',0) and size+len(raw)<=reservation.get('output_bytes',0):
        ledger.settle(run_id,{'candidates':reservation.get('candidates',0),'surrogates':reservation.get('surrogates',0),'seconds':elapsed,'output_bytes':size+len(raw)})
    return result

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--ledger',required=True); parser.add_argument('--run-id',required=True); parser.add_argument('--output',required=True); parser.add_argument('--reservation',required=True); parser.add_argument('command',nargs=argparse.REMAINDER)
    args=parser.parse_args(); command=args.command[1:] if args.command[:1]==['--'] else args.command
    if not command: raise ValueError('worker command required')
    print(json.dumps(supervise(Budget(args.ledger),args.run_id,args.output,json.loads(args.reservation),command)))

if __name__=='__main__': main()
