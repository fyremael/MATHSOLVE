"""Finite author-side regression: Boolean quotient visibility and support factors."""
from itertools import combinations
from random import Random
from fractions import Fraction


def deg(P):return max((m.bit_count() for m in P),default=-1)
def layer(P,d):return {m for m in P if m.bit_count()==d}
def mul(P,Q,ext=False):
    R=set()
    for p in P:
        for q in Q:
            if not ext or not p&q:R.symmetric_difference_update([p|q])
    return R


def rank(rows):
    B={}
    for row in rows:
        r=row.copy()
        while r:
            p=max(r)
            if p not in B:B[p]=r;break
            r^=B[p]
    return len(B)


def xor(xs):
    r=0
    for x in xs:r^=x
    return r


def ibasis(xs):
    B={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j not in B:B[j]=x;break
            x^=B[j]
    return list(B.values())


def span(B):return [xor(B[i] for i in range(len(B)) if a>>i&1) for a in range(1<<len(B))]
def vols(b,d):return tuple(((1<<d)-1)<<(i*d) for i in range(b))


def randpoly(rng,n,m,k):
    P=set()
    for _ in range(k):P.symmetric_difference_update([sum(1<<i for i in rng.sample(range(n),rng.randrange(m+1)))])
    return P


def divide(p,P,V):
    assert mul(p,P)==P
    d=deg(p);r=set();R=P.copy();steps=0
    while R:
        j=deg(R);assert d<=j<len(V)
        T=set()
        for m in layer(R,j):
            z=next((v for v in V if (m&v) in (0,v)),None)
            if z is not None and m&z==z:T.symmetric_difference_update([m^z])
        assert T and deg(T)==j-d and mul(set(V),T,True)==layer(R,j)
        r^=T;R^=mul(p,T);assert deg(R)<j;steps+=1
    assert mul(p,r)==P and (not r or deg(r)<=deg(P)-d)
    return r,steps


def quotient():
    rng=Random(202612044);splits=checks=transport=0
    for n in range(2,5):
      N=1<<n;unit=(1<<N)-1;z=sum(1<<i for i in range(N) if i&1)
      for _ in range(50):
        q=rng.randrange(1<<N);C=[1<<i for i in range(N) if q>>i&1]
        K0=[w for w in C if not w&z];K1=[w for w in C if not w&(unit^z)]
        assert len(ibasis(K0+K1))==len(C)==len(K0)+len(K1);splits+=1
        for w in [q&rng.randrange(1<<N) for _ in range(8)]:
            a=w&z;b=w&(unit^z);assert a^b==w and not a&b;checks+=1
        B=ibasis([rng.randrange(1<<N) for _ in range(4)])
        B2=ibasis(B+[rng.randrange(1<<N)])
        U=[w for w in span(B) if w&q==w];U2=[w for w in span(B2) if w&q==w]
        M=rng.randrange(1<<N);M2=M|rng.randrange(1<<N)
        r=lambda A,m:len(ibasis(w&m for w in A))
        k=lambda A,m:len(ibasis(w for w in A if not w&m))
        reveal=k(U,M)-k(U,M2);birth=r(U2,M2)-r(U,M2)
        assert 0<=birth<=1 and reveal>=0 and r(U2,M2)-r(U,M)==reveal+birth
        # Explicit common kernel for a pair of observation multipliers.
        a,b=rng.randrange(1<<N),rng.randrange(1<<N)
        assert all((not w&a and not w&b)==(not w&(a|b)) for w in U2)
        assert r(U2,a|b)==len(ibasis((w&a)|((w&b)<<N) for w in U2));transport+=1
    print('PASS quotient splits',splits,'individual decompositions',checks,'rank transport identities',transport)


def reveal():
    cases=directions=0
    for d in [3,4,6,9]:
      b=2*d;n=b*d;f=set(vols(b,d));q=f^{0};z=1<<n
      for N in [1,3,8,16,32]:
        y=[1<<(n+1+i) for i in range(N)];v=1<<(n+1+N);u=1<<(n+2+N)
        gates=[];terms=[]
        for i in range(b):
            p={z}
            for j in range(d):p=mul(p,{1<<(i*d+j)});gates.append(p)
            terms.append(p)
        w={z}
        for p in terms:w^=p
        assert w==mul(q,{z})
        W=[mul(w,{a}) for a in y];gates.extend(W)
        assert rank(W)==N and all(mul(q,p)==p for p in W)
        assert all(not mul({0,z},p) for p in W)
        mask=mul({z},{v});seen=[mul(mask,p) for p in W];assert rank(seen)==N
        affine=[{0}]+[{1<<i} for i in range(n+N+3)];before=affine+gates
        assert rank(before+[mask])==rank(before)+1
        assert rank(before+[f])==rank(before)+1 and rank(before+[mask,f])==rank(before)+2
        # Actually use the newly acquired mask in a subsequent multiplication.
        h={u}
        for p in W:h^=p
        out=mul(mask,h);assert rank(before+[mask,out])==rank(before)+2
        assert rank(before+[mask,out,f])==rank(before)+3
        cases+=1;directions+=N
    print('PASS preterminal reveal histories',cases,'independent directions revealed',directions)


def supported_products():
    rng=Random(202612045);cases=nonzero=high=quotients=0
    for d in range(4,17):
      V=vols(2*d,d);n=2*d*d+3;f=set(V)^randpoly(rng,n,d-1,5)
      for p in [f,f^{0}]:
        for a in range(d):
          for b in range(a,d):
            if 2*a+2*b+max(a,b)>=4*d:continue
            for _ in range(6):
                u=randpoly(rng,n,a,3);v=randpoly(rng,n,b,3);g=mul(u,v);cases+=1
                if g:
                    assert mul(p,g)!=g;nonzero+=1;high+=deg(g)>=d
            if a+b>=d:
                u={(1<<a)-1};v={((1<<d)-1)^((1<<a)-1)};g=mul(u,v)
                assert deg(u)<=a and deg(v)<=b and deg(g)==d and mul(p,g)!=g
                cases+=1;nonzero+=1;high+=1
        for _ in range(16):
            r=randpoly(rng,n,d-1,5);g=mul(p,r);assert mul(p,g)==g
            R,N=divide(p,g,V);assert R==r;quotients+=1
    assert high
    print('PASS two-sided factor tests',cases,'nonzero products',nonzero,'high-degree supported-product rejections',high,'supported quotient recoveries',quotients)


def gate_checks():
    rng=Random(202612046);cases=high=new=0
    for d in range(4,22):
      V=vols(2*d,d);n=2*d*d;f=set(V)^randpoly(rng,n,d-1,5)
      for c in range(1,(4*d+1)//5):
        assert 5*c+3<4*d and c+1<d
        for _ in range(36):
            u=randpoly(rng,n,c,3);v=randpoly(rng,n,c,3);g=mul(u,v);cases+=1
            if deg(g)>=d:
                assert deg(mul(f,g))>d+c+1;high+=1;new+=4*c+2>=3*d
        if 2*c>=d:
            u={(1<<c)-1};v={((1<<d)-1)^((1<<c)-1)};g=mul(u,v)
            assert deg(g)==d and deg(mul(f,g))==2*d
            cases+=1;high+=1;new+=4*c+2>=3*d
    assert high and new
    print('PASS gate tests',cases,'high-degree rejections',high,'new-range high-degree rejections',new)


def spectral():
    def cap(k,s):
        p=[Fraction(1)]+[Fraction(0)]*s
        for w in [Fraction(1,4),Fraction(1)]*(k//2)+[Fraction(1,2)]*(k%2):
            for j in range(s,0,-1):p[j]+=w*p[j-1]
        return Fraction(4**s,2**k)*sum(p)
    pairs=[]
    for s,K in enumerate([3,8,12,17,21,26,30,35,40,45,49,54],1):
        assert cap(K,s)>=1>cap(K+1,s)
        for d in range(4,80):
            old=d-3+(3*d+1)//4;new=d-3+(4*d+1)//5
            assert new>=old
            if old<=K<new:pairs.append((s,K,d,old,new))
    assert pairs==[(5,21,14,21,22),(7,30,19,30,31),(8,35,22,35,36),(11,49,30,49,51)]
    print('PASS ordered spectral separating pairs',pairs)

if __name__=='__main__':
    assert __debug__;quotient();reveal();supported_products();gate_checks();spectral()
