"""Exact finite arithmetic behind CURVE-58; no dependencies.

The theorem uses the standard Hilbert-symbol projection formula and Hensel.
This replay checks their finite inputs, not the source-period normalization.
"""
from itertools import product

M = 8


def add(a, b):
    return tuple((x+y) % M for x, y in zip(a, b))


def mul(a, b, c0, c1):
    # basis 1,z with z^2 = c0 + c1*z, reduced modulo 8.
    return ((a[0]*b[0]+c0*a[1]*b[1]) % M,
            (a[0]*b[1]+a[1]*b[0]+c1*a[1]*b[1]) % M)


def formal_step(w):
    return add(add((0, 2), mul((-2, 1), w, 2, 0)),
               mul(w, w, 2, 0))


w = (0, 0)
for _ in range(12):
    w = formal_step(w)
assert w == (4, 2)
assert formal_step(w) == w
# Maximal ideal in Z2[sqrt(2)] consists of elements with even constant term.
assert [v for v in product(range(0, 8, 2), range(8))
        if formal_step(v) == v] == [w]

f = lambda r: r**3-r**2+4*r-2
roots = [r for r in range(32) if r % 2 and f(r) % 32 == 0]
assert roots == [7]
r = roots[0]
w0, w1 = w
X_r = -2+2*r-r*r
q_r = ((6-X_r-2*w0)**2-8*(1+w1)**2) % 8
assert q_r == 1
# L: z^2 + (r-1)z + (r*r-r+4) = 0.
assert (r-1) % 2 == 0 and (r*r-r+4) % 4 == 2
half_X = ((r*r-r+2)//2 % 8, (r+1)//2 % 8)
assert half_X == (6, 4)
arg = ((3-half_X[0]-w0) % 8, -half_X[1] % 8)
qL = add(mul(arg, arg, -(r*r-r+4), -(r-1)),
         (-2*(1+w1)**2, 0))
assert qL == (7, 0)
# N_L(2*theta)=8/r has square class 2*r, as ratio is 4/r^2.
hilbert = (-1)**((r-1)//2)
assert hilbert == -1
print("PASS: formal w mod 8 =", w, "r mod 32 =", r)
print("rational q mod 8 =", q_r, "quadratic q/4 mod 8 =", qL)
print("Hilbert product =", hilbert, "(nonzero Tate pairing)")
print("Scope: finite arithmetic only; no Kato normalization or nonvanishing.")
