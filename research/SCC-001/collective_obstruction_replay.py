"""Exact low-degree buffers, collective discharge, and marginal leakage."""
from random import Random
from math import comb
from itertools import combinations
from target_ideal_replay import Space, affine, coords, kernel
from horizon_safe_simulation_replay import span, draw, require
from fourier_fibre_replay import parity
from constraint_polar_rank_replay import coefficient_mask, polar_rank

def monomials(n):
    xs=coords(n);M=[(1<<(1<<n))-1]
    for I in range(1,1<<n):
        b=I&-I;M.append(M[I^b]&xs[b.bit_length()-1])
    return M

def rm(M,d):
    return Space(m for I,m in enumerate(M) if I.bit_count()<=d)

def syndrome(L,v):
    return sum(parity(l&v)<<i for i,l in enumerate(L))

def dual(n,V):
    return kernel(Space(1<<i for i in range(1<<n)),lambda v:syndrome(list(V),v))

def independent_sample(V,k,rng):
    S=Space()
    require(len(V)>=k,"sample dimension")
    while len(S)<k:S.add(draw(V,rng))
    return S

def saturate(W,L,dim,rng,allow_stall=False):
    W=Space(W);gates=0
    require(all(not syndrome(L,w) for w in W),"safe starting state")
    while len(W)<dim:
        g=None
        for _ in range(128):
            u,v=draw(W,rng),draw(W,rng);q=u&v
            if q not in W and not syndrome(L,q):g=q;break
        if g is None:
            # Exact search for small dimensions, seeded search for larger
            # spaces. A missing large-space witness is a test failure.
            small=len(W)<=15
            us=span(W) if small else [*W,*[draw(W,rng) for _ in range(1024)]]
            for u in us:
                K=kernel(W,lambda v:syndrome(L,u&v))
                for v in K:
                    q=u&v
                    if q not in W:g=q;break
                if g is not None:break
            if g is None:
                require(allow_stall and small,"expected safe growth")
                break
        require(u in W and v in W and g==u&v and not syndrome(L,g),"actual safe gate")
        W.add(g);gates+=1
    return W,gates

def first_visibility(rng):
    cases=restrictions=0
    for n in range(2,8):
        M=monomials(n);D=[coefficient_mask(n,tuple(i for i in range(n) if I>>i&1)) for I in range(1<<n)]
        for j in range(2,n+1):
            Is=[I for I in range(1<<n) if I.bit_count()==j]
            for _ in range(12):
                I=rng.choice(Is);eta=D[I]
                for J in range(1<<n):
                    if J.bit_count()>j and rng.getrandbits(1):eta^=D[J]
                require(all(not parity(eta&v) for v in rm(M,j-1)) and parity(eta&M[I]),"first visibility")
                P=Space(M[S] for S in range(1,1<<n) if S!=I and S&~I==0)
                require(len(P)==(1<<j)-2 and polar_rank(list(P),eta)==len(P),"exact proper subset rank")
                cases+=1
                for k in (1,3,5):
                    L=[rng.getrandbits(1<<n) for _ in range(k)]
                    Q=kernel(P,lambda v:syndrome(L,v))
                    require(polar_rank(list(Q),eta)>=len(P)-2*k,"rank restriction")
                    restrictions+=1
    print("first-visible rank fixtures",cases,"restricted rank checks",restrictions,flush=True)

def all_subspaces(d):
    levels=[{frozenset([0])}]
    for j in range(d):
        nextlevel=set()
        for S in levels[-1]:
            for x in range(1<<d):
                if x not in S:nextlevel.add(S|frozenset(v^x for v in S))
        levels.append(nextlevel)
    return levels

def buffers(rng):
    cases=gates=0
    n=4;M=monomials(n);V=rm(M,2);D=list(dual(n,V))
    require(len(D)==5,"quadratic dual dim")
    for k,Ss in enumerate(all_subspaces(len(D))):
        if k>4:break
        for S in Ss:
            L=[]
            for a in Space(S):
                x=0
                for i,b in enumerate(D):
                    if a>>i&1:x^=b
                L.append(x)
            W,g=saturate(V,L,(1<<n)-k,rng)
            require(len(W)==(1<<n)-k,"complete buffered kernel")
            cases+=1;gates+=g
    for n,d,k in ((5,2,3),(5,2,4),(5,3,6),(6,3,8),(6,3,9)):
        M=monomials(n);V=rm(M,d);D=dual(n,V)
        require((1<<(d+1))-2>k and (1<<(d+2))-2>3*k,"degree cutoff")
        for _ in range(5):
            L=list(independent_sample(D,k,rng))
            W,g=saturate(V,L,(1<<n)-k,rng)
            require(len(W)==(1<<n)-k,"buffer saturation")
            cases+=1;gates+=g
    print("buffered kernels",cases,"actual safe growth gates",gates,flush=True)

def prelude_and_marginals(rng):
    systems=hits=compatible=gates=0
    for n in (3,4,5):
        M=monomials(n);A=affine(n);V=Space(A);xs=coords(n);pg=0
        for I in range(1,1<<n):
            if I.bit_count()!=2:continue
            a,b=[xs[i] for i in range(n) if I>>i&1]
            require(a in V and b in V and a&b==M[I] and M[I] not in V,"actual prelude")
            V.add(a&b);pg+=1
        require(pg==comb(n,2) and V.equal(rm(M,2)),"quadratic prelude")
        D=dual(n,A)
        for _ in range(24):
            k=3 if n==3 else rng.choice((3,4));L=list(independent_sample(D,k,rng))
            H=kernel(Space(1<<i for i in range(1<<n)),lambda v:syndrome(L,v))
            f=draw(H,rng)
            S=Space(syndrome(L,v) for v in V)
            # H_S is the preimage of the prelude's exact syndrome span.
            L2=list(kernel(Space(L),lambda l:syndrome(list(V),l)))
            require(len(L2)==k-len(S),"remaining constraint rank")
            W,g=saturate(V,L2,(1<<n)-len(L2),rng)
            require(f in W and Space(syndrome(L,v) for v in W).equal(S),"marginal compatibility")
            compatible+=1;gates+=g
            if n<=4:
                Z,_=saturate(A,L,(1<<n)-k,rng,allow_stall=True)
                if f not in Z:
                    # One stalled branch is not enough to prove global
                    # unreachability: compute the maximal safe closure.
                    # The absence of any enlarging product at Z implies
                    # all paths from A stay in Z.
                    require(not all(not syndrome(L,v) for v in V),"obstruction hit")
                    hits+=1
            systems+=1
    print("constraint systems",systems,"marginal completions",compatible,"safe completion gates",gates,"actual target obstructions hit",hits,flush=True)

def sharp_scale():
    cases=0
    for d in range(1,4):
        n=2*d+1;M=monomials(n);V=rm(M,d);H=Space([*V,M[-1]])
        P=Space(u&v for u in V for v in V)
        require(P.equal(rm(M,2*d)),"product span")
        require(kernel(P,H.reduce).equal(V),"all safe products already available")
        require((1<<n)-len(H)==(1<<(2*d))-1 and M[-1] not in V,"log scale obstruction")
        cases+=1
    print("logarithmic-scale deadlocks",cases,flush=True)

if __name__=="__main__":
    rng=Random(291126)
    first_visibility(rng);buffers(rng);prelude_and_marginals(rng);sharp_scale();print("PASS")
