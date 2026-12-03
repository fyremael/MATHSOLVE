"""Finite author-side replay of prefix fibre annihilator capacity."""
from fractions import Fraction
from itertools import combinations
from random import Random


def xor(xs):
    v=0
    for x in xs:v^=x
    return v


def basis(xs):
    p={}
    for x in xs:
        while x:
            k=x.bit_length()-1
            if k not in p:p[k]=x;break
            x^=p[k]
    return [p[k] for k in sorted(p)]


def anf(f,n):
    a=[(f>>i)&1 for i in range(1<<n)]
    for j in range(n):
        for i in range(1<<n):
            if i>>j&1:a[i]^=a[i^(1<<j)]
    return {i for i,b in enumerate(a) if b}


def degree(P):return max((a.bit_count() for a in P),default=-1)
def layer(P,d):return {a for a in P if a.bit_count()==d}
def mul(P,Q,ext=False):
    R=set()
    for a in P:
        for b in Q:
            if not ext or not a&b:R.symmetric_difference_update([a|b])
    return R


def eval_poly(P,n):
    return xor(sum((a&x==a)<<x for x in range(1<<n)) for a in P)


def substitute(P,v,H):return {a for a in P if not a&v} ^ mul({a^v for a in P if a&v},H)


def circuits():
    rng=Random(20261203);cases=cuts=cells=ann=robust=0
    for n in range(3,8):
      M=(1<<(1<<n))-1;X=[sum(((p>>i)&1)<<p for p in range(1<<n)) for i in range(n)]
      for t in range(1,9):
       for _ in range(30):
        G=[];D=[];ops=[]
        for j in range(t):
            ab=[rng.randrange(1<<(n+1+j)) for _ in range(2)];ops.append(ab);D.extend(a>>(n+1) for a in ab)
            A=[xor(v for i,v in enumerate([M,*X,*G]) if a>>i&1) for a in ab];G.append(A[0]&A[1])
        B=basis(D);k=len(B);cases+=1
        coeff={xor(b for i,b in enumerate(B) if a>>i&1):a for a in range(1<<k)}
        def linear(a):
            mask=((a>>1)&((1<<n)-1))|(coeff[a>>(n+1)]<<n)
            return ({0} if a&1 else set())|{1<<j for j in range(n+k) if mask>>j&1}
        P=[mul(linear(a),linear(b)) for a,b in ops];H=[]
        for b in B:
            h=set()
            for j in range(t):
                if b>>j&1:h^=P[j]
            H.append(h)
        hvals=[xor(g for j,g in enumerate(G) if b>>j&1) for b in B]
        F=G[-1];A=anf(F,n);d=degree(A)
        for l in range(k+1):
            cuts+=1;q=k-l+2;R=P[-1].copy()
            for i in reversed(range(l,k)):R=substitute(R,1<<(n+i),H[i])
            assert degree(R)<=q
            actual={}
            for x in range(1<<n):
                a=sum(((h>>x)&1)<<i for i,h in enumerate(hvals[:l]));actual[a]=actual.get(a,0)|(1<<x)
            for a,I in actual.items():
                cells+=1;J={0}
                for i in range(l):
                    Q=H[i].copy()
                    for j in range(i):Q=substitute(Q,1<<(n+j),{0} if a>>j&1 else set())
                    if not a>>i&1:Q^={0}
                    J=mul(J,Q)
                assert eval_poly(J,n)==I and J==anf(I,n)
                e=degree(J);assert e<=2*l
                U=R.copy()
                for i in range(l):U=substitute(U,1<<(n+i),{0} if a>>i&1 else set())
                assert degree(U)<=q and (eval_poly(U,n)^F)&I==0
                if d>q:
                    assert not mul(layer(A,d),layer(J,e),True);ann+=1
                # Independent perturbed target: nonzero top exterior product forces error on cell.
                f=F^(1<<rng.randrange(1<<n));a2=anf(f,n);d2=degree(a2)
                if d2>q and mul(layer(a2,d2),layer(J,e),True):
                    err=(f^F)&I;assert err.bit_count()*2**(d2+e)>=2**n;robust+=1
    assert ann and robust
    print('PASS histories',cases,'prefix cuts',cuts,'nonempty fibres',cells,'annihilation checks',ann,'robust checks',robust)


def blocks():
    rng=Random(20261204);checks=rankchecks=0
    for b,d in [(2,3),(3,3),(4,4),(6,6),(8,8),(11,11),(20,20)]:
        n=b*d;H={((1<<d)-1)<<(i*d) for i in range(b)};a=min(b,d)
        for j in range(a):
            tests=[sum(1<<i for i in I) for I in combinations(range(n),j)] if n<=12 else [sum(1<<i for i in rng.sample(range(n),j)) for _ in range(200)]
            for v in tests:
                u=next(u for u in H if not u&v);w=u|v
                assert [z for z in H if z&w==z]==[u];checks+=1
            if n<=12:
                rows=[xor(1<<w for w in mul(H,{v},True)) for v in tests]
                assert len(basis(rows))==len(rows);rankchecks+=1
        Z={sum(1<<(i*d) for i in range(b))} if b<=d else H
        assert degree(Z)==a and not mul(H,Z,True)
    print('PASS block unique coefficient checks',checks,'full injectivity rank checks',rankchecks)


def spectral():
    def cap(k,s):
        p=[Fraction(1)]+[Fraction(0)]*s
        for w in [Fraction(1,4),Fraction(1)]*(k//2)+[Fraction(1,2)]*(k%2):
            for j in range(s,0,-1):p[j]+=w*p[j-1]
        return Fraction(4**s,2**k)*sum(p)
    thresholds=[];checks=0
    for s in range(1,13):
        k=0
        while cap(k+1,s)>=1:k+=1
        assert cap(k,s)>=1>cap(k+1,s);thresholds.append(k)
        for j in range(80):assert cap(j,s)>=cap(j+1,s);checks+=1
    assert thresholds==[3,8,12,17,21,26,30,35,40,45,49,54]
    assert cap(12,3)==Fraction(655,512) and cap(13,3)==Fraction(3155,4096)
    # s=3, d=b=11: previous one-deficit demand k>=11 is compatible with k=12.
    assert 11<=12<11-2+(11-1)//2
    print('PASS spectral thresholds',thresholds,'monotonicity checks',checks)

if __name__=='__main__':
    assert __debug__;circuits();blocks();spectral()
