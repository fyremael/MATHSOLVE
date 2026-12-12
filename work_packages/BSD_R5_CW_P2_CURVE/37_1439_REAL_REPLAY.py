"""Exact rational real rank, height, generator and quotient bounds for E_1439."""
from fractions import Fraction as Q
from math import gcd,isqrt,factorial
D=1439;N=D
assert all(D%i for i in range(2,isqrt(D)+1))
F=lambda a,b:a**4-4*a*a*b*b+8*a*b**3+9*b**4
G=lambda a,b:4*a**3*b+5*a*a*b*b+8*a*b**3-4*b**4
for x in range(8):
    assert (48*x*x+40*x+103)*F(x,1)+(-12*x**3+5*x*x+40*x-128)*G(x,1)==D
    assert (-1248*x**3+2612*x*x+1184*x+1439)*F(1,x)+(-2808*x**3-2235*x*x+1156*x-296)*G(1,x)==D
def logbounds(n):
    k=n.bit_length()-1
    def series(z):
        a=(z-1)/(z+1);m=32
        s=2*sum(a**(2*j+1)/Q(2*j+1) for j in range(m))
        return s,s+2*a**(2*m+1)/((2*m+1)*(1-a*a))
    l,u=series(Q(2));a,b=series(Q(n,2**k));return k*l+a,k*u+b
A,B=2,1
for _ in range(5):
    a,b=F(A,B),G(A,B);d=gcd(a,b)
    assert D%d==0
    A,B=a//d,b//d
    if B<0:A,B=-A,-B
l,u=logbounds(max(abs(A),B));dl,du=logbounds(12978);cl,cu=logbounds(22)
hl=(l-du/3)/4**5;hu=(u+cu/3)/4**5
assert Q(118,100)<hl<hu<Q(121,100)
assert hu/9+du/3<logbounds(28)[0]
pts=[]
for a in range(-27,28):
    for b in range(1,28):
        if gcd(a,b)!=1:continue
        v=Q(4*a**3+5*a*a*b+8*a*b*b-4*b**3,b**3)
        if v>=0 and isqrt(v.numerator)**2==v.numerator and isqrt(v.denominator)**2==v.denominator:pts.append(Q(a,b))
assert pts==[Q(2)]
print("PASS exact canonical height and primitive-generator bound with local 2-primitivity")
p=lambda r:4*r**3+5*r*r+8*r-4
rlo,rhi=Q(0),Q(1);assert p(rlo)<0<p(rhi)
for _ in range(40):
    m=(rlo+rhi)/2
    if p(m)<0:rlo=m
    else:rhi=m
alo,ahi=12*rlo+5,12*rhi+5;blo,bhi=12*rlo**2+10*rlo+8,12*rhi**2+10*rhi+8
S=10**18;steps=2048
def invsqrt(z):
    i=isqrt(S*S*z.denominator//z.numerator);return i,i+1
ol=ou=0
for j in range(steps):
    x=Q(j,steps);y=Q(j+1,steps)
    ol+=invsqrt(4*y**4+ahi*y*y+bhi)[0]+invsqrt(bhi*y**4+ahi*y*y+4)[0]
    ou+=invsqrt(4*x**4+alo*x*x+blo)[1]+invsqrt(blo*x**4+alo*x*x+4)[1]
ol=Q(4*ol,S*steps);ou=Q(4*ou,S*steps)
assert Q(242,100)<ol<ou<Q(244,100)
M=160
primes=[p for p in range(2,M+1) if all(p%d for d in range(2,isqrt(p)+1))]
ap={}
for p in primes:
    if p==2:ap[p]=1
    else:ap[p]=-sum(0 if z%p==0 else (1 if pow(z%p,(p-1)//2,p)==1 else -1) for z in (4*x**3+5*x*x+8*x-4 for x in range(p)))
coeff=[0]*(M+1);coeff[1]=1
for n in range(2,M+1):
    p=next(p for p in primes if n%p==0);m=n//p
    coeff[n]=ap[p]*coeff[m]-(p*coeff[m//p] if m%p==0 else 0)
d=1024;S=10**24;Tmax=32;last=Tmax*d
exp=sum((-Q(1,d))**k/factorial(k) for k in range(9));err=Q(1,d)**9/factorial(9)
l=int((exp-err)*S);u=int(exp*S)+1;el=eu=S;L=[el];U=[eu]
for k in range(last):
    el=el*l//S;eu=(eu*u+S-1)//S;L.append(el);U.append(eu)
low=[0]*(last+1);high=[0]*(last+1);high[last]=(U[last]+Tmax-1)//Tmax
for k in range(last-1,0,-1):
    low[k]=low[k+1]+L[k+1]//(k+1);high[k]=high[k+1]+(U[k]+k-1)//k
c0=Q(1656,10000);c1=Q(1657,10000)
assert (2*Q(314159,100000)/c0)**2>N and (2*Q(314160,100000)/c1)**2<N
lo=hi=Q(0)
for n in range(1,M+1):
    an=coeff[n];k0=int(c0*n*d);v=c1*n*d;k1=-(-v.numerator//v.denominator);assert 0<k0<=k1<=last
    a,b=Q(low[k1],S),Q(high[k0],S);lo+=2*Q(an,n)*(a if an>=0 else b);hi+=2*Q(an,n)*(b if an>=0 else a)
q=Q(85,100);assert sum(c0**k/factorial(k) for k in range(5))>1/q
tail=4*q**(M+1)/((M+1)*c0*(1-q));lo-=tail;hi+=tail
assert Q(28,10)<lo<hi<Q(30,10)
rl=lo/(ou*hu);ru=hi/(ol*hl)
assert Q(9,10)<rl<ru<Q(11,10)
print("PASS exact rank-one Mellin and period bounds; real quotient in (9/10,11/10)")
print("CERTIFICATE_COMPLETE")
