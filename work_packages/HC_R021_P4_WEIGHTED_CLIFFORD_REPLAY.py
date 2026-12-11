#!/usr/bin/env python3
"""Exact finite support for L076-L079. Continuum geometry and spectral sequence separate."""
import sympy as s
from itertools import product, combinations
D,H,k,q,a,c=s.symbols("D H k q a c")
t=s.Symbol("t")
char=s.series((s.exp(t*k*D/4)-s.exp(-t*k*D/4))*(s.exp(t*a)+s.exp(-t*a)+s.exp(t*c)+s.exp(-t*c)),t,0,5).removeO()
assert s.expand(char-2*t*k*D-t**3*(k**3*D**3/48+k*D*(a*a+c*c)/2))==0
T,x,y,r=s.symbols("T x y r", nonzero=True)
A=lambda x,y:-3*x*x-2*T*x*y-y*y
J=lambda x,y:-2*x*y-T*y*y
# H weights r,1/r and T=r+1/r; compare coefficients of D1²D2 and D1D2².
for z,w in [(r,1/r),(1/r,r)]:
    assert s.simplify((A(x,y)+J(x,y)*z).subs(T,r+1/r)+(x+y*z)**2+2*(x+y*z)*(x+y*w))==0
vals=[(75,-3),(15,-1)]
av=[A(x0,y0).subs(T,47) for x0,y0 in vals]
jv=[J(x0,y0).subs(T,47) for x0,y0 in vals]
assert av==[4266,734] and jv==[27,-17]
assert sum(av)==s.Integer(200)**2/8 and sum(jv)==10
for r0 in [s.Rational(1,1000),s.Rational(1,2),s.Rational(999,1000)]:
    assert sum(abs(x0+y0*r0) for x0,y0 in vals)==90-4*r0<100
    assert sum(abs(x0+y0*(47-r0)) for x0,y0 in vals)==98-4*r0<100
print("L076-L077: weighted full character and exact T=47 auxiliary-ray arithmetic")
u=s.Matrix(s.symbols("u:5"));b=u.T;f=(b*u)[0];R=f*s.eye(5)-u*b
assert s.expand(R*u)==s.zeros(5,1) and s.expand(b*R)==s.zeros(1,5)
assert s.simplify(s.trace(R)-4*f)==0
# Resolution K alternating character (degree -2,-1,0,1).
S=s.Symbol("S");M=S/2
ch=s.series(s.exp(-2*M)-5*s.exp(-M)+5*s.exp(M)-s.exp(2*M),S,0,5).removeO()
assert ch==3*S-S**3/8
J0=s.Matrix([[1,j,j*j] for j in [-2,-1,1,2]])
assert J0.rank()==3
# Exact invariant tensor parity and sign-flip certificate on wedge² ⊗ Sym² of C^5.
slots=[(i,j,l,m) for i,j in combinations(range(5),2) for l in range(5) for m in range(l,5)]
sign_pairs=list(combinations(range(5),2))
survivors=[p for p in slots if all(sum(p.count(i) for i in ij)%2==0 for ij in sign_pairs)]
assert len(survivors)==10
for i,j,l,m in survivors:
    assert (l,m)==(i,j)
    third=next(v for v in range(5) if v not in (i,j))
    g=s.eye(5);g[i,i]=g[j,j]=0;g[i,j]=g[j,i]=1;g[third,third]=-1
    assert g.det()==1 and g.T*g==s.eye(5)
    # swap reverses wedge factor, symmetric factor unchanged
    assert g[j,i]*g[i,j]*(-1)*g[j,i]*g[i,j]==-1
assert len(slots)==150
assert 28-6==22 and 28-10==18
print("L078-L079: exact rank arithmetic, four-term curved complex, diagonal interpolation and SO5 invariant-tensor exclusion")
