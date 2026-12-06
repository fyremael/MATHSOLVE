#!/usr/bin/env python3
"""Exact sl2 fixtures, not the continuum geometric proof."""
import sympy as s
for d in range(1,13):
    H=s.diag(*[d-2*j for j in range(d+1)])
    X=s.zeros(d+1);Y=s.zeros(d+1)
    for j in range(1,d+1): X[j-1,j]=j*(d-j+1)
    for j in range(d): Y[j+1,j]=1
    comm=lambda A,B:A*B-B*A
    assert comm(H,X)==2*X and comm(H,Y)==-2*Y and comm(X,Y)==H
    # Every positive-weight +2 matrix has entries one above the diagonal.
    # The lowering commutator on these basis matrices is injective.
    cols=[]
    for j in range(1,d+1):
        u=s.zeros(d+1);u[j-1,j]=1
        assert comm(H,u)==2*u
        cols.append(s.Matrix(list(comm(Y,u))))
    assert s.Matrix.hstack(*cols).rank()==d
    # Finite-dimensional exact one-direction cancellation.
    J=H/2;b=-Y/2
    assert comm(X,b)==-J
print("12 irreducible sl2 tower fixtures: one-direction cancellation and transverse kernel zero")
# Reducible representations, including repeated weights and gaps.
for sizes in [(1,2),(2,3),(3,3),(1,4,5),(2,2,4)]:
    hs=[];xs=[];ys=[]
    for n in sizes:
        d=n-1;h=s.diag(*[d-2*j for j in range(n)]);x=s.zeros(n);y=s.zeros(n)
        for j in range(1,n):x[j-1,j]=j*(d-j+1)
        for j in range(d):y[j+1,j]=1
        hs.append(h);xs.append(x);ys.append(y)
    H=s.diag(*hs);X=s.diag(*xs);Y=s.diag(*ys);n=sum(sizes)
    assert comm(X,Y)==H
    cols=[]
    for i in range(n):
        for j in range(n):
            if H[i,i]-H[j,j]==2:
                u=s.zeros(n);u[i,j]=1;cols.append(s.Matrix(list(comm(Y,u))))
    if cols:assert s.Matrix.hstack(*cols).rank()==len(cols)
print("5 reducible sl2 fixtures: no positive weight vector killed by lowering")
