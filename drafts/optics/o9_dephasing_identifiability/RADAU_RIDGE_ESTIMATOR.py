"""AI-assisted reproducibility companion: synthetic fixed-axis dephasing diagnostic.
Python 3 + NumPy only.
No device reads, hardware data, or network. Use one BLAS thread."""
from fractions import Fraction as F
from itertools import product
import json, math, platform
import numpy as np

SEED, ETA, ALPHA, CONF = 122307, .5, .25, .05
rng = np.random.default_rng(SEED)
V = np.ones(3)
IDX = np.add.outer(np.arange(3),np.arange(3))

def fit(m, t1, ell):
    # eig floor fallback only used off confidence event / rounding; record count.
    B=m[IDX] + 4*ell*np.eye(3)
    eig_min=np.linalg.eigvalsh(B)[0]
    if eig_min < ell:
        B=B+np.eye(3)*(ell-eig_min)
    top=1.0/(V@np.linalg.solve(B,V))
    b=np.clip(top,0,1-ALPHA)
    return b, float(np.clip(1-(1-t1)/(1-b),0,1)), eig_min < ell*(1-1e-12)

def fixture(H, b, lam, wt):
    L,W=np.array(lam),np.array(wt)
    M=lambda u:b+(1-b)*np.dot(W,np.exp(-u*L))
    tau=H/4
    times=[j*tau for j in range(1,5)]
    obs=list(dict.fromkeys(times+[1.]))
    true=float(np.dot(W,np.exp(-L)))
    return times,obs,np.array([M(t) for t in obs]),true

models=[
 ('balanced-fast-short',1,.4,[.4,2.2],[.45,.55]),
 ('balanced-fast-long',8,.4,[.4,2.2],[.45,.55]),
 ('coalescent',4,.3,[.400,.401],[.45,.55]),
 ('mixed-slow-short',1,.4,[.01,1.0],[.4,.6]),
 ('mixed-slow-long',40,.4,[.01,1.0],[.4,.6]),
 ('both-slow-short',1,.6,[.025,.047],[.6,.4]),
 ('one-mobile',4,.3,[.25],[1.]),
 ('zero-offset',4,0,[.2,1.2],[.6,.4])]
out=[]
for name,H,b,L,W in models:
    times,obs,pop,T=fixture(H,b,L,W)
    for n in (2000,20000):
        ell=math.sqrt(2*math.log(2*len(obs)/CONF)/n)/ETA
        ys=(2*rng.binomial(n,(1+ETA*pop)/2,size=(300,len(pop)))/n-1)/ETA
        errors=[]; good=cert_viol=0; obs_under=spd=0
        for y in ys:
            m=np.array([1.]+[y[obs.index(t)] for t in times]); f1=y[obs.index(1.)]
            be,pred,fallback=fit(m,f1,ell)
            spd+=bool(fallback)
            signal=float(np.clip(1-f1,0,1))
            late=float(np.clip(m[-1],0,1-ALPHA))
            preds=[pred,1-signal,np.clip(1-signal/(1-late),0,1)]
            errors.append(np.abs(np.array(preds)-T))
            event=np.max(abs(y-pop))<=ell
            good+=int(event); cert_viol+=int(event and be<b-1e-10); obs_under+=int(be<b-1e-10)
        errs=np.array(errors)
        out.append(dict(name=name,n=n,ell=round(ell,6),MAE=list(np.round(errs.mean(axis=0),6)),q90_abs_ridge=round(np.quantile(errs[:,0],.90),6),covered=good,b_viol=cert_viol,b_under_all=obs_under,fallbacks=spd))
# Adversarial deterministic moment-noise corners: M0 known exactly; all 16 corners.
corners=0; violation=0; maxfrac=0.
for name,H,b,L,W in models:
    t,obs,p,T=fixture(H,b,L,W)
    m0=np.array([1.]+[p[obs.index(u)] for u in t]); tau=H/4
    x=np.exp(-tau*np.array(L)); x1=x[0]; x2=x[-1]
    coeff=np.array([x1*x2,-(x1+x2),1.])/((1-x1)*(1-x2))
    for ell in (1e-8,1e-4,.01):
      for signs in product((-1,1),repeat=4):
        m=m0+np.r_[0.,np.array(signs)*ell]
        be,_,_=fit(m,p[obs.index(1.)],ell)
        ub=7*ell*np.dot(coeff,coeff)
        corners+=1; violation+=int(be<b-1e-10 or be>b+ub+1e-10)
        maxfrac=max(maxfrac,float((be-b)/ub))
# Exact 3-atom misspecification -> indistinguishable positive 2-mobile-plus-offset Radau fit.
x=[F(1,5),F(1,2),F(4,5)]
m=[sum(z**j for z in x)/3 for j in range(6)]
k=[m[j]-m[j+1] for j in range(4)] # moments of (1-x) mu
a=(-k[3]*k[0]+k[2]*k[1])/(k[2]*k[0]-k[1]**2)
c=(-k[2]-a*k[1])/k[0]
# known roots (1,r1,r2) of P=(x-1)(x^2+a*x+c); recurrence.
bR=(m[2]+a*m[1]+c)/(1+a+c)
r=sorted(np.roots([1,float(a),float(c)]))
mass=np.linalg.solve(np.array([np.ones(3),[r[0],r[1],1],[r[0]**2,r[1]**2,1]]),np.array([float(t) for t in m[:3]]))
xn=np.array([*r,1]); normgap=[abs(float(m[j])-float(mass @ xn**j)) for j in range(5)]
m5R=(1-a)*m[4]+(a-c)*m[3]+c*m[2]
# Independent exact cross-check of Radau orthogonality and signed Hermite weight.
Q=lambda z:z*z+a*z+c
assert [Q(z) for z in x]==[F(3,190),-F(24,475),F(6,95)] and Q(F(1))==F(227,950)
assert [sum(z**j*(1-z)*Q(z) for z in x)/3 for j in (0,1)]==[0,0]
int_w=sum((z-1)*Q(z)**2 for z in x)/3
assert int_w==m[5]-m5R==-F(9,11875)
d5=F(1)
for j in range(5): d5*=F(1,2)-j
assert d5/math.factorial(5)==F(7,256)
half_lower=-d5/math.factorial(5)*int_w
assert half_lower==F(63,3040000)
half_diff=np.mean(np.sqrt([float(i) for i in x]))-mass @ np.sqrt(xn)
assert half_diff < -float(half_lower)
T_R=(m[1]-bR)/(1-bR)
assert bR==F(9,227) and T_R==F(209,436) and max(normgap)<1e-13 and min(mass)>0 and max(r)<.8 and min(r)>.2
print(json.dumps(dict(seed=SEED,python=platform.python_version(),numpy=np.__version__,replicates_per_cell=300,eta=ETA,alpha=ALPHA,conf=CONF,MAE_order=['ridge','zero_offset','last_wait_as_offset'],rows=out,deterministic=dict(corners=corners,violations=violation,max_error_to_bound=maxfrac),ambiguous=dict(q1=str(a),q0=str(c),world2_support=xn.tolist(),world2_masses=mass.tolist(),bR=str(bR),T3=str(m[1]),T2=str(T_R),target_gap=str(m[1]-T_R),F5_world3_minus_world2=str(m[5]-m5R),Fhalf_world3_minus_world2=float(half_diff),Fhalf_abs_analytic_lower=str(half_lower),max_float_gap4=max(normgap))),indent=2))
