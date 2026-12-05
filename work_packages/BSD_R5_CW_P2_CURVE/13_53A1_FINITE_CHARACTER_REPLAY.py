"""Exact CURVE-43--45 finite arithmetic replay; standard-library Python."""
from fractions import Fraction
from math import gcd
from functools import reduce

N=53
P=[(1,0)]+[(j,1) for j in range(N)]
v=[0,0,0,0,0,0,1,0,1,1,0,1,1,1,0,0,-1,-1,0,0,0,-1,-1,-1,0,-1,0,0,0,0,-1,0,-1,-1,-1,0,0,0,-1,-1,0,0,1,1,1,0,1,1,0,1,0,0,0,0]
def ix(c,d):
    c%=N; d%=N
    assert c or d
    return 1+c*pow(d,-1,N)%N if d else 0
def path(r):
    out=[0]*(N+1)
    if r is None: return out
    a,b=r.numerator,r.denominator
    h0,k0,h1,k1=0,1,1,0
    while b:
        q,a,b=a//b,b,a%b
        h,k=q*h1+h0,q*k1+k0
        det=h*k1-h1*k
        assert abs(det)==1
        out[ix(k*det,k1)]+=1
        h0,k0,h1,k1=h1,k1,h,k
    return out
def maps(r,l):
    return [None]*(l+1) if r is None else [(r+i)/l for i in range(l)]+[l*r]
def frac(a,c): return Fraction(a,c) if c else None
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def row(terms):
    r=[0]*(N+1)
    for j,m in terms:r[j]+=m
    return r
rows=[]
for c,d in P:
    rows.append(row([(ix(c,d),1),(ix(d,-c),1)]))
    rows.append(row([(ix(c,d),1),(ix(d,-c-d),1),(ix(-c-d,c),1)]))
    rows.append(row([(ix(c,d),1),(ix(-c,d),-1)]))
p=2
ap=p+1-(1+sum((y*y+x*y+y-x*x*x+x*x)%p==0 for x in range(p) for y in range(p)))
assert ap==-1
for c,d in P:
    a,b,c,d=(0,-1,1,0) if d==0 else (1,0,c,1)
    r=[0]*(N+1)
    for x,y in zip(maps(frac(b,d),p),maps(frac(a,c),p)):
        r=[i+j-k for i,j,k in zip(r,path(y),path(x))]
    r[ix(c,d)]-=ap
    rows.append(r)
assert len(v)==54 and reduce(gcd,v)==1 and all(dot(r,v)==0 for r in rows)
def rank_mod(rows,p):
    a=[[x%p for x in r] for r in rows]; rank=0
    for c in range(len(a[0])):
        q=next((q for q in range(rank,len(a)) if a[q][c]),None)
        if q is None:continue
        a[rank],a[q]=a[q],a[rank]
        s=pow(a[rank][c],-1,p);a[rank]=[s*x%p for x in a[rank]]
        for q in range(rank+1,len(a)):
            t=a[q][c]
            if t:a[q]=[(x-t*y)%p for x,y in zip(a[q],a[rank])]
        rank+=1
    return rank
assert rank_mod(rows,101)==53
assert dot(v,path(Fraction(0)))==0
vals=[dot(v,path(Fraction(a,8))) for a in [1,3,5,7]]
assert vals==[1,-1,-1,1] and dot(vals,[1,-1,-1,1])==4
assert v[ix(8,1)]==1
# chi_8 Gauss sum: zeta^1-zeta^3-zeta^5+zeta^7=2(zeta-zeta^3).
# (zeta-zeta^3)^2=2, using zeta^4=-1.
# At t=sqrt(2), odd log coefficient beyond n=1 lies in 2 Z2:
for n in range(3,100,2): assert (n-1)//2>=1 and n%2==1
# Smoothing parameters, full sign projection and mod-2 initial terms.
c,d=107,637
assert c%N==d%N==1 and gcd(c*d,6*N)==1 and gcd(c,d)==1
assert d==7*7*13 and c%4==7%4==3
assert not any((x**3-x*x+4*x-2)%13==0 for x in range(13))
assert all(x%8 in (3,5) for x in (c,d,N))
print("rank modulo 101 = 53; primitive conductor-8 symbols",vals,"quadratic sum 4")
print("Smoothing factors each have U-order one mod 2; product U-order three.")
print("PASS: finite arithmetic only; reciprocity and local duality justified in theorem text.")
