"""Exact finite regression: direct-sum packing, localization and tight kernel compatibility."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def parity(x):return x.bit_count()&1
def basis(xs):
    B={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in B:x^=B[j]
            else:B[j]=x;break
    return B

def rank(xs):return len(basis(xs))
def realrank(rows):
    B={}
    for row in rows:
        R=list(map(Fraction,row))
        for j,b in sorted(B.items()):
            if R[j]:
                a=R[j];R=[x-a*y for x,y in zip(R,b)]
        j=next((i for i,x in enumerate(R) if x),None)
        if j is not None:B[j]=[x/R[j] for x in R]
    return len(B)

def centered(rows,N):return [r^rows[0]^(((1<<N)-1) if (r^rows[0])&1 else 0) for r in rows]
def gram_counts(rows,N):return Counter(sum(N!=2*(x^y).bit_count() for y in rows) for x in rows)
def tr(xs):return sum(1<<i for i,x in enumerate(xs) if x)
def dot_table(A,B):return [tr(parity(a&b) for b in B) for a in A]
def real(rows,N):return realrank([[1-2*(r>>j&1) for j in range(N)] for r in rows])

def sets():
    A=[i|(g<<2)|(d<<3)|((i^j)<<4) for d,g,ii,jj in [(0,0,range(3),range(3)),(1,0,range(2),range(3)),(1,1,[0],[0])] for i in ii for j in jj]
    B=[(x&3)|(x&12)|((x&3)<<4 if x&4 else 0) for x in range(16)]
    # K2 centered row and column features in dual order.
    def K(x):
        u,v,p,q=(x>>i&1 for i in range(4));return u|(v<<1)|(q<<2)|(((u&v)^p)<<3)|((u&q)<<4)|((v&q)<<5)
    def dual(x):return sum(((x>>j)&1)<<i for i,j in enumerate((5,4,3,2,1,0)))
    A0=[K(x) for x in range(16)];B0=[dual(x) for x in A0]
    assert all(rank(T)==6 and len(set(T))==16 and T[0]==0 for T in (A,B,A0,B0))
    return A,B,A0,B0

def local_triples(S):
    vals=[tr(parity(x&a) for x in S) for a in range(64)];inv={v:a for a,v in enumerate(vals)};out=[]
    for q in range(1,64):
        pairs=[(u,inv[vals[q]&vals[u]]) for u in range(1,64) if vals[q]&vals[u] in inv]
        for u,uq in pairs:
            if rank((q,u,uq))<3:continue
            for v,vq in pairs:
                if rank((u,v,q,uq,vq))==5:out.append((u,v,q,uq,vq))
    return out

def compatible(A,B):
    # Row order u,v,q,uq,vq; column order VQ,UQ,Q,V,U.
    # Missing row r and column R can be completed iff this 5x5 pairing holds.
    AA=local_triples(A);BB=local_triples(B);n=0
    for u,v,q,uq,vq in AA:
        a=(u,v,q,uq,vq)
        for U,V,Q,UQ,VQ in BB:
            b=(VQ,UQ,Q,V,U)
            if all(parity(x&y)==int(i==j and i!=2) for i,x in enumerate(a) for j,y in enumerate(b)):n+=1
    return len(AA),len(BB),n

def base_and_compatibility():
    A,B,A0,B0=sets();T=dot_table(A,B);T0=dot_table(A0,B0)
    assert rank(centered(T,16))==rank(centered(T0,16))==6
    assert real(T,16)==real(T0,16)==10
    assert gram_counts(T,16)==Counter({5:12,4:4}) and gram_counts(T0,16)==Counter({7:16})
    a,b,n=compatible(A,B);assert a==0 and n==0
    vals=[tr(parity(x&z) for x in A) for z in range(64)];inv={v:z for z,v in enumerate(vals)};profile=Counter()
    for q in range(1,64):
        U=[u for u in range(64) if vals[u]&vals[q] in inv]
        image=[inv[vals[u]&vals[q]] for u in U];ker=[u for u in U if not vals[u]&vals[q]]
        a1,b1=rank(ker),rank(image);assert a1+b1==rank(U) and (a1<2 or b1<3);profile[a1,b1]+=1
    print('PASS exact obstructed row-bank selector profiles',sorted(profile.items()))
    a0,b0,n0=compatible(A0,B0);assert n0>0
    print('PASS base exact ranks and Gram counts, obstructed triples',a,b,'compatible',n,'canonical triples',a0,b0,'compatible',n0)


def packing():
    # Odd centered-rank full-sign-rank target; exhaustive small point checks.
    checks=cases=0
    for k in range(1,4):
        N=1<<(2*k);A=[x|(((x&3)==3)<<(2*k)) for x in range(N)];T=dot_table(A,A)
        assert rank(centered(T,N))==2*k+1 and real(T,N)==N
        for b in range(1,5):
            rng=Random(202612073+k*10+b);w=2*k*b+b
            for _ in range(200):
                X=[rng.randrange(N) for _ in range(b)];Y=[rng.randrange(N) for _ in range(b)]
                a=sum(A[x]<<((2*k+1)*i) for i,x in enumerate(X));c=sum(A[y]<<((2*k+1)*i) for i,y in enumerate(Y));f=0
                for i in range(0,w-1,2):
                    u,v=(a>>i&1),(a>>(i+1)&1);p,q=(c>>i&1),(c>>(i+1)&1);f^=((u^q)&(v^p))^(u&v)^(p&q)
                if w%2:f^=(a>>(w-1)&1)&(c>>(w-1)&1)
                assert f==parity(a&c)==parity(sum(((T[x]>>y)&1)<<i for i,(x,y) in enumerate(zip(X,Y))))
                checks+=1
            cases+=1
    print('PASS odd-rank full-real-rank bases',3,'joint packing cases',cases,'point checks',checks)


def localization():
    # Affine feature banks on small Cartesian products; test all
    # pairs modulo constants by explicit function multiplication, not symbols.
    rng=Random(202612074);cases=products=nontriv=0
    for dims in ((1,1),(2,2),(2,1,2),(3,3),(2,2,2)):
      for full in (False,True):
        D=sum(dims);points=list(product(*([0]+[1<<i for i in range(d)] if full else range(1<<d) for d in dims)))
        masks=[];pos=0
        for d in dims:masks.append(((1<<d)-1)<<pos);pos+=d
        Z=[sum(x<<(sum(dims[:i])) for i,x in enumerate(xs)) for xs in points]
        vals=[tr(parity(a&z) for z in Z) for a in range(1<<D)];V=set(vals);unit=(1<<len(Z))-1
        for a in range(1<<D):
            for b in range(1<<D):
                for c,d in ((0,0),(1,0),(0,1),(1,1)):
                    p=(vals[a]^(c*unit))&(vals[b]^(d*unit));p^=(p&1)*unit
                    expected=all(not (((a&m1)!=0 and (b&m2)!=0) or ((b&m1)!=0 and (a&m2)!=0)) or all(((a>>i&1)*(b>>j&1))==((b>>i&1)*(a>>j&1)) for i in range(D) if m1>>i&1 for j in range(D) if m2>>j&1) for i0,m1 in enumerate(masks) for m2 in masks[i0+1:])
                    assert p not in V or expected
                    if full:assert (p in V)==expected
                    products+=1
                    if p in V and rank((a,b))==2:
                        assert sum(bool((a|b)&m) for m in masks)==1;nontriv+=1
        cases+=1
    # Arbitrary non-coordinate local banks from the actual 16-point tables.
    A,B,A0,B0=sets();checks=0
    for bank in (A,B,A0,B0):
        Z=[a|(b<<6) for a in bank for b in bank];vals=[tr(parity(a&z) for z in Z) for a in range(1<<12)];V=set(vals);unit=(1<<len(Z))-1
        for _ in range(3000):
            a,b=rng.randrange(1<<12),rng.randrange(1<<12);c,d=rng.randrange(2),rng.randrange(2)
            p=(vals[a]^(c*unit))&(vals[b]^(d*unit));p^=(p&1)*unit
            if p in V and rank((a,b))==2:assert not ((a|b)&63) or not ((a|b)>>6)
            checks+=1
    assert nontriv
    print('PASS local algebra fixtures',cases,'exhaustive product tests',products,'independent localized pairs',nontriv,'actual-bank products',checks)


def tensors():
    A,B,A0,B0=sets();T=[dot_table(A0,B0),dot_table(A,B)];checks=0
    for a,b in ((0,0),(0,1),(1,0),(1,1)):
        rows=[sum((((T[a][x&15]>>(y&15))&1)^((T[b][x>>4]>>(y>>4))&1))<<y for y in range(256)) for x in range(256)]
        assert rank(centered(rows,256))==12 and len(set(centered(rows,256)))==256
        expected=Counter()
        for i,ni in gram_counts(T[a],16).items():
            for j,nj in gram_counts(T[b],16).items():expected[i*j]+=ni*nj
        assert gram_counts(rows,256)==expected
        assert len(expected)==1 if a==b==0 else len(expected)>1
        checks+=1
    print('PASS two-block tensor incidence fixtures',checks)

if __name__=='__main__':
    assert __debug__;base_and_compatibility();packing();localization();tensors()
