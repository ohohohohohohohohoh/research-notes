"""An integer-only outward certificate for the 1,3 Fock block. Python stdlib."""
from fractions import Fraction as Q
from math import isqrt
import sys,json,time
P=int(sys.argv[1]) if len(sys.argv)>1 else 256
B=int(sys.argv[2]) if len(sys.argv)>2 else 128
R=24; F=10**14; J=B*R
C=(1000,981,924,832,708,556,383,196)
block=sys.argv[4] if len(sys.argv)>4 else '13'
assert block in ('13','23')
c=Q(9,10) if len(sys.argv)<4 else Q(sys.argv[3])
assert 0<c<=1 and B>=2 and P>=2
def ceil(x): return -(-x.numerator//x.denominator)
h=Q(1,B)
q=1-h+h*h/2-h**3/6
ql=int(q*F);qu=ceil((q+h**4/24)*F)
d=e=F; cell=[]
for j in range(J):
    i=j+1;dn=d*ql//F;en=(e*qu+F-1)//F
    lo1=(2*j-B)*B**2;hi1=(2*i-B)*B**2
    lo3=-6*B**3+36*j*B**2-36*i*i*B+8*j**3
    hi3=-6*B**3+36*i*B**2-36*j*j*B+8*i**3
    absb=max(abs(8*j*j*B-12*i*B**2),abs(8*i*i*B-12*j*B**2))
    if block=='23':
        lo1=2*B**3-8*i*B**2+4*j*j*B
        hi1=2*B**3-8*j*B**2+4*i*i*B
        poly=max(abs(3*B**2-6*i*B+2*j*j),abs(3*B**2-6*j*B+2*i*i))
        vv=32*i*B*poly**2
        absb=isqrt(vv)+(isqrt(vv)**2<vv)
    cell.append((e,dn,lo1,hi1,lo3,hi3,absb,isqrt((2*j*F*F)//B),2*j))
    d,e=dn,en
tail=Q(e,F)*(7+50*(R+1)+44*(R*R+2*R+2)+8*(R**3+3*R**2+6*R+6))
if block=='23':
    tail=Q(e,F)*(20+80*(R+1)+72*(R*R+2*R+2)+16*(R**3+3*R**2+6*R+6))
# 333/106 < pi. Degree-eight Taylor upper bound for cosine at k*333/(16*106).
from math import factorial
for n,z in enumerate(C):
    x=Q(333*n,16*106)
    assert sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(5)) <= Q(z,1000)
result=[]
for k in range(P):
    l=P-k-1;u=l+1
    l2=l*l;u2=u*u;v2=k*k;w2=(k+1)**2
    ab=u*(k+1);sumW=sumH=0
    for eup,edn,t1,T1,t3,T3,b,sq,j2 in cell:
        dlo=t1*(u2 if t1<0 else l2)+t3*(w2 if t3<0 else v2)
        dhi=T1*(l2 if T1<0 else u2)+T3*(v2 if T3<0 else w2)
        D=1000*max(abs(dlo),abs(dhi));V=b*ab
        w=sum(max(D,z*V) for z in C)
        sumW+=w*eup
        a0=l*B;b0=j2*k
        m=min(a0,b0);M=max(a0,b0)
        # after integer floor, H0 is in units 1/F
        H0=(sq*(4*M*M+m*m)//(4*M*P*B)) if M else 0
        if block=='23':
            a0=l*F;b0=k*sq
            m=min(a0,b0);M=max(a0,b0)
            H0=j2*(4*M*M+m*m)//(4*M*P*B) if M else 0
        sumH+=H0*edn
    U=Q(sumW,8000*P*P*B**4*F)+tail
    L=Q(sumH,B*F**2)
    K=Q((1 if block=='13' else 2)*l*l+6*k*k,P*P)
    resid=c*L**2+(1-c)*K-U
    result.append(resid)
m=min(result);idx=result.index(m)
print(json.dumps(dict(block=block,P=P,B=B,R=R,F=F,c=str(c),boxes=len(result),failed=sum(v<=0 for v in result),minimum_cell=idx,minimum_exact=str(m),minimum_decimal=float(m),tail_bound=float(tail))))
if m<=0: sys.exit(1)

