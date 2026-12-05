#!/usr/bin/env python3
"""Exact arithmetic regression for L035/L036; not the continuum proof."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import lcm,isqrt
def coeff(x,y,T):return (-3*x*x-2*T*x*y-y*y,-2*x*y-T*y*y)
def mixed(x,y,T,k):
    p=[x+y*(T-1),x+y*T];q=[x,x+y]
    return (min(p)>k and max(q)<-k) or (max(p)<-k and min(q)>k)
def fixture(T,q):
    ap=T*T-2*T-7;am=T*T+2*T-7
    k=max(4,2*(isqrt((ap*q)//16)+1));s=k//4+1
    assert 4*k*k>ap*q and 4*s>k
    bp=(s*(T+1),-2*s);bm=(-2*s*(T-1),4*s)
    assert coeff(*bp,T)==(s*s*ap,4*s*s)
    assert coeff(*bm,T)==(4*s*s*am,-16*s*s)
    types=[(0,0),bp,tuple(-x for x in bp),bm,tuple(-x for x in bm)]
    for (x,y),(u,v) in combinations(types,2):
        assert mixed(x-u,y-v,T,k)
    wm=(Q(7*k*k,4)-Q(ap*q,4))/(4*s*s*(ap+am))
    wp=Q(q,4*s*s)+4*wm;w0=1-wp-wm
    assert min(wp,wm,w0)>0
    assert wp*s*s*ap+wm*4*s*s*am==Q(7*k*k,4)
    assert wp*4*s*s-wm*16*s*s==q
    m=lcm(wp.denominator,wm.denominator,w0.denominator)
    counts=tuple(int(w*m) for w in (wp,wm,w0))
    assert sum(counts)==m
    n=4*m;r=2*n
    # D^3 and H^3 coefficients of -i_*ch2(G).
    assert 2*m*k*Q(7*k*k,12)-Q(m*k**3,2)==Q(n*k**3,6)
    assert 2*m*k*Q(q,3)==Q(n*k*q,6)
    return k,s,m,counts,r
for t in range(3,101):
    for q in (1,2,3,5,7,11,13):fixture(t**4-4*t*t+2,q)
assert fixture(47,1)==(24,7,863184,(6328,481,856375),6905472)
print("686 exact-character, mixed-weight and coefficient cases passed")
print(fixture(47,1))
for a,b in product(range(-3,4),repeat=2):
    if a or b:
        e=(Q(a),Q(b));h1=(Q(1),Q(0));h2=(Q(0),Q(1))
        def proportional(x,y):return x[0]*y[1]==x[1]*y[0]
        assert not (proportional(e,h1) and proportional(e,h2))
print("48 nonzero two-direction extension fixtures checked")
