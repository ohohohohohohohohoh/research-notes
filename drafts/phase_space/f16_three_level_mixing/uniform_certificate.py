"""Uniform finite-epsilon entropy check. Run with Python 3 and SymPy (no network)."""
from math import comb,factorial
import sympy as S
q=S.Rational
x,y,z,e=S.symbols('x y z e')
N=1+2*e+e**2/2
t=e**4
def bnum(j):
    X=x-2*(j-1)*z
    R=X**2+y**2
    A=(1+2*z*X+z*z*(R-1))**2-z**4/2
    B=1-4*R+2*R**2
    G=S.Poly((1-z**8)*A+z**8*N.subs(e,z*z)*B,x,y,z,domain=S.QQ)**j
    tt={}
    def even_moment(i): return q(factorial(i),4**(i//2)*factorial(i//2))
    for (i,k,l),c in G.terms():
        if i%2==0 and k%2==0:
            assert l%2==0
            tt[l//2]=tt.get(l//2,0)+c*even_moment(i)*even_moment(k)
    return S.Poly.from_dict({(k,):v for k,v in tt.items()},(e,)).as_expr()
def exp_lo(v,n=5): return sum(v**i/factorial(i) for i in range(n+1))
def exp_hi(v,bound,n=5): return exp_lo(v,n)+v**(n+1)/factorial(n+1)/(1-bound/(n+2))
b2=bnum(2); b3=bnum(3)
b=q(1,100)
# upper bound on h(W)-h(vacuum)
offset=4*e+4*t+(1-t)*(-4*e-6*e**2)/N
U=offset-b2/N**2*exp_lo(8*e)+b3/(6*N**3)*exp_hi(24*e,24*b)+q(5,6)
P=S.Poly(S.cancel(-N**3*U/e**3),e)
print('degree',P.degree(),'endpoint P(0)',P.eval(0),'endpoint P(.01)',float(P.eval(b)),'ratio at .01',float(U.subs(e,b)/b**3))
# On [0,b], polynomial coefficient of t^j in P(b*t). Bernstein coefficients:
n=P.degree()
Bs=[sum(P.nth(i)*b**i*q(comb(j,i),comb(n,i)) for i in range(j+1)) for j in range(n+1)]
print('min max Bernstein',float(min(Bs)),float(max(Bs)),'>0.5?', min(Bs)>q(1,2))
print('U .01',float(U.subs(e,b)))
assert min(Bs) > q(49,100)*N.subs(e,b)**3
print('exact verified: uniform deficit exceeds 0.49 epsilon^3 on (0, 0.01]')
