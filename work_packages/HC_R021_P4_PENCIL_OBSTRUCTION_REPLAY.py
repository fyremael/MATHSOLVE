#!/usr/bin/env python3
"""Finite exact checks supporting L057–L059 (not continuum verification)."""
import sympy as s
# Dual multiplication on P1: span x,y times homogeneous degree a-3.
for a in range(2,25):
    if a==2:
        assert a-1==1
    else:
        cols=[]
        for j in range(a-2):
            cols.extend([s.eye(a-1)[:,j],s.eye(a-1)[:,j+1]])
        assert s.Matrix.hstack(*cols).rank()==a-1
print("P1 common kernel: exactly degree -2")
A,S,C=s.symbols("A S C")
g=1+(S+2*A)*(A*A+C)/2
pg=3+4*A**3/3+S*A*A+S*S*A/3
assert s.expand(2*(g-4)-pg-(2*A**3/3-S*S*A/3+(S+2*A)*C-9))==0
# GRR h0(L+B) on Y
B=s.Symbol("B")
chi=(S+B)**3/6-S*(S+B)**2/4+S*S*(S+B)/6-S**3/24
assert s.expand(chi-S**3/24)==B**3/6+S*B**2/4+S*S*B/6
print("Genus, canonical Euler characteristic and lower bound identities")
a,b,c,x,y,z=s.symbols("a b c x y z", nonzero=True)
q=s.Matrix([[x,y]]); k=s.Matrix([-y,x]); F=s.Matrix([[a,b],[c,-a]])
assert s.expand((q*F*k)[0])==b*x*x-2*a*x*y-c*y*y
u,v=s.symbols("u v"); col=s.Matrix([u,v])
gamma=col*q-s.eye(2)*(q*col)[0]/2
assert s.simplify(s.trace(gamma))==0 and s.expand(s.trace(gamma*F)-(q*F*col)[0])==0
assert s.simplify(q*gamma-(q*col)[0]*q/2)==s.zeros(1,2)
# Local jet map and determinant derivative
M=s.diag(z,1);N=s.Matrix([[z*a,b],[c,-a]])
P=N*M.inv()
assert s.trace(M.adjugate()*N)==0 and s.trace(P)==0
assert s.simplify(M.inv()*P*M)==s.Matrix([[a,b/z],[c,-a]])
assert s.det(M+s.Symbol("t")*N).coeff(s.Symbol("t"),1)==0
print("Trace-paired residue dual and determinant-preserving first jet checked")
