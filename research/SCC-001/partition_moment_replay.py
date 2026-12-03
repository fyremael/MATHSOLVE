"""Exact finite regression for joint feedback moments and continuation."""
from itertools import combinations
from random import Random
from fractions import Fraction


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


def deg(P):return max((a.bit_count() for a in P),default=-1)
def degree(f,n):return deg(anf(f,n))
def layer(P,d):return {a for a in P if a.bit_count()==d}
def mul(P,Q,ext=False):
    R=set()
    for a in P:
        for b in Q:
            if not ext or not a&b:R.symmetric_difference_update([a|b])
    return R


def mono(n,d):return (sum(1<<i for i in I) for I in combinations(range(n),d)) if 0<=d<=n else ()
def truth_mono(m,n):return sum((p&m==m)<<p for p in range(1<<n))
def prod(xs,unit):
    for x in xs:unit&=x
    return unit


def substitute(P,v,H):return {a for a in P if not a&v} ^ mul({a^v for a in P if a&v},H)


def continuation(rows,f):
    # Solve evaluation-column span membership; if inconsistent return a dual witness.
    # Row elimination on augmented feature evaluations gives an explicit point dependence.
    p={}
    for i,r in enumerate(rows):
        w=1<<i;y=(f>>i)&1
        while r:
            k=r.bit_length()-1
            if k not in p:p[k]=(r,w,y);break
            a,b,c=p[k];r^=a;w^=b;y^=c
        else:
            if y:
                assert xor(rows[j] for j in range(len(rows)) if w>>j&1)==0
                assert (w&f).bit_count()%2==1
                assert w.bit_count()<=len(p)+1
                return w
    return 0


def rows_from_cols(cols,N):return [sum(((v>>x)&1)<<j for j,v in enumerate(cols)) for x in range(N)]


def circuits():
    rng=Random(202612031);cases=cuts=moments=coarse=joint=negative=gatechecks=0
    for n in range(3,7):
      unit=(1<<(1<<n))-1;X=[truth_mono(1<<j,n) for j in range(n)]
      for t in range(1,7):
       for _ in range(18):
        G=[];D=[];ops=[];actual_ops=[]
        for j in range(t):
            ab=[rng.randrange(1<<(n+1+j)) for _ in range(2)];ops.append(ab);D.extend(a>>(n+1) for a in ab)
            vals=[xor(v for i,v in enumerate([unit,*X,*G]) if a>>i&1) for a in ab];actual_ops.append(vals);G.append(vals[0]&vals[1])
        B=basis(D);k=len(B);cases+=1
        coeff={xor(b for i,b in enumerate(B) if a>>i&1):a for a in range(1<<k)}
        def lin(a):
            m=((a>>1)&((1<<n)-1))|(coeff[a>>(n+1)]<<n)
            return ({0} if a&1 else set())|{1<<j for j in range(n+k) if m>>j&1}
        P=[mul(lin(a),lin(b)) for a,b in ops];H=[]
        for b in B:
            h=set()
            for j in range(t):
                if b>>j&1:h^=P[j]
            H.append(h)
        hv=[xor(g for j,g in enumerate(G) if b>>j&1) for b in B];f=G[-1]
        for g,(u,v) in zip(G,actual_ops):
            assert degree(f&g,n)<=k+4 and g&u==g and g&v==g;gatechecks+=1
        for l in range(k+1):
            cuts+=1;q=k-l+2;R=P[-1].copy()
            for i in reversed(range(l,k)):R=substitute(R,1<<(n+i),H[i])
            assert deg(R)<=q
            # Exact graph polynomial in x,a; x/h variables are independent here.
            I={0}
            for i in range(l):I=mul(I,H[i]^{0,1<<(n+i)})
            assert deg(I)<=2*l
            # Independently check all label moments up to degree two and mixed x moment.
            for p in range(min(2,l)+1):
                for S in combinations(range(l),p):
                    M=prod((hv[i] for i in S),unit)
                    assert degree(M,n)<=l+p and degree(f&M,n)<=k+2+p;moments+=1
                    assert degree(f&M&X[0],n)<=k+3+p
            # Sum over affine-label flats formed by coordinate assignments and a parity hyperplane.
            labels=[sum(((h>>x)&1)<<i for i,h in enumerate(hv[:l])) for x in range(1<<n)]
            for r in range(l+1):
                a=rng.randrange(1<<(l-r));mask=(1<<(l-r))-1
                C=sum((v&mask==a)<<x for x,v in enumerate(labels))
                assert degree(C,n)<=2*l-r and degree(f&C,n)<=2*l+q-r;coarse+=1
            if l:
                a=rng.randrange(1,1<<l);b=rng.randrange(2);C=sum(((v&a).bit_count()%2==b)<<x for x,v in enumerate(labels))
                assert degree(C,n)<=l+1 and degree(f&C,n)<=k+3;coarse+=1
            # Joint suffix linear compatibility, tested at selected cuts to bound runtime.
            if l==k or l==0:
                cols=[prod((([*X,*hv[:l]])[i] for i in S),unit) for p in range(min(q,n+l)+1) for S in combinations(range(n+l),p)]
                rows=rows_from_cols(cols,1<<n);assert continuation(rows,f)==0;joint+=1
                if len(basis(cols))<1<<n:
                    bad=next(1<<i for i in range(1<<n) if len(basis([*cols,1<<i]))>len(basis(cols)))
                    w=continuation(rows,bad);assert w;negative+=1
    print('PASS circuits',cases,'cuts',cuts,'moments',moments,'affine coarsenings',coarse,'gate checks',gatechecks,'joint systems',joint,'negative certificates',negative)


def strict_fixture():
    n=4;unit=(1<<(1<<n))-1;X=[truth_mono(1<<i,n) for i in range(n)];h=X[0]&X[1];f=h&X[2]&X[3]
    # Locally quadratic on both h cells but no shared degree-two suffix polynomial.
    assert f&(unit^h)==0 and (f^(X[2]&X[3]))&h==0
    cols=[prod((v for v in S),unit) for p in range(3) for S in combinations([*X,h],p)]
    w=continuation(rows_from_cols(cols,1<<n),f);assert w and w.bit_count()<=len(basis(cols))+1
    print('PASS strict local-versus-joint fixture witness',hex(w))


def homology():
    rng=Random(202612032);hom=rankchecks=absorption=0
    for b,d in [(1,2),(2,2),(3,2),(2,3),(3,3),(4,3),(6,4),(7,5),(9,7),(12,10)]:
        n=b*d;V=[((1<<d)-1)<<(i*d) for i in range(b)];H=set(V)
        def contraction(P):
            R=set()
            for m in P:
                z=next((v for v in V if (v&m) in (0,v)),None)
                if z is not None and z&m==z:R.symmetric_difference_update([m^z])
            return R
        for j in range(min(n,2*d)+1):
            tests=list(mono(n,j)) if n<=9 else [sum(1<<i for i in rng.sample(range(n),j)) for _ in range(120)]
            for m in tests:
                W=mul(H,{m},True);lhs=contraction(W)^mul(H,contraction({m}),True)
                assert lhs==({m} if any((v&m) in (0,v) for v in V) else set());hom+=1
            if n<=9:
                out=list(mono(n,j+d));idx={m:i for i,m in enumerate(out)}
                r=len(basis(xor(1<<idx[z] for z in mul(H,{m},True)) for m in tests))
                idx={m:i for i,m in enumerate(tests)}
                s=len(basis(xor(1<<idx[z] for z in mul(H,{m},True)) for m in mono(n,j-d)))
                partial=sum(all(0<v&m<v for v in V) for m in tests)
                assert len(tests)-r==s+partial;rankchecks+=1
        if b>=d+2 and d>=4:
            delta=(d-1)//2;hcap=delta+1
            for _ in range(100):
                U={sum(1<<i for i in rng.sample(range(n),rng.randint(1,hcap)))}
                assert mul(H,U,True);absorption+=1
                # For odd d, G=H L at degree d+1: G U=0 iff L U=0.
                if d%2:
                    L={1<<rng.randrange(n)};G=mul(H,L,True);assert G
                    assert bool(mul(G,U,True))==bool(mul(L,U,True));absorption+=1
            assert 2*hcap in (d,d+1) and d>delta+2
            if d%2:assert hcap+1<d
    print('PASS block homotopies',hom,'homology rank checks',rankchecks,'absorption checks',absorption)


def spectral():
    def cap(k,s):
        p=[Fraction(1)]+[Fraction(0)]*s
        for w in [Fraction(1,4),Fraction(1)]*(k//2)+[Fraction(1,2)]*(k%2):
            for j in range(s,0,-1):p[j]+=w*p[j-1]
        return Fraction(4**s,2**k)*sum(p)
    for d,s,K in [(7,2,8),(10,3,12)]:
        old=d-2+(d-1)//2;new=old+1
        assert old==K and cap(K,s)>=1>cap(K+1,s) and new>K
        print('PASS spectral separator',d,s,K,new,str(cap(K,s)),str(cap(K+1,s)))

if __name__=='__main__':
    assert __debug__;circuits();strict_fixture();homology();spectral()
