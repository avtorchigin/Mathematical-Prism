"""Synthetic generators; detector interfaces receive arrays only."""
import math
import numpy as np
def periodic(rng,n,sigma,strength,positive):
    eps=rng.normal(size=n); noise=np.empty(n);noise[0]=eps[0]
    for i in range(1,n):noise[i]=.6*noise[i-1]+.8*eps[i]
    phase=rng.uniform(0,2*math.pi)
    return sigma*noise+(strength*np.sin(2*math.pi*np.arange(n)/7+phase) if positive else 0)
def arch_pair(rng,n,sigma,strength):
    x=np.empty(n);var=1.0;z=rng.normal(size=n)
    for i in range(n):
        x[i]=math.sqrt(var)*z[i];var=1-strength+strength*x[i]*x[i]
    return x+sigma*rng.normal(size=n),rng.permutation(x)+sigma*rng.normal(size=n)
