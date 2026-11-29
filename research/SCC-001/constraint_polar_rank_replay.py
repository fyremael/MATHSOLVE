"""Exact polar-regular safe span, anchored simulation, and slack fixtures."""
from itertools import combinations
from random import Random
from target_ideal_replay import Space, affine, coords, kernel
from horizon_safe_simulation_replay import span, draw, safe_component, saturate, xor_selected, require
from fourier_fibre_replay import parity

def polar_rows(V,lam):
    return [sum(parity(lam&u&v)<<j for j,v in enumerate(V)) for u in V]

def polar_rank(V,lam):
    return len(Space(polar_rows(V,lam)))

def exterior_rows(d,q):
    rows=[0]*d
    for j,(a,b) in enumerate(combinations(range(d),2)):
        if q>>j&1:
            rows[a]^=1<<b;rows[b]^=1<<a
    return rows

def wedge(u,v,pairs):
    return sum((((u>>i&1)&(v>>j&1))^((u>>j&1)&(v>>i&1)))<<h
               for h,(i,j) in enumerate(pairs))

def check_exterior(rng):
    cases=regular=defects=0
    for d in range(3,9):
        pairs=list(combinations(range(d),2));N=len(pairs)
        D={wedge(u,v,pairs) for u in range(1<<d) for v in range(u)}
        tests=[]
        if d==3:
            tests=[list(Space([a,b,c])) for a,b,c in combinations(range(1,1<<N),3)]
        if d==4:
            tests.append([1,12,22])
        for k in (2,3,4):
            for _ in range(60):
                A=Space()
                while len(A)<min(k,N):A.add(rng.randrange(1<<N))
                tests.append(list(A))
        for A in tests:
            k=len(A)
            low=min(len(Space(exterior_rows(d,a))) for a in span(A) if a)
            R=Space(q for q in D if all(not parity(q&a) for a in A))
            expected=N-k;bad=len(R)<expected
            require(len(R)<=expected,"safe span dimension")
            if bad:require(low<=4*(k//2),"low-rank obstruction");defects+=1
            if low>=4*(k//2)+2:
                require(not bad,"regular safe span");regular+=1
            cases+=1
    print("exterior systems",cases,"regular",regular,"span defects",defects,flush=True)

def coefficient_mask(n,indices):
    # ANF coefficient at monomial indices: parity on its origin subcube.
    I=sum(1<<i for i in indices)
    return sum(1<<x for x in range(1<<n) if x&~I==0)

def mul8(a,b):
    z=0
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
        if a&8:a^=11
    return z

def field_constraints(n):
    L=[]
    for a in (1,2,4):
        lam=0
        for i in range(3):
            for j in range(3):
                if mul8(a,1<<j)>>i&1:lam^=coefficient_mask(n,(i,3+j))
        L.append(lam)
    return L

def simulate_anchored(n,A,anchors,records,output,checks,rng,stats):
    one=(1<<(1<<n))-1
    synd=lambda v:sum(parity(v&u)<<j for j,u in enumerate(checks))
    require(all(not synd(v) for v in A) and not synd(output),"constraint input/output")
    require(all(polar_rank(anchors,lam)>=6 for lam in span(checks) if lam),"anchor ranks")
    W=Space(A);reps=[];stored=[];gates=0;first=[]
    for u,v,g in records:
        hu,mu=safe_component(u,reps,synd);hv,mv=safe_component(v,reps,synd)
        require(hu is not None and hv is not None and hu in W and hv in W,"safe operands")
        require(g==u&v,"original gate")
        gens=[*stored,hu,hv]
        h,m=safe_component(g,reps,synd)
        if h is None:
            reps.append(g);stored=gens
            require(len(reps)<=len(checks),"rep count")
        else:
            local=[*anchors,*gens]
            require(all(polar_rank(local,lam)>=6 for lam in span(checks) if lam),"local regularity")
            gates+=saturate(local,h,W,one,synd,rng,stats,output,first)
            require(g==h^xor_selected(reps,m) and h in W,"decomposition")
        require(all(not synd(v) for v in W),"physically safe state")
        require(len(Space(synd(p) for p in reps))==len(reps),"independent reps")
        stats["original_gates"]+=1
    require(output in W,"safe output")
    require(gates<=len(records)*2**(len(anchors)+2*len(checks)+2),"overhead")
    stats["circuits"]+=1;stats["safe_gates"]+=gates
    stats["three_rep_cases"]+=int(len(reps)==3)

def check_field(rng):
    stats={k:0 for k in ("circuits","original_gates","safe_gates","local_extensions","max_local_dim","three_rep_cases")}
    for n in (6,7):
        xs=coords(n);A=list(affine(n));L=field_constraints(n);anchors=xs[:6]
        require(len(Space(L))==3 and all(polar_rank(A,l)==6 for l in span(L) if l),"field regularity")
        P=[]
        S=Space()
        for i in range(3):
            for j in range(3,6):
                g=xs[i]&xs[j];sy=sum(parity(l&g)<<h for h,l in enumerate(L))
                if sy not in S:S.add(sy);P.append((i,j,g))
        require(len(P)==3,"three independent forbidden syndromes")
        # Force all three representatives, then correct their cubic products.
        for _ in range(6):
            records=[(xs[i],xs[j],g) for i,j,g in P];f=0
            for i,j,g in P:
                h=rng.choice([h for h in range(n) if h not in (i,j)])
                v=g&xs[h];records.append((g,xs[h],v));f^=v
            require(not any(parity(l&f) for l in L),"cubic target safe")
            simulate_anchored(n,A,anchors,records,f,L,rng,stats)
    require(stats["three_rep_cases"]==stats["circuits"],"all three reps exercised")
    print("anchored field simulations",stats,flush=True)

def check_deadlocks(rng):
    cases=dead=0
    for n in (3,4):
        A=affine(n);N=1<<n;W0=kernel(Space(1<<i for i in range(N)),lambda v:sum(parity(v&z)<<j for j,z in enumerate(A)))
        for _ in range(40):
            C=Space()
            while len(C)<3:C.add(draw(W0,rng))
            W=Space(A)
            while True:
                old=list(W);g=None
                for u in span(old):
                    K=kernel(W,lambda v:sum(parity(l&u&v)<<j for j,l in enumerate(C)))
                    g=next((u&v for v in K if u&v not in W),None)
                    if g is not None:break
                if g is None:break
                W.add(g)
                # full H; stop without scanning huge spaces
                if len(W)==N-len(C):break
            if len(W)<N-len(C):
                require(min(polar_rank(list(W),l) for l in span(C) if l)<=4,"stalled rank obstruction")
                dead+=1
            cases+=1
    a,b,c=coords(3);L=[coefficient_mask(3,I) for I in ((0,1),(0,2),(1,2))]
    require(all(not parity(l&a&b&c) for l in L),"cubic in kernel")
    require(all((u&v) in affine(3) for u in span(affine(3)) for v in span(affine(3)) if not any(parity(l&u&v) for l in L)),"explicit deadlock")
    print("actual saturation systems",cases,"stalled",dead,flush=True)

def check_slack(rng):
    cases=0
    for n in range(2,8):
        A=list(affine(n));xs=coords(n);basis=A[:];records=[]
        for _ in range(5):
            u,v=draw(basis,rng),draw(basis,rng);g=u&v;records.append((u,v,g));basis.append(g)
        f=draw(basis,rng);J=Space()
        for I in range(1<<n):
            W=Space(A);mon=(1<<(1<<n))-1;cost=0
            for i in range(n):
                if I>>i&1:
                    g=mon&xs[i]
                    if g not in W:W.add(g);cost+=1
                    mon=g
            require(cost<=max(0,I.bit_count()-1),"prepended chain")
            for u,v,g in records:
                require(u in W and v in W and g==u&v,"original replay")
                if g not in W:W.add(g);cost+=1
            require(f in W and mon in W and cost<=5+max(0,I.bit_count()-1),"successful padded history")
            for z in W:J.add(z)
            cases+=1
        require(len(J)==1<<n,"successful history span full")
    print("slack successful histories",cases,flush=True)

if __name__=="__main__":
    rng=Random(291126);check_exterior(rng);check_field(rng);check_deadlocks(rng);check_slack(rng);print("PASS")
