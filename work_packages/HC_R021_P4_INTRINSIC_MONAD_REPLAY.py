#!/usr/bin/env python3
"""Finite exact checks of L024 class identity and L025 residue witness. Not geometry proof."""
from fractions import Fraction as Q
from itertools import combinations

for t in range(3,101):
    T=t**4-4*t*t+2
    for q0 in (1,2,3,5,7,11,13):
        ell=1
        while ell*ell*q0<=T: ell+=1
        k=24*ell*ell*q0;q=144*ell*ell*q0
        u=k//12-2*T;v=6
        assert u>0 and u%2==0 and k-u-v*T>0
        assert k*k*(u+Q(v*T,3))==Q(k**3,12)
        assert k*k*Q(v,3)==Q(k*q,3)
print("686 exact class arithmetic checks passed")
pairs=list(combinations(range(4),2))
def wedge(a,b):
    return [a[i]*b[j]-a[j]*b[i] for i,j in pairs]
def rank(rows):
    a=[list(map(Q,r)) for r in rows];s=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(s,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[s],a[pivot]=a[pivot],a[s];p=a[s][j];a[s]=[v/p for v in a[s]]
        for i in range(len(a)):
            if i!=s:
                p=a[i][j];a[i]=[x-p*y for x,y in zip(a[i],a[s])]
        s+=1
    return s
for lam,expected in [([1,0,0,0],1),([0,0,1,0],1),([1,0,1,0],2),([1,2,3,4],2)]:
    vals=[wedge(lam,[int(i==j) for i in range(4)]) for j in range(4)]
    assert rank([[r[0],r[-1]] for r in vals])==expected
print("incident residue witness projection checks passed")
