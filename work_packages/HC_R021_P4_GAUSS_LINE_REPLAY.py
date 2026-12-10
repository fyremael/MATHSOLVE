#!/usr/bin/env python3
"""Exact arithmetic for L068-L071; continuum line detection and geometry separate."""
import sympy as s
from itertools import combinations
W=list(s.eye(4).columnspace()); pairs=list(combinations(range(4),2))
def wedge(a,b):return s.Matrix([a[i]*b[j]-a[j]*b[i] for i,j in pairs])
zero=s.zeros(4,1); z6=s.zeros(6,1)
h1=wedge(W[0],W[1]);h2=wedge(W[2],W[3])
# Exact quotient by annihilating linear equations of representative lines.
for a,b,c,d in [(W[0],W[1],W[2],W[3]),(W[2],W[3],W[0],W[1]),
                 (W[0]+W[2],W[1]+W[3],W[0]-W[2],W[1]-W[3])]:
    K=s.Matrix.hstack(*[wedge(x,w) for x in (c,d) for w in W])
    ev=wedge(a,b).T
    assert K.rank()==5 and ev*K==s.zeros(1,8)
    assert ev.rank()==1
print("L068: exact Koszul restriction exterior kernels on three line controls")
J2=s.Matrix([[0,1],[-1,0]]); Z=s.zeros(2); I=s.eye(2)
pi1=s.diag(J2,Z);pi2=s.diag(Z,J2)
def block(a,b,c,d):return s.BlockMatrix([[a,b],[c,d]]).as_explicit()
A=block(Z,I,Z,Z); B=block(Z,Z,s.diag(1,-1),Z)
def pairing(alpha,w):
    assert sum((wedge(W[j],w[j]) for j in range(4)),z6)==z6
    return s.Matrix.vstack(*[sum((wedge(M[j,:].T,w[j])-wedge(P[j,:].T,alpha[j]) for j in range(4)),z6) for M,P in ((A,pi1),(B,pi2))])
a1=pairing([W[0],zero,zero,zero],[zero]*4)
a2=pairing([zero,zero,W[2],zero],[zero]*4)
t1=pairing([zero]*4,[W[3],zero,zero,W[0]])
t2=pairing([zero]*4,[zero,W[2],W[1],zero])
assert a1==s.Matrix.vstack(h1,z6) and a2==s.Matrix.vstack(z6,h2)
assert t1==s.Matrix.vstack(h2,h1) and t2==s.Matrix.vstack(-h2,h1)
basis=s.Matrix.hstack(a1,(t1-t2)/2,(t1+t2)/2,a2)
assert basis.rank()==4
# Both complete endpoint matrices for h1,h2 (entrywise transpose sign).
for h,cols in [(h1,[basis[:,0],basis[:,2]]),(h2,[basis[:,1],basis[:,3]])]:
    for i in range(2):
        for j in range(2):
            assert cols[j][6*i:6*(i+1),0]==int(i==j)*h
print("L070: actual cup image contains four independent pure slots; both full endpoint matrices")
J=block(s.zeros(4),s.eye(4),-s.eye(4),s.zeros(4))
a=s.Matrix(s.symbols('a1:5'));b=s.Matrix(s.symbols('b1:5'))
def U(n):return s.Matrix.vstack(s.Matrix.hstack(n,A*n,B*n),s.Matrix.hstack(s.zeros(4,1),pi1*n,pi2*n))
assert s.simplify(U(a).T*J*U(a))==s.zeros(3)
M=s.expand(U(a).T*J*U(b))
p=lambda i,j:a[i]*b[j]-a[j]*b[i]
expected=s.Matrix([[0,p(0,1),p(2,3)],[p(0,1),p(0,3)-p(1,2),0],[p(2,3),0,p(0,3)+p(1,2)]])
assert s.simplify(M-expected)==s.zeros(3)
assert s.expand(M.det()+p(0,1)**2*(p(0,3)+p(1,2))+p(2,3)**2*(p(0,3)-p(1,2)))==0
for a0,b0 in [(W[0],W[1]),(W[2],W[3])]:
    assert (U(a0).T*J*U(b0)).rank()==2
# Direct line cochain block trace: a regular column in upper O², row kills upper.
l0=s.Matrix([1,0,0,0]);l1=s.Matrix([0,1,0,0])
J4=block(Z,I,-I,Z);n0=l0.T*J4;n1=l1.T*J4
x0=s.Matrix(1,4,s.symbols('x:4'));x1=s.Matrix(1,4,s.symbols('xx:4'))
y0=s.Matrix(4,1,s.symbols('y:4'));y1=s.Matrix(4,1,s.symbols('yy:4'))
K=l0*x1-l1*x0+y1*n0-y0*n1
assert s.expand(s.trace(K[:2,:2])-(x1*l0-x0*l1)[0])==0
assert n0[:,:2]==s.zeros(1,2) and n1[:,:2]==s.zeros(1,2)
print("L069/L071: charge-three jumping matrix, two pure jumping lines, exact block-trace identity")
S=s.Symbol('S');e=8-(1+S+S*S/2)-(1-S+S*S/2)
g=e-2*(1+S+S*S/2)-2*(1-S+S*S/2)
assert s.expand(e)==6-S*S and s.expand(g)==2-3*S*S
print("L070: middle and normalized cohomology rank/Chern identities")
