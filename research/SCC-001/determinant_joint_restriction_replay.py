"""Exact regression: joint affine elimination can fail despite refactorization savings."""
from itertools import combinations
from math import prod
from random import Random
from determinant_rank_one_cancellation_replay import (
    rank, basis, span, lin, parity, flip, symbasis, qvalue, polar_rows,
    restricted, sample_space, outer
)

def wedge(a,b,n):
    # Full polar matrix packed into one integer. Its zero test is exactly
    # absence of the Boolean quadratic symbol; diagonal cancels.
    result=0
    for i in range(n):
        row=(b if a>>i&1 else 0)^(a if b>>i&1 else 0)
        result |= row << (n*i)
    return result

def gauss(n,s):
    return prod((1<<(n-i))-1 for i in range(s))//prod((1<<(s-i))-1 for i in range(s))

def isotropic(n,s):
    return prod((1<<(n-i))-(1<<i) for i in range(s))//prod((1<<s)-(1<<i) for i in range(s))

def symp(x,y,n):
    return parity(sum(((x>>(i^1))&1)<<i for i in range(n))&y)

def finite_isotropic_counts():
    for n in (2,4,6):
        # Enumerate all isotropic lines and planes via canonical set of points;
        # for n=6 also enumerate Lagrangian spaces from extensions.
        sets={frozenset([0])}
        for s in range(1,n//2+1):
            nxt=set()
            for U in sets:
                for v in range(1,1<<n):
                    if v not in U and all(symp(u,v,n)==0 for u in U):
                        nxt.add(U|frozenset(u^v for u in U))
            assert len(nxt)==isotropic(n,s)
            sets=nxt
            print(f"PASS isotropic enumeration n={n} s={s} count={len(sets)}")

def bound_arithmetic():
    count=0
    for m in range(8,129,2):
        n=m*m; h=n//2
        # Exact inequalities used in the uniform proof:
        # 96*m*n*2^(-5*n/16) < 1 (avoid fractional exponents).
        assert (96*m*n)**16 < (1<<(5*n))
        assert (2*h)**32 <= (1<<(17*n))
        for k in range(1,m//8+1):
            d=n-(m-k)**2
            assert 64*d<=15*n
            assert 32*2*k*(m-k)<=7*n
            # The ratio bound for each s follows from the product formula;
            # check exact rational values at moderate dimensions.
            if m<=16:
                for s in range(1,d+1):
                    assert 2*isotropic(2*s,s)*(1<<((n-2*s)*s))<=3*isotropic(n,s)
                    assert gauss(d,s)<=4*(1<<(s*(d-s)))
                    count+=1
    print(f"PASS union-bound arithmetic orders=61 ratios={count}")

def check_cuts():
    rng=Random(2026120803)
    total_cuts=total_values=total_gates=0
    for m,cases in ((8,160),(10,80),(12,50),(16,24),(20,12)):
        n=m*m; h=n//2
        pairs=symbasis(m,rng)
        assert len(pairs)==h and rank([v for p in pairs for v in p])==n
        assert polar_rows(pairs,n)==[flip(1<<i,m) for i in range(n)]
        linfix=0
        for a,b in pairs: linfix^=a&b
        for _ in range(50):
            x=rng.getrandbits(n)
            y=parity(linfix&x)^parity(sum((parity(a&x)&parity(b&x))<<i for i,(a,b) in enumerate(pairs)))
            assert y==qvalue(x,m)
            u,v,w=[rng.getrandbits(m) for _ in range(3)]
            for ds in ((outer(u,v,m),outer(u,w,m)),(outer(v,u,m),outer(w,u,m))):
                a,b=ds
                assert qvalue(x,m)^qvalue(x^a,m)^qvalue(x^b,m)^qvalue(x^a^b,m)==0
            total_values+=1
        minimum_saving=n
        for _ in range(cases):
            k=rng.randrange(1,m//8+1); dim=m-k; ell=dim*dim
            U,V=sample_space(m,dim,rng),sample_space(m,dim,rng)
            pp=[(restricted(a,U,V,m),restricted(b,U,V,m)) for a,b in pairs]
            symbols=[wedge(a,b,ell) for a,b in pp]
            assert rank(symbols)==h, (m,k,"joint dependency")
            # Even though all original products survive, the output polar
            # admits a new symplectic factorization using rank/2 products.
            out=polar_rows(pp,ell)
            r=rank(out)
            assert r%2==0 and r<=ell and h-r//2>0
            # Independent restriction of target's tensor polar:
            lrows=polar_rows([(restricted(1<<(i*m+j),U,V,m),
                               restricted(flip(1<<(i*m+j),m),U,V,m))
                               for i in range(m) for j in range(m)
                               if i*m+j < (i^1)*m+(j^1)],ell)
            assert lrows==out
            minimum_saving=min(minimum_saving,h-r//2)
            total_cuts+=1;total_gates+=h
        print(f"PASS order={m} cuts={cases} all_joint_symbols_independent={h} min_refactor_saving={minimum_saving}")
    print(f"PASS total cuts={total_cuts} restricted_symbols={total_gates} target_values={total_values}")

if __name__=="__main__":
    assert __debug__
    finite_isotropic_counts()
    bound_arithmetic()
    check_cuts()
