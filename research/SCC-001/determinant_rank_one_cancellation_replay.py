"""Exact finite regression for SCC M3 rank-one affinity and Schur gate elimination."""
from itertools import combinations
from math import comb
from random import Random

def parity(x):
    return x.bit_count() & 1

def basis(rows):
    piv = {}
    for x in rows:
        while x:
            k = x.bit_length()-1
            if k in piv:
                x ^= piv[k]
            else:
                piv[k] = x
                break
    return list(piv.values())

def rank(rows):
    return len(basis(rows))

def span(rows):
    a = [0]
    for x in rows:
        a += [z ^ x for z in a]
    return a

def lin(x, rows):
    y = 0
    while x:
        k = (x & -x).bit_length()-1
        y ^= rows[k]
        x &= x-1
    return y

def rows(M,m):
    return [(M >> (i*m)) & ((1<<m)-1) for i in range(m)]

def transpose(M,m):
    return sum(((M>>(i*m+j))&1)<<(j*m+i) for i in range(m) for j in range(m))

def mrank(M,m):
    return rank(rows(M,m))

def outer(u,v,m):
    return sum(v<<(i*m) for i in range(m) if (u>>i)&1)

def det(M,m):
    return int(mrank(M,m)==m)

def null_combination(rs):
    """Basis of combinations of listed rows summing to zero."""
    piv, out = {}, []
    for i,r in enumerate(rs):
        c=1<<i
        while r:
            k=r.bit_length()-1
            if k in piv:
                s,d=piv[k]; r^=s; c^=d
            else:
                piv[k]=(r,c)
                break
        if not r:
            out.append(c)
    return out

def minor(M,m,I,J):
    q=len(I)
    return det(sum(((M>>(i*m+j))&1)<<(a*q+b)
                   for a,i in enumerate(I) for b,j in enumerate(J)),q)

def classification():
    for m in (1,2,3):
        n=m*m; size=1<<n; constraints=[]
        for tr in (False,True):
            for u in range(1,1<<m):
                for a,b in combinations(range(m),2):
                    h,k=outer(u,1<<a,m),outer(u,1<<b,m)
                    if tr:
                        h,k=transpose(h,m),transpose(k,m)
                    for x in range(size):
                        constraints.append((1<<x)^(1<<(x^h))^(1<<(x^k))^(1<<(x^h^k)))
        minors=[]
        for k in range(m+1):
            for I in combinations(range(m),k):
                for J in combinations(range(m),k):
                    minors.append(sum(minor(x,m,I,J)<<x for x in range(size)))
        d=comb(2*m,m)
        assert len(minors)==rank(minors)==d
        assert rank(constraints)==size-d
        assert all(parity(c&f)==0 for c in constraints for f in minors)
        print(f"PASS rank-one affinity m={m} equations={len(constraints)} exact kernel={d}",flush=True)

def flip(M,m):
    return sum(((M>>((i^1)*m+(j^1)))&1)<<(i*m+j)
               for i in range(m) for j in range(m))

def symbasis(m,rng):
    n=m*m; W=[1<<i for i in range(n)]; pairs=[]
    def omega(x,y):
        return parity(flip(x,m)&y)
    while W:
        a=lin(rng.randrange(1,1<<len(W)),W)
        while True:
            b=lin(rng.randrange(1,1<<len(W)),W)
            if omega(a,b):
                break
        pairs.append((a,b))
        # orthogonal projection onto complement of pair
        fa,fb=flip(a,m),flip(b,m)
        W=basis(x^(a if parity(x&fb) else 0)^(b if parity(x&fa) else 0) for x in W)
    return pairs

def qvalue(M,m):
    s=0
    for i in range(0,m,2):
        for j in range(0,m,2):
            a,b,c,d=[(M>>(k*m+l))&1 for k,l in ((i,j),(i,j+1),(i+1,j),(i+1,j+1))]
            s^=(a&d)^(b&c)
    return s

def polar_rows(pairs,n):
    out=[0]*n
    for a,b in pairs:
        for i in range(n):
            if a>>i&1: out[i]^=b
            if b>>i&1: out[i]^=a
    return out

def restricted(M,U,V,m):
    rs=rows(M,m)
    return sum(parity(lin(u,rs)&v)<<(i*len(V)+j)
               for i,u in enumerate(U) for j,v in enumerate(V))

def sample_space(m,d,rng):
    B=[]
    while len(B)<d:
        B=basis(B+[rng.randrange(1,1<<m)])
    return B

def opt_controls():
    rng=Random(2026120801)
    restrictions=0; values=0
    for m in (8,10,12,16,20):
        n=m*m;r=m//4;a=2*r
        for attempts in range(1,51):
            pairs=symbasis(m,rng)
            slopes=[M for L,R in pairs for M in (L,R,L^R)]
            if min(map(lambda x:mrank(x,m),slopes))>a:
                break
        else:
            raise AssertionError("seeded basis search exhausted")
        assert len(pairs)==n//2 and rank([x for p in pairs for x in p])==n
        assert polar_rows(pairs,n)==[flip(1<<i,m) for i in range(n)]
        linear=0
        for L,R in pairs: linear^=L&R
        for _ in range(100):
            x=rng.getrandbits(n)
            y=parity(x&linear)
            for L,R in pairs:y^=parity(L&x)&parity(R&x)
            assert y==qvalue(x,m)
            # Independent rank-one affinity evaluation with arbitrary directions
            u,v,w=[rng.getrandbits(m) for _ in range(3)]
            assert qvalue(x,m)^qvalue(x^outer(u,v,m),m)^qvalue(x^outer(u,w,m),m)^qvalue(x^outer(u,v^w,m),m)==0
            assert qvalue(x,m)^qvalue(x^outer(v,u,m),m)^qvalue(x^outer(w,u,m),m)^qvalue(x^outer(v^w,u,m),m)==0
            values+=1
        bad=[]
        for trans in (False,True):
            union=set()
            for M in slopes:
                if trans: M=transpose(M,m)
                ker=null_combination(rows(M,m))
                assert len(ker)==m-mrank(M,m)
                union.update(span(ker))
            assert 0 in union and len(union)-1 <= len(slopes)*((1<<(m-a-1))-1)
            bad.append(len(union)-1)
            # Exact all-slope nonaffinity check at a surviving fibre when it exists
            u=next((i for i in range(1,1<<m) if i not in union),None)
            if u is not None:
                pp=[(lin(u,rows(transpose(L,m) if trans else L,m)),
                     lin(u,rows(transpose(R,m) if trans else R,m))) for L,R in pairs]
                assert all(L and R and L!=R for L,R in pp)
                assert polar_rows(pp,m)==[0]*m
        for _ in range(16):
            k=rng.randrange(r+1);d=m-k
            U,V=sample_space(m,d,rng),sample_space(m,d,rng)
            pp=[(restricted(L,U,V,m),restricted(R,U,V,m)) for L,R in pairs]
            assert all(L and R and L!=R for L,R in pp)
            J=sum(1<<(i*m+(i^1)) for i in range(m))
            JU,JV=restricted(J,U,U,m),restricted(J,V,V,m)
            r1,r2=mrank(JU,d),mrank(JV,d)
            rr=rank(polar_rows(pp,d*d))
            assert rr==r1*r2 and (m-2*k)**2<=rr<=(m-k)**2
            restrictions+=len(pp)
        print(f"PASS optimal m={m} ANDs={n//2} minimum_slope_rank={min(mrank(x,m) for x in slopes)} attempts={attempts} bad_rank_one_u={bad}/{(1<<m)-1}",flush=True)
    print(f"PASS {restrictions} actual restricted gate-plane checks; {values} target and rank-one affinity tests",flush=True)

class Circuit:
    def __init__(self,n):
        self.n=n; self.gates=[];self.out=0
    def AND(self,u,v):
        self.gates.append((u,v))
        return 1<<(self.n+len(self.gates))
    def value(self,x):
        state=1|(x<<1)
        for i,(u,v) in enumerate(self.gates):
            if parity(u&state) and parity(v&state):
                state|=1<<(self.n+1+i)
        return parity(self.out&state)

def gaussian(m):
    c=Circuit(m*m)
    A=[[1<<(1+i*m+j) for j in range(m)] for i in range(m)]
    for k in range(m):
        for i in range(k+1,m):
            flag=c.AND(1^A[k][k],A[i][k])
            for j in range(k,m):
                z=c.AND(flag,A[k][j]^A[i][j])
                A[k][j]^=z;A[i][j]^=z
        for i in range(k+1,m):
            for j in range(k+1,m):
                A[i][j]^=c.AND(A[i][k],A[k][j])
            A[i][k]=0
    d=A[0][0]
    for i in range(1,m):
        d=c.AND(d,A[i][i])
    c.out=d
    return c

def masked(c,m,rng):
    n=m*m;cut=2*(m//4);D=Circuit(n);mapping=[]
    raw=(1<<n)-1; low=(1<<(n+1))-1
    def remap(a):
        return (a&low)^lin(a>>(n+1),mapping)
    for u,v in c.gates:
        alpha,beta=(u>>1)&raw,(v>>1)&raw
        for attempt in range(100):
            A,B=rng.getrandbits(n),rng.getrandbits(n)
            if all(mrank(x,m)>cut for x in (A,A^alpha,B,B^beta,A^B,A^B^alpha,A^B^beta,A^B^alpha^beta)):
                break
        else:
            raise AssertionError("seeded mask search exhausted")
        u,v=remap(u),remap(v);A<<=1;B<<=1
        mapping.append(D.AND(u^A,v^B)^D.AND(u^A,B)^D.AND(A,v^B)^D.AND(A,B))
    D.out=remap(c.out)
    assert len(D.gates)==4*len(c.gates)
    assert all(mrank((z>>1)&raw,m)>cut for u,v in D.gates for z in (u,v,u^v))
    return D

def mask_controls():
    rng=Random(2026120802)
    for m in (8,10):
        c=gaussian(m);D=masked(c,m,rng)
        identity=sum(1<<(i*m+i) for i in range(m))
        tests=[0,identity,identity^1]+[outer(rng.getrandbits(m),rng.getrandbits(m),m) for _ in range(16)]
        tests+=[rng.getrandbits(m*m) for _ in range(96)]
        for x in tests:
            assert c.value(x)==D.value(x)==det(x,m)
        print(f"PASS actual determinant m={m}: original_gates={len(c.gates)} masked_gates={len(D.gates)} all {3*len(D.gates)} raw slopes above threshold; {len(tests)} independent determinant evaluations",flush=True)

if __name__=="__main__":
    assert __debug__
    classification();opt_controls();mask_controls()
