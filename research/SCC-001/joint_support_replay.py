"""Exact finite regression for recursive supported factors and shared prefix demand."""
from random import Random
from fractions import Fraction
from itertools import product


def deg(P):return max((m.bit_count() for m in P),default=-1)
def layer(P,d):return {m for m in P if m.bit_count()==d}
def mul(P,Q,ext=False):
    R=set()
    for a in P:
        for b in Q:
            if not ext or not a&b:R.symmetric_difference_update([a|b])
    return R


def prod(P):
    R={0}
    for Q in P:R=mul(R,Q)
    return R


def vols(b,d):return tuple(((1<<d)-1)<<(i*d) for i in range(b))
def xor(P):
    R=set()
    for p in P:R^=p
    return R


def randpoly(rng,n,m,k):
    R=set()
    for _ in range(k):R.symmetric_difference_update([sum(1<<i for i in rng.sample(range(n),rng.randrange(m+1)))])
    return R


def divide(p,P,V):
    assert mul(p,P)==P;d=deg(p);r=set();R=P.copy();steps=0
    while R:
        j=deg(R);assert d<=j<len(V);T=set()
        for m in layer(R,j):
            z=next((v for v in V if (m&v) in (0,v)),None)
            if z is not None and m&z==z:T.symmetric_difference_update([m^z])
        assert T and mul(set(V),T,True)==layer(R,j)
        r^=T;R^=mul(p,T);assert deg(R)<j;steps+=1
    assert mul(p,r)==P and (not r or deg(r)<=deg(P)-d)
    return r,steps


def support_products():
    rng=Random(202612047);pairs=multi=high=new=overlap=boundary=div=0
    for d in range(3,13):
      b=2*d;n=b*d+2;V=vols(b,d);f=set(V)^randpoly(rng,n,d-1,5)
      for p in [f,f^{0}]:
        for a in range(d):
          for c in range(a,d):
            for _ in range(12):
                u=randpoly(rng,n,a,3);v=randpoly(rng,n,c,3);g=mul(u,v)
                if not g:continue
                assert mul(p,g)!=g;pairs+=1
                high+=deg(g)>=d;new+=deg(g)>=d and 2*a+2*c+max(a,c)>=4*d
            if a+c>=d:
                u={(1<<a)-1};v={((1<<d)-1)^((1<<a)-1)};g=mul(u,v)
                assert mul(p,g)!=g;pairs+=1;high+=1;new+=2*a+2*c+max(a,c)>=4*d
        for _ in range(35):
            r=randpoly(rng,n,d-1,4);w=mul(p,r);R,N=divide(p,w,V);assert R==r;div+=N
        for _ in range(100):
            factors=[randpoly(rng,n,rng.randrange(1,min(d,4)),2) for _ in range(rng.randrange(3,7))];g=prod(factors)
            if g and deg(g)<2*d:
                assert mul(p,g)!=g;multi+=1;high+=deg(g)>=d
                repeated=factors+[factors[0]]*4;assert prod(repeated)==g
                if sum(deg(x) for x in repeated)>=2*d:overlap+=1
      # Pure target, b=2d: all block monomials killed by one zero per block.
      if d>6:continue
      f=set(V);literals=[{0,1<<(i*d)} for i in range(b)]
      g=prod(literals);assert deg(g)==2*d and g and not mul(f,g)
      quadratics=[mul(literals[i],literals[i+1]) for i in range(0,b,2)]
      assert len(quadratics)==d and prod(quadratics)==g and all(deg(x)==2 for x in quadratics)
      # Remove either one quadratic constraint or a single literal: support fails.
      assert mul(f,prod(quadratics[:-1])) and mul(f,prod(literals[:-1]));boundary+=1
    assert new and overlap and high
    print('PASS nonzero two-factor products',pairs,'joint products',multi,'high-degree exclusions',high,'new-range two-factor exclusions',new,'overlap fixtures',overlap,'sharp boundary fixtures',boundary,'division steps',div)


def basis(xs):
    p={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j not in p:p[j]=x;break
            x^=p[j]
    return [p[j] for j in sorted(p)]


def ibxor(xs):
    r=0
    for x in xs:r^=x
    return r


def subst(P,v,H):return {a for a in P if not a&v} ^ mul({a^v for a in P if a&v},H)
def choose_mask(rng,n,j):
    # Sparse genuine affine combinations of inputs and previous gate outputs.
    terms=rng.sample(range(n+1+j),rng.randint(1,2))
    if j and rng.randrange(3)==0:terms[-1]=n+1+rng.randrange(j)
    return ibxor(1<<i for i in terms)


def variables(n):
    size=1<<(n-3);X=[int.from_bytes(bytes([a])*size,'little') for a in (0xaa,0xcc,0xf0)]
    for j in range(3,n):
        w=1<<(j-3);X.append(int.from_bytes((b'\0'*w+b'\xff'*w)*(size//(2*w)),'little'))
    return (1<<(1<<n))-1,X


def truth(P,unit,X):
    vals=[]
    for m in P:
        z=unit
        while m:
            b=m&-m;z&=X[b.bit_length()-1];m^=b
        vals.append(z)
    return ibxor(vals)


def histories():
    rng=Random(202612048);cases=cuts=nonempty=empty=agreement=disagreement=robust=0
    for d in range(3,7):
      b=2*d;n=b*d;V=vols(b,d);f=set(V)^randpoly(rng,n,d-1,4)
      if d==3:unit,X=variables(n);ft=truth(f,unit,X)
      for t in range(1,7):
       for _ in range(24):
        G=[];D=[];ops=[];inputs=[{0}]+[{1<<i} for i in range(n)]
        for j in range(t):
            ab=[choose_mask(rng,n,j) for _ in range(2)];ops.append(ab);D.extend(a>>(n+1) for a in ab)
            vals=[xor(v for i,v in enumerate(inputs+G) if a>>i&1) for a in ab];G.append(mul(*vals))
        B=basis(D);k=len(B);l=max(0,k+3-d)
        if l>=d:continue
        q=k-l+2;assert 0<=l<=k and q<d;cases+=1;cuts+=1
        coeff={ibxor(b for i,b in enumerate(B) if a>>i&1):a for a in range(1<<k)}
        def lin(a):
            m=((a>>1)&((1<<n)-1))|(coeff[a>>(n+1)]<<n)
            return ({0} if a&1 else set())|{1<<i for i in range(n+k) if m>>i&1}
        Ps=[mul(lin(a),lin(b)) for a,b in ops];H=[xor(Ps[j] for j in range(t) if b>>j&1) for b in B]
        hv=[xor(G[j] for j in range(t) if b>>j&1) for b in B]
        for i,h in enumerate(H):assert all(m>>(n+i)==0 for m in h)
        F=G[-1];R=Ps[-1].copy()
        for i in reversed(range(l,k)):R=subst(R,1<<(n+i),H[i])
        assert deg(R)<=q;partition=set();mass=Fraction(0)
        if d==3:Ft=truth(F,unit,X);E=Fraction((Ft^ft).bit_count(),1<<n)
        for label in product((0,1),repeat=l):
            I={0};J={0};P=R.copy()
            for i,a in enumerate(label):
                factor=H[i].copy()
                for j in range(i):factor=subst(factor,1<<(n+j),{0} if label[j] else set())
                factor^=({0} if a==0 else set());assert deg(factor)<=2 and all(m>>n==0 for m in factor)
                I=mul(I,factor);J=mul(J,hv[i]^({0} if a==0 else set()));P=subst(P,1<<(n+i),{0} if a else set())
            assert I==J and deg(I)<=2*l and deg(P)<=q
            assert not mul(I,F^P);partition^=I
            if not I:empty+=1;continue
            nonempty+=1;assert deg(I)<2*d
            a=mul(I,f^P);b0=I^a;assert a and b0
            assert a==mul(I,f^F) and b0==mul(I,f^F^{0});disagreement+=1;agreement+=1
            assert deg(a)<=d+deg(I) and deg(b0)<=d+deg(I)
            mass+=Fraction(1,2**(d+deg(I)))
            if d==3:
                at=truth(a,unit,X);bt=truth(b0,unit,X)
                assert at.bit_count()*2**(d+deg(I))>=1<<n
                assert bt.bit_count()*2**(d+deg(I))>=1<<n
        assert partition=={0} and mass>=Fraction(1,2**(d+2*l))
        if d==3:assert E>=mass and 1-E>=mass;robust+=1
    print('PASS actual circuit histories',cases,'cuts',cuts,'nonempty cells',nonempty,'empty cells',empty,'agreement checks',agreement,'disagreement checks',disagreement,'exact truth-table robust checks',robust)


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
            old=d-3+(4*d+1)//5;new=2*d-3
            assert new>=old
            if old<=K<new:pairs.append((s,K,d,old,new))
    assert (2,8,6,8,9) in pairs and (3,12,8,11,13) in pairs and len(pairs)==23
    print('PASS exact ordered spectral separating pairs',pairs)

if __name__=='__main__':
    assert __debug__;support_products();histories();spectral()
