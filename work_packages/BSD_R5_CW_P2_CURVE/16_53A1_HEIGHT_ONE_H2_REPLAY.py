"""Exact finite arithmetic accompanying CURVE-52--54, not a duality proof."""
from itertools import permutations, product
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).with_name("11_53A1_RESIDUAL_LOCALIZATION_REPLAY.py")))
S3=list(permutations(range(3)))
identity=(0,1,2)
tau=(1,0,2)
def comp(a,b): return tuple(a[b[i]] for i in range(3))
def inv(a): return tuple(a.index(i) for i in range(3))
assert [g for g in S3 if comp(comp(g,tau),inv(g))==tau]==[identity,tau]
V=[v for v in product(range(2),repeat=3) if sum(v)%2==0]
def act(g,v): return tuple(v[inv(g)[i]] for i in range(3))
def add(a,b): return tuple(x^y for x,y in zip(a,b))
fixed=[v for v in V if act(tau,v)==v]
norm={add(v,act(tau,v)) for v in V}
assert len(V)==4 and len(fixed)==2 and norm==set(fixed)
assert [v for v in V if all(act(g,v)==v for g in S3)]==[(0,0,0)]
# Local square classes: -53=3 mod8 differs from 2 and from the square class 1.
assert -53%8==3
# For the procyclic real cyclotomic action, 53 is a generator at every layer:
# v2(53-1)=2, v2(53+1)=1; LTE v2(53^(2^r)-1)=r+2.
def v2(n): return (n&-n).bit_length()-1
assert v2(53-1)==2 and v2(53+1)==1
for n in range(1,13):
    modulus=2**(n+2)
    assert pow(53,2**n,modulus)==1
    assert pow(53,2**(n-1),modulus) not in (1,modulus-1)
print("PASS: residual global invariants zero, both local C2 fixed lines dimension one, real Tate groups zero")
print("PASS: 53 generates the real cyclotomic group (LTE proof in theorem); exact checks through degree 4096")
print("Scope: finite arithmetic and earlier localization replay only; Poitou-Tate and inverse-limit deduction in theorem.")
