"""Optional addendum: additional locked exposures after loss before feedback.
python lag_check.py (stdlib; keep certify.py beside it).
"""
import contextlib, io, itertools, json
from functools import lru_cache
with contextlib.redirect_stdout(io.StringIO()):
    from certify import ends,risk,INF,t7
@lru_cache(None)
def complete(prefix):
    if len(prefix)==7:return risk(prefix,t7)
    v=INF
    for k in range(3):v=ends(v,complete(prefix+(k,)),min)
    return v
def solve(lag):
    best=INF
    for b in itertools.product(range(3),repeat=7):
        # Before erasure notification actions have to match the no-loss path.
        cur=risk(b,t7)
        if cur[0]>=best[1]:continue
        for e in range(7):
            h=list(b[:min(7,e+lag+1)])
            h[e]=-1
            cur=ends(cur,complete(tuple(h)),max)
        best=ends(cur,best,min)
    return None if best==INF else best
print(json.dumps({str(k):solve(k) for k in range(7)}))
