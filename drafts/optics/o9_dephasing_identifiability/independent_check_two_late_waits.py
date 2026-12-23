"""Independent O9 fixture witness + exact dual/contact + quartic Hausdorff PSD check.
Synthetic arithmetic only. No floating-point optimization or original checker imports."""
from fractions import Fraction as F
from itertools import combinations, product, permutations

a,b=F(1,4),F(7,8)
worlds=((F(19,20),((F(1,4),F(1,2)),(F(4,5),F(1,2)))),
        (F(39,40),((F(3,5),F(9,10)),(F(7,8),F(1,10)))))
B={2:(F(6139,16000),F(265951,640000)),
   4:(F(200577751,1024000000),F(1577059,6400000))}
kb=(F(40,39),F(20,19))
def det(mat):
    d=len(mat)
    return sum((-1)**sum(p[i]>p[j] for i in range(d) for j in range(i+1,d)) *
               prod(mat[i][p[i]] for i in range(d)) for p in permutations(range(d)))
def prod(xs):
    ans=F(1)
    for x in xs: ans*=x
    return ans
def dual(z,x):
    # Interpolate Q(y)=c0+c1*y+c2*y^2 below/above sqrt(y).
    # Meet sqrt(y) at z^2 and x^2 and match derivative at x^2.
    A=[[1,z*z,z**4],[1,x*x,x**4],[0,1,2*x*x]]
    rhs=[z,x,1/(2*x)]
    c=[]
    for j in range(3):
        M=[r.copy() for r in A]
        for i in range(3): M[i][j]=rhs[i]
        c.append(det(M)/det(A))
    # (X-z)(X-x)^2(X+z+2x) times a positive constant
    pol=[F(1)]
    for root in (z,x,x,-z-2*x):
        out=[F(0)]*(len(pol)+1)
        for i,k in enumerate(pol): out[i]-=root*k;out[i+1]+=k
        pol=out
    assert pol[1]>0 and [h/pol[1] for h in pol]==[-c[0],1,-c[1],0,-c[2]]
    return c
def bounds(c):
    vals=[c[0]+c[1]*(1-k+k*o2)+c[2]*(1-k+k*o4) for k,o2,o4 in product(kb,B[2],B[4])]
    return min(vals), max(vals)
lo=bounds(dual(a,F(4,5)))[0]
hi=bounds(dual(b,F(3,5)))[1]
assert (lo,hi)==(F(21,40),F(251,400))
def principal_minors(M):
    return [[det([[M[i][j] for j in ids] for i in ids]) for ids in combinations(range(len(M)),r)]
            for r in range(1,len(M)+1)]
for i,(A,atoms) in enumerate(worlds):
    assert all(a<=x<=b and w>0 for x,w in atoms) and sum(w for x,w in atoms)==1
    m=[sum(w*x**k for x,w in atoms) for k in range(5)]
    assert m[1]==(lo,hi)[i] and kb[0]<=1/A<=kb[1]
    assert all(B[j][0]<=1-A+A*m[j]<=B[j][1] for j in (2,4))
    H=[[m[r+s] for s in range(3)] for r in range(3)]
    L=[[(a+b)*m[r+s+1]-a*b*m[r+s]-m[r+s+2] for s in range(2)] for r in range(2)]
    for matrix in (H,L):
        rows=principal_minors(matrix)
        assert all(v>=0 for row in rows for v in row) and rows[-1]==[0] and rows[-2][0]>0
print("PASS: independent Cramer/Hermite dual, eight corners, positive two-rate witnesses, "
      "all Hankel and localizer principal minors; exact endpoints",lo,hi,"width",hi-lo)
