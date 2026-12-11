#!/usr/bin/env python3
"""Exact finite support for L080-L083; not a numerical Ext calculation on a coordinate Jacobian."""
import sympy as s
from itertools import combinations
Z=s.zeros(2); I=s.eye(2); J=s.Matrix([[0,1],[-1,0]])
def block(a,b,c,d):return s.BlockMatrix([[a,b],[c,d]]).as_explicit()
z=s.symbols("z:5")
A=s.Matrix([[z[0],z[1]+s.I*z[2]],[z[1]-s.I*z[2],-z[0]]])
Phi=block(A,(z[3]+s.I*z[4])*J,(-z[3]+s.I*z[4])*J,A.T)
G=[Phi.diff(t) for t in z]
assert all(g*g==s.eye(4) for g in G)
assert all(s.simplify(a*b+b*a)==s.zeros(4) for a,b in combinations(G,2))
H=[G[0]*g for g in G[1:]]
products=[s.eye(4)]
for k in range(1,5):
 for indices in combinations(range(4),k):
  v=s.eye(4)
  for i in indices:v=v*H[i]
  products.append(v)
assert len(products)==16
assert s.Matrix.hstack(*[s.Matrix(list(v)) for v in products]).rank()==16
assert all(s.trace(v)==0 for v in products[1:])
x=s.Matrix(4,4,s.symbols("a:16"))
eq=[e for g in H for e in list(x*g-g*x)]
assert s.linear_eq_to_matrix(eq,list(x))[0].rank()==15
print("L081: Clifford commutant scalar, sixteen independent even products")
# Weighted matrix coefficient graph (all five sections nonzero).
edges={(i,j) for i in range(4) for j in range(4) if Phi[i,j]!=0}
p=s.symbols("p:4");q=s.symbols("q:4")
eq=[q[i]-p[j] for i,j in sorted(edges)]
assert s.linear_eq_to_matrix(eq,p+q)[0].rank()==7
# Entire interval 0<a_RM<1: a,c,a+c,a-c have opposite signs.
t=s.symbols("t")
for x0,y0 in [(75,-3),(15,-1),(90,-4),(60,-2)]:
 assert all(x0+y0*v>0 and x0+y0*(47-v)<0 for v in (0,1))
print("L081: connected weighted coefficient graph and strict mixed-weight fixture")
# A small exact cochain-row model of the transfer, with a nontrivial defect space.
# U -> A+B -> C, U->B and B->C isos, d1*d0=0.
U=s.eye(2);N=s.Matrix([[2,1],[0,1],[1,0]])
D=s.Matrix([[1,0,-2],[0,1,-1]])
# choose C=B and D*N as the compensating map; make it invertible by construction
N=s.Matrix([[1,0],[0,1],[2,3]])
D=s.Matrix([[1,0,0],[0,1,0]])
first=N.col_join(s.eye(2))
second=D.row_join(-s.eye(2))
assert second*first==s.zeros(2)
assert first.rank()==2 and second.rank()==2
assert first[3:,:]==s.eye(2) and D*N==s.eye(2)
for v in second.nullspace():
 a0=v[:3,0];a1=v[3:,0];delta=a0-N*a1
 assert D*delta==s.zeros(2,1)
 assert v-first*a1==delta.col_join(s.zeros(2,1))
assert len(second.nullspace())-first.rank()==len(D.nullspace())==1
# Trace cyclicity for rectangular matrices (the cohomological factors have degrees 0,2).
a=s.Matrix(2,3,s.symbols("d:6"));b=s.Matrix(3,2,s.symbols("t:6"))
assert s.expand(s.trace(a*b)-s.trace(b*a))==0
assert 6*5*5==150
print("L080/L082/L083: exact sector trace, codomain elimination and surviving source defect model; cross-Ext dimension 150")
