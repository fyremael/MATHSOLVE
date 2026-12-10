#!/usr/bin/env python3
"""Exact cochains for L065-L067; actual section existence and uniform proof separate."""
import sympy as s
from itertools import combinations
P=list(combinations(range(4),2)); W=list(s.eye(4).columnspace())
J2=s.Matrix([[0,1],[-1,0]])
def wedge(a,b):return s.Matrix([a[i]*b[j]-a[j]*b[i] for i,j in P])
# Positive scalar endpoint from kernel of normal map.
B=s.BlockMatrix([[s.zeros(2),s.eye(2)],[s.eye(2),s.zeros(2)]]).as_explicit()
J4=s.diag(J2,J2);assert B.T*J4==J4*B
w=[W[3],s.zeros(4,1),s.zeros(4,1),W[0]]
assert sum((wedge(W[j],w[j]) for j in range(4)),s.zeros(6,1))==s.zeros(6,1)
curved=sum((wedge(B[:,j],w[j]) for j in range(4)),s.zeros(6,1))
h1=wedge(W[0],W[1]);h2=wedge(W[2],W[3])
assert curved==h2-h1 and s.Matrix.hstack(curved,h1).rank()==2
print("L065: actual scalar endpoint classes h2-h1 and h1 span both pure directions")
def endpoint(B,J4,lc):
    J=s.diag(J4,J2);assert B.T*J4==J4*B
    L=[s.zeros(6,2) for i in W]
    for i in range(4):L[i][i,0]=1;L[i][:4,1]=B[:,i]
    for a in range(4):
        for i in range(2):L[a][4+i,1]=lc[i][a]
    N=[l.T*J for l in L]
    xs=s.symbols('x:48');ys=s.symbols('y:48');hs=s.symbols('h:6')
    X=[s.Matrix(2,6,xs[12*i:12*i+12]) for i in range(4)]
    Y=[s.Matrix(6,2,ys[12*i:12*i+12]) for i in range(4)]
    eq=[]
    for k,(a,b) in enumerate(P):
        eq+=list(L[a]*X[b]-L[b]*X[a]+Y[b]*N[a]-Y[a]*N[b])
        eq+=list(X[b]*L[a]-X[a]*L[b]-hs[k]*s.eye(2))
        eq+=list(N[a]*Y[b]-N[b]*Y[a]+hs[k]*s.eye(2))
    M=s.linear_eq_to_matrix(eq,xs+ys+hs)[0]
    # Exact dual row-space certificate: h-coordinate functionals vanish on nullspace.
    K=M.nullspace()
    I=s.Matrix.hstack(*[k[-6:,0] for k in K]) if K else s.zeros(6,0)
    return I.rank()
pairs=[(W[0],W[1]),(W[2],W[3]),(W[0],W[2]),(W[0]+W[2],W[1]+W[3]),(W[0]+W[2],W[1]-W[3]),(W[0],W[1]+W[3]),(W[0],W[0]),(s.zeros(4,1),s.zeros(4,1))]
for B0 in [B,s.diag(1,1,-1,-1)]:
    for p in pairs:assert endpoint(B0,J4,p)<=1
assert endpoint(B,J4,pairs[0])==0
print("L066: 16 regular semisimple fixtures; full scalar endpoint control has zero compatible endpoint")
J4=s.zeros(4);J4[:2,2:]=s.eye(2);J4[2:,:2]=-s.eye(2)
N=s.zeros(4);N[:2,2:]=J2
assert N*N==s.zeros(4) and N.rank()==2
for p in pairs:assert endpoint(N,J4,p)==0
print("L067: eight nilpotent boundary fixtures, zero compatible endpoint")

# L067 uniform inner-block certificates (canonical self-adjoint normal forms).
def inner_matrix(B,J4):
    L=[s.zeros(4,2) for i in W]
    for i in range(4):L[i][i,0]=1;L[i][:,1]=B[:,i]
    N=[l.T*J4 for l in L]
    xs=s.symbols('xx:32');ys=s.symbols('yy:32');hs=s.symbols('hh:6')
    X=[s.Matrix(2,4,xs[8*i:8*i+8]) for i in range(4)]
    Y=[s.Matrix(4,2,ys[8*i:8*i+8]) for i in range(4)]
    eq=[]
    for k,(a,b) in enumerate(P):
        eq+=list(L[a]*X[b]-L[b]*X[a]+Y[b]*N[a]-Y[a]*N[b])
        eq+=list((X[b]*L[a]-X[a]*L[b]-hs[k]*s.eye(2))[:,0])
        eq+=list((N[a]*Y[b]-N[b]*Y[a]+hs[k]*s.eye(2))[0,:])
    return s.linear_eq_to_matrix(eq,xs+ys+hs)[0]
sem=[({6:1,20:1,36:-1,37:-1},[0,1,0,0,0,0]),
     ({7:1,40:1,56:-1,57:-1},[0,0,1,0,0,0]),
     ({2:-1,21:1,60:1,76:-1,77:-1},[0,0,0,1,0,0]),
     ({3:-1,41:1,80:1,96:-1,97:-1},[0,0,0,0,1,0]),
     ({0:1,5:1,16:-1,17:-1,18:-2,42:1,67:-1,116:-1,117:-1},[-1,0,0,0,0,1])]
nil=[({0:1,5:1,16:-1},[1,0,0,0,0,0]),
     ({7:1,24:1,40:1,56:-1},[0,0,1,0,0,0]),
     ({2:-1,21:1,60:1,76:-1},[0,0,0,1,0,0]),
     ({3:-1,6:-1,17:-1,20:-2,36:1,41:1,64:1,96:-1},[0,-1,0,0,1,0]),
     ({23:-1,39:1,110:1,116:-1},[0,0,0,0,0,1])]
for B0,J0,cert in [(s.diag(1,1,-1,-1),s.diag(J2,J2),sem),(N,J4,nil)]:
    M0=inner_matrix(B0,J0)
    assert M0.shape==(120,70)
    for coeff,target in cert:
        row=sum((v*M0[i,:] for i,v in coeff.items()),s.zeros(1,70))
        assert row==s.Matrix([[0]*64+target])
    assert s.Matrix([target for _,target in cert]).rank()==5
    assert M0.rank()==63
    assert s.Matrix.hstack(*[v[-6:,0] for v in M0.nullspace()]).rank()==1
print("L067 uniform: ten sparse integer row-space certificates on the two exhaustive canonical inner-block forms")
