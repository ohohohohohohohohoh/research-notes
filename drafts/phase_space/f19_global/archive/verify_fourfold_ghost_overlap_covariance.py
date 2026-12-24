from fractions import Fraction as Q
delta,eps=Q(1,1000),Q(1,10**8)
a={j:(Q(1,2) if j==2 else Q(1,3) if j==3 else delta/j) for j in range(1,7)}
assert min(a.values())>=delta/6
assert 4*sum(a.values())<4
assert 48*eps/delta<Q(1,1000)
upper=-16*Q(7,22)/5+Q(256,1000)+256*delta+256*delta**2
assert upper<-Q(2,5)
B=4*sum(a[j]*j*j for j in a)
assert 20<=B<=21
assert 2/(1+4*eps)>Q(199,100)
assert Q(4,3)*B+2304*eps<Q(199,100)*B
print('signed limit bound:',upper,'=',float(upper),'; B=',B)

