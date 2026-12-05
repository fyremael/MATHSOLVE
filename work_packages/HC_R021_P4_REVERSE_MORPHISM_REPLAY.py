#!/usr/bin/env python3
"""L033/L034 finite exact checks; not a substitute for the continuum proof."""
from fractions import Fraction as Q
from math import isqrt,lcm
from itertools import combinations
def norm(x,y,T):return x*x+x*y*T+y*y
def coeff(x,y,T):return (-3*x*x-2*T*x*y-y*y,-2*x*y-T*y*y)
def mixed(x,y,T):
    # a in (T-1,T), b in (0,1): strict endpoint signs suffice.
    p=[x+y*(T-1),x+y*T];q=[x,x+y]
    return min(p)>0 and max(q)<0 or max(p)<0 and min(q)>0
def fixture(T,q):
    ap=T*T-2*T-7;am=T*T+2*T-7
    k=max(4,2*(isqrt((ap*q)//16)+1));s=k//4+1
    bp=(s*(T+1),-2*s);bm=(-2*s*(T-1),4*s)
    assert k%2==0 and 4*s>k and 4*k*k>ap*q
    assert coeff(*bp,T)==(s*s*ap,4*s*s)
    assert coeff(*bm,T)==(4*s*s*am,-16*s*s)
    types=[(0,0),bp,tuple(-x for x in bp),bm,tuple(-x for x in bm)]
    for (x,y),(u,v) in combinations(types,2):assert mixed(x-u,y-v,T)
    for x,y in (bp,bm):
        assert mixed(2*x,2*y,T) and mixed(2*x-k,2*y,T)
        n0=norm(2*x,2*y,T);n1=norm(2*x-k,2*y,T)
        assert n1<n0<0 and n1*n1>n0*n0
    wm=(Q(k*k)-Q(ap*q,4))/(4*s*s*(ap+am))
    wp=Q(q,4*s*s)+4*wm;w0=1-wp-wm
    assert min(wp,wm,w0)>0
    assert wp*s*s*ap+wm*4*s*s*am==k*k
    assert wp*4*s*s-wm*16*s*s==q
    m=lcm(wp.denominator,wm.denominator,w0.denominator)
    counts=tuple(int(w*m) for w in (wp,wm,w0))
    assert sum(counts)==m
    return k,s,m,counts,4*m
for t in range(3,101):
    T=t**4-4*t*t+2
    for q in (1,2,3,5,7,11,13):fixture(T,q)
assert fixture(47,1)==(24,7,863184,(4600,49,858535),3452736)
print("686 exact character, mixed weight and index dimension fixtures passed")
print("T=47,q=1:",fixture(47,1))
# Matrix trace pairing with matrix units detects every coefficient.
for n in range(1,8):
    for i in range(n):
        for j in range(n):
            b=[[int((a,c)==(i,j)) for c in range(n)] for a in range(n)]
            c=[[int((a,d)==(j,i)) for d in range(n)] for a in range(n)]
            assert sum(c[a][d]*b[d][a] for a in range(n) for d in range(n))==1
print("140 matrix-unit trace witnesses passed")
