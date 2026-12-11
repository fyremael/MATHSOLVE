"""Exact rational real rank, height, generator and quotient bounds for E_1607."""
from fractions import Fraction as Q
from math import gcd,isqrt,factorial
D=1607;N=D
assert all(D%i for i in range(2,isqrt(D)+1))
F=lambda a,b:a**4+14*a*a*b*b+64*a*b**3+57*b**4
G=lambda a,b:4*a**3*b+a*a*b*b-28*a*b**3-32*b**4
for x in range(8):
    assert (48*x*x+8*x-449)*F(x,1)+(-12*x**3+x*x-140*x-850)*G(x,1)==D
    assert (-43392*x**3-21808*x*x+8200*x+D)*F(1,x)+(-77292*x**3-57999*x*x+340*x-2050)*G(1,x)==D
def logbounds(n):
    k=n.bit_length()-1
    def series(z):
        a=(z-1)/(z+1);m=32
        s=2*sum(a**(2*j+1)/Q(2*j+1) for j in range(m))
        return s,s+2*a**(2*m+1)/((2*m+1)*(1-a*a))
    l,u=series(Q(2));a,b=series(Q(n,2**k));return k*l+a,k*u+b
A,B=3,1
for _ in range(6):
    a,b=F(A,B),G(A,B);d=gcd(a,b)
    assert D%d==0 and b>0
    A,B=a//d,b//d
l,u=logbounds(A);dl,du=logbounds(D);cl,cu=logbounds(136)
hl=(l-du/3)/4**6;hu=(u+cu/3)/4**6
assert Q(153,100)<hl<hu<Q(154,100)
assert hu/9+du/3<logbounds(14)[0]
pts=[]
for a in range(1,14):
    for b in range(1,a//2+1):
        if gcd(a,b)!=1:continue
        v=Q(4*a**3+a*a*b-28*a*b*b-32*b**3,b**3)
        if v>=0 and isqrt(v.numerator)**2==v.numerator and isqrt(v.denominator)**2==v.denominator:pts.append(Q(a,b))
assert pts==[Q(3)]
print("PASS exact height and primitive-generator bound (with local 2-primitivity)")
p=lambda r:4*r**3+r*r-28*r-32
rlo,rhi=Q(2),Q(3);assert p(rlo)<0<p(rhi)
for _ in range(40):
    m=(rlo+rhi)/2
    if p(m)<0:rlo=m
    else:rhi=m
alo,ahi=12*rlo+1,12*rhi+1;blo,bhi=12*rlo**2+2*rlo-28,12*rhi**2+2*rhi-28
S=10**18;steps=2048
def invsqrt(z):
    i=isqrt(S*S*z.denominator//z.numerator);return i,i+1
ol=ou=0
for j in range(steps):
    x=Q(j,steps);y=Q(j+1,steps)
    ol+=invsqrt(4*y**4+ahi*y*y+bhi)[0]+invsqrt(bhi*y**4+ahi*y*y+4)[0]
    ou+=invsqrt(4*x**4+alo*x*x+blo)[1]+invsqrt(blo*x**4+alo*x*x+4)[1]
ol=Q(4*ol,S*steps);ou=Q(4*ou,S*steps)
assert Q(146,100)<ol<ou<Q(147,100)
M=180
primes=[p for p in range(2,M+1) if all(p%d for d in range(2,isqrt(p)+1))]
ap={}
for p in primes:
    if p==2:ap[p]=-1
    else:ap[p]=-sum(0 if z%p==0 else (1 if pow(z%p,(p-1)//2,p)==1 else -1) for z in (4*x**3+x*x-28*x-32 for x in range(p)))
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
c0=Q(1567,10000);c1=Q(1568,10000)
assert (2*Q(314159,100000)/c0)**2>N and (2*Q(314160,100000)/c1)**2<N
lo=hi=Q(0)
for n in range(1,M+1):
    an=coeff[n];k0=int(c0*n*d);v=c1*n*d;k1=-(-v.numerator//v.denominator);assert 0<k0<=k1<=last
    a,b=Q(low[k1],S),Q(high[k0],S);lo+=2*Q(an,n)*(a if an>=0 else b);hi+=2*Q(an,n)*(b if an>=0 else a)
q=Q(86,100);assert sum(c0**k/factorial(k) for k in range(5))>1/q
tail=4*q**(M+1)/((M+1)*c0*(1-q));lo-=tail;hi+=tail
assert Q(22,10)<lo<hi<Q(23,10)
rl=lo/(ou*hu);ru=hi/(ol*hl)
assert Q(9,10)<rl<ru<Q(11,10)
print("PASS exact rank-one Mellin and period bounds; real quotient in (9/10,11/10)")
print("CERTIFICATE_COMPLETE")
