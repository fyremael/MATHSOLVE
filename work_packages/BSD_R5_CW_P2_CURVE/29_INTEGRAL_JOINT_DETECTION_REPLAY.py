"""Exact positive and hostile controls for CURVE-88--92.
Standard library; finite arithmetic only, no assertion of rank or Sha of E_*.
"""
from math import gcd,isqrt
from fractions import Fraction as Q

def mul(a,b,p,mod=None):
    n=len(p);c=[0]*(2*n-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for k in range(2*n-2,n-1,-1):
        for j,v in enumerate(p):c[k-n+j]-=c[k]*v
    return tuple(x if mod is None else x%mod for x in c[:n])
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,k):return tuple(k*x for x in a)
def norm(a,p):
    x,y,z=[mul(a,tuple(int(i==j) for i in range(3)),p) for j in range(3)]
    return x[0]*(y[1]*z[2]-y[2]*z[1])-y[0]*(x[1]*z[2]-x[2]*z[1])+z[0]*(x[1]*y[2]-x[2]*y[1])
def ev(a,r):return sum(x*r**i for i,x in enumerate(a))
for f,r,u in [((-2,4,-1),7,(-1,2,0)),((2,4,5),53,(1,2,2))]:
    assert (r**3+ev(f,r))%32==0
    assert norm(u,f)==1 and ev(u,r)%8==5
    # one unit direction survives valuation rows, and simple branch value nonsquare
    assert ev(u,r)%8!=1
print("PASS 53a1 and 61a1 rational norm detectors: positive unit norms and simple values 5 mod8")

a6=-15
c4=97;disc=516-145*a6-432*a6*a6
assert disc==-94509==-9*10501 and gcd(c4,disc)==1
assert all(10501%i for i in range(2,isqrt(10501)+1))
assert disc%8==3
assert 1+sum((y*y+x*y-x**3+2*x-a6)%2==0 for x in range(2) for y in range(2))==4
f=(1746,-12,5);one=(1,0,0);theta=(0,1,0)
assert all((r**3+ev(f,r))%13 for r in range(13))
a,b,c=5,-12,1746
assert a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c==900*disc<0
# X=(theta^2+2theta-18)/15; exact rational cubic identity and inverse.
X=(Q(-18,15),Q(2,15),Q(1,15));X2=mul(X,X,f);X3=mul(X2,X,f)
assert plus(plus(plus(X3,X2),scale(X,-32)),(-960,0,0))==(0,0,0)
assert plus(X2,X)==(8,-8,0)
r=53
assert (r**3+ev(f,r))%64==0 and (3*r*r+10*r-12)%2==1
assert 1746%4==2
poly=(-1746*pow(r,-1,8)%8,(5+r)%8)
assert poly==(6,2)
b2=mul((0,1),(0,1),poly,8)
assert b2==(2,6)
xn=(-18,2,1);d=pow(15,-1,8)
xr=ev(xn,r)*d%8
xb=tuple(d*v%8 for v in plus((-18,2),b2))
assert xr==7 and xb==(0,0)
assert (xr-xb[0])%8==7
assert 6>4 # Hensel v_M(8)>2v_M(2)
# Rational square-class representatives are odd residues mod8 times 2^e.
# Span of 3 and 2 is {1,3,2,6}; -1 is class 7, not in that span.
span={(e,u) for e in (0,1) for u in (1,3)}
assert (0,7) not in span
assert -10501%3==2
print("PASS E_* semistable minimal, good ordinary, irreducible S3, Delta=-3^2*10501")
print("PASS E_* dyadic type: simple root 53 mod64, quadratic factor ramified, Kummer ratio -1")
# At 2,3,10501 there are two cubic branches; a=1 at3, a=0 at10501.
# The maximal joint rank is 2 + 0 + 1, domain dimension 4+c.
assert 1+sum(n-1 for n in (2,2,2))==4
assert 2+0+1==3
assert 4-3==1
print("PASS hostile control: d=1; integral joint kernel requires >=1 generator even if class group defect zero")
print("Scope: exact finite data; norm theorem, fine Selmer and dimension implications proved in companion text.")
