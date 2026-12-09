#!/usr/bin/env python3
"""Exact rational cochain fixtures; not an explicit Jacobian or continuum proof."""
import sympy as s
from itertools import combinations
W=list(s.eye(4).columnspace());P=list(combinations(range(4),2))
def vec(M):return s.Matrix(list(M))
def d1(xs,ops):return s.Matrix.vstack(*[vec(ops[i](xs[j])-ops[j](xs[i])) for i,j in P])
units=[]
for i in range(4):
 for j in range(4):
  M=s.zeros(4);M[i,j]=1;units.append(M)
N=[s.zeros(4) for _ in W];N[0][0,1]=1;N[2][2,3]=1
J=s.diag(s.Matrix([[0,1],[-1,0]]),s.Matrix([[0,1],[-1,0]]))
def setup(N):
 D=s.Matrix.hstack(*[d1([U if i==k else s.zeros(4) for i in range(4)],[lambda A,N0=N0:N0*A-A*N0 for N0 in N]) for k in range(4) for U in units])
 K=s.Matrix.hstack(*[d1([u if i==k else s.zeros(4,1) for i in range(4)],[lambda A,N0=N0:N0*A for N0 in N]) for k in range(4) for u in W])
 Z=[[v[4*i:4*i+4,0] for i in range(4)] for v in K.nullspace()]
 return D,Z
D,Z=setup(N)
assert D.rank()==30 and len(Z)==10
D0=s.Matrix.hstack(*D.columnspace())
def endpoint(l):
 X=[[v.T*J for v in z] for z in Z];nu=[v.T*J for v in l]
 zeroR=[s.zeros(1,4)]*4;zeroC=[s.zeros(4,1)]*4
 def middle(x,y):return s.Matrix.vstack(*[vec(l[i]*x[j]-l[j]*x[i]+y[j]*nu[i]-y[i]*nu[j]) for i,j in P])
 A=s.Matrix.hstack(*[middle(x,zeroC) for x in X],*[middle(zeroR,y) for y in Z],D0)
 H=s.Matrix.hstack(*[s.Matrix([(x[j]*l[i]-x[i]*l[j])[0] for i,j in P]) for x in X],s.zeros(6,len(Z)+D0.cols))
 return H*s.Matrix.hstack(*A.nullspace())
h1=s.eye(6)[:,0];h2=s.eye(6)[:,5]
for beta in (0,1,2):
 for delta in (0,1,3):
  for a,b in ((W[1],W[3]),(W[2],W[3]),(W[3],W[1])):
   l=[a[i]*W[0]+beta*int(i==0)*W[1]+b[i]*W[2]+delta*int(i==2)*W[3] for i in range(4)]
   I=endpoint(l)
   assert I.row_join(h1).row_join(h2).rank()>I.rank()
   if beta==delta==1 and a==W[1] and b==W[3]:
    assert I.rank()==1 and I.row_join(h1+h2).rank()==1
print("L063: 27 exact cochain fixtures; balanced boundary gives one endpoint line")
N=[s.zeros(4) for _ in W];N[0][0,2]=1;N[1][0,3]=N[1][1,2]=1;N[2][1,3]=1
D,Z=setup(N)
assert len(Z)==8
assert all(v[2:4,0]==s.zeros(2,1) for z in Z for v in z)
K=s.Matrix.hstack(*[s.Matrix.vstack(*[vec(N0*U-U*N0) for N0 in N]) for U in units])
assert len(K.nullspace())==5
print("L064: upper-only closed one-forms; scalar plus square-zero endomorphism algebra")
