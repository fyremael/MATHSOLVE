"""Exact finite certificate for 61a1; standard library only."""
from fractions import Fraction as Q
from math import isqrt,gcd,factorial
from functools import reduce
N=61
P1=[(1,0)]+[(j,1) for j in range(N)]
def ix(c,d):
    c%=N;d%=N
    assert c or d
    return 1+c*pow(d,-1,N)%N if d else 0
def path(r):
    out=[0]*(N+1)
    if r is None:return out
    a,b=r.numerator,r.denominator;h0,k0,h1,k1=0,1,1,0
    while b:
        q,a,b=a//b,b,a%b;h,k=q*h1+h0,q*k1+k0
        det=h*k1-h1*k;assert abs(det)==1
        out[ix(k*det,k1)]+=1;h0,k0,h1,k1=h1,k1,h,k
    return out
def row(terms):
    r=[0]*(N+1)
    for j,m in terms:r[j]+=m
    return r
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def count(p):return 1+sum((y*y+x*y-x**3+2*x-1)%p==0 for x in range(p) for y in range(p))
def maps(r,l):return [None]*(l+1) if r is None else [(r+i)/l for i in range(l)]+[l*r]
def frac(a,c):return Q(a,c) if c else None
def rank_mod(rows,p):
    a=[[x%p for x in r] for r in rows];rank=0
    for c in range(len(a[0])):
        i=next((i for i in range(rank,len(a)) if a[i][c]),None)
        if i is None:continue
        a[i],a[rank]=a[rank],a[i]
        s=pow(a[rank][c],-1,p);a[rank]=[s*x%p for x in a[rank]]
        for i in range(rank+1,len(a)):
            s=a[i][c]
            if s:a[i]=[(x-s*y)%p for x,y in zip(a[i],a[rank])]
        rank+=1
    return rank
vp=[0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,-1,0,0,0,0,0,0,-1,-1,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0]
vm=[0,0,0,0,-2,-2,-2,-2,-1,1,1,2,0,2,0,0,2,0,2,2,0,2,2,2,1,0,2,1,-1,0,-2,0,0,2,0,1,-1,-2,0,-1,-2,-2,-2,0,-2,-2,0,-2,0,0,-2,0,-2,-1,-1,1,2,2,2,2,0,0]
for sign,v in [(1,vp),(-1,vm)]:
    rows=[]
    for c,d in P1:
        rows.extend([row([(ix(c,d),1),(ix(d,-c),1)]),row([(ix(c,d),1),(ix(d,-c-d),1),(ix(-c-d,c),1)]),row([(ix(c,d),1),(ix(-c,d),-sign)])])
    for l in [2,3,5]:
        ap=l+1-count(l)
        for c,d in P1:
            a,b,c,d=(0,-1,1,0) if d==0 else (1,0,c,1)
            r=[0]*(N+1)
            for x,y in zip(maps(frac(b,d),l),maps(frac(a,c),l)):r=[i+j-k for i,j,k in zip(r,path(y),path(x))]
            r[ix(c,d)]-=ap;rows.append(r)
    assert len(v)==62 and reduce(gcd,v)==1 and all(dot(r,v)==0 for r in rows)
    assert rank_mod(rows,101)==61
assert [dot(vp,path(Q(a,8))) for a in [1,3,5,7]]==[1,-1,-1,1]
assert -47%8==1 and pow(-47%61,30,61)==1
assert all(47%i for i in range(2,7))
sm=sum(dot(vm,path(Q(a,47)))*(1 if pow(a,23,47)==1 else -1) for a in range(1,47))
assert sm==-16
assert [count(p) for p in [2,3,5,7]]==[4,6,9,7]
g=lambda x:4*x**3+x*x-8*x+4
assert all(g(Q(a,b))!=0 for a in [-4,-2,-1,1,2,4] for b in [1,2,4])
def mul(f,g):
    h=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):h[i+j]+=a*b
    return h
def plus(f,g):
    h=[0]*max(len(f),len(g))
    for a in (f,g):
        for i,b in enumerate(a):h[i]+=b
    return h
f=[3,-8,4,0,1];gpoly=[4,-8,1,4,0]
a,b=[-129,8,48],[112,-40,1,-12]
aa,bb=[61,-32,-140,96],[8,-28,153,-72]
assert plus(mul(a,f),mul(b,gpoly))==[61]+[0]*7
assert plus(mul(aa,f[::-1]),mul(bb,gpoly[::-1]))==[61]+[0]*7
assert max(sum(map(abs,a+b)),sum(map(abs,aa+bb)))==590
assert max(sum(map(abs,f)),sum(map(abs,gpoly)))==17
a=b=1
for k in range(5):
    a,b=a**4+4*a*a*b*b-8*a*b**3+3*b**4,4*a**3*b+a*a*b*b-8*a*b**3+4*b**4
    d=gcd(a,b);assert 61%d==0;a//=d;b//=d
    if b<0:a,b=-a,-b
assert 2**116<=max(abs(a),b)<2**117
def esum(x,n):return sum(Q(x)**i/factorial(i) for i in range(n+1))
def eup(x,n):
    x=Q(x);assert x<n+2
    return esum(x,n)+x**(n+1)/factorial(n+1)/(1-x/Q(n+2))
log2lo=2*sum(Q(1,3)**(2*k+1)/(2*k+1) for k in range(5))
log2hi=log2lo+2*Q(1,3)**11/11/(1-Q(1,9))
assert Q(6931,10000)<log2lo<log2hi<Q(6932,10000)
assert esum(7,9)>590 and esum(3,5)>17
assert eup(Q(236,100),14)<11 and Q(7,3)+Q(81,4000)<Q(236,100)
hlo=(116*Q(6931,10000)-Q(7,3))/1024;hhi=(117*Q(6932,10000)+1)/1024
assert hlo>Q(3,40) and hhi<Q(81,1000)
def sq(x):return x>=0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator
xs={Q(a,b) for a in range(-10,11) for b in range(1,11) if gcd(a,b)==1 and sq(g(Q(a,b)))}
assert xs=={Q(-1),Q(0),Q(1),Q(3,4),Q(7)}
def add(P,R):
    if P is None:return R
    x,y=P;z,w=R
    if x==z and y+w+x==0:return None
    lam=(w-y)/(z-x) if x!=z else (3*x*x-2-y)/(2*y+x);nu=y-lam*x;X=lam*lam+lam-x-z
    return X,-(lam+1)*X-nu
P=(Q(1),Q(0));R=None;ps=[]
for i in range(5):R=add(R,P);ps.append(R)
assert [x for x,y in ps]==[1,0,-1,Q(3,4),7]
rlo=Q(-1734970125,10**9);rhi=Q(-1734970124,10**9)
assert g(rlo)<0<g(rhi)
A0,A1=12*rlo+1,12*rhi+1
B0,B1=12*rhi*rhi+2*rhi-8,12*rlo*rlo+2*rlo-8
def ext(a,b,c,l,u):
    v=[a*z*z+b*z+c for z in (l,u)];z=-b/(2*a)
    if l<z<u:v.append(a*z*z+b*z+c)
    return min(v),max(v)
S=10**8
def rt(x):return isqrt(x.numerator*S*S//x.denominator)
lo=hi=Q(0);n=1024
for i in range(n):
    l,u=Q(i,n)**2,Q(i+1,n)**2
    for a,b,c,d,e,f in [(Q(4),A0,B0,Q(4),A1,B1),(B0,A0,Q(4),B1,A1,Q(4))]:
        p=ext(a,b,c,l,u)[0];q=ext(d,e,f,l,u)[1];assert p>0
        lo+=Q(S,rt(q)+1);hi+=Q(S,rt(p))
lo*=Q(4,n);hi*=Q(4,n)
assert Q(6)<lo<hi<Q(63,10)
S=10**15;d=32;M=24*d
exp=sum((-Q(1,d))**k/factorial(k) for k in range(7));err=Q(1,d)**7/factorial(7)
l=int((exp-err)*S);u=int(exp*S)+1
el=eu=S;L=[el];U=[eu]
for k in range(M):
    el=el*l//S;eu=(eu*u+S-1)//S;L.append(el);U.append(eu)
low=[Q(0)]*(M+1);high=[Q(U[M],S*24)]*(M+1)
for k in range(M-1,0,-1):
    low[k]=low[k+1]+Q(L[k+1],S*(k+1));high[k]=high[k+1]+Q(U[k],S*k)
c0=Q(804,1000);c1=Q(805,1000)
assert (2*Q(314159,100000)/c0)**2>61 and (2*Q(314160,100000)/c1)**2<61
ap={p:p+1-count(p) for p in [2,3,5,7,11]}
a2,a3,a5,a7,a11=[ap[p] for p in [2,3,5,7,11]]
coeff=[1,a2,a3,a2*a2-2,a5,a2*a3,a7,a2**3-4*a2,a3*a3-3,a2*a5,a11,(a2*a2-2)*a3]
assert coeff==[1,-1,-2,-1,-3,2,1,3,1,3,-5,2]
a=b=Q(0)
for n,an in enumerate(coeff,1):
    k0=int(c0*n*d);v=c1*n*d;k1=-(-v.numerator//v.denominator)
    x,y=low[k1],high[k0];a+=2*Q(an,n)*(x if an>=0 else y);b+=2*Q(an,n)*(y if an>=0 else x)
q=Q(45,100);assert esum(c0,5)>1/q
tail=4*q**13/(13*c0*(1-q));a-=tail;b+=tail
assert a>Q(2,5) and b<Q(3,5)
assert Q(1,4)<Q(2,5)/(Q(63,10)*Q(81,1000))<Q(3,5)/(6*Q(3,40))<Q(9,4)
print("PASS: both Manin rank certificates, chi8 sum 4, D=-47 sum -16")
print("PASS: exact height, generator, real period and derivative bounds")
print("PASS: integer square divided by four forced to one; no Selmer-side inference")
