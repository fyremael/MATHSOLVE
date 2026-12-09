"""Exact finite arithmetic for CURVE-68--70.
The cohomology and determinant comparison are proved in the companion text.
"""
from pathlib import Path
from itertools import product
import runpy
old=runpy.run_path(str(Path(__file__).with_name("17_53A1_EXACT_RESIDUAL_NORM_REPLAY.py")))
r=old["r"]
assert r%8==7
# The sum-zero plane, its invariant functional and the transposition.
V=[v for v in product(range(2),repeat=3) if sum(v)%2==0]
tau=lambda v:(v[0],v[2],v[1])
w=(0,1,1)
assert [v for v in V if tau(v)==v]==[(0,0,0),w]
q=lambda v:(v[1]+v[2])%2
assert {v for v in V if q(v)==0}=={(0,0,0),w}
assert all(q(tau(v))==q(v) for v in V)
# In K=Q2(beta), N(beta)=2/r. Divide by r^2.
odd=pow(r,-3,8)
assert odd==7
# Square classes in Q2, represented by valuation parity and odd unit mod8.
theta_norm=(1,odd)
cyclotomic=(1,1)
identity=(0,1)
assert theta_norm not in (cyclotomic,identity)
assert (theta_norm[0]^cyclotomic[0],theta_norm[1]*cyclotomic[1]%8)==(0,7)
# For finite A/U^j, ker((1+U)-1) is the unique line U^(j-1).
# Work in binary polynomials, checked through j=12; all-j argument in proof.
for j in range(1,13):
    mask=(1<<j)-1
    assert [x for x in range(1<<j) if (x<<1)&mask==0]==[0,1<<(j-1)]
# The base boundary for the torsion class is the cyclotomic exponent mod2.
# (1+U)^(-a) mod U^2 = 1+(a mod2)U.
for a in range(32):
    assert ((-a)%2)==(a%2)
print("PASS: unique ordinary quotient functional, theta norm square class -2")
print("PASS: -2 distinct from the torsion specialization class 2 (quotient -1)")
print("PASS: local coefficient invariant line checked through j=12; exact boundary parity")
print("Scope: finite arithmetic, not an independent source review or computation of infinite Selmer groups.")
