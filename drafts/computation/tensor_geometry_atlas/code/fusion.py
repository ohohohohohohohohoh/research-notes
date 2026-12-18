"""Exact residue cameras. No optical calibration assumptions, sensors see x mod q only.
Any two of the three noninteractive packets must determine all object IDs exactly.
No third-party dependency. Run under Python >=3.10, without -O.
"""
from itertools import product,combinations
from collections import Counter
import json
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'data'

def single(x):
    z12,z15,z20=(x%q for q in [12,15,20])
    a,b=z12%4,z12%3
    return (4*((a%2)^(b%2))+2*(a//2)+b//2,
            z15,5*(z20%2)+(z20%5+z20%4//2)%5)

def pack(seq,base):return sum((x%base)*base**i for i,x in enumerate(seq))

def packet12(x):
    a=pack(x,4);b=pack(x,3)
    return (((a&3)^(b&3))<<7)|((b>>2)<<4)|(a>>2)
def packet15(x):
    b=pack(x,3);c=pack(x,5)
    return ((b&3)<<7)|(((b>>2)^(c&7))<<4)|(c>>3)
def packet20(x):
    c=pack(x,5);a=pack(x,4)
    return ((a&3)<<7)|((c&7)<<4)|((a>>2)^(c>>3))
def triple(xs):
    return [f(tuple(x%q for x in xs)) for f,q in zip((packet12,packet15,packet20),(12,15,20))]
def recover(ps,missing):
    # Each of the three chunks has one parity and two unmodified shares.
    a,b,c=[None if i==missing else p for i,p in enumerate(ps)]
    if a is None:
        a=((c>>7)^(b>>7))<<7 | ((((b>>4)^(c>>4))&7)<<4) | ((c^b)&15)
    if b is None:
        b=((a>>7)^(c>>7))<<7 | ((((a>>4)^(c>>4))&7)<<4) | ((c^a)&15)
    if c is None:
        c=((a>>7)^(b>>7))<<7 | ((((b>>4)^(a>>4))&7)<<4) | ((a^b)&15)
    pa=((a&15)<<2)|(c>>7)
    pb=(((a>>4)&7)<<2)|(b>>7)
    pc=((b&15)<<3)|((c>>4)&7)
    # CRT weights for moduli 4,3,5 are 45,40,36.
    return tuple((45*((pa//4**i)%4)+40*((pb//3**i)%3)+36*((pc//5**i)%5))%60 for i in range(3))
def main():
    if not __debug__:raise RuntimeError('Run without -O')
    one=[single(x) for x in range(60)]
    for i in range(3):
        assert len({p[:i]+p[i+1:] for p in one})==60
    assert [max(v).bit_length() for v in zip(*one)]==[3,4,4]
    count=0
    for xs in product(range(60),repeat=3):
        code=triple(xs)
        assert min(code)>=0 and max(code)<512
        for absent in range(3):
            assert recover(code,absent)==xs
            count+=1
    assert count==648000
    print('Decoded 60 distinct one-object IDs from each surviving pair.')
    print('All',count,'three-object input/erasure cases decoded exactly.')
    (D/'fusion.json').write_text(json.dumps({'one_object_packets':one,'triple_tests':count},
        separators=(',',':'))+'\n',encoding='utf8')
if __name__=='__main__':main()
