"""Run with python -B and numpy. Deterministic classical photonic envelope model."""
import numpy as np
n,p,a,b,g=9,4,.30,.27,.55
m=np.arange(n)-p
s=np.diag(np.ones(n-1),-1)
A0=a*np.eye(n)+b*(s+s.T)
Ag=a*np.eye(n)+b*(np.exp(g)*s+np.exp(-g)*s.T)
def sim(A,u):
    x=np.zeros(n); out=[]
    for t in u:
        x=A@x; x[p]+=t; out.append(x)
    return np.array(out)
rng=np.random.default_rng(20261223)
inp=rng.normal(size=4096)
X,Y=sim(A0,inp),sim(Ag,inp)
# Fourier grid; independent, unit-variance white classical disturbances at each node
noise_ratios=[]; gain_err=0.
for w in np.linspace(0,np.pi,513):
    R0,Rg=(np.linalg.inv(np.exp(1j*w)*np.eye(n)-A) for A in (A0,Ag))
    noise_ratios.append(np.sum(abs(Rg[p])**2)/np.sum(abs(R0[p])**2))
    gain_err=max(gain_err,abs(Rg[p,p]-R0[p,p]))
print("settings: common norm upper bound:",a+2*b*np.cosh(g))
print("norm(A0),norm(Ag):",*(np.linalg.norm(A,2) for A in (A0,Ag)))
print("center max abs signal error:",np.max(abs(X[:,p]-Y[:,p])))
print("predicted all-port scaling max error:",np.max(abs(Y-X*np.exp(g*m))))
print("total noiseless fluence nonrecip / recip:",np.sum(Y**2)/np.sum(X**2))
print("noise PSD ratios min/max:",min(noise_ratios),max(noise_ratios))
print("center transfer deviation:",gain_err)
assert np.max(abs(Y-X*np.exp(g*m))) < 1e-12
assert np.min(np.sum(Y*Y-X*X,axis=1))>-1e-12
assert min(noise_ratios)>1 and gain_err<1e-12
# Contrast: on the left boundary, the equal i.i.d. process noise can improve SNR.
def left_noise(A):
    R=np.linalg.inv(np.eye(n)-A); return np.sum(abs(R[0])**2)
print("left boundary DC noise ratio:",left_noise(Ag)/left_noise(A0))
assert left_noise(Ag)<left_noise(A0)

# General (not restricted to mirror-symmetric center): energy-noise product for
# same-site monochromatic drive & observation, reciprocal A0, homogeneous node noise.
I=np.eye(n); qs=[]
for port in range(n):
    rows=[]
    for w in np.linspace(0,np.pi,257):
        R0,Rg=(np.linalg.inv(np.exp(1j*w)*I-A) for A in (A0,Ag))
        energy_ratio=np.sum(abs(Rg[:,port])**2)/np.sum(abs(R0[:,port])**2)
        noise_ratio=np.sum(abs(Rg[port,:])**2)/np.sum(abs(R0[port,:])**2)
        rows.append((energy_ratio,noise_ratio,1/(energy_ratio*noise_ratio)))
        assert energy_ratio*noise_ratio >= 1-1e-12
    qs+=rows
    if port in [0,p,n-1]:
        print("port, DC energy ratio, noise ratio, equal-energy SNR ratio:",port,*rows[0])
print("equal-energy SNR min/max on grid:",min(row[-1] for row in qs),max(row[-1] for row in qs))

# Symmetry-breaking positive control: fixed total technical-noise budget in all arms.
# Use a common hotspot one site from the center. A mirrored hotspot is an independent sign control.
def hotspot_dc(offset, g_test):
    dg=np.exp(g_test*m)
    T=A0*dg[:,None]/dg[None,:]
    Rr,R=(np.linalg.inv(np.eye(n)-A) for A in (A0,T))
    q=np.ones(n); q[p+offset]=16 # variances, not amplitudes
    e=np.sum(abs(R[:,p])**2)/np.sum(abs(Rr[:,p])**2)
    v=np.sum(q*abs(R[p,:])**2)/np.sum(q*abs(Rr[p,:])**2)
    return 1/(e*v)
for off in [-1,1]:
    print("hotspot offset, SNR ratios(-0.2,0,+0.2) at equal stored energy:",off,
          *(hotspot_dc(off,g2) for g2 in [-.2,0,.2]))
assert hotspot_dc(1,.2)>1>hotspot_dc(-1,.2)
assert abs(hotspot_dc(1,.2)-hotspot_dc(-1,-.2))<1e-12
