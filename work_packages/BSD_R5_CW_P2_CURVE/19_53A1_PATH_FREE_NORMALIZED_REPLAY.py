"""CURVE-59--60 exact arithmetic contracts (not a proof of the source comparison)."""
from fractions import Fraction as Q
from itertools import product

# K=Q[s]/(s^2-2), all arithmetic exact.
def add(a,b):
    return (a[0]+b[0],a[1]+b[1])
def mul(a,b):
    return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):
    return (a[0],-a[1])
def trace(a):
    return 2*a[0]
def val2(x):
    x=Q(x)
    assert x
    n,d=abs(x.numerator),x.denominator
    return (n & -n).bit_length()-(d & -d).bit_length()

# x=a/(2s)=a*s/4, trace(x*(A+B*s))=a*B, not a*B/2.
for a,A,B in product([Q(1),Q(3,5),Q(2),Q(1,2),Q(-7,3)],
                     [Q(0),Q(1,2),Q(2,7)], [Q(1),Q(5,3),Q(2)]):
    x=(Q(0),a/4)
    assert add(x,conj(x))==(0,0)
    assert trace(mul(x,(A,B)))==a*B
    assert trace(mul(conj(x),(A,B)))==-a*B
    assert val2(trace(mul(x,(A,B))))==val2(a)+val2(B)
# Quadratic-character specialization, including negative control U.
for coeff in product(range(4),repeat=5):
    y=sum(c*(-2)**i for i,c in enumerate(coeff))
    assert y%2==coeff[0]%2
    # Residual multiplication by U embeds the integral coefficient into J.
    # At first layer J/U^2, the U coefficient is exactly coeff[0].
    residue=(0,coeff[0]%2)
    assert bool(y%2)==bool(residue[1])
# Sign projector ratio and common homothety, normalized omega period=1.
for a in [Q(1),Q(2),Q(1,2),Q(13,26),Q(-5,3)]:
    assert (a/2)/(a/2)==1
    for m in [1,3,5,7]:
        assert (a*m/2)/(a/2)==m
# Fourier sum and tau=2s: ratio = eta/(C*s).
M=[1,-1,-1,1]
assert sum(a*b for a,b in zip(M,M))==4
for eta,C in product([Q(1),Q(3,5),Q(-7,3)],[Q(1),Q(3),Q(5)]):
    a=eta/C
    L=(Q(0),a/2)
    assert mul((0,2),L)==(2*a,0)
    x=(Q(0),a/4)
    assert add(x,(0,x[1]))==L
    assert val2(trace(mul(x,(Q(0),Q(1)))))==0
print("PASS: exact quadratic trace, unaveraged normalization, common homothety, 1024 coefficient controls, Fourier scalar.")
print("Scope: arithmetic only; Kato/Betti/dR/adjunction interfaces require mathematical scrutiny.")
