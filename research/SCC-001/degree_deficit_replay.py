from itertools import combinations
from random import Random
from math import comb

def xor(xs):
    a=0
    for x in xs:a^=x
    return a

def basis(xs):
    p={}
    for x in xs:
        while x:
            k=x.bit_length()-1
            if k not in p:p[k]=x;break
            x^=p[k]
    return [p[k] for k in sorted(p)]

def add(*ps):
    R=set()
    for p in ps:R^=p
    return R

def mul(A,B,exterior=False):
    R=set()
    for a in A:
        for b in B:
            if not exterior or not a&b:R.symmetric_difference_update([a|b])
    return R

def mono(n,d):return [sum(1<<i for i in I) for I in combinations(range(n),d)] if 0<=d<=n else []
def layer(P,d):return {a for a in P if a.bit_count()==d}
def deg(P):return max((a.bit_count() for a in P),default=-1)
def vec(P):return xor(1<<a for a in P)
def anf(f,n):
    a=[(f>>i)&1 for i in range(1<<n)]
    for j in range(n):
        for i in range(1<<n):
            if i>>j&1:a[i]^=a[i^(1<<j)]
    return {i for i,b in enumerate(a) if b}
def jet(P,b,delta):return {(m,b-m.bit_count()) for m in P if 0<=b-m.bit_count()<=delta}
def jetmul(A,B,delta):
    R=set()
    for a,i in A:
        for b,j in B:
            k=i+j+(a&b).bit_count()
            if k<=delta:R.symmetric_difference_update([(a|b,k)])
    return R

def eliminate(J,H,v,delta):
    A={(m,z+1) for m,z in J if not m&v and z<delta}
    B={(m^v,z) for m,z in J if m&v}
    return A^jetmul(jet(H,2,delta),B,delta)

def ideal_contains(H,n,d,gs):
    rows=[]
    for g in gs:
        if not g:continue
        e=deg(g)
        rows += [vec(mul(g,{m},True)) for m in mono(n,d-e)]
    B=basis(rows)
    return len(basis([*B,vec(H)]))==len(B)

def eval_anf(P,x):return sum(m&x==m for m in P)%2

def canonical_seed(q,n):
    Q=layer(q,2)
    def polar(a,b):return eval_anf(Q,a^b)^eval_anf(Q,a)^eval_anf(Q,b)
    rest=[1<<i for i in range(n)];B=[]
    while True:
        ij=next(((i,j) for i in range(len(rest)) for j in range(i+1,len(rest)) if polar(rest[i],rest[j])),None)
        if ij is None:break
        i,j=ij;a,b=rest[i],rest[j];B.extend([a,b])
        rest=[v^(a if polar(v,b) else 0)^(b if polar(v,a) else 0) for k,v in enumerate(rest) if k not in ij]
    r=len(B)//2;B+=rest;assert len(basis(B))==n
    def change(P,offset=0):
        return anf(xor(eval_anf(P,offset^xor(v for j,v in enumerate(B) if x>>j&1))<<x for x in range(1<<n)),n)
    qq=change(q);Q={3<<(2*j) for j in range(r)};assert layer(qq,2)==Q
    offset=xor(B[2*j] if (1<<(2*j+1)) in qq else 0 for j in range(r))^xor(B[2*j+1] if (1<<(2*j)) in qq else 0 for j in range(r))
    qq=change(q,offset);L=layer(qq,1);assert layer(qq,2)==Q and all(m.bit_length()>2*r for m in L)
    return Q,L,lambda P:change(P,offset)

def circuits():
    rng=Random(202612021);cases=checks=jets=one=nonzero=0
    for n in range(3,8):
      x=[sum(((i>>j)&1)<<i for i in range(1<<n)) for j in range(n)]; unit=(1<<(1<<n))-1
      for t in range(1,8):
       for _ in range(35):
        G=[];D=[];operands=[]
        for j in range(t):
            ab=[rng.randrange(1<<(n+1+j)) for _ in range(2)];operands.append(ab);D.extend(a>>(n+1) for a in ab)
            vals=[xor(v for l,v in enumerate([unit,*x,*G]) if a>>l&1) for a in ab];G.append(vals[0]&vals[1])
        B=basis(D);k=len(B);cases+=1
        coeff={xor(b for i,b in enumerate(B) if a>>i&1):a for a in range(1<<k)}
        def linear(a):
            m=((a>>1)&((1<<n)-1))|(coeff[a>>(n+1)]<<n)
            return ({0} if a&1 else set())|{1<<j for j in range(n+k) if m>>j&1}
        R=[mul(linear(a),linear(b)) for a,b in operands]
        H=[add(*(R[j] for j in range(t) if b>>j&1)) for b in B]
        for i,h in enumerate(H):assert all(m<(1<<(n+i)) for m in h)
        if k>=2:
            Q1,L,transform=canonical_seed(H[0],n)
            Q2=layer(transform({m for m in H[1] if not m&(1<<n)}),2)
        for r,g in zip(R,G):
            actual=anf(g,n);cap=k+2
            for delta in sorted({0,1,min(2,cap),cap}):
                J=jet(r,2,delta)
                for i in reversed(range(k)):J=eliminate(J,H[i],1<<(n+i),delta)
                assert J==jet(actual,cap,delta);jets+=1
            checks+=1
            if k>=2 and deg(actual)==k+1:
                symbol=layer(transform(actual),k+1)
                assert ideal_contains(symbol,n,k+1,[Q1,Q2,L])
                one+=1;nonzero+=bool(layer(actual,k+1))
    print('PASS triangular circuits',cases,'output ANFs',checks,'deficit jets',jets,'one-deficit ideal memberships',one)

def seed_tests():
    rng=Random(202612022);hom=checks=exceptions=0
    for n in range(2,9):
      for r in range(n//2+1):
        Q={3<<(2*j) for j in range(r)}
        for e in range(n+1):
            a=mono(n,e);im=basis(vec(mul(Q,{m},True)) for m in mono(n,e-2));rank=len(basis(vec(mul(Q,{m},True)) for m in a))
            primitives=[m for m in a if all((m&(3<<(2*j))).bit_count()==1 for j in range(r))]
            assert len(a)-rank==len(im)+len(primitives)
            assert len(basis([*im,*(1<<m for m in primitives)]))==len(im)+len(primitives);hom+=1
            if e<1:continue
            for _ in range(12):
                L={1<<j for j in range(2*r,n) if rng.randrange(2)};q=Q|L|({0} if rng.randrange(2) else set())
                R={m for m in mono(n,e-2) if rng.randrange(2)}
                P=add(mul(Q,R,True),{m for m in primitives if rng.randrange(2)})
                S=P|{m for j in range(e) for m in mono(n,j) if rng.randrange(2)}
                F=mul(q,S);d=e+1;assert deg(F)<=d
                T=layer(F,d)
                assert ideal_contains(T,n,d,[Q,L]);checks+=1
                if not ideal_contains(T,n,d,[Q]):exceptions+=1
    # Genuine feedback circuit: g1=z(b+1), g2=(a+z)b, h1=g1+g2=ab+z,
    # h2=a*h1, f=c*h2. Rank two, degree three, not divisible by ab.
    a,b,z,c=1,2,4,8;h1=add(mul({z},{b,0}),mul({a,z},{b}));h2=mul({a},h1);F=mul({c},h2)
    assert h1=={a|b,z} and F=={a|b|c,a|z|c}
    assert not ideal_contains(F,4,3,[{a|b}]);assert ideal_contains(F,4,3,[{a|b},{z}]);assert exceptions
    print('PASS exterior homology layers',hom,'one-loss ideal checks',checks,'linear exceptions',exceptions,'actual circuit fixture PASS')

def block_tests():
    rng=Random(202612023);checks=0
    for d,r in [(3,3),(4,4),(6,6),(10,6)]:
        n=d*r;H=[((1<<d)-1)<<(i*d) for i in range(r)]
        for j in range(min(d,r,6)):
            tests=mono(n,j) if n<=16 else [sum(1<<i for i in rng.sample(range(n),j)) for _ in range(400)]
            for m in tests:
                u=next(b for b in H if not b&m);w=u|m
                assert [b for b in H if b&w==b]==[u]
                assert w^u==m;checks+=1
    K=[]
    for s in range(1,13):
        k=0
        def ok(k):return 4**s*sum(comb(k,j) for j in range(min(k,s)+1))>=2**k
        while ok(k+1):k+=1
        assert ok(k) and not ok(k+1);K.append(k)
    assert K[:3]==[4,9,15]
    # Full Walsh replay of a small analogous three-block bent target.
    m=6;n=12;mask=(1<<m)-1;v=[]
    for p in range(1<<n):
        x,y=p&mask,p>>m;h=x&y;f=h.bit_count()%2 ^ int(y&3==3)^int(y&12==12)^int(y&48==48);v.append(1-2*f)
    for j in range(n):
        for p in range(1<<n):
            if not p>>j&1:
                q=p|(1<<j);a,b=v[p],v[q];v[p],v[q]=a+b,a-b
    assert all(abs(a)==1<<m for a in v)
    print('PASS block injectivity witness checks',checks,'thresholds',K,'Walsh coefficients',len(v))
if __name__=='__main__':
    assert __debug__;circuits();seed_tests();block_tests()
