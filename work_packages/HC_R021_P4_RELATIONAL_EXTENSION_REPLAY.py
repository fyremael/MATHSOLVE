#!/usr/bin/env python3
"""L030–L032 exact finite regression of composition constraints, not the geometry proof."""
from fractions import Fraction as F
from itertools import product

# In a two-dimensional H^1 slice the two normal directions are independent.
h1=(F(1),F(0)); h2=(F(0),F(1))
def prop(a,b):return a[0]*b[1]==a[1]*b[0]
for a,b in product(range(-3,4),repeat=2):
    if (a,b)==(0,0):continue
    e=(F(a),F(b))
    assert not (prop(e,h1) and prop(e,h2))
    if prop(e,h1):
        c=-1/e[0]
        assert tuple(h+c*x for h,x in zip(h1,e))==(0,0)
    if prop(e,h2):
        c=-1/e[1]
        assert tuple(h+c*x for h,x in zip(h2,e))==(0,0)
print("48 nonzero extension-direction fixtures: at most one pure direction")

def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def I(n,s=1):return [[s*int(i==j) for j in range(n)] for i in range(n)]
def zero(p,q):return [[0]*q for _ in range(p)]
for T in ([[1,0],[0,1]],[[1,2],[0,1]],[[2,1],[1,1]],[[0,1],[1,0]]):
    a,b=T[0];c,d=T[1];det=a*d-b*c
    inv=[[F(d,det),F(-b,det)],[F(-c,det),F(a,det)]]
    B=[[(-F(1,2))*x for x in row] for row in inv]
    assert mm(T,B)==mm(B,T)==I(2,-F(1,2))
    # A different nonzero coefficient cannot be annihilated by this invertible B.
    for entries in product(range(-1,2),repeat=4):
        E=[list(entries[:2]),list(entries[2:])]
        if mm(E,B)==zero(2,2):assert E==zero(2,2)
print("Exact two-level reverse-map matrix fixtures passed")
# ch(exp S - exp -S) truncated on a fourfold: odd degrees only.
from math import factorial
assert [F(1-(-1)**j,factorial(j)) for j in range(5)]==[0,2,0,F(1,3),0]
print("Exact supported control character: 2S + S^3/3")
