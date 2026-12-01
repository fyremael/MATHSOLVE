"""Exact horizon kernel bounds, finite compression, and sparse support attacks."""
from random import Random
from itertools import product
from fractions import Fraction
from target_ideal_replay import Space, affine, coords, kernel
from collective_obstruction_replay import monomials, syndrome
from horizon_safe_simulation_replay import span, draw, require
from constraint_polar_rank_replay import coefficient_mask
from fourier_fibre_replay import parity
from joint_compatibility_defect_replay import state_graph
from ideal_measurement_transfer_replay import cost_table

def nonlinear_masks(n):
    return [coefficient_mask(n,tuple(i for i in range(n) if j>>i&1))
            for j in range(1<<n) if j.bit_count()>=2]

def rows(columns,m):
    return [sum(1<<j for j,c in enumerate(columns) if c>>i&1) for i in range(m)]

def truth_rows(R,C):
    result=[]
    for r in R:
        mask=0
        for j,c in enumerate(C):
            if r>>j&1:mask^=c
        result.append(mask)
    return result

def rank(R,V):
    return len(Space(syndrome(R,v) for v in V))

def exact_small():
    initial,G=state_graph();C=nonlinear_masks(3)
    W={V:Space(syndrome(C,v) for v in Space(V)) for V in G}
    allgood=[];tested=0;valid=0
    # All 3-by-4 binary compression matrices, not only sampled maps.
    for R in product(range(16),repeat=3):
        good=True
        for V,Z in W.items():
            l=len(Z);require(l==len(V).bit_length()-1-4,"actual quotient dimension")
            if rank(R,Z)<(l+1)//2:good=False;break
        tested+=1
        if good:
            valid+=1
            if len(Space(R))<4 and len(allgood)<12:allgood.append(R)
    require(valid>0 and valid<tested and len(allgood)==12,"nontrivial good and bad compressors")
    targets=[v for v in span(Space(m for j,m in enumerate(monomials(3)) if j.bit_count()>=2)) if v]
    cases=states=0
    for R in allgood:
        L=truth_rows(R,C)
        require(all(not syndrome(L,v) for v in initial),"affine annihilation")
        for f in targets:
            # Target quotient: retain the row combinations annihilating f.
            A=list(kernel(Space(L),lambda v:parity(v&f)))
            D=cost_table(G,A,f)
            s=min(len(V).bit_length()-1-4 for V in G if f in V)
            lo=max(0,(s+1)//2-1)
            if not syndrome(L,f):lo=(s+1)//2
            require(lo<=D[initial]<=min(s-1,len(A)),"target-relative minimum actual leakage")
            for V,Z in W.items():
                require(rank(A,Space(V))>=max(0,(len(Z)+1)//2-1),"target quotient rank")
                states+=1
            cases+=1
    # Exact probability of annihilating a fixed independent subspace.
    subchecks=0
    for h in (1,2,3,4):
        kills=0
        for R in product(range(16),repeat=3):
            kills+=all(not (r&((1<<h)-1)) for r in R)
        require(kills==1<<(3*(4-h)),"fixed subspace annihilation probability")
        subchecks+=1
    print("exhaustive matrices",tested,"valid half-loss condensers",valid,
          "target-relative exact minima",cases,"target-state rank checks",states,
          "fixed-subspace probability checks",subchecks,flush=True)

def mod(a,p):
    while a.bit_length()>=p.bit_length():a^=p<<(a.bit_length()-p.bit_length())
    return a

def gcd(a,b):
    while b:a,b=b,mod(a,b)
    return a

def mul(a,b,p):
    z=0
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
        if a.bit_length()==p.bit_length():a^=p
    return z

def irreducible(p,M):
    x=2;v=x
    for i in range(1,M+1):
        v=mul(v,v,p)
        if i<=M//2 and gcd(v^x,p)!=1:return False
    return v==x

def field_fixture(rng):
    n,t=8,3;eps=Fraction(1,2)
    m=t+int((2*n+t+3)/eps);Ct=t*(2*n+t+1)
    M=Ct+t+n+t.bit_length()+3
    require(m<(1<<n)-n-1 and M<(1<<n)-n-1,"proper compression")
    while True:
        p=(1<<M)|rng.getrandbits(M)|1
        if irreducible(p,M):break
    require(irreducible(p,M),"verified irreducible field modulus")
    a=rng.randrange(2,1<<M)
    powers=[1]
    for j in range(1,1<<n):powers.append(mul(powers[-1],a,p))
    C=nonlinear_masks(n);J=[powers[j] for j in range(1<<n) if j.bit_count()>=2]
    R=[rng.getrandbits(M) for _ in range(m)]
    L=truth_rows(rows([syndrome(R,j) for j in J],m),C)
    def fp(v):
        z=0
        for c,j in zip(C,J):
            if parity(c&v):z^=j
        return z
    checks=0;histories=160
    for _ in range(histories):
        V=Space(affine(n));l=0
        while l<t:
            u,v=draw(V,rng),draw(V,rng);g=u&v
            if g in V:continue
            V.add(g);l+=1
            require(len(Space(fp(w) for w in V))==l,"fingerprint injectivity on actual state")
            require(all(syndrome(L,w)==syndrome(R,fp(w)) for w in V),"two-stage composition")
            require(rank(L,V)>=(l+1)//2,"sampled reachable kernel bound")
            checks+=1
    print("proper two-stage fixture",n,t,"field degree",M,"measurement rows",m,
          "rank",len(Space(L)),"actual histories",histories,"prefix checks",checks,flush=True)

def sparse_witness(rng):
    cases=gates=hidden=0
    for n in range(3,9):
        X=coords(n);one=(1<<(1<<n))-1
        for t in range(2,n):
            for eps in (Fraction(1,3),Fraction(1,2),Fraction(2,3)):
                loss=int(eps*t);r=t-loss+1
                for _ in range(3):
                    missing=rng.randrange(1<<r)
                    P=[j|(rng.randrange(1<<(n-r))<<r) for j in range(1<<r) if j!=missing]
                    # Use the ENTIRE dual of the affine restrictions on P,
                    # not just a selected sparse mask.
                    A0=affine(n)
                    L=list(kernel(Space(1<<x for x in P),lambda v:syndrome(list(A0),v)))
                    require(all(not syndrome(L,v) for v in A0),"sparse affine annihilation")
                    V=Space(A0);e=one
                    for j in range(r):
                        lit=X[j] if missing>>j&1 else one^X[j]
                        require(e in V and lit in V,"actual chain operands")
                        g=e&lit
                        if j:
                            require(g not in V,"nonredundant chain");V.add(g);gates+=1
                        e=g
                    require(not syndrome(L,e),"missing flat")
                    for j in range(r,r+t-r+1):
                        g=e&X[j]
                        require(e in V and X[j] in V and g not in V,"nonredundant extension")
                        require(not syndrome(L,g),"invisible extension")
                        V.add(g);gates+=1
                    require(len(V)-len(A0)==t,"exact horizon")
                    h=t-rank(L,V)
                    require(h>=loss+1,"sparse measurement violates kernel bound")
                    cases+=1;hidden+=h
    print("sparse support witnesses",cases,"actual nonredundant gates",gates,
          "hidden directions",hidden,flush=True)

if __name__=="__main__":
    rng=Random(120126)
    exact_small();field_fixture(rng);sparse_witness(rng);print("PASS")
