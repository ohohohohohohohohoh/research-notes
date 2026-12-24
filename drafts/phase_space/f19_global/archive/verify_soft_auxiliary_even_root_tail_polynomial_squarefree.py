"""Exact integer certificate for Q_{k,d} squarefree, d<=120.
No third-party dependencies. Coefficients stored lowest power first.
"""
from math import isqrt
P=2147483647
LIMIT=120

def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def rem(a,b):
    a=a.copy()
    inv=pow(b[-1],P-2,P)
    while len(a)>=len(b):
        j=len(a)-len(b)
        f=a[-1]*inv%P
        for i,x in enumerate(b):
            a[j+i]=(a[j+i]-f*x)%P
        trim(a)
    return a

def main():
    assert P%2 and all(P%i for i in range(3,isqrt(P)+1,2))
    fac=[1]*(2*LIMIT+1)
    for i in range(1,len(fac)):
        fac[i]=fac[i-1]*i%P
    invfac=[1]*len(fac)
    invfac[-1]=pow(fac[-1],P-2,P)
    for i in range(len(fac)-1,0,-1):
        invfac[i-1]=invfac[i]*i%P
    def choose(n,k):
        return fac[n]*invfac[k]*invfac[n-k]%P
    count=0
    for d in range(1,LIMIT+1):
        for k in range(1,d+1):
            a=[0]*(k+1)
            for j in range(k+1):
                a[k-j]=fac[2*j]*choose(k,j)*choose(d,j)%P
            assert a[-1]==1 and a[0]
            b=[i*a[i]%P for i in range(1,len(a))]
            while b:
                a,b=b,rem(a,b)
            assert len(a)==1,(k,d,a)
            count+=1
    print(f"PASS {count} pairs (all 1<=k<=d<={LIMIT}), prime {P}")

if __name__=="__main__":
    main()

