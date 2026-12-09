"""Exact finite regression for common multishift fibres and target demand."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from derivative_transcript_replay import (
    degree, fourier_grid, history, lin, masks, one, parity,
    random_history, require, shift, walsh,
)

def gamma(f, n):
    w = walsh([(f >> x) & 1 for x in range(1 << n)])
    return n - min((abs(z) & -abs(z)).bit_length()-1 for z in w if z)

def profiles(ops, hs, prefix, j):
    a,b,ra,rb=ops[j]
    A=sum(parity(ra&h)<<l for l,h in enumerate(hs)) ^ lin(a,prefix)
    B=sum(parity(rb&h)<<l for l,h in enumerate(hs)) ^ lin(b,prefix)
    return A,B

def choices(A,B):
    return {(A* q) ^ (B*p) ^ (A&B) for p,q in product(range(2),repeat=2)}

def labels(ops,hs,prefix=()):
    if len(prefix)==len(ops):
        yield prefix
        return
    A,B=profiles(ops,hs,prefix,len(prefix))
    for d in sorted(choices(A,B)):
        yield from labels(ops,hs,prefix+(d,))

def direct_cells(n,gs,hs):
    C={():one(n)}
    for g in gs:
        bits=[g^shift(g,h,n) for h in hs]
        # Split each previous fibre by all differences of this actual gate.
        N={}
        for prefix,I in C.items():
            S={0:I}
            for l,f in enumerate(bits):
                S={u+(v<<l):J for u,K in S.items()
                   for v,J in enumerate((K&~f,K&f)) if J}
            N.update({prefix+(u,):J for u,J in S.items()})
        C=N
    return C

def modified(n,ops,hs,D):
    G=[];I=one(n);ranks=[]
    X=[*masks(n),one(n)]
    for j,(a,b,ra,rb) in enumerate(ops):
        A,B=profiles(ops,hs,D[:j],j);d=D[j]
        uv=[(u,v) for u,v in product(range(2),repeat=2)
            if (u*B)^(v*A)^(A&B)==d]
        if not uv:
            return 0,None
        rank=2-(len(uv).bit_length()-1)
        ranks.append(rank)
        p=lin(ra,X)^lin(a,G);q=lin(rb,X)^lin(b,G)
        if not rank:
            G.append(p&q)
            continue
        # Choose independent rows of the local two-column system.
        seen=set()
        for l in range(len(hs)):
            aa=(A>>l)&1;bb=(B>>l)&1;e=(d>>l)&1
            row=bb+2*aa
            if not row or row in seen:continue
            if len(seen)==2:break
            seen.add(row)
            test=(p if bb else 0)^(q if aa else 0)
            if e^(aa&bb):test^=one(n)
            I&=one(n)^test
        require(len(seen)==rank,"independent local rows")
        if rank==2:
            u,v=uv[0];G.append(one(n) if u&v else 0)
        else:
            l=((A|B)&-(A|B)).bit_length()-1
            G.append((p if (A>>l)&1 else q) if (d>>l)&1 else 0)
    return I,ranks

def fibre_cases():
    rng=Random(2026120902);ct=Counter()
    cases=[(2*t,t,True,8) for t in range(1,5)]
    cases += [(3,4,False,8),(5,5,False,8),(7,7,False,8)]
    for n,t,raw,reps in cases:
        for _ in range(reps):
            ops=random_history(rng,n,t,raw)
            gs,ps,qs=history(n,ops)
            for ell in (1,2,3,5):
                hs=[rng.randrange(1<<n) for _ in range(ell)]
                C=direct_cells(n,gs,hs);ct["histories_shifts"]+=1
                expected=list(labels(ops,hs)) if raw else list(C)
                if raw:require(set(expected)==set(C),"complete formal label census")
                require(sum(I.bit_count() for I in C.values())==1<<n,"partition mass")
                ranks={}
                for D in expected:
                    I,rs=modified(n,ops,hs,D)
                    require(I==C[D],"exact projected fibre")
                    if raw:require(I.bit_count()==1<<(2*t-sum(rs)),"formal size")
                    r2=rs.count(2);ranks[D]=r2
                    require(degree(I,n)<=t+r2,"fibre degree")
                    ct["fibre_fourier_entries"]+=fourier_grid(I,n,t+r2,True)
                    ct["fibre_rank_"+str(r2>0)]+=1
                # Check deliberately inconsistent and projected-empty labels.
                for _ in range(8):
                    D=tuple(rng.randrange(1<<ell) for _ in range(t))
                    I,rs=modified(n,ops,hs,D)
                    require(I==C.get(D,0),"arbitrary prescribed label")
                    ct["arbitrary_labels"]+=1
                c=rng.randrange(1<<t);F=lin(c,gs)^lin(rng.randrange(1<<(n+1)),[*masks(n),one(n)])
                # Gate-output derivatives use a common output mask; recover
                # the affine output shift via its actual derivative.
                lF=F^lin(c,gs)
                const=sum(((lF^shift(lF,h,n))&1)<<l for l,h in enumerate(hs))
                groups=defaultdict(int);mx=defaultdict(int)
                for D,I in C.items():
                    v=lin(c,D)^const;groups[v]|=I;mx[v]=max(mx[v],ranks[D])
                want=direct_cells(n,[F],hs)
                require(groups=={v[0]:I for v,I in want.items()},"output response partition")
                for v,I in groups.items():
                    require(gamma(I,n)<=t+mx[v]-1,"selected fibre sign budget")
                    ct["selected_responses"]+=1
                # Joint test need not be a single pattern.
                U=0;R=0
                for D,I in C.items():
                    if rng.randrange(2):U|=I;R=max(R,ranks[D])
                require(degree(U,n)<=t+R,"joint degree")
                ct["test_fourier_entries"]+=fourier_grid(U,n,t+R-1,False)
    for t in range(1,6):
        n=2*t;ops=[(0,0,1<<(2*j),1<<(2*j+1)) for j in range(t)]
        gs,*_=history(n,ops)
        hs=[sum(1<<(2*j+k) for j in range(t)) for k in range(2)]
        C=direct_cells(n,gs,hs)
        require(len(C)==1<<n and all(I.bit_count()==1 for I in C.values()),"sharp singleton fibres")
        D,I=next(iter(C.items()));J,rs=modified(n,ops,hs,D)
        require(J==I and rs==[2]*t and gamma(I,n)==2*t-1 and degree(I,n)==2*t,"sharp joint bound")
        ct["sharp_histories"]+=1
    print("joint fibre replay",dict(ct),flush=True)

def target(m):
    mask=(1<<m)-1
    return sum((parity((z&mask)&(z>>m))^int(z>>m==0)^
                int(bool(z>>m&1) and (z&mask)>>1==0))<<z
               for z in range(1<<(2*m)))

def target_cases():
    rng=Random(2026120903);ct=Counter()
    for m in range(4,7):
        n=2*m;f=target(m);h=1<<m;k=2<<m
        require(degree(f,n)==m,"target degree")
        W=walsh([(f>>x)&1 for x in range(1<<n)])
        require(set(map(abs,W))=={1<<m},"flat spectrum")
        d=f^shift(f,h,n);e=f^shift(f,k,n)
        require(degree(d&e,n)==2*m-2,"sharp derivative product degree")
        require(gamma(d,n)==2*m-4 and d.bit_count()==1<<(n-1),"exact balanced derivative")
        hs=range(1<<n) if m<=5 else [h,k,0]+[rng.randrange(1<<n) for _ in range(60)]
        require(max(gamma(f^shift(f,z,n),n) for z in hs)==2*m-4,"single-shift maximum")
        ct["target_displacements"]+=len(hs)
        for c in range(2):
            I=d if c else one(n)^d
            require(gamma(I,n)==2*m-4,"pattern factor sign grid")
            W=walsh([(I>>x)&1 for x in range(1<<n)])
            a=[((1<<n if i==0 else 0)-z)//2 for i,z in enumerate(W)]
            # Exact minimum valuation of the normalized indicator, attained off zero.
            v=n-min((abs(z)&-abs(z)).bit_length()-1 for z in a if z)
            require(v==2*m-3 and any(i and z and (z*(1<<v))%(1<<(n+1))
                                     for i,z in enumerate(a)),"indicator odd coefficient")
            ct["factor_patterns"]+=1
    # A genuine two-block truth table: all four response classes are nonempty
    # and all attain their exact predicted sign denominator.
    m=4;n=2*m;N=1<<n;f=target(m);h=1<<m
    F=sum(((f>>x&(1))^(f>>y&1))<<(x+(y<<n)) for y in range(N) for x in range(N))
    D=[F^shift(F,z,2*n) for z in (h,h<<n)]
    require((F^shift(F,h^(h<<n),2*n))==D[0]^D[1],"affine target on every shift coset")
    require(gamma(F,2*n)==2*m and gamma(D[0]^D[1],2*n)==2*(2*m-4),"two-block scalar granularity")
    for c in range(4):
        I=one(2*n)
        for j,d in enumerate(D):I&=d if c>>j&1 else one(2*n)^d
        require(I.bit_count()==1<<(2*n-2),"independent balanced responses")
        require(gamma(I,2*n)==2*(2*m-3)-1,"every pattern denominator")
        ct["two_block_patterns"]+=1
    # Pair-product ceiling independently tested on every 3-bit truth function.
    for f in range(256):
        ds=[f^shift(f,h,3) for h in range(8)]
        G=max(gamma(d,3) for d in ds)
        for a,b in product(ds,repeat=2):
            require(gamma(a&b,3)<=G+1 and degree(a&b,3)<=G+2,"target-only ceiling")
            ct["pair_ceiling"]+=1
    print("target replay",dict(ct),flush=True)

if __name__=="__main__":
    fibre_cases();target_cases();print("PASS",flush=True)
