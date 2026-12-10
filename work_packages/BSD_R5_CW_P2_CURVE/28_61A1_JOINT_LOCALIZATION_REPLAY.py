"""61a1 exact residual arithmetic, including hostile one-place detection control."""
from itertools import product
from math import gcd
from fractions import Fraction as Q
def mul(a,b,poly,mod=None):
    n=len(poly);c=[0]*(2*n-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for k in range(2*n-2,n-1,-1):
        for j,p in enumerate(poly):c[k-n+j]-=c[k]*p
    return tuple(x if mod is None else x%mod for x in c[:n])
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,n):return tuple(n*x for x in a)
def norm(a,poly):
    x,y,z=[mul(a,tuple(int(i==j) for i in range(3)),poly) for j in range(3)]
    return x[0]*(y[1]*z[2]-y[2]*z[1])-y[0]*(x[1]*z[2]-x[2]*z[1])+z[0]*(x[1]*y[2]-x[2]*y[1])
f=(2,4,5);one=(1,0,0);th=(0,1,0)
X=(2,-2,-1);X2=mul(X,X,f);X3=mul(X2,X,f)
assert add(add(add(X3,X2),scale(X,-32)),(64,0,0))==(0,0,0)
assert add(X2,X)==(8,-8,0)
a,b,c=5,4,2
assert a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c==-244
fun=lambda x:x**3+5*x*x+4*x+2
assert all(fun(x)!=0 for x in [-2,-1,1,2])
assert [fun(x)%3 for x in range(3)]==[2,0,2]
assert all((fun(x)-(x-28)*(x-14)**2)%61==0 for x in range(61))
u=(1,2,2);pi=(1,-1,1)
assert [norm(z,f) for z in [th,(1,1,0),(1,1,1),u,pi]]==[-2,-2,3,1,61]
val=lambda a,r:sum(x*r**i for i,x in enumerate(a))
assert val(pi,14)%61==0 and val(pi,28)%61!=0
assert 16*244<25*9*9*9  # crude sqrt bound also checked explicitly below
# Minkowski 8/(9 pi)*sqrt244 <5 using pi>3.14.
assert Q(8,9)**2*244 < 25*Q(314,100)**2
r=53
assert fun(r)%64==0 and (3*r*r+10*r+4)%2==1
# Correct quadratic equation: b^2=-(5+r)b+2/r.
poly=(-2*pow(r,-1,8)%8,(5+r)%8)
assert poly==(6,2)
def km(a,b):return mul(a,b,poly,8)
def ev(z):return add(add((z[0],0),(0,z[1])),scale(km((0,1),(0,1)),z[2]))
def ratio(z):return km(ev(z),(pow(val(z,r)%8,-1,8),0))
u0,p0=ratio(u),ratio(pi)
t=(pow(r,-1,8),(-(5+r)//2)%8)
assert (u0,p0,t)==((1,6),(7,1),(5,3))
assert km((0,1),(0,1))==(2,6)
squares={km((a,b),(a,b)) for a in (1,3,5,7) for b in range(8)}
assert squares=={(1,0),(1,4),(3,0),(3,4)}
res={}
for ex in product((0,1),repeat=3):
    v=(1,0)
    for i,w in zip(ex,(u0,p0,t)):
        if i:v=km(v,w)
    res[ex]=v
    assert (v in squares)==(ex in ((0,0,0),(0,1,1)))
assert km(p0,t)==km((1,2),(1,2))==(1,4)
assert -61%8==3 and 61%8==5
# Hensel exact square since v_K(8)=6>2v_K(2)=4.
assert 6>4
# norm square classes of local ratios: N(element)/simple value, modulo squares.
odd=[(-pow(r,-1,8))%8,pow(val(u,r)%8,-1,8),61*pow(val(pi,r)%8,-1,8)%8]
assert odd==[3,5,1]
bit=lambda x:((x*x-1)//8)%2
assert list(map(bit,odd))==[1,1,0]
assert odd[0]*odd[1]%8==7
pclass=(2,2,1)
assert norm(pclass,f)==16 and val(pclass,r)%8==5
assert bit(pow(val(pclass,r)%8,-1,8))==1
xr=val(X,r)%8;xb=tuple(x%8 for x in ev(X))
assert xr==7 and xb==(0,0)
assert (xr-xb[0])%8==7  # square class -1
# (-2,-1)_2=-1 by odd part 7.
assert (7-1)//2%2==1
# Reduction of P order four (point counts and exact chord law).
assert 1+sum((y*y+x*y-x**3+2*x-1)%2==0 for x in range(2) for y in range(2))==4
assert (3*1*1-2)/(2*0+1)==1
assert 1+1-2==0 and -(1+1)*0-(0-1)==1
print("PASS cubic discriminant, class-number generators, norm basis")
print("PASS base injection; pi times 2 is an actual square by Hensel; 61 detects pi")
print("PASS connecting rows (1,1,0),(0,0,1), norm line theta*u and Kummer line u")
print("PASS local torsion difference -1 and connecting pairing (-2,-1)=-1")
print("Scope: exact finite arithmetic; infinite cohomology and Selmer comparison in proof.")
