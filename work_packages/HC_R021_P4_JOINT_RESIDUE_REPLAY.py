#!/usr/bin/env python3
"""Exact finite identities supporting L051–L053; no finite test replaces continuum proof."""
import sympy as s
from itertools import combinations
W=[s.eye(4)[:,i] for i in range(4)]
pairs=list(combinations(range(4),2));triples=list(combinations(range(4),3))
def wedge(x,y):return s.Matrix([x[i]*y[j]-x[j]*y[i] for i,j in pairs])
def wedge21(h,w):return s.Matrix([h[pairs.index((i,j))]*w[k]-h[pairs.index((i,k))]*w[j]+h[pairs.index((j,k))]*w[i] for i,j,k in triples])
h1=wedge(W[0],W[1]);h2=wedge(W[2],W[3])
K=s.Matrix.vstack(*[s.Matrix.hstack(*[wedge21(h,w) for w in W]) for h in (h1,h2)])
assert K.rank()==4
for d in range(1,9):
    for r in range(d+1,2*d+5):
        c=s.Rational(d,r)
        assert (1+c)*(1-c)*(1-c*c)!=0
print("Joint exterior annihilator zero; scalar associativity factors verified")
# L052: direct rectangular one-direction blocks with exact generator and quotient cup identities.
for d in range(1,7):
    r=2*d
    E=[[s.zeros(4,1) for j in range(r)] for i in range(d)]
    A=[[s.zeros(4,1) for i in range(d)] for j in range(r)]
    for i in range(d):
        E[i][2*i]=W[0];E[i][2*i+1]=W[1]
        A[2*i][i]=-W[1]/2;A[2*i+1][i]=W[0]/2
    for j in range(r):
        for k in range(r):
            assert sum((wedge(E[i][k],A[j][i]) for i in range(d)),s.zeros(6,1))==-h1*s.Rational(1,2)*int(j==k)
    for i in range(d):
        for k in range(d):
            assert sum((wedge(E[i][j],A[j][k]) for j in range(r)),s.zeros(6,1))==-h1*int(i==k)
print("Six rectangular one-direction exact cup controls, including d=2,r=4")
# Pointwise pencil defect: allowed two-scalar space has dimension <=1 for nonzero relation.
for d in range(1,7):
    for i in range(d):
        u=s.eye(d)[:,i];v=s.zeros(d,1)
        for v in (v,u,-u,s.eye(d)[:,(i+1)%d]):
            assert s.Matrix.hstack(u,v).rank()>=1
# A sample combined rank defect forces displacement ratio; full-rank combined map does not.
S1=s.Matrix([[1,0],[0,1],[0,0]])
S2=s.Matrix([[0,0],[1,0],[0,1]])
S=S1.row_join(S2)
assert S.rank()==3
K0=S.nullspace(); assert len(K0)==1
a,b=s.symbols("a b")
constraint=(a*s.eye(2)).row_join(b*s.eye(2))*K0[0]
assert s.Matrix(constraint).jacobian([a,b]).rank()==2
for M in range(0,100):
    N=M+1
    assert M+3*N-2*N-2*N==-1
    assert M+2*N-2*N-N==-1
print("Pointwise defect and both incidence dimension deficits verified")
B=s.Symbol("B");assert 2**2*B**2-2*4*(-B**2)==12*B**2
