"""Reproduce phase-cycle limits. Python 3 and NumPy. No external data or GPU."""
import itertools, math, json
from functools import lru_cache
import numpy as np
C=(1.,-.5,-.5); S=(0.,math.sqrt(3)/2,-math.sqrt(3)/2)
def risk(q,t):
    # Absolute variance of the worst linear unit projection of fitted (c,s);
    # units: per-frame IID intensity-noise variance. -1 marks a known erased frame.
    vs=[]
    for k in range(3):
        x=[w for g,w in zip(q,t) if g==k]
        if x==[0]: vs.append(1.); continue
        if len(x)<2: return math.inf
        h=sum(z*z for z in x); vs.append(h/(len(x)*h-sum(x)**2))
    a,b,c=vs
    z=((a-b)**2+(b-c)**2+(c-a)**2)/2
    return 2/9*(a+b+c+math.sqrt(z))
def lose(q,i): return q[:i]+(-1,)+q[i+1:]
t9=tuple(range(-4,5)); t7=tuple(range(-3,4))
fixed=list(sorted(set(itertools.permutations((0,1,2)*3))))
def fixedscore(q): return max(risk(lose(q,i),t9) for i in range(9))
best9=min((fixedscore(p),p) for p in fixed)
@lru_cache(None)
def dp(q,rem):
    if len(q)==7: return (risk(q,t7),-1)
    erased=dp(q+(-1,),False)[0] if rem else -1.
    return min((max(dp(q+(k,),rem)[0],erased),k) for k in range(3))
cost,_=dp((),True)
def action_path(del_idx):
    obs=(); emitted=()
    for i in range(7):
        _,k=dp(obs,-1 not in obs)
        emitted+=(k,)
        obs+=(-1 if i==del_idx else k,)
    return emitted,obs
def direct(q,t,angles=None):
    """Independent 6-coefficient design solution, handles identifiable contrasts even if rank-deficient."""
    k=np.array(q); good=k>=0
    phase=(np.arange(3)*2*np.pi/3 if angles is None else angles)[k[good]]
    x=np.stack([np.ones(sum(good)),np.cos(phase),np.sin(phase)],axis=1)
    H=np.hstack([x,x*np.asarray(t)[good,None]])
    target=np.eye(6)[1:3]
    w=target@np.linalg.pinv(H)
    if not np.allclose(w@H,target,atol=1e-8,rtol=0): return math.inf
    return np.linalg.eigvalsh(w@w.T)[-1]
paths=[]
for i in range(-1,7):
    em,obs=action_path(i)
    direct_r=direct(obs,t7)
    assert abs(direct_r-risk(obs,t7))<1e-10
    assert direct_r<=cost+1e-10
    paths.append(dict(erasure=None if i<0 else i+1,emitted=''.join(map(str,em)),risk=direct_r))
for i in range(9):
    q=lose(best9[1],i);assert abs(direct(q,t9)-risk(q,t9))<1e-10
def late_score(p):
    # If first 6 already valid, frame 7 may fail; it cannot make fit worse.
    cases=[risk(p,t7[:6])]
    for i in range(6): cases.append(risk(lose(p,i)+(p[i],),t7))
    return max(cases)
best_late=min((late_score(p),p) for p in sorted(set(itertools.permutations((0,1,2)*2))))
# Honest check when not restricted to 3 calibrated templates:
# best fixed order of 7 equally spaced phases, all distinct, per-frame 6-parameter LS fits.
# Batching speeds the 5,040 policies times 7 possible omissions.
angles=np.arange(7)*2*np.pi/7
order=np.array(list(itertools.permutations(range(7))))
x=np.stack([np.ones(order.shape),np.cos(angles[order]),np.sin(angles[order])],axis=2)
H=np.concatenate([x,x*np.asarray(t7)[None,:,None]],axis=2)
target=np.eye(6)[1:3]
scores=np.zeros(len(order))
for e in range(7):
    h=np.delete(H,e,axis=1)
    w=target@np.linalg.pinv(h); ident=np.max(abs(w@h-target),axis=(1,2))<1e-7
    r=np.linalg.eigvalsh(w@np.swapaxes(w,1,2))[:,-1]
    scores=np.maximum(scores,np.where(ident,r,np.inf))
j=np.argmin(scores)
assert abs(scores[j]-max(direct(lose(tuple(order[j]),i),t7,angles) for i in range(7)))<1e-8
print(json.dumps({'fixed_9_templates3_count':len(fixed),'fixed_9_best_order':best9[1],
 'fixed_9_best_risk':best9[0],'fixed_9_ABCx3_risk':fixedscore((0,1,2)*3),
 'feedback_7_best_risk':cost,'feedback_7_branches':paths,
 'delay_repair_to_frame7_best_risk':best_late[0],
 'fixed_7_distinct_templates_best_risk':scores[j],
 'fixed_7_distinct_templates_best_order':order[j].tolist()},indent=2))

