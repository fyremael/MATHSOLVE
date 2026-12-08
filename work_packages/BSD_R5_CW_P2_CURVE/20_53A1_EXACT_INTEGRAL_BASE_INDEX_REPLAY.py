"""Exact arithmetic certificate for CURVE-62--64.

The cohomology and Tate-duality deductions are proved in the companion text,
not simulated by this script. Standard library only.
"""
from itertools import product
from math import prod

def f(t):
    return t**3-t**2+4*t-2

r, = [t for t in range(1, 32, 2) if f(t)%32 == 0]
assert r==7
# Quadratic factor: b^2=(1-r)b-2/r.
c0=(-2*pow(r,-1,8))%8
c1=(1-r)%8
assert (c0,c1)==(2,2)
def mul(x,y):
    a,b=x;c,d=y
    return ((a*c+c0*b*d)%8,(a*d+b*c+c1*b*d)%8)
def add(x,y):return tuple((a+b)%8 for a,b in zip(x,y))
def neg(x):return tuple(-a%8 for a in x)
Xr=(-2+2*r-r*r)%8
Xb=add((-2,2),neg(mul((0,1),(0,1))))
assert Xr==3 and Xb==(4,0)
difference=add((Xr,0),neg(Xb))
assert difference==(7,0)

# Square-class signatures on Q2: parity of valuation and odd part mod 8.
def squareclass(n):
    v=0
    while n%2==0:n//=2;v+=1
    return v%2,n%8
assert squareclass(-1) not in {squareclass(n) for n in (1,-53,2,-106)}
# Norm of b/r is 2/r^3. Pair with -1 by the rational Hilbert formula.
odd_norm=pow(r,-3,8)
assert odd_norm==7
assert (-1)**((odd_norm-1)//2)==-1
# Independently enumerate norms modulo 8 of the Eisenstein quadratic
# extension obtained by adjoining sqrt(b/r).
R=list(product(range(8),repeat=2))
alpha=(0,pow(r,-1,8))
norms={add(mul(x,x),neg(mul(alpha,mul(y,y)))) for x in R for y in R}
assert len(norms)==40
assert (7,0) not in norms and (1,0) in norms

# 53 is a generator of the sign-free cyclotomic group, by the standard
# v2(53^(2^n)-1)=n+2 identity. Check its first finite orders.
for n in range(1,13):
    modulus=2**(n+2)
    assert pow(53,2**n,modulus)==1
    assert pow(53,2**(n-1),modulus)!=1
assert 53**2!=1
print("PASS: local two-torsion Kummer difference = 7 mod 8; square class -1")
print("PASS: -1 not in the biquadratic square-class span of -53 and 2")
print("PASS: rational Hilbert symbol -1; independent 4096-pair norm exclusion")
print("PASS: 53 cyclotomic generator finite-order checks")
print("Scope: arithmetic inputs only; integral H2 and base index use the companion proof.")
