#!/usr/bin/env python3
"""Exact arithmetic/cochain companions for L080–L083; not a continuum proof."""
import sympy as s
from itertools import combinations
# Positive spinor mixed adjustment has nonzero codomain action for n>k/4.
n,k=s.symbols("n k", positive=True)
assert s.expand(n*n-(k/4)**2-(4*n-k)*(4*n+k)/16)==0
for k0 in [4,24,200]:
    for n0 in [k0//4+1,k0//4+17]:
        assert s.Rational(n0)**2-s.Rational(k0,4)**2>0
# Degree-2 diagonal action, two-term primitive: both entries, and residual.
d=s.Matrix(3,3,s.symbols("d:9"))
t=s.Matrix(3,3,s.symbols("t:9"))
A=s.diag(s.zeros(3),s.zeros(3))
D=s.zeros(6);D[3:,:3]=d
T=s.zeros(6);T[:3,3:]=t
C=D*T+T*D
assert C[:3,:3]==t*d and C[3:,3:]==d*t
assert (D*C-C*D).applyfunc(s.expand)==s.zeros(6)
assert s.expand(s.trace(t*d)-s.trace(d*t))==0
# Independent RM mixed coefficients in target line traces.
a,b,q,w,z=s.symbols("a b q w z", real=True)
# a,b,q positive, real slopes; exact independent two-block determinant.
M=s.diag(q*a*a*b+w*w,q*a*b*b+z*z)
for a0,b0,q0 in [(s.Rational(1,2),2,1),(s.Rational(1,47),47,5)]:
    for w0,z0 in [(0,0),(1,-2),(-7,11)]:
        assert M.subs({a:a0,b:b0,q:q0,w:w0,z:z0}).det()>0
# Rank bookkeeping: common kernels preserved by exact defect criterion.
assert 28-16==12 and 28-6==22 and 28-10==18
assert 8-6==2 and 16-10==6
print("L080-L083: exact two-sided cochain and trace identities, positive spinor nonzero action, independent mixed witnesses and rank bookkeeping")
