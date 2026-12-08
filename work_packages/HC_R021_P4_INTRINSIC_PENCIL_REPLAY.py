#!/usr/bin/env python3
"""Exact arithmetic/exterior checks for L054–L056; geometry proved separately."""
import sympy as s
from itertools import combinations
P=list(combinations(range(4),2)); T3=list(combinations(range(4),3))
W=list(s.eye(4).columnspace())
def wedge(a,b):return s.Matrix([a[i]*b[j]-a[j]*b[i] for i,j in P])
def wedge21(h,w):return s.Matrix([h[P.index((i,j))]*w[k]-h[P.index((i,k))]*w[j]+h[P.index((j,k))]*w[i] for i,j,k in T3])
h1=wedge(W[0],W[1]);h2=wedge(W[2],W[3])
assert s.Matrix.hstack(*[wedge21(h1+h2,w) for w in W]).rank()==4
for w in W:
    M=s.Matrix.hstack(*[wedge(w,t) for t in W])
    assert M.row_join(h1).row_join(h2).rank()>M.rank()
print("L054 symplectic cup isomorphism; complementary wedge obstruction")
# L055 and L056 GRR at rank two (formal intersection ring).
A,J,S,q,k,m,H=s.symbols("A J S q k m H")
B=2*A
ch2v=B**2/2-J
ch2g=s.expand(ch2v-2*A*A+A*A)
assert ch2g==A*A-J
assert s.expand(B*B-4*ch2v)==4*(J-A*A)
assert s.expand(ch2g.subs(J,A*A))==0
print("L055/L056 normalized character and discriminant identities")
a,u,v,T=s.symbols("a u v T",nonzero=True); b=1/a
x=u+v*(2*a-b);y=u+v*(2*b-a)
assert s.simplify(x*x+4*x*y+y*y-3*(2*u*u+2*(a+b)*u*v+(6-(a+b)**2)*v*v))==0
assert s.simplify(2*(2*a-b)+(2*b-a)-3*a)==0
assert s.simplify((2*a-b)+2*(2*b-a)-3*b)==0
t=s.symbols("t",real=True);root=(-T+s.sqrt(3*T*T-12))/2
assert s.simplify((2*t*t+2*T*t+6-T*T).subs(t,root))==0
for T0 in (47,322,1154):
    for m0 in (1,3,5,11):
        for q0 in (1,7,100):
            u0=s.Rational(m0*m0+3,2*m0);v0=s.Rational(q0,6*m0)
            f=2*u0*u0+2*T0*u0*v0+(6-T0*T0)*v0*v0
            # rational comparison of squared inequality, both sides positive
            assert (f>=0)==((2*u0/v0+T0)**2>=3*T0*T0-12)
print("L056 full class coefficients, square identity, 36 exact bound fixtures")
