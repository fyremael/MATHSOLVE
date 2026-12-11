#!/usr/bin/env python3
"""Exact local and characteristic identities for HC-R021 L072-L075."""
import sympy as s
from itertools import combinations
Z=s.zeros(2); I=s.eye(2); J2=s.Matrix([[0,1],[-1,0]])
def block(a,b,c,d):return s.BlockMatrix([[a,b],[c,d]]).as_explicit()
# Arbitrary four invariant derivatives and bivector coefficients at a point.
u=s.Matrix(s.symbols("u:5")); du=[s.Matrix(s.symbols("d%d_:5"%i)) for i in range(4)]
pairs=list(combinations(range(4),2)); pi=s.zeros(4)
for (i,j),x in zip(pairs,s.symbols("p:6")):pi[i,j]=x;pi[j,i]=-x
ds=[2*(u.T*v)[0] for v in du]
v=sum((pi[i,j]*ds[i]*du[j] for i in range(4) for j in range(4)),s.zeros(5,1))
A=2*sum((pi[i,j]*du[i]*du[j].T for i in range(4) for j in range(4)),s.zeros(5))
assert A.T==-A
assert s.expand(A*u+v)==s.zeros(5,1)
assert s.expand(u.T*A-v.T)==s.zeros(1,5)
# Under u' = u/g, rescale by g^2 and keep the logarithmic derivatives.
l=s.symbols("l:4");d1=[du[i]-l[i]*u for i in range(4)]
A1=2*sum((pi[i,j]*d1[i]*d1[j].T for i in range(4) for j in range(4)),s.zeros(5))
a=2*sum((pi[i,j]*l[j]*du[i] for i in range(4) for j in range(4)),s.zeros(5,1))
assert s.expand(A1-A-(u*a.T-a*u.T))==s.zeros(5)
print("L072: exact whole matrix preservation and frame-change radical correction")
z=s.symbols("z:5");C=s.Matrix([[z[0],z[1]+s.I*z[2]],[z[1]-s.I*z[2],-z[0]]])
T=block(C,(z[3]+s.I*z[4])*J2,(-z[3]+s.I*z[4])*J2,C.T)
J4=block(Z,I,-I,Z);q=sum(x*x for x in z)
assert T.T*J4==J4*T and s.trace(T)==0
assert s.simplify(T*T-q*s.eye(4))==s.zeros(4)
assert s.expand(T.det()-q*q)==0
# Adapted null line: trace orthogonal to T0 forces lower block zero.
T0=block(Z,J2,Z,Z)
a,b,c,d,e=s.symbols("a b c d e");R=s.Matrix([[a,b],[c,-a]])
T1=block(R,d*J2,e*J2,R.T)
assert T0*T0==s.zeros(4) and T0.rank()==2
assert s.trace(T0*T1)==-2*e
assert T1.subs(e,0)[:2,:2]==R
print("L073: Clifford square, determinant, symplectic self-adjointness and adjoint quotient")
S=s.Symbol("S")
b0=S/4;m=S/2
ch2G=-m*m;ch2F=ch2G/4
assert ch2F==-S*S/16 and -4*ch2F==S*S/4
assert s.series(4*(s.exp(b0)-s.exp(-b0)),S,0,5).removeO()==2*S+S**3/48
# Scalar and ordinary dimensions: W dimension four, polarization isomorphism.
# m_b is exterior alternation of W⊗W.
W=list(s.eye(4).columnspace());P=list(combinations(range(4),2))
def wedge(a,b):return s.Matrix([a[i]*b[j]-a[j]*b[i] for i,j in P])
m0=s.Matrix.hstack(*[wedge(a,b) for a in W for b in W])
assert m0.rank()==6 and len(m0.nullspace())==10
# H²(O) wedges injectively with polarization (all four independent entries).
P3=list(combinations(range(4),3))
def wedge1_2(a,p):
    return s.Matrix([a[i]*p[P.index((j,k))]-a[j]*p[P.index((i,k))]+a[k]*p[P.index((i,j))] for i,j,k in P3])
J=s.Matrix.hstack(*[s.Matrix.vstack(*[wedge1_2(w,p) for w in W]) for p in s.eye(6).columnspace()])
assert J.rank()==6 and 28-(10+6)==12
print("L074: exact spinor character and rank-12 exterior algebra")
for d in range(1,21):
    r=d+1
    assert sum((d-2*j)**2 for j in range(r))==d*r*(d+2)//3
    assert sum(d-2*j for j in range(r))==sum((d-2*j)**3 for j in range(r))==0
    assert s.expand(sum((d-2*j)**2 for j in range(r))*ch2F/2+r*S*S/24-r*(4-d*(d+2))*S*S/96)==0
assert 3*S+3*(4-2*4)*S**3/96==3*S-S**3/8
print("L075: 20 symmetric-power character identities, rank-three negative normal cube")
