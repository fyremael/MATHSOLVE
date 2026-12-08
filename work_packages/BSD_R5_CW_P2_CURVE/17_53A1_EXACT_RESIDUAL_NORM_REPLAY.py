"""Exact arithmetic for CURVE-55--57; no external dependencies."""
from pathlib import Path
import runpy
from itertools import product
old=runpy.run_path(str(Path(__file__).with_name("11_53A1_RESIDUAL_LOCALIZATION_REPLAY.py")))
mul,norm=old["mul"],old["norm"]
p=(-2,4,-1)
r=old["r"]
assert r==7
theta,u,pi=(0,1,0),(-1,2,0),(-1,3,1)
def val(x,l):
    assert x
    v=0
    while x%l==0: x//=l; v+=1
    return v
def eval_at(v,x): return sum(a*x**i for i,a in enumerate(v))
def bit2(v):
    N=norm(v,p); a=eval_at(v,r)
    assert a%2
    odd=N//2**val(N,2)*pow(a,-1,8)%8
    return int(odd in (3,5))
def bit53(v):
    N=norm(v,p)
    assert eval_at(v,19)%53
    return val(N,53)%2
matrix=[tuple(fun(v) for v in (theta,u,pi)) for fun in (bit2,bit53)]
assert matrix==[(0,1,0),(0,0,1)]
assert [v for v in product(range(2),repeat=3) if all(sum(a*b for a,b in zip(row,v))%2==0 for row in matrix)]==[(0,0,0),(1,0,0)]
# Check X=-2+2theta-theta^2 and theta=(X^2+X+4)/8.
X=(-2,2,-1)
X2=mul(X,X,p)
X3=mul(X2,X,p)
assert tuple(X3[i]-3*X2[i]+8*X[i]+16*(i==0) for i in range(3))==(0,0,0)
assert tuple(X2[i]+X[i]+4*(i==0) for i in range(3))==(0,8,0)
minusX=tuple(-x for x in X)
assert norm(minusX,p)==16
assert eval_at(minusX,r)%8==5
assert val(norm(minusX,p),2)%2==0
assert (bit2(minusX),bit53(minusX))==(1,0)
# Distinct invariants distinguish all eight global classes.
signature=lambda v:(val(norm(v,p),2)%2,bit2(v),bit53(v))
assert [signature(v) for v in (theta,u,pi)]==[(1,0,0),(0,1,0),(0,0,1)]
assert signature(minusX)==signature(u)
print("PASS: exact cup matrix",matrix,"Kummer(P)=u, residual base norm line=theta")
print("Scope: finite arithmetic; duality, inverse limits and integral lattice argument in theorem.")
