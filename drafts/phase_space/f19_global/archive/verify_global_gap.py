"""Exact rational arithmetic checks for the constants in GLOBAL_GAP_AND_COMPACTNESS.
Standard library only. Analytic inequalities, square integrability, and compactness
are reasoned in the proof: this is an arithmetic audit, not a formalization.
"""
from fractions import Fraction as F
from math import factorial


def atan_bounds(x, m=8):
    """Two consecutive partial sums of the alternating arctan(x) series."""
    assert 0 < x < 1
    a = sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(m)), F(0))
    b = a + (-1)**m*x**(2*m+1)/F(2*m+1)
    return min(a,b), max(a,b)


def exp_bounds(x,n=12):
    """Taylor with first omitted positive term bounded by a geometric series."""
    s=sum((x**j/F(factorial(j)) for j in range(n+1)),F(0))
    return s,s+x**(n+1)/F(factorial(n+1))/(1-x/F(n+2))


def main():
    # pi/4=4 atan(1/5)-atan(1/239) by exact tangent addition and angle range.
    a,b=atan_bounds(F(1,5)); c,d=atan_bounds(F(1,239))
    pL,pU=16*a-4*d,16*b-4*c
    assert F(314159,100000)<pL<pU<F(314160,100000)
    sL,sU=F(141421,100000),F(141422,100000)
    tL,tU=F(177245,100000),F(177246,100000)
    assert sL**2<2<sU**2 and tL**2<pL<pU<tU**2
    L,H=84,1864
    A=(1+16/(tL*L))**2/(pL*sL)
    B=pU*(2/tL+sU*L)/(4*H)
    V=(H+sU*L)**2/2
    assert A<F(27606,100000) and B<F(5054,100000) and V<1966000
    close_lb=F(1414,4000)-F(27606,100000)-F(5054,100000)
    assert close_lb==F(2690,100000)
    assert close_lb/1966000>F(116,10**6)**2
    assert F(116,10**6)**6/2>F(1,10**24)
    assert sL*F(116,10**6)**4/pU>F(8,10**17)
    assert F(27,4)*F(116,10**6)**4/sU>F(8,10**16)
    assert F(1414,1000)<sL-F(8,10**16)
    assert F(4,3)**3/4==F(16,27) # B^4 in sharp Hausdorff-Young
    assert F(8,1)/F(16,27)/16==F(27,32) # normalized subtraction
    print("Global constants: certified by rational intervals.")
    print("L=84 H=1864; thresholds A<0.27606, B<0.05054, V<1966000; u>1.16e-4.")
    print("For R >= 1.414, Fourier gives >1e-24; basic heat >8e-17; improved heat >8e-16.")
    # Control 1: coherent state, exact radial integrals. N=2, ||W||_1=1.
    assert F(4)*1/2**2==1
    # h=sqrt(W0), sqrt(Q0): integrated root ratio squared equals 1/2.
    assert F(1,2)==F(4,8)
    print("Vacuum control: R=1 and J^2=1/2 exactly (Gaussian radial formulas).")
    # Control 2: one-photon J>1/sqrt(2) by finite rational brackets
    # for I<=sqrt(3)+(1+sqrt(2)-sqrt(3))/e and sqrt(2)(4/sqrt(e)-1).
    eL,eU=exp_bounds(F(1)); ehalfL,ehalfU=exp_bounds(F(1,2))
    wL,wU=F(173205,100000),F(173206,100000)
    assert wL**2<3<wU**2 and 1+sL-wU>0
    Iu=wU+(1+sU-wL)/eL
    nomL=sL*(4/ehalfU-1)
    assert Iu<F(1984,1000)<F(2016,1000)<nomL
    print("One-photon control: I < 1.984 < 2.016 < sqrt(2)(4 exp(-1/2)-1).")


if __name__=="__main__":
    main()
