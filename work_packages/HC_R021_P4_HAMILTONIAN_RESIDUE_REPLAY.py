#!/usr/bin/env python3
"""Exact exterior-algebra fixture for L026; does not prove geometric existence."""
from fractions import Fraction as Q
from itertools import combinations
def mul(A,B):
    C={}
    for a,x in A.items():
        for b,y in B.items():
            if set(a)&set(b): continue
            sign=(-1)**sum(i>j for i in a for j in b)
            k=tuple(sorted(a+b))
            C[k]=C.get(k,Q(0))+sign*x*y
    return {k:v for k,v in C.items() if v}
def add(A,B):
    C=A.copy()
    for k,v in B.items():C[k]=C.get(k,Q(0))+v
    return {k:v for k,v in C.items() if v}
def scale(A,v):return {k:v*x for k,x in A.items()}
def pow_(A,n):
    B={():Q(1)}
    for _ in range(n):B=mul(B,A)
    return B
D1={(0,1):Q(1),(2,3):Q(1)}
D2={(4,5):Q(1),(6,7):Q(1)}
D=add(D1,D2);top=tuple(range(8))
assert mul(pow_(D1,2),pow_(D2,2))[top]==4
for a in (Q(2),Q(7,3),Q(47)):
    b=1/a;H=add(scale(D1,a),scale(D2,b))
    for k,r,q in [(2,2,1),(6,3,7),(1176,2,7056)]:
        N=r*k
        Delta=add(scale(pow_(D,3),Q(r*r*k**3,12)),scale(pow_(H,3),Q(r*N*q,3)))
        assert mul(Delta,D2)[top]==r*r*k**3+4*r*N*q*a
        assert mul(Delta,D1)[top]==r*r*k**3+4*r*N*q*b
    # Complementary-block holomorphic factors cannot pair with that block D_j.
    for hol,Dj in [((0,2),D1),((4,6),D2)]:
        for antihol in combinations((1,3,5,7),2):
            assert not mul(mul({hol:Q(1)},{antihol:Q(1)}),Dj)
print("Exact block pairings, positivity and complementary wedge checks passed")
