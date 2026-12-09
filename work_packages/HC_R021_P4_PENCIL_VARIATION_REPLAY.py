#!/usr/bin/env python3
"""Finite exact controls for L060–L062; continuum arguments separate."""
import sympy as s
from itertools import combinations
q1,q2=s.symbols("q1 q2")
q=s.Matrix([[q1,q2]]);k=s.Matrix([-q2,q1])
a,b,c=s.symbols("a b c")
p=s.expand((q*s.Matrix([[a,b],[c,-a]])*k)[0])
assert p==b*q1**2-2*a*q1*q2-c*q2**2
assert s.Matrix([[s.expand(p).coeff(q1,2).coeff(x) for x in (a,b,c)],[s.expand(p).coeff(q1,1).coeff(q2,1).coeff(x) for x in (a,b,c)],[s.expand(p).coeff(q2,2).coeff(x) for x in (a,b,c)]]).rank()==3
print("All quadratic jet corrections span")
W=list(s.eye(4).columnspace());pairs=list(combinations(range(4),2))
def wedge(x,y):return s.Matrix([x[i]*y[j]-x[j]*y[i] for i,j in pairs])
def check(lam,nu):
    xs=s.symbols("x:16");ys=s.symbols("y:16");x=[s.Matrix(xs[4*i:4*i+4]) for i in range(4)];y=[s.Matrix(ys[4*i:4*i+4]) for i in range(4)]
    eq=s.Matrix.vstack(*[wedge(lam[i],x[j])+wedge(nu[j],y[i]) for i in range(4) for j in range(4)])
    B=eq.jacobian(xs+ys)
    H=sum((wedge(lam[j],x[j]) for j in range(4)),s.zeros(6,1)).jacobian(xs+ys)
    K=B.nullspace();image=H*s.Matrix.hstack(*K) if K else s.zeros(6,0)
    e1=wedge(W[0],W[1]);e2=wedge(W[2],W[3])
    assert image.row_join(e1).row_join(e2).rank()>image.rank()
    return image
for t in (-3,-1,1,2,5):
    J=s.diag(s.Matrix([[0,1],[-1,0]]),s.Matrix([[0,t],[-t,0]]))
    nu=[sum((J[i,j]*W[i] for i in range(4)),s.zeros(4,1)) for j in range(4)]
    I=check(W,nu);assert I.rank()==1
    f=sum((wedge(W[j],nu[j]) for j in range(4)),s.zeros(6,1))
    assert I.row_join(f).rank()==1
for rank in range(4):
    for perm in [(0,1,2,3),(0,2,1,3)]:
        lam=[W[perm[i]] if i<rank else s.zeros(4,1) for i in range(4)]
        nu=[-lam[1],lam[0],-lam[3],lam[2]]
        check(lam,nu)
print("13 exact moving and deficient boundary-rank cochain fixtures; no joint pure span")
S=s.Symbol("S")
assert s.expand(-((-S)**2+S**2)/2)==-S**2
print("Bott quotient nonzero second character")
