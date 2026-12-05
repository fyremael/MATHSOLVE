"""Finite degree-four norm certificate. Exact arithmetic; no external packages."""
from math import isqrt, gcd
from pathlib import Path
from fractions import Fraction
import runpy

old = runpy.run_path(str(Path(__file__).with_name("13_53A1_FINITE_CHARACTER_REPLAY.py")))
v, ix = old["v"], old["ix"]
# Explicit Farey route infinity -> 0 -> 1/6 -> 2/13.
route = [(1,0),(0,1),(1,6),(2,13)]
assert all(abs(a*d-b*c)==1 for (a,b),(c,d) in zip(route,route[1:]))
indices = [ix(1,0), ix(6,1), ix(-13,6)]
assert indices == [0,7,43] and [v[i] for i in indices] == [0,0,1]
assert old["dot"](v,old["path"](Fraction(2,13))) == 1
A,c,d=13,131,443
for p in (A,c,d):
    assert all(p%i for i in range(2,isqrt(p)+1))
assert c%A==d%A==1 and gcd(c,6*2*A)==gcd(d,6*2*53)==gcd(c,d)==1
assert gcd(c*d,A*53)==1 and c%4==d%4==3
points=1+sum((y*y+x*y+y-x*x*x+x*x)%A==0 for x in range(A) for y in range(A))
assert points==17 and A+1-points==-3
assert all((x**3-x*x+4*x-2)%A for x in range(A))
def exponent(a):
    return next(j for j in range(4) if a%16 in (pow(5,j,16),(-pow(5,j,16))%16))
def mul(x,y):
    z=0
    for i in range(4):
        for j in range(4):
            if ((x>>i)&1) and ((y>>j)&1):
                z^=1<<((i+j)%4)
    return z
assert [exponent(k) for k in (c,d,A)]==[3,1,3]
B=mul(mul(1^(1<<exponent(c)),1^(1<<exponent(d))),1^(1<<(-exponent(A)%4))^(1<<(-2*exponent(A)%4)))
assert B==0b0101
assert [mul(B,1<<i) for i in range(4)]==[5,10,5,10]
assert mul(B,0)==0 # scalar 2 reduces to zero, negative control
# Independent polynomial-basis conversion g=1+U, U^4=0.
from math import comb
assert sum((sum(comb(i,j) for i in range(j,4) if B>>i&1)%2)<<j for j in range(4))==4
print("PASS: a13=-3; path=1; B=1+g^2=U^2 at the degree-four layer")
