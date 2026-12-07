#!/usr/bin/env python3
"""Exact cohomology and graph fixtures, not a substitute for the continuum proof."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import isqrt
import sympy as s
F=s.Matrix([[2,1],[1,1]]);d=F.inv();C=d**2
assert F.det()==1 and F.trace()==3 and s.trace(C**2)==47
I=s.eye(4);Rm=s.diag(F,F);B0=s.diag(1,1,-1,-1);B1=s.diag(d**2,-d**2);H=s.diag(C**2,C**2)
for B in (B0,B1):
    assert Rm*B==B*Rm and s.trace(B)==s.trace(Rm*B)==0
t=s.Symbol('t')
for rows,cols in product(list(combinations(range(4),3)),repeat=2):
    for B,target in ((B0,I),(B1,H)):
        p=s.Poly(s.expand((I+t*B).extract(rows,cols).det()),t)
        assert p.coeff_monomial(t**2)==-target.extract(rows,cols).det()
print("Both degree-six identities checked on 16 exterior entries")
def four_squares(n):
    pairs={}
    for x in range(isqrt(n)+1):
        for y in range(isqrt(n-x*x)+1):pairs[x*x+y*y]=(x,y)
    for z,p in pairs.items():
        if n-z in pairs:return (*p,*pairs[n-z])
    raise AssertionError(n)
def check(ms,q):
    r=4*len(ms);k=24
    assert sum(m*m for m in ms)==len(ms)*q
    vertices=list(product(range(len(ms)),(-1,1),(-1,1)))
    coeffs=[(t*Q(k,2),t*s*ms[j]) for j,s,t in vertices]
    assert sum(x for x,y in coeffs)==sum(y for x,y in coeffs)==0
    assert sum(x*y for x,y in coeffs)==0
    assert -Q(k,3)*sum(x*x for x,y in coeffs)/2==-Q(r*k**3,24)
    assert -Q(k,3)*sum(y*y for x,y in coeffs)/2==-Q(r*k*q,6)
    graph={v:set() for v in vertices}
    for v,w in combinations(vertices,2):
        j,a,b=v;h,c,d=w
        if b==d or (j==h and a==-c and b==-d):
            graph[v].add(w);graph[w].add(v)
            u,z=coeffs[vertices.index(v)];u1,z1=coeffs[vertices.index(w)]
            if b==d:assert u==u1
            else:assert abs(u-u1)==k and z==z1
    reach={vertices[0]}
    while (new:=reach.union(*(graph[v] for v in reach)))!=reach:reach=new
    assert len(reach)==r
for q in range(1,257):check(four_squares(4*q),q)
for m in range(1,17):check((m,),m*m)
print("256 integral-q rank-16 and 16 square-q rank-4 character/graph fixtures passed")
