"""Spot checks of two limiting vertices in pure Python.
Shares only the outward one-dimensional tables with the main verifier.
Evaluates the defining squared moduli on 5 x 5 rational interpolation
nodes, and reconstructs the entire cell polynomial by exact inversion.
Applies only to the chart-0 M2 and chart-1 L-16 vertices listed below.
"""
from math import isqrt
from fractions import Fraction as F
from weights import gauss_table,angular,require
U=2048
W=1<<60
PH=1<<56
R=range(5)
def transform(v):
    a,b,c,d,e=v
    return (36*a,-39*a+144*b-108*c+48*d-9*e,26*(a+e)-128*(b+d)+240*c,
            -9*a+48*b-108*c+144*d-39*e,36*e)

def controls(nodes):
    return list(map(transform,zip(*map(transform,nodes))))

def area(v,depth=8):
    # 5*32**depth times the integral bound. No intermediate rounding.
    if max(v)<=0: return 0
    if depth==0 or min(v)>=0: return sum(max(0,x) for x in v)*32**depth
    a,b,c,d,e=v
    s=a+4*b+6*c+4*d+e
    left=(16*a,8*(a+b),4*(a+2*b+c),2*(a+3*b+3*c+d),s)
    right=(s,2*(b+3*c+3*d+e),4*(c+2*d+e),8*(d+e),16*e)
    return area(left,depth-1)+area(right,depth-1)

def squared(a,b):return a*a+b*b
def point(a,b,c,f,x,y,w):
    # z=(x+i y)/w. Inputs are integer coefficient numerators.
    u=x*x-y*y; v=2*x*y
    return (squared(a*w*w+b*x*w+c*u-f*v,b*y*w+c*v+f*u)-
            squared(b*w+2*(c*x-f*y),2*(c*y+f*x))*w*w+2*squared(c,f)*w**4)

def polar_vertex(p,h):
    # b=1, corner 2. Support phase from independent midpoints.
    a,c,f=p
    return a-h,U,c+h,f-h

def support(p,h,rad,ang):
    left=[0]*4; right=[0]*4
    def product(u,v):
        z=[a*b for a in u for b in v]
        return min(z),max(z)
    def flip(z):return -z[1],-z[0]
    for u in rad:
        for v in ang:
            # Rotated basis integrals for 1,z,z^2,i z^2.
            m0=product(u[0:2],v[2:4]),flip(product(u[0:2],v[4:6]))
            m1=product(u[2:4],v[0:2]),(0,0)
            m2=product(u[4:6],v[2:4]),product(u[4:6],v[4:6])
            mom=[m0,m1,m2,(flip(m2[1]),m2[0])]
            center=(p[0],U,p[1],p[2])
            x,y=[sum(k*sum(z[j]) for k,z in zip(center,mom)) for j in (0,1)]
            r=isqrt(x*x+y*y)+1
            g=(1 if x>=0 else -1)*(abs(x)*PH//r)
            t=(1 if y>=0 else -1)*(abs(y)*PH//r)
            require(g*g+t*t<=PH**2,'phase')
            for j,(re,im) in enumerate(mom):
                s=[g*x+t*y for x in re for y in im]
                left[j]+=min(s);right[j]+=max(s)
    scale=W**2*PH
    a,b,c,f=polar_vertex(p,h)
    ell=sum(min(k*l,k*r) for k,l,r in zip((a,b,c,f),left,right))
    require(ell>0,'alignment')
    penalty=h*h*sum(max(0,max(abs(left[j]),abs(right[j]))**2-m*scale**2)
                     for j,m in [(0,1),(2,2),(3,2)])
    return F(ell**2-penalty,(U*scale)**2)-F(a*a+b*b+2*squared(c,f),U**2)

def check(p,h,polar,s):
    d=16 if polar else 2
    rad=gauss_table(d,polar)
    ang=angular(d) if polar else rad
    if polar:
        a,b,c,f=polar_vertex(p,h)
        db=support(p,h,rad,ang)
        shift=(1,0,2)
    else:
        a,b,c,f=U,p[0]+h,p[1]+h,p[2]+h
        # Use the linear Fourier mode and |c| >= Re(c) on this cube.
        j=F(177*(p[0]-h)*(p[1]-h),100*U**2)
        require(j>0,'M2 separation')
        db=j*j/(4*(1+F(b*b+4*squared(c,f),U**2)+j))
        shift=(0,1,2)
    q=4*d
    scale=q**(8 if polar else 4)
    acc=0; ref=5*32**8
    for i,row in enumerate(rad):
        for j,col in enumerate(ang):
            nodes=[]
            for k in R:
                samples=[]
                for l in R:
                    if polar:
                        r=4*i+k;t=4*(j%d)+l
                        w=q*(q*q+t*t)
                        x,y=r*(q*q-t*t),2*r*q*t
                        for _ in range(j//d): x,y=-y,x
                        factor=(q*q+t*t)**2
                        val,rem=divmod(point(a,b,c,f,x,y,w),factor)
                        require(rem==0,'polar cancellation')
                        r2=r*r
                    else:
                        x=4*i+k-8*q;y=4*j+l-8*q
                        val=point(a,b,c,f,x,y,q);factor=1;r2=x*x+y*y
                    samples.append((-val,q**4*factor,(r2-q*q)*q*q*factor,
                                     (r2*r2-4*r2*q*q+2*q**4)*factor))
                nodes.append(samples)
            bundle=[controls([[t[r] for t in line] for line in nodes]) for r in range(4)]
            for l in R:
                v=[bundle[0][l][k]+h*h*sum(m*max(0,bundle[jj+1][l][k])
                   for jj,m in enumerate(shift)) for k in R]
                ub=sum(max(v[k],0)*row[7+2*k]*col[7+2*l] for k in R)*ref
                if polar and min(v)<0<max(v):
                    signed=sum(n*row[6+2*k+(n>0)]*col[6+2*l+(n>0)] for k,n in enumerate(v))
                    peak=row[17]*col[7+2*l]
                    ub=min(ub,peak*area(v),ref*signed+peak*area([-x for x in v]))
                require(ub>=0,'upper integral')
                acc+=ub
    tail=2*b*b+528*squared(c,f)+h*h*sum(k*m for k,m in zip(shift,[1,66,4362]))
    n=2*(F(acc,ref*W**2*36**2*scale*U**2)+F(1267*tail,10**17*U**2))
    gap=s*db-n
    require(gap>0,'nonpositive gap')
    print('PASS',p,'gap',float(gap),'exact',gap,flush=True)
if __name__=='__main__':
    print('01.0000444446 / 7 / M2')
    check((127,3,1),1,False,F(3,4))
    print('10.22242 / 2 / L-16')
    check((160,-160,32),32,True,F(3,4))
