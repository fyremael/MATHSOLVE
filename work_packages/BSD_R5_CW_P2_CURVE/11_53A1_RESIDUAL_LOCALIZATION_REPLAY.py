"""Exact finite arithmetic fixture for CURVE-37–39; standard Python only."""
from itertools import product
from fractions import Fraction

def mul(a, b, poly, modulus=None):
    n = len(poly)
    c = [0] * (2*n-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    for k in range(2*n-2,n-1,-1):
        for j,p in enumerate(poly):
            c[k-n+j] -= c[k]*p
    return tuple(x if modulus is None else x % modulus for x in c[:n])

def norm(a, poly):
    cols = [mul(a, tuple(int(i==j) for i in range(3)), poly) for j in range(3)]
    x,y,z = cols
    return (x[0]*(y[1]*z[2]-y[2]*z[1])
            -y[0]*(x[1]*z[2]-x[2]*z[1])
            +z[0]*(x[1]*y[2]-x[2]*y[1]))

def f(x):
    return x**3-x*x+4*x-2

g=(16,8,-3)
t=(4,1,1)
t2=mul(t,t,g)
t3=mul(t2,t,g)
assert tuple(t3[i]-8*t2[i]+256*t[i]-(1024 if i==0 else 0) for i in range(3))==(0,0,0)
assert all(f(x)!=0 for x in [-2,-1,1,2])
a,b,c=-1,4,-2
assert a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c==-212
p=(-2,4,-1)
assert [norm(v,p) for v in [(0,1,0),(-1,1,0),(-1,2,0),(-1,3,1)]]==[2,-2,1,53]
assert all(f(x)%3 for x in range(3))
assert all((f(x)-(x-19)*(x+9)**2)%53==0 for x in range(53))
assert f(-9)%53==0 and (-9)**2+3*(-9)-1==53
assert (19**2+3*19-1)%53!=0
# Minkowski bound: pi>3 and sqrt(212)<15 give bound < 40/9 <5.
assert 212<225 and Fraction(4,3)*Fraction(6,27)*15<5
roots=[r for r in range(1,32,2) if f(r)%32==0]
assert roots==[7]
r=roots[0]
assert (2*r-1)%8==5
q=(2*pow(r,-1,8)%8,-(1-r)%8)
def m(x,y):
    return mul(x,y,q,8)
squares={m(v,v) for v in product(range(8),repeat=2) if v[0]%2}
assert squares=={(1,0),(1,4),(3,0),(3,4)}
u=((-pow(2*r-1,-1,8))%8,(2*pow(2*r-1,-1,8))%8)
a=(r*r+3*r-1)%8
pi=((-1-q[0])*pow(a,-1,8)%8,(3-q[1])*pow(a,-1,8)%8)
two=(-pow(r,-1,8)%8,((1-r)//2)%8)
assert (u,pi,two)==((3,2),(5,1),(1,5))
expected=[(1,0),(1,5),(5,1),(7,4),(3,2),(7,5),(3,1),(5,2)]
for exponents,want in zip(product(range(2),repeat=3),expected):
    value=(1,0)
    for exponent,unit in zip(exponents,(u,pi,two)):
        if exponent:
            value=m(value,unit)
    assert value==want
    assert (value in squares)==(not any(exponents))
    print(exponents,value,"square" if value in squares else "nonsquare")
print("PASS: exact arithmetic; continuum tower proof in CURVE-37–39")
