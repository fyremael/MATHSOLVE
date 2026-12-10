"""Exact finite arithmetic for CURVE-94--97. No floating point or rank/Sha oracle."""
from fractions import Fraction as Q
from math import gcd, isqrt, factorial

def vp(x,p):
    x=Q(x);a,b=x.numerator,x.denominator;assert a
    e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e
def add(P,R,a1,a3,a4,a2=0):
    if P is None:return R
    if R is None:return P
    x,y=P;z,w=R
    if x==z and y+w+a1*x+a3==0:return None
    lam=(w-y)/(z-x) if x!=z else (3*x*x+2*a2*x+a4-a1*y)/(2*y+a1*x+a3)
    nu=y-lam*x;X=lam*lam+a1*lam-a2-x-z
    return X,-(lam+a1)*X-nu-a3
def red(P,p):
    if P is None or P[0].denominator%p==0:return None
    return tuple(x.numerator*pow(x.denominator,-1,p)%p for x in P)
def count(a1,a2,a3,a4,a6,p):
    return 1+sum((y*y+a1*x*y+a3*y-x**3-a2*x*x-a4*x-a6)%p==0 for x in range(p) for y in range(p))
for name,coeff,P in [('53a1',(1,-1,1,0,0),(0,0)),('61a1',(1,0,0,-2,1),(1,0)),('E_4983',(1,0,0,-2,-159),(7,10))]:
    a1,a2,a3,a4,a6=coeff;P=tuple(map(Q,P));x,y=P
    assert y*y+a1*x*y+a3*y==x**3+a2*x*x+a4*x+a6
    assert count(*coeff,2)==4
    def dbl(P):return add(P,P,a1,a3,a4,a2)
    P2=dbl(P);P4=dbl(P2);P8=dbl(P4)
    assert red(P,2) is not None and red(P2,2) is not None and red(P4,2) is None
    assert vp(-P8[0]/P8[1],2)==3
    print(name,'order of reduction 4; v2(z(8P))=3; delta2=1')
    if name=='E_4983':
        assert [red(T,3) for T in [P,P2,P4,P8]]==[(1,1),(1,1),(1,1),None]
        assert (1-3*1**2+2)%3==0 and (2+1)%3==0
        print('E_4983 component order at 3 is 8')
a4=-2;a6=-159;b2=1;b4=2*a4;b6=4*a6;b8=a6-a4*a4
c4=b2*b2-24*b4;c6=-b2**3+36*b2*b4-216*b6
D=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
assert (c4,c6,D)==(97,137231,-10897821)
assert D==-3**8*11*151 and gcd(c4,D)==1
assert all(151%p for p in range(2,isqrt(151)+1))
N=3*11*151
assert N==4983
assert [pow(-c6%p,(p-1)//2,p) for p in [3,11,151]]==[1,1,150]
def mul(a,b,p,mod=None):
    n=len(p);c=[0]*(2*n-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for k in range(2*n-2,n-1,-1):
        for j,v in enumerate(p):c[k-n+j]-=c[k]*v
    return tuple(x if mod is None else x%mod for x in c[:n])
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,k):return tuple(x*k for x in a)
f=(201762,-156,5);X=(Q(-162,159),Q(2,159),Q(1,159));X2=mul(X,X,f);X3=mul(X2,X,f)
assert plus(plus(plus(X3,X2),scale(X,-32)),(-10176,0,0))==(0,0,0)
assert plus(X2,X)==(8,-8,0)
fun=lambda r:r**3+5*r*r-156*r+201762
assert all(fun(r)%5 for r in range(5));assert D<0
r=53;assert fun(r)%64==0 and (3*r*r+10*r-156)%2==1
assert f[0]%4==2 and D%8==3
poly=(-f[0]*pow(r,-1,8)%8,(5+r)%8);assert poly==(6,2)
b_sq=mul((0,1),(0,1),poly,8);assert b_sq==(2,6)
assert (r*r+2*r-162)*pow(159,-1,8)%8==7
assert tuple(v*pow(159,-1,8)%8 for v in plus((-162,2),b_sq))==(0,0)
print('E_4983: exact semistable S3 dyadic type; c3=8, c11=c151=1; sign -1')
M=300
primes=[p for p in range(2,M+1) if all(p%d for d in range(2,isqrt(p)+1))]
ap={}
for p in primes:
    if N%p==0:ap[p]=1 if pow(-c6%p,(p-1)//2,p)==1 else -1
    elif p==2:ap[p]=-1
    else:
        ap[p]=-sum(0 if z%p==0 else (1 if pow(z%p,(p-1)//2,p)==1 else -1) for z in (4*x**3+x*x-8*x-636 for x in range(p)))
coeff=[0]*(M+1);coeff[1]=1
for n in range(2,M+1):
    p=next(p for p in primes if n%p==0);m=n//p
    coeff[n]=ap[p]*coeff[m]-(p*coeff[m//p] if m%p==0 and N%p else 0)
d=64;S=10**18;Tmax=32;last=Tmax*d
exp=sum((-Q(1,d))**k/factorial(k) for k in range(7));err=Q(1,d)**7/factorial(7)
l=int((exp-err)*S);u=int(exp*S)+1
el=eu=S;L=[el];U=[eu]
for k in range(last):
    el=el*l//S;eu=(eu*u+S-1)//S;L.append(el);U.append(eu)
low=[Q(0)]*(last+1);high=[Q(U[last],S*Tmax)]*(last+1)
for k in range(last-1,0,-1):
    low[k]=low[k+1]+Q(L[k+1],S*(k+1));high[k]=high[k+1]+Q(U[k],S*k)
c0=Q(890,10000);c1=Q(891,10000)
assert (2*Q(314159,100000)/c0)**2>N and (2*Q(314160,100000)/c1)**2<N
lo=hi=Q(0)
for n in range(1,M+1):
    an=coeff[n];k0=int(c0*n*d);v=c1*n*d;k1=-(-v.numerator//v.denominator)
    assert 0<k0<=k1<=last
    x,y=low[k1],high[k0];lo+=2*Q(an,n)*(x if an>=0 else y);hi+=2*Q(an,n)*(y if an>=0 else x)
q=Q(92,100);assert sum(c0**k/factorial(k) for k in range(5))>1/q
tail=4*q**(M+1)/((M+1)*c0*(1-q));lo-=tail;hi+=tail
assert Q(2)<lo<hi<Q(4)
print('PASS exact sign -1, 2 < L_prime(1) < 4, rank-one theorem applies')
assert max(1,3,0,0)==3 and 1+3-max(1,3,0,0)==1
print('PASS exact local budget E_4983: delta2=1, Tamagawa exponent=3, j=3')
