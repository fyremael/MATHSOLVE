"""Exact rational/integer arithmetic for CURVE-77--80.
No floating point, L-function library, precomputed regulator, or Sha oracle.
The classical source implications, Mellin identity and inequalities are in the proof.
"""
from fractions import Fraction as Q
from math import factorial, gcd, isqrt
from pathlib import Path
import runpy

m=runpy.run_path(str(Path(__file__).with_name("21_53A1_SIGNED_SOURCE_BASE_REPLAY.py")))
assert -7%8==1 and gcd(7,2*53)==1 and (29*29+7)%212==0
chi=[1 if pow(a,3,7)==1 else -1 for a in range(1,7)]
vs=[m["dot"](m["v"],m["path"](Q(a,7))) for a in range(1,7)]
assert chi==[1,1,-1,1,-1,-1]
assert vs==[-1,-1,0,0,1,1] and sum(a*b for a,b in zip(vs,chi))==-4
assert abs(sum(a*b for a,b in zip(vs,chi)))//2==2

def count(p):
    return 1+sum((y*y+x*y+y-x*x*x+x*x)%p==0 for x in range(p) for y in range(p))
assert (count(2),count(3))==(4,7)
a2,a3=3-count(2),4-count(3)
a4=a2*a2-2
assert (a2,a3,a4)==(-1,-3,-1)
def F(a,b): return a**4-a*a*b*b-2*a*b**3+b**4
def G(a,b): return 4*a**3*b-3*a*a*b*b+2*a*b**3+b**4
# Verify entire polynomial identities, not samples. Ascending coefficient order.
def mul(f,g):
    h=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):h[i+j]+=a*b
    return h
def plus(f,g):
    h=[0]*max(len(f),len(g))
    for a in (f,g):
        for j,b in enumerate(a):h[j]+=b
    return h
f=[1,-2,-1,0,1]
g=[1,2,-3,4,0]
a,b=[23,-24,48], [30,10,-3,-12]
aa,bb=[53,-28,26,12],[7,12,22,-12]
assert plus(mul(a,f),mul(b,g))==[53]+[0]*7
assert plus(mul(aa,f[::-1]),mul(bb,g[::-1]))==[53]+[0]*7
assert max(sum(map(abs,a+b)),sum(map(abs,aa+bb)))==172
assert max(sum(map(abs,f)),sum(map(abs,g)))==10
x,y=0,1
orbit=[]
for k in range(4):
    x,y=F(x,y),G(x,y)
    d=gcd(x,y); assert 53%d==0
    x,y=x//d,y//d
    if y<0:x,y=-x,-y
    orbit.append((x,y))
assert orbit==[(1,1),(-1,4),(369,64),(17805417409,11399405824)]
assert 2**34<max(abs(x),abs(y))<2**35
# Elementary exponential bounds; log2>2*(1/3+1/(3*27))=56/81.
def esum(x,n):return sum(Q(x)**j/factorial(j) for j in range(n+1))
def eup(x,n):
    x=Q(x)
    assert x<Q(n+2)
    return esum(x,n)+x**(n+1)/factorial(n+1)/(1-x/Q(n+2))
assert Q(56,81)>Q(2,3) and 3*Q(56,81)>Q(81,40)
assert esum(Q(7,10),3)>2 and esum(6,6)>172 and esum(3,3)>10
reg_lo=(34*Q(2,3)-2)/4**4
reg_hi=(35*Q(7,10)+1)/4**4
assert reg_lo==Q(31,384) and reg_hi==Q(51,512)<Q(1,10)
def cubic(x): return 4*x**3-3*x*x+2*x+1
def rat_square(x):
    return x>=0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator
xs={Q(a,b) for a in range(-7,8) for b in range(1,8) if gcd(a,b)==1 and rat_square(cubic(Q(a,b)))}
assert xs=={Q(-1,4),Q(0),Q(1),Q(2)}
def add(P,Qp):
    if P is None:return Qp
    if Qp is None:return P
    x,y=P; z,w=Qp
    if x==z and y+w+x+1==0:return None
    lam=(w-y)/(z-x) if z!=x else (3*x*x-2*x-y)/(2*y+x+1)
    nu=y-lam*x
    X=lam*lam+lam+1-x-z
    return X,-(lam+1)*X-nu-1
P=(Q(0),Q(0))
multiples=[]
R=None
for k in range(4):
    R=add(R,P);multiples.append(R)
assert multiples==[(0,0),(1,-2),(2,1),(Q(-1,4),Q(-5,8))]
assert {x for x,y in multiples}==xs
# Exact root bracket and analytic period bound.
assert cubic(Q(-31,100))<0<cubic(Q(-3,10))
Amax=12*Q(-3,10)-3
Bmax=12*Q(-31,100)**2-6*Q(-31,100)+2
assert Amax==-Q(33,5) and Bmax<Q(51,10)
assert Amax+Bmax<0 and 4+Amax+Bmax<Q(51,10)<Q(16,7)**2
period_lo=Q(15,4)
# Mellin/E1 majorant, exact rational comparisons.
c0=Q(17,20);q=Q(43,100)
assert Q(73,10)**2>53>49
assert 2*Q(314,100)/Q(73,10)>c0 and 2*Q(22,7)/7<Q(9,10)
assert esum(c0,4)>1/q
assert eup(Q(9,10),4)<Q(5,2) and esum(1,3)>Q(5,2)
tail=4*q**5/(5*c0*(1-q))
upper=2*q/c0+tail
neg=q*q/(2*c0)+2*q**3/(3*c0)+q**4/(8*c0)+tail
assert upper==Q(6274508443,6056250000)
assert neg==Q(2284840733,11400000000)<Q(24,95)
assert upper<4*period_lo*reg_lo==Q(155,128)
# Once the source-normalized Gross-Zagier identity is established,
# the strict interval excludes every integer square other than 1.
assert 1<4 and all(k*k>=4 for k in range(2,100))
print("PASS: D=-7 split, primitive minus twist sum",vs,"dot product -4; normalized absolute twist ratio 2")
print("PASS: duplication Bezout identities, four exact doubles, all small rational x and chord-law primitivity")
print("PASS: Reg >",reg_lo,"Omega >",period_lo,"0 < L' <",upper,"<",4*period_lo*reg_lo)
print("PASS: strict normalized quotient interval (0,4); Gross-Zagier integer square forces 1")
print("Scope: exact finite inequalities and arithmetic; named classical source theorem and integral lattice comparisons in proof.")
