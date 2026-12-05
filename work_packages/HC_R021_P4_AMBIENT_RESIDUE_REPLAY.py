#!/usr/bin/env python3
"""Exact finite/exterior-algebra replay for L028/L029, not the continuum holonomy proof."""
from itertools import combinations
from fractions import Fraction as Q

pairs=list(combinations(range(4),2))
basis=[(h,a) for h in pairs for a in pairs]
alive=[]
for h,a in basis:
    if all(not (i in h and j not in a) for i in range(4) for j in range(4) if i//2==j//2):
        alive.append((h,a))
assert alive==[((0,1),(0,1)),((2,3),(2,3))]
# For each elementary map, nonzero monomials have distinct images.
for i in range(4):
    for j in range(4):
        if i//2!=j//2: continue
        images=[(tuple(v for v in h if v!=i),tuple(sorted(a+(j,)))) for h,a in basis if i in h and j not in a]
        assert len(images)==len(set(images))
print("36-dimensional (2,2) space: common elementary-block kernel exactly 2")

for d in [(1,2,-1,-2),(3,-2,5,-6),(0,0,0,0),(-2,7,1,-6)]:
    assert sum(d)==0
    for z in [[(0,0)]*4,[(1,2),(-3,1),(4,-1),(2,2)]]:
        n=[x*x+y*y for x,y in z]
        lhs=sum(d[a]*d[b]-n[2*a+b-2] for a in (0,1) for b in (2,3))
        assert lhs==-(d[0]+d[1])**2-sum(n)
print("Primitive cross-block Chern-Weil identity fixtures passed")
for r,k,q,a in [(4,6,5,Q(2)),(2,8,7,Q(3,2)),(6,12,2,Q(5))]:
    b=1/a; N=r*k
    m1=Q(r*k*k,8)+r*q*a/2
    m2=Q(r*k*k,8)+r*q*b/2
    assert k*m1==Q(r*k**3,8)+N*q*a/2
    assert k*m2==Q(r*k**3,8)+N*q*b/2
    assert m1>0 and m2>0
print("Exact target pure-block coefficients and control positivity checked")
