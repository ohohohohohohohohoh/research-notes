"""Supplementary numerical experiments, not a proof. Requires NumPy.
Run python check_stream.py in the same folder as verify.wl.
All tokens have scalar keys, queries in [-1,1] and values in [-1,1]^128.
Only the running summaries are counted as retained state. The test harness
keeps the raw input separately to compute the float64 reference.
"""
import numpy as np
from pathlib import Path

def nodes5():
    u = np.cos((2*np.arange(5)+1)*np.pi/10)
    u[2] = 0.0
    return u

def stream(k, v, q, times, typ):
    # The query interpolation coefficients are computed locally in float64.
    u = nodes5()
    gram = np.exp(np.outer(u, u))
    sums = np.zeros((5, v.shape[1]), dtype=typ)
    mass = np.zeros(4, dtype=typ)
    err = []
    for i,(ki,vi) in enumerate(zip(k,v),1):
        z = np.exp(u*ki).astype(typ)
        sums += z[:,None]*vi.astype(typ)[None,:]
        mass += z[[0,1,3,4]]
        if i in times:
            weights = np.exp(q[i-1]*k[:i])
            ref = weights @ v[:i] / weights.sum()
            a = np.linalg.solve(gram, np.exp(q[i-1]*u)).astype(typ)
            den = np.insert(mass,2,i)
            out = (a @ sums)/(a @ den)
            err.append(np.max(np.abs(ref-out)))
    return max(err)

def main():
    n,d=4096,128
    rng=np.random.default_rng(20261214)
    times=set(range(64,n+1,64))
    k=rng.uniform(-1,1,n)
    v=rng.uniform(-1,1,(n,d))
    q=rng.uniform(-1,1,n)
    lines=[f"NumPy {np.__version__}. T={n}, d={d}, tested {len(times)} prefixes per case. Seed 20261214.",
           "Max absolute error vs float64 dense causal softmax; includes current pair."]
    for label,keys,vals,queries in [
        ("uniform", k,v,q),
        ("alternating endpoints",(-1.)**np.arange(n),(-1.)**np.arange(n)[:,None]*np.ones((1,d)),np.ones(n)),
    ]:
        for typ in [np.float64,np.float32]:
            e=stream(keys,vals,queries,times,typ)
            lines.append(f"{label:24} {typ.__name__:10} {e:.9e}")
            assert np.isfinite(e) and e<3e-4
    lines.append("Query coefficients computed in float64 then cast. No hardware speed or real model measured.")
    raw='\n'.join(lines)+'\n'
    print(raw)
    Path(__file__).with_name("stream_results.txt").write_text(raw,encoding="utf-8")

if __name__=='__main__':
    main()
