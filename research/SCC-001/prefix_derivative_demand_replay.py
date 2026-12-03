"""Exact truth-table regression for simultaneous derivative capacity at cuts."""
from math import comb
from random import Random
from itertools import combinations
from target_ideal_replay import Space, coords, kernel
from spectral_strata_replay import values
from common_feedback_rank_replay import feedback
from collective_obstruction_replay import monomials
from horizon_safe_simulation_replay import require
from fourier_fibre_replay import parity, walsh

def xor(mask,vs):
    z=0
    for i,v in enumerate(vs):
        if mask>>i&1:z^=v
    return z

def translator(r):
    X=coords(r)
    one=(1<<(1<<r))-1
    def shift(f,v):
        for i,x in enumerate(X):
            if v>>i&1:
                f=((f&(one^x))<<(1<<i))|((f&x)>>(1<<i))
        return f
    return shift

def rm(r,l):
    return Space(v for i,v in enumerate(monomials(r)) if i.bit_count()<=l)

def delta_span(S,dirs,shift):
    return Space(f^shift(f,v) for f in S for v in dirs)

def cut_checks():
    rng=Random(120226)
    histories=cuts=derivatives=ranks=nonzero=loss_checks=0
    for r in range(2,8):
        N=1<<r;one=(1<<N)-1;X=coords(r);shift=translator(r)
        RMs=[rm(r,l) for l in range(r+1)]
        for rep in range(20):
            t=rng.randrange(1,8)
            alpha=[rng.randrange(1<<(i+1)) for i in range(t)]
            beta=[rng.randrange(1<<(i+1)) for i in range(t)]
            if rep%4==0:alpha=[v&1 for v in alpha];beta=[v&1 for v in beta]
            D,U,piv,_=feedback(alpha,beta)
            raw=[rng.randrange(1<<r) for _ in range(2*t)]
            G=[]
            for i in range(t):
                u=xor(raw[2*i],X)^xor(alpha[i],[one,*G])
                v=xor(raw[2*i+1],X)^xor(beta[i],[one,*G])
                G.append(u&v)
            F=xor(rng.randrange(1<<(r+t+1)),[one,*X,*G])
            err=rng.getrandbits(N)&rng.getrandbits(N)
            for j in range(t+1):
                V=Space(raw[:2*j])
                K=kernel(Space(1<<i for i in range(r)),lambda v:sum(parity(v&w)<<i for i,w in enumerate(V)))
                dirs=values(list(K))
                require(len(K)==r-len(V)>=r-2*j,"prefix direction capacity")
                require(all(shift(g,v)==g for g in G[:j] for v in dirs),"prefix invariance")
                B=Space(v&((1<<j)-1) for v in D[2*j:])
                h=[xor(v,G[:j]) for v in B]
                b=len(B);lam=len(Space(v>>j for v in D));q=lam+2
                require(lam==len(U)-sum(p<j for p in piv),"suffix rank nullity")
                require(b<=min(j,2*(t-j),len(U)),"cross rank bounds")
                require(all(shift(g,v)==g for g in h for v in dirs),"cross feedback invariance")
                S=Space([F])
                for p in range(1,q+2):
                    S=delta_span(S,dirs,shift)
                    if p<=q:
                        l=q-p;L=RMs[min(l,r)]
                        rank=len(Space(L.reduce(f) for f in S))
                        cap=sum(comb(b,a)*sum(comb(r,i) for i in range(min(r,l-a)+1))
                                for a in range(1,min(b,l)+1))
                        require(rank<=cap,"simultaneous derivative rank")
                        # Check actual containment in the claimed formal monomial span.
                        H=Space(L)
                        for a in range(1,min(b,l)+1):
                            for hs in combinations(h,a):
                                z=one
                                for v in hs:z&=v
                                for i in range(min(r,l-a)+1):
                                    for xs in combinations(X,i):
                                        w=z
                                        for x in xs:w&=x
                                        H.add(w)
                        require(all(f in H for f in S),"derivative monomial span")
                        ranks+=1;nonzero+=rank>0
                    else:require(not len(S),"higher differences vanish")
                    v=err
                    for _ in range(p):
                        z=rng.choice(dirs);v^=shift(v,z)
                    require(v.bit_count()<=(1<<p)*err.bit_count(),"loss translates")
                    loss_checks+=1;derivatives+=len(S)
                    if not len(S):break
                cuts+=1
            histories+=1
    print("histories",histories,"cuts",cuts,"derivative span dimensions summed",derivatives,
          "rank tests",ranks,"nonzero rank tests",nonzero,"loss checks",loss_checks,flush=True)

def block_checks():
    rng=Random(120227);cases=violations=deriv=sharp=robust=rank_margin=0
    for d,m in ((3,1),(3,2),(3,3),(4,1),(4,2),(5,1),(5,2)):
        r=d*m;N=1<<r;one=(1<<N)-1;X=coords(r);shift=translator(r)
        f=xor((1<<m)-1,[monomials(r)[((1<<d)-1)<<(d*i)] for i in range(m)])
        for _ in range(32):
            K=Space(rng.randrange(1<<r) for __ in range(rng.randrange(r+1)))
            dirs=values(list(K));proj=[len(Space((v>>(i*d))&((1<<d)-1) for v in K)) for i in range(m)]
            S=Space([f])
            for p in range(1,d):
                S=delta_span(S,dirs,shift)
                if d==3 and p==1:
                    L=rm(r,1)
                    require(len(Space(L.reduce(v) for v in S))==len(K),"cubic derivative injection")
                    deriv+=1
                    # Every nonempty combination of basis derivatives has
                    # a nonzero quadratic symbol; compute exact affine distance.
                    ds=[f^shift(f,v) for v in K]
                    for g in values(ds)[1:]:
                        W=walsh([g>>x&1 for x in range(N)])
                        dist=(N-max(abs(w) for w in W))//2
                        require(4*dist>=N,"robust cubic rank margin")
                        rank_margin+=1
                if p>=2:
                    const=Space([one])
                    is_constant=all(v in const for v in S)
                    require(is_constant==all(a<p for a in proj),"block contraction criterion")
                    if is_constant:require(len(K)<=m*(p-1),"intrinsic cut dimension")
                    else:
                        violations+=1
                        # Obtain a genuine derivative, not an arbitrary sum.
                        i=next(i for i,a in enumerate(proj) if a>=p)
                        chosen=[];B=Space()
                        for v in K:
                            w=(v>>(i*d))&((1<<d)-1)
                            if w not in B:B.add(w);chosen.append(v)
                            if len(B)==p:break
                        z=f
                        for v in chosen:z^=shift(z,v)
                        require(min(z.bit_count(),(z^one).bit_count())>=1<<(r-d+p),"constant-distance threshold")
                        robust+=1
                cases+=1
        if d==3:
            K=Space(1<<(3*i+2) for i in range(m))
            hs=[X[3*i]&X[3*i+1] for i in range(m)]
            L=rm(r,1);S=delta_span(Space([f]),values(list(K)),shift)
            require(Space(L.reduce(z) for z in S).equal(Space(L.reduce(z) for z in hs)),"sharp crossing span")
            require(len(K)==m and all(shift(h,v)==h for h in hs for v in K),"sharp deadline")
            sharp+=1
    print("block checks",cases,"violating projections",violations,"cubic injection checks",deriv,
          "sharp cuts",sharp,"robust constant-distance witnesses",robust,"cubic combination distance checks",rank_margin,flush=True)

if __name__=="__main__":
    cut_checks();block_checks();print("PASS",flush=True)
