"""Registered bounded DET-002-style lag search, with array-only inputs."""
import numpy as np
def represent(x,kind):
    if kind=='raw':return x.copy()
    if kind=='symbol':return np.where(x>=0,1.0,-1.0)
    if kind=='signed_log':return np.sign(x)*np.log1p(np.abs(x))
    raise ValueError('incompatible representation')
def score(y,lags,magnitude):
    if magnitude:y=np.abs(y)
    vals=[]
    for k in lags:
        a=y[:-k];b=y[k:];a=a-a.mean();b=b-b.mean();den=np.sqrt(np.dot(a,a)*np.dot(b,b))
        vals.append(abs(float(np.dot(a,b)/den)) if den else 0.0)
    return max(vals)
