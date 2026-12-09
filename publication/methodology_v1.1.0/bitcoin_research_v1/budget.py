"""Persistent conservative reservations for bounded research runs."""
import json
import math
import sqlite3
import time
from pathlib import Path

LIMITS = {"candidates": 10000, "surrogates": 1000, "seconds": 3600, "output_bytes": 512*1024*1024, "observations": 20000, "representations": 16, "matrix_dim": 2048, "memory_bytes": 2*1024**3}
CUMULATIVE = ("candidates", "surrogates", "seconds", "output_bytes")

class Budget:
    def __init__(self, path):
        self.path=Path(path)
        self.db=sqlite3.connect(str(path), timeout=10, isolation_level=None)
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.execute('CREATE TABLE IF NOT EXISTS reservations (run_id TEXT PRIMARY KEY, state TEXT NOT NULL, maximum TEXT NOT NULL, actual TEXT, created REAL NOT NULL)')
        self.db.execute('CREATE TABLE IF NOT EXISTS history (run_id TEXT PRIMARY KEY, details TEXT NOT NULL)')

    def record_history(self, run_id, details):
        """Record earlier project runs separately from this task's budget scope."""
        self.db.execute('INSERT INTO history VALUES(?,?)',(run_id,json.dumps(details,sort_keys=True)))

    def reserve(self, run_id, maximum):
        if not run_id or set(maximum)-set(CUMULATIVE): raise ValueError('invalid reservation')
        req={k:maximum.get(k,0) for k in CUMULATIVE}
        if any(type(v) not in (int,float) or not math.isfinite(v) or v<0 for v in req.values()): raise ValueError('invalid budget amount')
        self.db.execute('BEGIN IMMEDIATE')
        try:
            total={k:0 for k in CUMULATIVE}
            for state, maximum_json, actual_json in self.db.execute('SELECT state,maximum,actual FROM reservations'):
                # Unsettled reservations remain fully charged after an interruption.
                values=json.loads(actual_json if state=='complete' else maximum_json)
                for k in total: total[k]+=values[k]
            if any(total[k]+req[k]>LIMITS[k] for k in CUMULATIVE): raise ValueError('aggregate budget exhausted')
            self.db.execute('INSERT INTO reservations VALUES(?,?,?,?,?)',(run_id,'reserved',json.dumps(req),None,time.time()))
            self.db.execute('COMMIT')
        except Exception:
            self.db.execute('ROLLBACK'); raise
        return req

    def settle(self, run_id, actual):
        if set(actual)!=set(CUMULATIVE): raise ValueError('all actual counters required')
        self.db.execute('BEGIN IMMEDIATE')
        try:
            row=self.db.execute('SELECT state,maximum FROM reservations WHERE run_id=?',(run_id,)).fetchone()
            if not row or row[0]!='reserved': raise ValueError('reservation not active')
            maximum=json.loads(row[1])
            if any(type(actual[k]) not in (int,float) or not math.isfinite(actual[k]) or actual[k]<0 or actual[k]>maximum[k] for k in CUMULATIVE): raise ValueError('actual exceeds reservation')
            self.db.execute('UPDATE reservations SET state=?,actual=? WHERE run_id=?',('complete',json.dumps(actual),run_id))
            self.db.execute('COMMIT')
        except Exception:
            self.db.execute('ROLLBACK'); raise

    def rows(self):
        return list(self.db.execute('SELECT run_id,state,maximum,actual FROM reservations ORDER BY created,run_id'))
