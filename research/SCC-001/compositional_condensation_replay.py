"""Finite exact checks of compositional and succinct-evaluation barriers."""
from itertools import combinations
from random import Random
from target_ideal_replay import Space, affine, coords
from collective_obstruction_replay import all_subspaces, monomials
from constraint_polar_rank_replay import coefficient_mask
from horizon_safe_simulation_replay import draw, require
from fourier_fibre_replay import parity
from horizon_kernel_condensation_replay import mul

def ideal_checks(rng):
    total=compatible=0
    for n in (2,3):
        N=1<<n
        M=monomials(n)
        if n==2:
            cases=[Space(s) for level in all_subspaces(N) for s in level]
        else:
            cases=[Space(1<<j for j in range(N) if mask>>j&1) for mask in range(1<<N)]
            cases += [Space(rng.getrandbits(N) for _ in range(rng.randrange(N+1))) for _ in range(128)]
        for K in cases:
            factors=all((u&v) in K for u in K for v in M)
            atoms=Space(1<<j for j in range(N) if 1<<j in K)
            require(factors==K.equal(atoms),"bilinear quotient iff coordinate ideal")
            if factors:
                S=[j for j in range(N) if 1<<j not in K]
                require(len(S)==N-len(K),"quotient rank equals point count")
                compatible+=1
            total+=1
    pair_checks=0
    for n in range(2,9):
        X=coords(n);one=(1<<(1<<n))-1;M=monomials(n)
        for _ in range(100):
            S,T=rng.randrange(1<<n),rng.randrange(1<<n)
            V=Space(affine(n));gates=0
            def extend(v,bits):
                nonlocal gates
                for i in range(n):
                    if bits>>i&1:
                        require(v in V and X[i] in V,"monomial pair operands")
                        g=v&X[i]
                        if v!=one:
                            V.add(g);gates+=1
                        v=g
                return v
            common=extend(one,S&T)
            u=extend(common,S&~T);v=extend(common,T&~S)
            require(u==M[S] and v==M[T] and u in V and v in V,"monomial pair construction")
            require(u&v==M[S|T] and gates+1<=n,"bounded pair multiplication")
            pair_checks+=1
    print("kernel factorization cases",total,"coordinate ideals",compatible,"monomial pair histories",pair_checks,flush=True)

def quadratic_checks():
    count=gates=extensions=0
    for k in range(2,6):
        r=k//2+1;n=k+r
        X=coords(n);M=monomials(n);pairs=list(combinations(range(k),2))
        masks={(i,j):coefficient_mask(n,(i,j)) for i,j in pairs}
        def coeff(q,i,j):return parity(q&masks[tuple(sorted((i,j)))])
        for bits in range(1,1<<len(pairs)):
            q=0
            for j,(a,b) in enumerate(pairs):
                if bits>>j&1:q^=M[(1<<a)|(1<<b)]
            V0=affine(n);V=Space(V0);h=q;steps=0
            while h not in V0:
                i,j=next((a,b) for a,b in pairs if coeff(h,a,b))
                u,v=X[i],X[j]
                for z in range(k):
                    if z not in (i,j):
                        if coeff(h,j,z):u^=X[z]
                        if coeff(h,i,z):v^=X[z]
                require(u in V and v in V,"quadratic decomposition operands")
                g=u&v;V.add(g);h^=g;steps+=1
                require(all(not coeff(h,a,b) for a,b in pairs if i in (a,b) or j in (a,b)),"polar pair eliminated")
            require(q in V and steps<=k//2,"quadratic gate upper bound")
            H=Space()
            for y in X[k:]:
                g=q&y;require(q in V and y in V,"extension operands")
                V.add(g);H.add(V0.reduce(g));extensions+=1
            require(len(H)==r and r>(steps+r)/2,"independent hidden products")
            K=Space([*V0,*H])
            observed=len(Space(K.reduce(v) for v in V))
            require(len(V)-len(V0)-observed>=r,"hidden intersection")
            require(2*observed<len(V)-len(V0),"half-loss violation")
            count+=1;gates+=steps
    print("quadratics",count,"decomposition gates",gates,"spectator products",extensions,flush=True)

def sat_checks(rng):
    cases=nonzero=zero=valid=0
    for n in range(1,5):
        for s in range(5):
            r=s+2;N=n+r+1;T=s+1+r
            X=coords(N);V0=affine(N);B=Space([((1<<(1<<N))-1),*X[:n]])
            for j in range(20):
                W=Space(B);V=Space(V0)
                for _ in range(s):
                    u,v=draw(W,rng),draw(W,rng);g=u&v
                    W.add(g);V.add(g)
                f=0 if j%5==0 else draw(W,rng)
                require(f in V,"actual circuit output")
                h=f&X[n];V.add(h)
                G=[h&z for z in X[n+1:]]
                for g in G:V.add(g)
                require(len(V)-len(V0)<=T,"SAT amplification horizon")
                R=[rng.getrandbits(1<<N) for _ in range(max(1,T))]
                def measure(v):
                    z=V0.reduce(v)
                    return sum(parity(row&z)<<i for i,row in enumerate(R))
                if not f:
                    require(not any(map(measure,G)),"no false positive even for bad seed")
                    zero+=1
                else:
                    require(len(Space(V0.reduce(g) for g in G))==r,"satisfiable fiber independence")
                    l=len(V)-len(V0);rho=len(Space(measure(v) for v in V))
                    if 2*rho>=l:
                        require(any(map(measure,G)),"half-loss measurement detects SAT")
                        valid+=1
                    K=Space([*V0,*G])
                    require(2*len(Space(K.reduce(v) for v in V))<l,"all-zero measurements violate half-loss")
                    nonzero+=1
                cases+=1
    print("SAT histories",cases,"nonzero",nonzero,"zero",zero,"locally half-loss nonzero tests",valid,flush=True)

def field_checks(rng):
    evaluations=reductions=0
    for n in range(1,7):
        fs=list(range(1<<(1<<n))) if n<=3 else [rng.getrandbits(1<<n) for _ in range(25)]
        for p,M in ((7,2),(11,3),(19,4)):
            for a in (0,1,2,3):
                N=n+2
                powers=[1]
                for _ in range(1,1<<N):powers.append(mul(powers[-1],a,p))
                weights=[]
                for x in range(1<<N):
                    w=1
                    for i in range(N):
                        b=powers[1<<i]
                        w=mul(w,b if x>>i&1 else 1^b,p)
                    weights.append(w)
                def direct(v,nonlinear):
                    c=[v>>i&1 for i in range(1<<N)]
                    for i in range(N):
                        for j in range(1<<N):
                            if j>>i&1:c[j]^=c[j^(1<<i)]
                    z=0
                    for i,bit in enumerate(c):
                        if bit and (not nonlinear or i.bit_count()>=2):z^=powers[i]
                    return z
                for f in fs:
                    v=f<<(3*(1<<n))
                    weighted=0
                    for i,w in enumerate(weights):
                        if v>>i&1:weighted^=w
                    require(weighted==direct(v,False)==direct(v,True),"weighted Mobius identity")
                    evaluations+=1
                    if a not in (0,1):
                        parts=[0]*M
                        for x in range(1<<n):
                            w=weights[x+(3<<n)]
                            require(w!=0,"nontrivial field weight")
                            j=(w&-w).bit_length()-1
                            if f>>x&1:parts[j]|=1<<(x+(3<<n))
                        z=0
                        for j,part in enumerate(parts):z^=direct(part,True)>>j&1
                        require(z==parity(f),"parity-SAT partition reduction")
                        reductions+=1
    print("field fingerprint identities",evaluations,"parity recovery cases",reductions,flush=True)

if __name__=="__main__":
    rng=Random(120126)
    ideal_checks(rng);quadratic_checks();sat_checks(rng);field_checks(rng);print("PASS")
