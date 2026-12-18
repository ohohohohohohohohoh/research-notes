"""Independent checks of the pure-state ring. Only Python and NumPy.
1. Build normalized reduced external density matrices using every permutation.
2. Propagate these through each spatial number-count outcome, including bunching.
3. Check the eigenvalue trace norm, charge distribution, and proper subsets.
4. Compare analytic optima with a deterministic search over feasible Gram pairs.
This is ideal simulation with pure independent internal states, not hardware data.
"""
from itertools import combinations, permutations, combinations_with_replacement
from math import pi, factorial, prod, cos, sin, sqrt
from pathlib import Path
import json, numpy as np
D=Path(__file__).resolve().parents[1]/'data'
if not __debug__:raise RuntimeError("Keep assertions enabled.")
def shape(k):
    b=pi/(2*(k-k%2))
    u=0 if k%2 else b
    t=pi/2-b
    phases=[((k+1)*pi+u+x)%(2*pi) for x in (t,-t)]
    return 1/(2*cos(b)),phases
def predicted(k):
    b=pi/(2*(k-k%2))
    return (2*cos(b))**(1-k)*(1/np.tan(pi/(2*k)) if k%2 else 1/sin(pi/(2*k)))/k
def gram(k,rs,ph):
    mat=np.eye(k,dtype='complex128')
    for i in range(k):
        j=(i+1)%k
        mat[i,j]=rs[i]*np.exp(1j*ph/k)
        mat[j,i]=mat[i,j].conjugate()
    return mat
def density(mat):
    k=len(mat)
    perms=np.array(list(permutations(range(k))))
    out=np.prod(mat[perms[None,:,:],perms[:,None,:]],axis=2)/factorial(k)
    assert abs(np.trace(out)-1)<2.e-14
    return perms,out
def simulate(mat):
    k=len(mat)
    perms,rho=density(mat)
    u=np.exp(2j*pi*np.outer(np.arange(k),np.arange(k))/k)/sqrt(k)
    scenes=list(combinations_with_replacement(range(k),k))
    amps=np.prod(u[np.array(scenes)[:,None,:],perms[None,:,:]],axis=2)
    prob=np.sum((amps@rho)*amps.conj(),axis=1)
    prob*=np.asarray([factorial(k)/prod(factorial(s.count(j)) for j in range(k)) for s in scenes])
    assert np.max(np.abs(prob.imag))<2.e-13 and np.min(prob.real)>-1.e-13
    assert abs(sum(prob)-1)<2.e-13
    prob=prob.real
    masses=np.bincount([sum(s)%k for s in scenes],weights=prob,minlength=k)
    return rho,prob,masses,float(prob[scenes.index(tuple(range(k)))])
def scalar(k,r,p):
    return (1+2*r**k*np.cos(p+2*pi*np.arange(k)/k))/k
def case(k,r,phases,explicit=False):
    if explicit:
        assert k==3
        vecs=[np.array([[1,0],[1,1],[1,sg*1j]])/np.array([[1],[sqrt(2)],[sqrt(2)]]) for sg in (1,-1)]
        gramset=[vec.conj()@vec.T for vec in vecs]
    else:
        gramset=[gram(k,[r]*k,p) for p in phases]
    lo=min(np.linalg.eigvalsh(g).min() for g in gramset)
    assert lo>=-3e-14
    for j in range(1,k):
        for t in combinations(range(k),j):
            small=[density(g[np.ix_(t,t)])[1] for g in gramset]
            assert np.max(np.abs(small[0]-small[1]))<5.e-14
    runs=[simulate(g) for g in gramset]
    for (_,_,mass,_),p in zip(runs,phases):
        assert np.max(np.abs(scalar(k,r,p)-mass))<3e-13
    values=[np.sum(np.abs(np.linalg.eigvalsh(runs[0][0]-runs[1][0])))/2]
    values.extend(np.abs(runs[0][j]-runs[1][j]).sum()/2 for j in (1,2))
    assert np.ptp(values)<3.e-13
    return dict(k=k,r=r,phases=phases,dark_eigenvalue=float(lo),proper_subsets=2**k-2,count_patterns=len(runs[0][1]),
                uniform_outputs=[t[3] for t in runs],mass=[t[2].tolist() for t in runs],
                TV_trace_counts_charge=[float(z) for z in values],success=(1+float(values[0]))/2)
def scan(k):
    # Samples arbitrary, generally unequal edge lengths. Scale until the
    # smaller of the two least Gram eigenvalues is zero, without using
    # the equal-weight analytic formula in the optimization.
    rng=np.random.default_rng(814720+k)
    n=12000
    radii=np.exp(rng.normal(size=(n,k))*rng.uniform(size=(n,1)))
    radii[:1000]=1
    ph=rng.uniform(-pi,pi,(n,2))
    mat=np.zeros((n,2,k,k),dtype=complex)
    for j in range(k):
        mat[:,:,j,(j+1)%k]=radii[:,j,None]*np.exp(1j*ph/k)
        mat[:,:,(j+1)%k,j]=mat[:,:,j,(j+1)%k].conj()
    factor=-np.linalg.eigvalsh(mat).min(axis=(1,2))
    amplitude=np.prod(radii/factor[:,None],axis=1)
    delta=amplitude*(np.exp(1j*ph[:,0])-np.exp(1j*ph[:,1]))
    best=np.abs((delta[:,None]*np.exp(2j*pi*np.arange(k)/k)).real).mean(1).max()
    assert 0.98<best/predicted(k)<1.0000000001
    return dict(feasible_pairs=n,best=float(best),bound=float(predicted(k)))
def main():
    x={'two_known_phases':case(3,.5,[0,pi]),'optimal':[],'scans':{}}
    for k in range(3,6):
        ans=case(k,*shape(k),explicit=(k==3))
        assert abs(ans['TV_trace_counts_charge'][0]-predicted(k))<3.e-13
        assert abs(ans['uniform_outputs'][0]-ans['uniform_outputs'][1])<2.e-13 or k%2==0
        x['optimal'].append(ans)
        print(k,ans['TV_trace_counts_charge'],ans['uniform_outputs'],flush=True)
    assert np.max(np.abs(np.array(x['optimal'][0]['mass'])-
           [[.5,(3-sqrt(3))/12,(3+sqrt(3))/12],[.5,(3+sqrt(3))/12,(3-sqrt(3))/12]]))<3e-14
    for k in range(3,11):
        x['scans'][k]=scan(k)
        print(k,x['scans'][k],flush=True)
    (D/'optics.json').write_text(json.dumps(x,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':main()
