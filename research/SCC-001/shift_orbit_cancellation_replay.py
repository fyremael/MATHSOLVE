"""Exact regression for full shift-orbit conservation and optimal free cancellation."""
from collections import Counter, defaultdict
from random import Random
from multishift_interaction_replay import direct_cells, modified, profiles, gamma
from derivative_transcript_replay import (
    history, random_history, lin, masks, one, parity, shift,
    require, fourier_grid, walsh,
)

def span_basis(rng,n,b):
    L={0}; basis=[]
    while len(basis)<b:
        h=rng.randrange(1<<n)
        if h not in L:
            L|={u^h for u in L};basis.append(h)
    return sorted(L)

def orbit_map(D,hs,s):
    ix={h:i for i,h in enumerate(hs)}
    return tuple(sum((((d>>ix[h^s])^(d>>ix[s]))&1)<<i
                     for i,h in enumerate(hs)) for d in D)

def profile(f,x,hs):
    return sum((((f>>(x^h))^(f>>x))&1)<<i for i,h in enumerate(hs))

def exact_structure(D,hs):
    # Independently determine the stabilizer on every prefix.
    K=set(hs);prefix=[]
    for d in D:
        prefix.append(d)
        K1={s for s in K if orbit_map((d,),hs,s)==(d,)}
        yield K,K1
        K=K1

def orbit_cases():
    rng=Random(2026120904);ct=Counter()
    cases=[(2*t,t,True,12) for t in range(1,5)]
    cases += [(3,4,False,12),(5,5,False,12),(7,7,False,12)]
    for n,t,raw,reps in cases:
        for _ in range(reps):
            ops=random_history(rng,n,t,raw)
            gs,ps,qs=history(n,ops)
            for b in range(min(n,3)+1):
                hs=span_basis(rng,n,b)
                C=direct_cells(n,gs,hs);remaining=set(C);ct["history_groups"]+=1
                orbits=[];weights=[]
                while remaining:
                    D=min(remaining);I=C[D]
                    x=(I&-I).bit_length()-1
                    O={orbit_map(D,hs,s) for s in hs}
                    require(O<=remaining,"actual complete orbit")
                    remaining-=O
                    K={s for s in hs if orbit_map(D,hs,s)==D}
                    k=b-(len(K).bit_length()-1)
                    require(len(O)==1<<k,"orbit stabilizer")
                    R=[];E=[]
                    for j,(K0,K1) in enumerate(exact_structure(D,hs)):
                        A,B=profiles(ops,hs,D[:j],j)
                        require(A==profile(ps[j],x,hs) and B==profile(qs[j],x,hs),
                                "actual operand profiles")
                        rank=0 if not (A|B) else 1 if not A or not B or A==B else 2
                        E.append((len(K0).bit_length()-1)-(len(K1).bit_length()-1))
                        R.append(rank)
                        if rank<2:
                            require(K1==K0,"rank at most one preserves structures")
                        else:
                            require(K1=={s for s in K0 if not ((A|B)>>hs.index(s)&1)},
                                    "rank-two exact shrink")
                        ct["prefix_structure_tests"]+=1
                    r2=R.count(2)
                    N=[sum(r==2 and e==i for r,e in zip(R,E)) for i in range(3)]
                    require(sum(E)==k and r2-k==N[0]-N[2],"exact surplus identity")
                    if r2:
                        require(k>=2 and E[R.index(2)]==2,"first rank two")
                    else:require(k==0,"all affine profiles")
                    J=0
                    for d in O:
                        require(not J&C[d],"orbit fibres disjoint");J|=C[d]
                        I1,rs=modified(n,ops,hs,d)
                        require(I1==C[d] and rs==R,"rank invariance")
                        ct["orbit_labels"]+=1
                    for s in hs:
                        d=orbit_map(D,hs,s)
                        require(shift(I,s,n)==C[d],"rebasing of fibre")
                        require(shift(J,s,n)==J,"orbit invariance")
                        ct["translations"]+=1
                    q=t+r2-k
                    require(q>=0,"nonempty orbit exponent")
                    ct["orbit_fourier_entries"]+=fourier_grid(J,n,q,True)
                    # Direct Fourier equality at every annihilator frequency.
                    W=walsh([(I>>u)&1 for u in range(1<<n)])
                    V=walsh([(J>>u)&1 for u in range(1<<n)])
                    W=[((1<<n if a==0 else 0)-w)//2 for a,w in enumerate(W)]
                    V=[((1<<n if a==0 else 0)-w)//2 for a,w in enumerate(V)]
                    require(all(v==((1<<k)*w if all(not parity(a&s) for s in hs) else 0)
                                for a,(v,w) in enumerate(zip(V,W))),"exact orbit Fourier transport")
                    orbits.append(J);weights.append(q);ct["orbits"]+=1
                    ct["positive_shrink_orbits"]+=int(k>0)
                require(sum(J.bit_count() for J in orbits)==1<<n,"orbit partition")
                for _ in range(4):
                    U=0;q=0
                    for J,w in zip(orbits,weights):
                        if rng.randrange(2):U|=J;q=max(q,w)
                    require(gamma(U,n)<=max(0,q-1),"orbit Boolean test")
                    ct["orbit_tests"]+=1
    print("orbit replay",dict(ct),flush=True)

def examples():
    ct=Counter()
    # Rank-two birth then affine external response: exact orbit exponent 1.
    n=3;ops=[(0,0,1,2),(0,0,1,4)]
    gs,*_=history(n,ops);hs=[0,1,2,3]
    C=direct_cells(n,gs,hs)
    O={orbit_map(next(iter(C)),hs,s) for s in hs}
    J=0
    for D in O:J|=C[D]
    require(J.bit_count()==4,"nonconstant sharp orbit")
    require(gamma(J,n)==0,"affine sharp orbit sign")
    for t in (2,4,6):
        n=2*t+2;X=masks(n)
        # Independent pairs s+u_j,r+v_j, with t even.
        G=[(X[0]^X[2*j+2])&(X[1]^X[2*j+3]) for j in range(t)]
        F=lin((1<<t)-1,G)
        require(gamma(F,n)==t,"optimal Fourier gate bound")
        U=lin(sum(1<<(2*j+2) for j in range(t)),X)
        V=lin(sum(1<<(2*j+3) for j in range(t)),X)
        require(F^shift(F,1,n)==V and F^shift(F,2,n)==U,"affine final slopes")
        require(F^shift(F,3,n)==U^V,"affine on full coset")
        for c in range(4):
            I=(V if c&1 else one(n)^V)&(U if c&2 else one(n)^U)
            require(I.bit_count()==1<<(n-2) and gamma(I,n)==1,"small balanced demand")
        hs=[0,1,2,3];C=direct_cells(n,G,hs)
        for D,I in C.items():
            x=(I&-I).bit_length()-1
            require(all(profile(X[0]^X[2*j+2],x,hs)==10 and
                        profile(X[1]^X[2*j+3],x,hs)==12 for j in range(t)),
                    "every gate rank two")
            E=[(len(K).bit_length()-1)-(len(K1).bit_length()-1)
               for K,K1 in exact_structure(D,hs)]
            require(E==[2]+[0]*(t-1),"one birth, unlimited repeated interactions")
            require(len({orbit_map(D,hs,s) for s in hs})==4,"orbit size four")
            ct["optimal_transcripts"]+=1
        ct["optimal_circuits"]+=1
    print("sharp and free cancellation",dict(ct),flush=True)

if __name__=="__main__":
    orbit_cases();examples();print("PASS",flush=True)
