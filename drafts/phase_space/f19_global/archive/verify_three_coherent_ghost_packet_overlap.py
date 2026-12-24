from fractions import Fraction as Q
eps,delta=Q(1,10000),Q(1,100)
m=eps*(1+2*delta)/(1+eps+eps*delta)
A,B,C=m/eps,1-m,delta*(2-m)
assert Q(1019,1000)<=A<=Q(102,100) and Q(999,1000)<=B<=1 and 0<C<=Q(1,50)
h=eps/(2*delta)
assert h==Q(1,200)
upper=Q(102,100)**2+Q(1,50)**2-Q(14,11)*Q(1019,1000)*Q(999,1000)+Q(4,3)*Q(1,50)+Q(2,3)*Q(1,199)
assert upper<-Q(1,5)
print('Exact rational overlap upper:',upper,'=',float(upper),'< -1/5')

