#!/usr/bin/env python3
"""Finite exact checks of the line-contraction and determinantal relations, not geometric existence."""
import sympy as s
from itertools import combinations
pairs=list(combinations(range(4),2)); B=s.Matrix(4,4,lambda i,j:s.Symbol(f'b{i}{j}'))
expr=[]
for a,b in [(0,1),(2,3)]:
    for p,q in pairs:
        expr.append(int(a==p)*B[b,q]-int(a==q)*B[b,p]-int(b==p)*B[a,q]+int(b==q)*B[a,p])
M,_=s.linear_eq_to_matrix(expr,list(B))
assert M.rank()==10
for v in M.nullspace():
    V=s.Matrix(4,4,list(v))
    assert s.trace(V[:2,:2])==s.trace(V[2:,2:])==0
    assert V[:2,2:]==s.zeros(2) and V[2:,:2]==s.zeros(2)
print("L041 simultaneous line contraction kernel: dimension 6, block trace zero")
# Determinantal invariance: dM=C M-M B, exact 2x2 minors tested by first-order differentiation.
A=s.Matrix([[1,2,3],[2,4,6],[0,1,1]])
C=s.Matrix([[1,2,0],[0,-1,1],[3,0,2]])
B=s.Matrix([[0,1,2],[2,0,-1],[1,3,0]])
dA=C*A-A*B
t=s.Symbol('t')
for I in combinations(range(3),2):
    for J in combinations(range(3),2):
        lhs=s.diff((A+t*dA).extract(I,J).det(),t).subs(t,0)
        rhs=0
        for a,i in enumerate(I):
            for k in range(3):
                K=list(I);K[a]=k
                rhs+=C[i,k]*A.extract(K,J).det()
        for a,j in enumerate(J):
            for k in range(3):
                K=list(J);K[a]=k
                rhs-=B[k,j]*A.extract(I,K).det()
        assert lhs==rhs
print("L041 all nine 2x2 minor derivative identities verified")
r,b,l=s.symbols('r b l')
ch2=b*b/2-b*(b+l)
assert s.expand(b*b-2*r*ch2-((r+1)*b*b+2*r*b*l))==0
print("L042 exact divisor modification discriminant")
# Dimension bound is for the full independent tensor span.
for r in range(1,8):
    h1=s.eye(6)[:,0];h2=s.eye(6)[:,5]
    cols=[s.kronecker_product(h,s.eye(r)[:,j]) for h in (h1,h2) for j in range(r)]
    assert s.Matrix.hstack(*cols).rank()==2*r
print("L042 paired tensor-span dimensions 2r verified for ranks 1–7")
