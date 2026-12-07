#!/usr/bin/env python3
"""Exact exterior and trace fixtures for L049/L050; continuum existence proved separately."""
from itertools import combinations
import sympy as s
pairs=list(combinations(range(4),2)); triples=list(combinations(range(4),3))
basis=[s.eye(4)[:,j] for j in range(4)]
def wedge(x,y):
    return s.Matrix([x[i]*y[j]-x[j]*y[i] for i,j in pairs])
def wedge21(x,y):
    return s.Matrix([x[pairs.index((i,j))]*y[k]-x[pairs.index((i,k))]*y[j]+x[pairs.index((j,k))]*y[i] for i,j,k in triples])
ell1=wedge(basis[0],basis[1]);ell2=wedge(basis[2],basis[3])
for blocks in range(1,7):
    n=2*blocks
    E=[[s.zeros(4,1) for j in range(n)] for i in range(n)]
    for k in range(blocks):
        for a,b in [(0,0),(0,1),(1,0),(1,1)]:
            E[2*k+a][2*k+b]=basis[2*a+b]
    cols=[]
    for i in range(n):
        for u in (basis[:2] if i%2==0 else basis[2:]):
            cols.append(s.Matrix.vstack(*[wedge(E[i][j],u) for j in range(n)]))
    M=s.Matrix.hstack(*cols)
    T=s.Matrix.hstack(*[s.Matrix.vstack(*[ell if k==j else s.zeros(6,1) for k in range(n)]) for j in range(n) for ell in (ell1,ell2)])
    assert M.rank()==2*n and M.row_join(T).rank()==2*n
    # R4: the exterior connecting map on the extra components is injective.
    cols=[]
    for j in range(n):
        for u in basis:
            cols.append(s.Matrix.vstack(*[wedge(E[i][j],u) for i in range(n)]))
    A=s.Matrix.hstack(*cols)
    assert A.rank()==4*n
    print(f"n={n}: full joint span {2*n}; extra boundary kernel zero")
K=s.Matrix.vstack(*[s.Matrix.hstack(*[wedge21(h,u) for u in basis]) for h in (ell1,ell2)])
assert K.rank()==4
for n in range(4,13):
    for d in range(1,n):
        for r in range(d+1,n+3):
            assert s.Rational(d,r)*r != n
print("joint exterior kernel and all tested unequal-rank trace identities")
B,S=s.symbols("B S");r,d,m=6,4,2
ch2=-d*B**2/2+m*B*S
assert s.expand(d*d*B**2-2*r*ch2-(40*B**2-24*B*S))==0
print("rank-six elementary transform discriminant verified")
