"""Exact finite algebraic regressions for the interior-anchor/incidence note."""
from fractions import Fraction as F
from itertools import product

eta, b = F(1, 2), F(1, 4)
delta = eta*eta-b*b
checks = 0
for m0 in range(4):
    for multiplicities in product(range(3), repeat=4):
        q = F(m0)/(eta*eta)
        ratio = (b/eta)**(2*m0)
        for x, m in zip((F(1, 9), F(1, 2), F(1), F(3)), multiplicities):
            q += m/(x*x+eta*eta)
            ratio *= ((x*x+b*b)/(x*x+eta*eta))**m
        # From product of factors (1-u)^(-1) >= 1+u:
        assert 0 < ratio <= 1 and 1/ratio >= 1+delta*q
        checks += 1

# Use w_j=j^2 (a=pi). H numerator at its pole j is
# alpha_j*w_j*prod_(l!=j)(w_j-w_l), exactly.
# Every same-sign adjacent nonzero pair therefore gives opposite
# polynomial signs and a distinct open-interval root by IVT.
def prod(values):
    out=1
    for x in values:
        out*=x
    return out

cases, adjacent, zeros = 0, 0, 0
w = [j*j for j in range(1,6)]
for alpha in product((-2,0,2), repeat=len(w)):
    # The term c0*prod(w-w_i) vanishes at every pole for any c0.
    values=[a*x*prod(x-y for y in w if y!=x) for a,x in zip(alpha,w)]
    assert all((a==0)==(v==0) for a,v in zip(alpha,values))
    for j in range(len(w)-1):
        if alpha[j]*alpha[j+1]>0:
            assert values[j]*values[j+1]<0
            adjacent += 1
    zeros += sum(a==0 for a in alpha)
    cases += 1
print(f"PASS rational products={checks}; secular patterns={cases}; adjacent brackets={adjacent}; zero coefficients={zeros}")
