"""Exact finite arithmetic for CURVE-49--51. Reuse protected Manin vector."""
from math import gcd, isqrt
from fractions import Fraction
from pathlib import Path
import runpy

old = runpy.run_path(str(Path(__file__).with_name("13_53A1_FINITE_CHARACTER_REPLAY.py")))
A,a,c,d = 8,1,11,59
for p in (c,d):
    assert all(p%i for i in range(2,isqrt(p)+1))
assert gcd(c*d,6*2*53*A)==gcd(c,d)==1
args = [a,a*c%A,a*pow(d,-1,A)%A,a*c*pow(d,-1,A)%A]
vals = [old["dot"](old["v"],old["path"](Fraction(x,A))) for x in args]
assert args == [1,3,3,1] and vals == [1,-1,-1,1]
assert [(p-1)//2 for p in (c,d)] == [5,29]
assert all(((p-1)//2)%2 for p in (c,d))
assert A & (A-1) == 0
def e(b):
    return next(j for j in range(4) if b%16 in (pow(5,j,16),(-pow(5,j,16))%16))
assert e(c)==e(d)==1
def conv(x,y):
    z=0
    for i in range(4):
        for j in range(4):
            if (x>>i)&1 and (y>>j)&1:
                z ^= 1<<((i+j)%4)
    return z
# All four input coefficients are odd. Their residual input is the same.
assert all(v%2 for v in vals)
four_terms = 1 ^ (1<<e(c)) ^ (1<<e(d)) ^ (1<<e(c*d))
assert four_terms == conv(1^(1<<e(c)),1^(1<<e(d))) == 5
assert [conv(four_terms,1<<i) for i in range(4)] == [5,10,5,10]
assert conv(four_terms,0)==0
# Negative-control prime q=13 has nontrivial 2-primary real ray group.
assert ((13-1)//2)%2 == 0
print("PASS: paths 1,3,3,1; symbols 1,-1,-1,1; smoothing primes have trivial real 2-ray fields")
print("PASS: exact finite residual multiplier 1+g^2, no extra away-2 Euler factor")
print("Scope: finite arithmetic only; full tower and source comparison arguments are in theorem text.")
