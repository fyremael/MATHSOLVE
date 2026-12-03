"""Exact finite author-side replay; no enumeration of large truth tables."""
from random import Random
from itertools import combinations
from fractions import Fraction


def deg(P):return max((m.bit_count() for m in P),default=-1)
def layer(P,j):return {m for m in P if m.bit_count()==j}
def mul(A,B,ext=False):
    R=set()
    for a in A:
        for b in B:
            if not ext or not a&b:R.symmetric_difference_update([a|b])
    return R


def vol(b,d):return tuple(((1<<d)-1)<<(i*d) for i in range(b))
def contraction(P,V):
    R=set()
    for m in P:
        z=next((v for v in V if (m&v) in (0,v)),None)
        if z is not None and m&z==z:R.symmetric_difference_update([m^z])
    return R


def reduce(f,g,V,c):
    d=deg(f);b=len(V);H=set(V);assert layer(f,d)==H
    assert deg(g)<=2*c and deg(g)<b and deg(mul(f,g))<=d+c+1 and c+1<d
    rem=g.copy();r=set();steps=0
    while deg(rem)>c+1:
        j=deg(rem);G=layer(rem,j);assert not mul(H,G,True)
        assert j>=d
        R=contraction(G,V);assert R and deg(R)==j-d and mul(H,R,True)==G
        rem^=mul(f,R);r^=R;steps+=1
        assert deg(rem)<j and deg(mul(f,rem))<=d+c+1
    assert g==mul(f,r)^rem
    return r,rem,steps


def randpoly(rng,n,maxdeg,count):
    if maxdeg<0:return set()
    P=set()
    for _ in range(count):
        m=sum(1<<i for i in rng.sample(range(n),rng.randrange(maxdeg+1)))
        P.symmetric_difference_update([m])
    return P


def reductions():
    rng=Random(202612035);cases=steps=unique=0
    for d in range(4,13):
      b=2*d;n=b*d+2;V=vol(b,d);H=set(V)
      for c in range((d+1)//2,d-1):
       for _ in range(18):
        f=H^randpoly(rng,n,d-1,7);r=randpoly(rng,n,2*c-d,8);s=randpoly(rng,n,c+1,10)
        g=mul(f,r)^s
        assert deg(g)<=2*c and deg(mul(f,g))<=d+c+1
        R,S,N=reduce(f,g,V,c);cases+=1;steps+=N
        assert R==r and S==s;unique+=1
        # Support division is exact also for the complement.
        for q in [f,f^{0}]:
            w=mul(q,r);A,B,N=reduce(q,w,V,c);assert A==r and not B;steps+=N;cases+=1
    print('PASS Boolean normal-form cases',cases,'degree reductions',steps,'unique pair checks',unique)


def absorption():
    rng=Random(202612036);samples=high=low=0
    for d in range(4,17):
      b=2*d;n=b*d;V=vol(b,d);H=set(V);f=H^randpoly(rng,n,d-1,6)
      for c in range(1,(2*d+2)//3):
        assert 3*c<2*d and c+1<d and 4*c+2<3*d
        for _ in range(120):
            # Sparse genuine Boolean products, including overlapping operands.
            u=randpoly(rng,n,c,3);v=randpoly(rng,n,c,3);g=mul(u,v);samples+=1
            assert mul(g,u)==g and mul(g,v)==g
            if deg(g)<d:low+=1;continue
            high+=1;assert deg(mul(f,g))>d+c+1
        # Deterministic high products on a block, when reachable at this degree cap.
        if 2*c>=d:
            u={(1<<c)-1};v={((1<<d)-1)^((1<<c)-1)};g=mul(u,v)
            assert deg(g)==d and deg(mul(f,g))==2*d;high+=1;samples+=1
      # Local gate compatibility at c=d-1, showing the argument cannot simply
      # forbid every high gate at all deficits using the same local hypotheses.
      c=d-1;u={(1<<c)-1};v={1<<c};g=mul(u,v)
      assert deg(g)==d and deg(mul(f,g))<=d+c+1
      assert deg(mul(f,u))<=d+c and deg(mul(f,v))<=d+c
    assert high and low
    print('PASS actual product checks',samples,'high-degree rejections',high,'low-degree cases',low,'boundary fixtures',13)


def sparse_injectivity():
    rng=Random(202612037);checks=0
    for d in range(4,15):
        V=vol(2*d,d);H=set(V);n=2*d*d+3
        for e in range(d):
            for _ in range(12):
                P={sum(1<<i for i in rng.sample(range(n),e)) for _ in range(6)}
                assert P and mul(H,P,True);checks+=1
    print('PASS sparse injectivity checks',checks)


def spectral():
    def cap(k,s):
        p=[Fraction(1)]+[Fraction(0)]*s
        for w in [Fraction(1,4),Fraction(1)]*(k//2)+[Fraction(1,2)]*(k%2):
            for j in range(s,0,-1):p[j]+=w*p[j-1]
        return Fraction(4**s,2**k)*sum(p)
    thresholds=[3,8,12,17,21,26,30,35,40,45,49,54];cases=[]
    for s,K in enumerate(thresholds,1):
        assert cap(K,s)>=1>cap(K+1,s)
        for d in range(4,60):
            old=d-1+(d-1)//2;new=d-3+(2*d+2)//3
            assert new>=old
            if old<=K<new:cases.append((s,K,d,new))
    assert (5,21,15,22) in cases and (6,26,18,27) in cases
    print('PASS ordered spectral separators',cases)

if __name__=='__main__':
    assert __debug__;reductions();absorption();sparse_injectivity();spectral()
