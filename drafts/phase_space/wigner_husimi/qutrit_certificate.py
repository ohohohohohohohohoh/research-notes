"""Gaussian/Bernstein certificate for P=a+b*z+c*z**2. See qutrit.tex.

Run with Python 3, NumPy, Numba, mpmath. All proof comparisons include
roundoff margins; do not enable fastmath. Cached arrays are not inputs.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
from math import comb, sqrt
from time import monotonic

import mpmath as mp
import numpy as np
from numba import njit


def primitive(x):
    """Standard Gaussian mass from 0 to x, with Taylor remainder (0<=x<=8)."""
    iv = mp.iv
    term = x
    total = term
    for j in range(1, 257):
        term = -term * x*x*(2*j-1)/(2*j*(2*j+1))
        total += term
    rem = abs(term * x*x*513/(514*515))
    return (total + iv.mpf([-1, 1])*rem) / iv.sqrt(2*iv.pi)


def binary(v):
    val = float(v.mid)
    assert abs(v-val) <= abs(v)*mp.iv.mpf("4e-16") + mp.iv.mpf("1e-65")
    return val


def bernstein_weights(moment,x,h):
    local = [sum(comb(k,j)*(-x)**(k-j)*moment[j] for j in range(k+1))/h**k
             for k in range(5)]
    wt = [comb(4,k)*sum((-1)**j*comb(4-k,j)*local[j+k]
                        for j in range(5-k)) for k in range(5)]
    assert all(v>0 for v in wt)
    return [binary(v) for v in wt]


def gaussian_bins(den):
    """Enclose integrals of x^k and of the five Bernstein basis functions."""
    iv = mp.iv
    iv.dps = 90
    h = iv.mpf(1)/den
    norm = 1/iv.sqrt(2*iv.pi)

    rows = []
    prev = iv.mpf(0)
    for index in range(8*den):
        x = index*h
        y = (index+1)*h
        fx, fy = norm*iv.exp(-x*x/2), norm*iv.exp(-y*y/2)
        after = primitive(y)
        moment = [after-prev, fx-fy]
        prev = after
        for k in range(2, 5):
            moment.append((k-1)*moment[k-2] + x**(k-1)*fx-y**(k-1)*fy)
        rows.append([binary(v) for v in moment[:3]]+bernstein_weights(moment,x,h))
    right = np.asarray(rows)
    left = right[::-1].copy()
    left[:,1] *= -1
    left[:,3:] = left[:,3:][:,::-1].copy()
    return np.vstack((left,right))


@njit
def make_cells(bins, control, h):
    n = len(bins)
    cells = np.empty((n,n,8))
    weights = np.empty((n,n,25))
    shapes = np.empty((n,n,25,8))
    for i in range(n):
        for j in range(n):
            x, y = -8+(i+0.5)*h, -8+(j+0.5)*h
            cells[i,j,0:3] = x, y, sqrt(x*x+y*y)+h
            p, q = bins[i,0], bins[j,0]
            cells[i,j,3:] = (p*q, bins[i,1]*q, p*bins[j,1],
                              bins[i,2]*q-p*bins[j,2],2*bins[i,1]*bins[j,1])
            for k in range(5):
                for l in range(5):
                    ix = 5*k+l
                    xx,x2,x3,x4 = control[i,k,1:]
                    yy,y2,y3,y4 = control[j,l,1:]
                    r2 = x2+y2
                    shapes[i,j,ix,:] = (r2-1, x4+2*x2*y2+y4-4*r2+2,
                        xx, yy, x2-y2, 2*xx*yy, x3+xx*y2-2*xx, y3+x2*yy-2*yy)
                    weights[i,j,ix] = bins[i,k+3]*bins[j,l+3]
    return cells, weights, shapes


@lru_cache(maxsize=None)
def grid(den):
    if den not in (2,4,8,16,32):
        raise ValueError("unsupported mesh")
    bins = gaussian_bins(den)
    h = 1/den
    control = np.array([power_controls(-8+i*h,h) for i in range(len(bins))])
    return make_cells(bins,control,h)


def power_controls(x,h):
    x,h=Fraction(x),Fraction(h)
    return np.array([[float(sum(Fraction(comb(p,v)*comb(k,v),comb(4,v))*x**(p-v)*h**v
                                for v in range(min(k,p)+1))) for p in range(5)] for k in range(5)])


@lru_cache(maxsize=None)
def polar_grid(den):
    """Four rotated copies of theta=2 atan(t), 0<=t<=1; radial bins split at 1."""
    iv=mp.iv
    iv.dps=90
    h=iv.mpf(1)/den
    radial=[]; angular=[]
    before=iv.mpf(0)
    for i in range(8*den):
        x=i*h; y=x+h
        fx,fy=iv.exp(-x*x/2),iv.exp(-y*y/2)
        after=primitive(y)
        moment=[fx-fy, x*fx-y*fy+(after-before)*iv.sqrt(2*iv.pi)]
        before=after
        for k in range(2,5):
            moment.append(x**k*fx-y**k*fy+k*moment[k-2])
        radial.append(([binary(v) for v in moment[:3]],bernstein_weights(moment,x,h),
                       power_controls(i/den,1/den)))

    def ant(t):
        d=1+t*t
        a=iv.atan2(t,1)
        b=t/(2*d)+a/2
        c=t/(4*d*d)+3*b/4
        return [c,-1/(4*d*d),b-c,-1/(2*d)+1/(4*d*d),a-2*b+c]

    for rot in range(4):
        for j in range(den):
            x=j*h; y=x+h
            cov=[(v-u)/iv.pi for v,u in zip(ant(y),ant(x))]
            prob=binary((iv.atan2(y,1)-iv.atan2(x,1))/iv.pi)
            re=binary((2*y/(1+y*y)-2*x/(1+x*x))/(2*iv.pi))
            im=binary(((1-x*x)/(1+x*x)-(1-y*y)/(1+y*y))/(2*iv.pi))
            phase=complex(re,im)*1j**rot
            ctl=power_controls(j/den,1/den)
            t,t2,t3,t4=ctl[:,1:].T
            d=1+2*t2+t4
            z=(1-t4+1j*(2*t+2*t3))*1j**rot
            zz=(1-6*t2+t4+1j*(4*t-4*t3))*(-1)**rot
            angular.append((prob,phase,bernstein_weights(cov,x,h),d,z,zz))
    nr,na=len(radial),len(angular)
    amps=np.empty((nr,na,3),complex)
    weights=np.empty((nr,na,25))
    shapes=np.empty((nr,na,25,9))
    for i,(rm,rw,rc) in enumerate(radial):
        r,r2,r3,r4=rc[:,1:].T
        for j,(p,phase,aw,d,z,zz) in enumerate(angular):
            amps[i,j,:]=rm[0]*phase.conjugate(),rm[1]*p,rm[2]*phase
            weights[i,j]=np.outer(rw,aw).ravel()
            for k,(left,right) in enumerate((
                (np.ones(5),d),(r2-1,d),(r4-4*r2+2,d),(r,z.real),(r,z.imag),
                (r2,zz.real),(r2,zz.imag),(r3-2*r,z.real),(r3-2*r,z.imag))):
                shapes[i,j,:,k]=np.outer(left,right).ravel()
    # Max of r*exp(-r^2/2) on each radial bin. Includes bin width and
    # angular Bernstein weight. Used only when radial signs change.
    peak=np.empty((nr,na,5))
    for i in range(nr):
        x=iv.mpf(min(max(1.,i/den),(i+1)/den))
        bound=binary(x*iv.exp(-x*x/2)*h)
        for j,data in enumerate(angular):
            peak[i,j,:]=bound*np.asarray(data[2])*(1+1e-13)
    return amps,weights,shapes,shapes.min(axis=2),shapes.max(axis=2),peak


@njit
def polar_support(amps,a,b,c):
    coef=np.zeros(3,dtype=np.complex128)
    for i in range(len(amps)):
        row=np.zeros(3,dtype=np.complex128)
        for j in range(amps.shape[1]):
            v=amps[i,j]
            p=a*v[0]+b*v[1]+c*v[2]
            ph=(1-1e-12)*p.conjugate()/max(abs(p),1e-150)
            if ph.real*ph.real+ph.imag*ph.imag>1-1e-14:
                raise ArithmeticError("invalid support phase")
            for k in range(3):
                row[k]+=ph*v[k]
        coef+=row
    return coef


@njit
def sign_areas(v0,v1,v2,v3,v4,depth):
    """Lebesgue upper bounds of both parts by de Casteljau subdivision."""
    avg=(v0+v1+v2+v3+v4)/5
    if min(v0,v1,v2,v3,v4)>=0:
        return avg,0.
    if max(v0,v1,v2,v3,v4)<=0:
        return 0.,-avg
    if depth==0:
        pos=(max(0.,v0)+max(0.,v1)+max(0.,v2)+max(0.,v3)+max(0.,v4))/5
        return pos,pos-avg
    a,b,c,d=(v0+v1)/2,(v1+v2)/2,(v2+v3)/2,(v3+v4)/2
    e,f,g=(a+b)/2,(b+c)/2,(c+d)/2
    h,k=(e+f)/2,(f+g)/2
    m=(h+k)/2
    lp,ln=sign_areas(v0,a,e,h,m,depth-1)
    rp,rn=sign_areas(m,k,g,d,v4,depth-1)
    return (lp+rp)/2,(ln+rn)/2


@njit
def polar_num(weights,shapes,lo,hi,peak,a,b,c,va,vb,vc):
    ab,ac,bc=2*a.conjugate()*b,2*a.conjugate()*c,2*b.conjugate()*c
    aa,bb,cc=a.real*a.real+a.imag*a.imag,b.real*b.real+b.imag*b.imag,c.real*c.real+c.imag*c.imag
    q=(aa,bb,cc,ab.real,-ab.imag,ac.real,-ac.imag,bc.real,-bc.imag)
    total=0.
    for i in range(len(weights)):
        row=0.
        for j in range(weights.shape[1]):
            v=hi[i,j]
            top=va*v[0]+vb*max(v[1],0.)+vc*max(v[2],0.)
            for k in range(9):
                top-=q[k]*(lo[i,j,k] if q[k]>=0 else v[k])
            if top < -2e-9:
                continue
            for angle in range(5):
                vals=np.empty(5)
                coarse=0.; signed=0.; abs_sum=0.
                for rr in range(5):
                    l=rr*5+angle
                    v=shapes[i,j,l]
                    t=va*v[0]+vb*max(v[1],0.)+vc*max(v[2],0.)
                    for k in range(9):
                        t-=q[k]*v[k]
                    vals[rr]=t+2e-9
                    wt=weights[i,j,l]
                    coarse+=wt*max(0.,vals[rr])
                    signed+=wt*vals[rr]
                    abs_sum+=wt*abs(vals[rr])
                if vals.min()<0. and vals.max()>0.:
                    pos,neg=sign_areas(vals[0],vals[1],vals[2],vals[3],vals[4],8)
                    # Conditioning of the signed complement is paid additively.
                    peakw=peak[i,j,angle]
                    delta=2e-13*(abs_sum+peakw*max(abs(vals.min()),abs(vals.max())))
                    coarse=min(coarse,peakw*pos+delta,signed+peakw*neg+delta)
                row+=max(0.,coarse)
        total+=row
    tail=1.267e-14*(2*bb+8*cc*66+va+66*vb+4362*vc)
    return 2*(total*(1+1e-10)+tail)+1e-24


@njit
def support(cells, a, b, c):
    # A linear minorant. Each chosen complex phase lies in the unit disk.
    coef = np.zeros(3,dtype=np.complex128)
    for i in range(len(cells)):
        row = np.zeros(3,dtype=np.complex128)
        for j in range(len(cells)):
            m = cells[i,j]
            z1,z2 = complex(m[4],m[5]), complex(m[6],m[7])
            value = a*m[3]+b*z1+c*z2
            phase = (1-1e-12)*value.conjugate()/max(abs(value),1e-150)
            if phase.real*phase.real+phase.imag*phase.imag>1-1e-14:
                raise ArithmeticError("invalid support phase")
            row[0] += phase*m[3]
            row[1] += phase*z1
            row[2] += phase*z2
        coef += row
    return coef


@njit
def neg_upper(cells, weights, shapes, h, a, b, c, va, vb, vc):
    # Upper bound including the parameter-box variance correction.
    aa,bb,cc=a.real*a.real+a.imag*a.imag,b.real*b.real+b.imag*b.imag,c.real*c.real+c.imag*c.imag
    ab,ac,bc = 2*a.conjugate()*b,2*a.conjugate()*c,2*b.conjugate()*c
    s = h*0.708   # > h/sqrt(2)
    cabs = abs(c)
    total = 0.
    for i in range(len(cells)):
        row = 0.
        for j in range(len(cells)):
            x,y,rmax = cells[i,j,:3]
            z = complex(x,y)
            p = abs(a+z*(b+z*c))
            der = abs(b+2*z*c)
            low = max(0.,p-s*(der+s*cabs))
            # All variables bounded by 2 in magnitude, |x|,|y|<=8.
            high = (der+2*s*cabs)**2-low**2-2*cc
            if high+va+vb*rmax**2+vc*(rmax**4+2) < -2e-9:
                continue
            for ix in range(25):
                v = shapes[i,j,ix]
                t = aa+bb*v[0]+cc*v[1]+ab.real*v[2]-ab.imag*v[3]+ac.real*v[4]-ac.imag*v[5]+bc.real*v[6]-bc.imag*v[7]
                shift = va+vb*max(0.,v[0])+vc*max(0.,v[1])
                # Pointwise coefficient error from all operations is
                # bounded by 2e-9 on [-8,8]^2. Add it BEFORE taking +.
                row += weights[i,j,ix]*max(0.,shift-t+2e-9)
        total += row
    tail = 1.267e-14*(2*bb+8*cc*66+va+66*vb+4362*vc)
    return 2*(total*(1+1e-10)+tail)+1e-24


def coeff(chart, p):
    b,x,y = p
    if chart == 0:
        return np.array([1,b,complex(x,y)],complex)
    if chart == 1:
        return np.array([b,1,complex(x,y)],complex)
    return np.array([complex(x,y),b,1],complex)


axes = tuple(tuple(coeff(k, np.eye(3)[j])-coeff(k,(0,0,0)) for j in range(3))
             for k in range(3))
corners = tuple((a,b,c) for a in (-1,1) for b in (-1,1) for c in (-1,1))
mass = np.array([1,1,2])


@lru_cache(maxsize=250000)
def vertex_num(den,chart,p,var):
    if den<0:
        return polar_num(*polar_grid(-den)[1:],*coeff(chart,p),*var)
    return neg_upper(*grid(den),1/den,*coeff(chart,p),*var)


def test_box(chart, mid, widths, den, goal):
    h = np.asarray(widths)
    axis = np.asarray(axes[chart])
    var = tuple(h**2 @ abs(axis)**2)
    poly = coeff(chart,mid)
    rad = h @ abs(axis)
    hi = abs(poly)+rad+1e-13
    lo = np.maximum(0,abs(poly)-rad-1e-13)
    if chart == 0 and hi[1] <= 1/16 and hi[2] <= 1/256:
        return 'vacuum'
    a,b,c = poly
    # Midpoint denominator bound on the entire box.
    ja = abs(2*a*c-b*b)-2*(abs(a)*rad[2]+abs(c)*rad[0]+rad[0]*rad[2])-2*abs(b)*rad[1]-rad[1]**2-1e-13
    lower = max(0,ja,1.77*lo[1]*lo[2],2*lo[2]**2)
    dbound = lower**2/(4*(hi**2@mass+lower+2*hi[2]**2))*(1-1e-12)
    vs = [tuple(mid+h*sign) for sign in corners]
    nums = [vertex_num(den,chart,p,var) for p in vs]
    if goal*dbound > max(nums)+1e-22:
        return 'midpoint'
    ell = polar_support(polar_grid(-den)[0],*poly) if den<0 else support(grid(den)[0],*poly)
    slope = abs((axis @ ell).real)+2e-11
    penalty = goal*(h**2 @ np.maximum(0,slope**2-(abs(axis)**2 @ mass)))
    for p,num in zip(vs,nums):
        f = coeff(chart,p)
        val = max(0.,abs((f @ ell).real)-1e-10)
        if goal*(val**2-abs(f)**2@mass) <= num+penalty+1e-13:
            return None
    return 'linear'


def cover(chart):
    # s is strictly below both 74654/100000 and the exact photon value.
    goal=np.nextafter(0.74654,0.)
    start = monotonic()
    # Each initial box is a unit cube. x covers both signs.
    stack = [(np.array([0.5,x,0.5]),0) for x in (-0.5,0.5)]
    counts = {}
    worst_depth = 0
    while stack:
        mid,depth = stack.pop()
        width = 0.5**(depth+1)
        widths = (width,)*3
        ok = None
        if chart==1:
            b,x,y=abs(mid)+width
            # dyadic boxes, exact integer comparison against (21/200)^2
            if 200*b<=21 and 40000*(x*x+y*y)<=441:
                counts['photon']=counts.get('photon',0)+1
                continue
        for den in (2,4,8,16,32):
            if den>2 and den > 2**max(1,depth-1):
                break
            mode = -den if chart==1 and max(mid[0],abs(complex(mid[1],mid[2])))<0.8 else den
            ok = test_box(chart,mid,widths,mode,goal)
            if ok:
                break
        if ok:
            counts[ok] = counts.get(ok,0)+1
        elif depth >= 15:
            print('UNRESOLVED',chart,mid,depth,flush=True)
            return False
        else:
            stack.extend((mid+0.5*width*np.asarray(s),depth+1) for s in corners)
        if depth>worst_depth:
            worst_depth=depth
            print('depth',depth,'center',mid,'leaves',sum(counts.values()),'seconds',round(monotonic()-start,1),flush=True)
    nleaves=sum(counts.values())
    assert (nleaves-2)%7==0
    print('CERTIFIED',chart,'ordinary ceiling',goal,counts,'leaves',nleaves,
          'maxdepth',worst_depth,'seconds',round(monotonic()-start,1),flush=True)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--chart',type=int,choices=(0,1,2),help='run just one of the three charts')
    args=parser.parse_args()
    raise SystemExit(0 if all(cover(k) for k in (range(3) if args.chart is None else [args.chart])) else 1)
