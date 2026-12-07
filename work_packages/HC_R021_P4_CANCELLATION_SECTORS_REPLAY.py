#!/usr/bin/env python3
"""Finite exact fixtures for L046–L048, not a replacement for continuum proofs."""
from itertools import product, combinations
from fractions import Fraction as F
import sympy as s
# A rational block-scalar class x+y sqrt(5) and its conjugate.
# Index 0,2,4; a nonzero pair cannot have one zero embedding.
for x,y in product(range(-5,6),repeat=2):
    if x==y==0:continue
    n=x*x-5*y*y
    assert n!=0
    index=2 if n<0 else (0 if x>0 else 4)
    assert index in (0,2,4)
print("120 nonzero quadratic block-scalar index fixtures")
# The sector cancellation identity: any active pair stays in the sector.
# Use arbitrary rational shifts, with each sector centered at common mean.
S=s.Matrix([1,0]);mean=s.Matrix([F(2,3),F(-1,5)])
for left,right in [((-2,1,1),(-1,0,1)),((-3,3),(-5,2,3)),((0,),(0,0))]:
    cs=[mean+t*S for t in left+right];r=len(cs)
    avg=sum(cs,s.zeros(2,1))/r
    assert avg==mean
    cov=sum(((c-avg)*(c-avg).T for c in cs),s.zeros(2))
    assert cov==sum(t*t for t in left+right)*(S*S.T)
    assert (-r*cov)[0,0]<=0
# For each possible nonzero e, its wedge image cannot contain both pure block forms.
pairs=list(combinations(range(4),2))
def wedge_map(e):
    return s.Matrix([[e[i]*int(j==k)-e[j]*int(i==k) for k in range(4)] for i,j in pairs])
l1=s.eye(6)[:,0];l2=s.eye(6)[:,5]
for e in product(range(-1,2),repeat=4):
    M=wedge_map(e)
    assert M.row_join(l1).row_join(l2).rank()>M.rank()
    assert M.row_join(l1+l2).rank()>M.rank()
print("81 exterior fixtures: no single wedge image contains both pure directions or their nondecomposable sum")
# Full pure tensor span for rank 3 cannot be supplied by a common two-dimensional input.
for es in product([(1,0),(0,1),(1,1),(1,-1)],repeat=3):
    M=s.Matrix([[-b,a] for a,b in es])
    assert M.rank()<=2
print("64 shared-input pure-block rank-three quotient fixtures")
# Exact local lattice transformation: polar diagonal and upper-right first-jet constraints.
z=s.Symbol("z",nonzero=True);u=s.Symbol("u");v=s.Symbol("v")
for r in range(2,7):
    for d in range(1,r):
        P=s.diag(*([z]*d+[1]*(r-d)))
        D=s.diag(*([1]*d+[0]*(r-d)))
        C=s.diag(*([-F(r-d,r)/z]*d+[F(d,r)/z]*(r-d)))
        C[0,d]=z*u;C[d,0]=v/z
        assert s.trace(C)==0
        A=s.simplify(P.inv()*C*P+D/z-s.eye(r)*F(d,r)/z)
        assert A[0,d]==u and A[d,0]==v
        assert all(not a.has(z) for a in A)
        C[0,d]=u # residue still valid, but first jet fails
        A=P.inv()*C*P+D/z-s.eye(r)*F(d,r)/z
        assert s.simplify(A[0,d]-u/z)==0
print("15 exact lattice block fixtures: residue alone misses first-jet obstruction")
