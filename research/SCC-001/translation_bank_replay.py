"""Exact finite checks of joint translation-bank transport."""
from random import Random
from itertools import product
from functools import lru_cache
from target_ideal_replay import Space, coords
from fourier_fibre_replay import walsh, require
from selector_acquisition_replay import lin, rank

def one(n):
    return (1<<(1<<n))-1

@lru_cache(None)
def masks(n):
    return tuple(coords(n))

def shift(f,z,n):
    for i,x in enumerate(masks(n)):
        if z>>i&1:
            f=((f&(one(n)^x))<<(1<<i))|((f&x)>>(1<<i))
    return f

def diffs(f,n):
    return [f^shift(f,z,n) for z in range(1,1<<n)]

def dbank(f,n):
    return Space(diffs(f,n))

def trank(f,n):
    return len(Space([f,*diffs(f,n)]))

def crank(f,n):
    return len(Space(g^(one(n) if g&1 else 0) for g in diffs(f,n)))

def support(f,n):
    return sum(a!=0 for a in walsh([(f>>i)&1 for i in range(1<<n)]))

def lift(f,n,k=2):
    return sum(f<<(i*(1<<n)) for i in range(1<<k))

def check(u,v,w,n,U=None):
    N=1<<n;O=one(n);a,b=masks(n+2)[-2:]
    F=(a^lift(u,n))&(b^lift(v,n))^lift(w,n)
    du,dv,dq=diffs(u,n),diffs(v,n),diffs((u&v)^w,n)
    W=Space([O,*du,*dv])
    const=lambda f:f^(O if f&1 else 0)
    J=[const(y)|(const(x)<<N) for x,y in zip(du,dv)]
    require(all((q^(u&y)^(v&x))==((x&y)^z) for x,y,q,z in zip(du,dv,dq,diffs(w,n))),"difference product identity")
    L=[j|(W.reduce(q^(u&y)^(v&x))<<(2*N)) for j,x,y,q in zip(J,du,dv,dq)]
    r=trank(F,n+2)
    require(r==3+len(W)+rank(L),"exact translation quotient")
    require(crank(F,n+2)==r-2,"centered rank")
    require(support(F,n+2)==sum(support(h,n) for h in (w,w^u,w^v,w^u^v)),"four-mask support")
    if U is not None:
        require(all(h in U for h in W),"old derivative containment")
        Q=[j|(U.reduce(q^(u&y)^(v&x))<<(2*N)) for j,x,y,q in zip(J,du,dv,diffs(u&v,n))]
        G=(a^lift(u,n))&(b^lift(v,n))
        Unew=Space([*(lift(h,n) for h in U),*diffs(G,n+2)])
        require(len(Unew)-len(U)==2+rank(Q),"joint bank increment")
        rj=rank(J)
        require(rank(Q)-rj<=rj*(rj-1)//2,"relation polarization capacity")
        return Unew,G
    return r

def histories():
    rng=Random(202612071);cases=masktests=joint=0
    for n in range(6):
        for _ in range(40):
            u,v,w=(rng.getrandbits(1<<n) for _ in range(3))
            check(u,v,w,n);cases+=1
    A=[1,4]
    for i in range(2,10):A.append(2*(A[-1]+A[-2]))
    for rep in range(48):
        gs=[];U=Space([1]);n=0;lengths=[];run=0;cap=1
        for j in range(4):
            serial=j>0 and rng.randrange(3)!=0
            if serial:
                a,b=rng.choice([(1<<(j-1),0),(0,1<<(j-1)),(1<<(j-1),1<<(j-1))])
                run+=1
            else:
                if run:lengths.append(run);cap*=A[run]
                a,b=rng.randrange(1<<j),rng.randrange(1<<j);run=1
            u=lin(a,gs)^(one(n) if rng.randrange(2) else 0)
            v=lin(b,gs)^(one(n) if rng.randrange(2) else 0)
            U1=None
            for c in range(1<<j):
                U1,g=check(u,v,lin(c,gs),n,U);masktests+=1
            U=U1;gs=[lift(g0,n) for g0 in gs]+[g];n+=2;joint+=1
            M=max(support(lin(c,gs),n) for c in range(1<<(j+1)))
            require(M<=cap*A[run],"serial run capacity")
    print("arbitrary quotient cases",cases,"actual histories",48,"mask transports",masktests,"joint bank updates",joint,flush=True)

def chain(p,mode=0):
    n=0;gs=[];g=0
    for i in range(p):
        a,b=masks(n+2)[-2:]
        old=lift(g,n)
        g=(a^(old if i and mode!=1 else 0))&(b^(old if i and mode!=0 else 0))
        gs=[lift(h,n) for h in gs]+[g];n+=2
    return gs,n

def serial_and_merger():
    A=[1,4]
    for i in range(2,6):A.append(2*(A[-1]+A[-2]))
    masks_checked=mergers=0
    for mode in range(3):
        for p in range(1,5):
            gs,n=chain(p,mode)
            supports=[]
            for c in range(1,1<<p):
                f=lin(c,gs);i=c.bit_length()
                require(trank(f,n)==1<<(i+1),"serial binary rank")
                supports.append(support(f,n));masks_checked+=1
            require(max(supports)==A[p] and supports[-1]==A[p],"serial exact maximum")
            require(support(gs[-1],n)==3*(1<<p)-2,"last-only support")
            U=Space([one(n),*(v for g in gs for v in diffs(g,n))])
            require(U.equal(dbank(gs[-1],n)),"nested shared bank")
    for p in (1,2):
        gs,n=chain(p,2);g=gs[-1]
        h=sum(one(n)<<(x*(1<<n)) for x in range(1<<n) if g>>x&1)
        g=lift(g,n,n)
        U=Space([one(2*n),*diffs(g,2*n),*diffs(h,2*n)])
        R=1<<(p+1)
        require(len(U)==2*R-3,"independent old banks")
        Un,f=check(g,h,0,2*n,U)
        require(trank(f,2*n+2)==R*R,"merger product rank")
        require(len(Un)==R*R-1 and Un.equal(dbank(f,2*n+2)),"one gate joint merger")
        tensors=Space(U.reduce(a&b) for a in dbank(g,2*n) for b in dbank(h,2*n))
        require(len(tensors)==(R-2)**2,"exact residual tensor rank")
        # Separate coordinate differences give genuine joint-kernel witnesses.
        ker=Space(U.reduce((g^shift(g,z,2*n))&(h^shift(h,w<<n,2*n)))
                  for z in range(1,1<<n) for w in range(1,1<<n))
        require(ker.equal(tensors),"tensor span via joint-kernel differences")
        mergers+=1
    print("pure serial output masks",masks_checked,"deep independent-bank mergers",mergers,flush=True)

def forest_capacity(parents,deleted):
    s=len(parents);children=[[] for _ in range(s)]
    roots=[];T=[0]*s;D=[0]*s
    for i,p in enumerate(parents):
        if deleted>>i&1:continue
        ps=[j for j in p if not deleted>>j&1]
        if len(ps)>1:return None
        if ps:children[ps[0]].append(i)
        else:roots.append(i)
    from math import prod
    for i in reversed(range(s)):
        if deleted>>i&1:continue
        P=prod(T[j] for j in children[i])
        Q=prod(D[j] for j in children[i])
        require((5*P+3*Q)%2==0 and (P-Q)%2==0,"integer tree recurrence")
        T[i]=(5*P+3*Q)//2;D[i]=(P-Q)//2
        require(0<=5*D[i]<=T[i],"tree imbalance")
        if children[i]:
            c=len(children[i])
            require(2*T[i]*5**c<=P*(5**(c+1)+3),"local branching capacity")
        else:require(T[i]==4,"leaf")
    return 4**deleted.bit_count()*prod(T[i] for i in roots)

def formal_gates(ops):
    gs=[];n=0
    for a,b in ops:
        x,y=masks(n+2)[-2:]
        g=(x^lift(lin(a,gs),n))&(y^lift(lin(b,gs),n))
        gs=[lift(v,n) for v in gs]+[g];n+=2
    return gs,n

def forest_tests():
    rng=Random(202612072);forests=general=masktests=deletions=0
    for s in range(1,6):
        # At s<=4 enumerate all rooted predecessor forests; at 5 use a seeded subset.
        choices=product(*(range(-1,i) for i in range(s))) if s<=4 else (tuple(rng.randrange(-1,i) for i in range(s)) for _ in range(12))
        for ps in choices:
            ops=[]
            for p in ps:
                if p<0:ops.append((0,0))
                else:ops.append(rng.choice([(1<<p,0),(0,1<<p),(1<<p,1<<p)]))
            gs,n=formal_gates(ops)
            scores=[support(lin(c,gs),n) for c in range(1<<s)]
            cap=forest_capacity([[] if p<0 else [p] for p in ps],0)
            require(scores[-1]==max(scores)==cap,"exact forest maximum")
            forests+=1;masktests+=len(scores)
        for _ in range(16):
            ops=[(rng.randrange(1<<i),rng.randrange(1<<i)) for i in range(s)]
            parents=[[j for j in range(i) if (a|b)>>j&1] for i,(a,b) in enumerate(ops)]
            gs,n=formal_gates(ops)
            scores=[support(lin(c,gs),n) for c in range(1<<s)]
            for z in range(1<<s):
                cap=forest_capacity(parents,z)
                if cap is not None:
                    require(max(scores)<=cap,"arbitrary DAG deletion bound")
                    deletions+=1
            general+=1;masktests+=len(scores)
    for ps,expected in [((-1,0,0,1,1,2,4),2560),((-1,0,0,1,1,2,5),2848)]:
        gs,n=formal_gates([(0,0) if p<0 else (1<<p,0) for p in ps])
        require(forest_capacity([[] if p<0 else [p] for p in ps],0)==expected,"same-profile graph capacity")
        require(support(lin(127,gs),n)==expected,"same-profile actual Walsh support")
    print("exact forests",forests,"arbitrary DAGs",general,"spectral output masks",masktests,"valid deletion sets",deletions,"seven-gate profiles",2,flush=True)

if __name__=="__main__":
    histories();serial_and_merger();forest_tests();print("PASS",flush=True)
