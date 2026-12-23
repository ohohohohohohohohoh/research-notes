"""Exact checks for OQM M17 clean path x path grid. Run: python audit.py"""
from math import cos, pi, sqrt, log
import json
def det(v):
    a=[r[:] for r in v]; n=len(a); p=1; sg=1
    if n==0: return 1
    for k in range(n-1):
        i=next((i for i in range(k,n) if a[i][k]),None)
        if i is None: return 0
        if i!=k: a[k],a[i]=a[i],a[k]; sg=-sg
        t=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                h=a[i][j]*t-a[i][k]*a[k][j]
                assert h%p==0
                a[i][j]=h//p
        p=t
    return sg*a[-1][-1]
def dense(m,n,v,t,imag):
    a,b,c,d=v
    mat=[[0]*(m*n) for _ in range(m*n)]
    for x in range(m):
        for y in range(n):
            i=x*n+y; mat[i][i]=t
            for dx,dy,coeff in [(1,0,a),(-1,0,c),(1,1,b),(1,-1,b),(-1,1,d),(-1,-1,d)]:
                if 0<=x+dx<m and 0<=y+dy<n:
                    mat[i][(x+dx)*n+y+dy]=(1 if (imag and dx==1) else -1)*coeff
    return det(mat)
def transfer(m,n,v,t,imag):
    a,b,c,d=v; I=[[int(i==j) for j in range(n)] for i in range(n)]
    P=[[int(abs(i-j)==1) for j in range(n)] for i in range(n)]
    C=[[a*c*I[i][j]+(a*d+b*c)*P[i][j]+b*d*sum(P[i][k]*P[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    G=I; F=[[t*z for z in r] for r in I]
    for _ in range(2,m+1):
        G,F=F,[[t*F[i][j]+(1 if imag else -1)*sum(C[i][k]*G[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    return det(F)
def check():
    ct=0
    for v in [(3,1,3,-1),(5,2,4,1),(3,1,6,2)]:
        for m in range(1,7):
            for n in range(1,7):
                for t,imag in [(0,False),(1,False),(3,False),(8,False),(1,True),(2,True)]:
                    assert dense(m,n,v,t,imag)==transfer(m,n,v,t,imag)
                    ct+=1
    n=10000
    def slice_gap(y):
        d=abs(2*cos(y)); c=(1+sqrt(1+4*(9-d*d)))/2
        return max(0,log((3+d)/c))
    gap=sum(slice_gap((j+0.5)*pi/n) for j in range(n))/n
    lb=(2/3)*log(8/(1+sqrt(33)))
    assert gap>lb>0
    return dict(exact_determinant_comparisons=ct, negative_control_m2_n1_energy7=(dense(2,1,(3,1,3,-1),7,False)==40 and dense(2,1,(3,1,4,-1),7,False)==37),sample_m5_n4_normalized_det_at_i=dense(5,4,(3,1,3,-1),1,True), off_real_witness_E="i",gap_midpoint_10000=gap, analytic_lower_bound=lb, predicted_second_imaginary_moment=4, actual_second_imaginary_moment=0)
if __name__=="__main__": print(json.dumps(check(),indent=2))
