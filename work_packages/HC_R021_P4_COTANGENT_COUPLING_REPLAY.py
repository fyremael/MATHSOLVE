#!/usr/bin/env python3
"""Exact exterior coefficient checks for L039/L040; continuum proofs are separate."""
import sympy as s
from itertools import combinations
pairs=list(combinations(range(4),2))
# L039: rank-three image of each nonzero w, normalized coordinate witness.
for k in range(4):
    rows=[]
    for j in range(4):
        rows.append([int(j==a)*int(k==b)-int(j==b)*int(k==a) for a,b in pairs])
    assert s.Matrix(rows).rank()==3
E=s.Matrix(4,4,lambda i,j:s.Symbol(f'u{i}{j}'))
W=s.Matrix(4,4,lambda i,j:s.Symbol(f'w{i}{j}'))
l=s.symbols('l:6'); variables=list(E)+list(W)+list(l)
for A,r in [(s.Matrix([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]]),4),
            (s.Matrix([[0,1,0,0],[-1,0,0,0],[0,0,0,0],[0,0,0,0]]),2),(s.zeros(4),0)]:
    eq=[]
    for i in range(4):
        for j in range(4):
            for t,(a,b) in enumerate(pairs):
                eq.append(A[j,a]*E[i,b]-A[j,b]*E[i,a]-int(i==j)*l[t]-(int(i==a)*W[j,b]-int(i==b)*W[j,a]))
    M,_=s.linear_eq_to_matrix(eq,variables); N=M.nullspace()
    assert A.rank()==r and all(v[-6:,0]==s.zeros(6,1) for v in N)
    assert M.rank()==(37 if r else 22)
    print("L039 skew rank",r,"system rank",M.rank(),"ell projection zero")
# L040: mixed antiholomorphic components of the diagonal exterior map.
u=s.Matrix(4,4,lambda i,j:s.Symbol(f'v{i}{j}'))
eq=[]
for h,k in pairs:
    for p,q in pairs:
        if p//2==q//2:continue
        eq.append(int(h==p)*u[k,q]-int(k==p)*u[h,q]-int(h==q)*u[k,p]+int(k==q)*u[h,p])
M,_=s.linear_eq_to_matrix(eq,list(u))
assert M.rank()==15
assert M*s.Matrix([1,0,0,0,0,1,0,0,0,0,-1,0,0,0,0,-1])==s.zeros(M.rows,1)
a1=s.symbols('a:4');a2=s.symbols('b:4')
w=s.Matrix(4,16,lambda j,i:s.Symbol(f'c{j}_{i}'));vars=list(a1)+list(a2)+list(w)
expr=[]
for j in range(4):
    for h,k in pairs:
        for p,q in pairs:
            left=(a2[h]*int(k==j)-a2[k]*int(h==j))*int((p,q)==(0,1))-(a1[h]*int(k==j)-a1[k]*int(h==j))*int((p,q)==(2,3))
            def term(i,r):return int(i==p)*w[j,4*r+q]-int(i==q)*w[j,4*r+p]
            expr.append(left-(term(h,k)-term(k,h)))
M,_=s.linear_eq_to_matrix(expr,vars)
assert M.shape==(144,72) and M.rank()==72
print("L040 mixed-projection rank 15/16; joint wedge system rank 72/72")
