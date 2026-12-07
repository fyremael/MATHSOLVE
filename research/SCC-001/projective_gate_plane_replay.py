"""Exact exploratory replay of cubic obstruction transport and gate-plane compatibility."""
from itertools import combinations
from functools import lru_cache
from random import Random

def parity(x): return x.bit_count() & 1
def rank(rows):
    piv={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k in piv: x^=piv[k]
            else:
                piv[k]=x
                break
    return len(piv)
def span(bs):
    out=[0]
    for b in bs: out += [x^b for x in out]
    return out
def lin(c,bs):
    x=0
    for i,b in enumerate(bs):
        if c>>i&1: x^=b
    return x
@lru_cache(None)
def aff(n):
    N=1<<n; full=(1<<N)-1
    L=tuple(sum(parity(x&a)<<x for x in range(N)) for a in range(N))
    return L+tuple(full^v for v in L)
@lru_cache(None)
def planes(n):
    return tuple((a,b,a^b) for a in range(1,1<<n)
                 for b in range(a+1,1<<n) if b<a^b)
@lru_cache(None)
def indices(n,a,b):
    pivot=a.bit_length()-1
    return tuple(x|((parity(x&a)^b)<<pivot)
                 for z in range(1<<(n-1))
                 for x in [((z>>pivot)<<(pivot+1))|(z&((1<<pivot)-1))])
def rest(f,n,a,b):
    return sum(((f>>x)&1)<<j for j,x in enumerate(indices(n,a,b)))
@lru_cache(None)
def e0(f,n):
    return min((f^a).bit_count() for a in aff(n))
@lru_cache(None)
def err(f,n,t):
    z=e0(f,n)
    if z==0 or t==0 or n<2:return z
    if t>=n-1:return 0
    cs=[0]+[sum(err(rest(f,n,a,b),n-1,t-1) for b in (0,1))
             for a in range(1,1<<n)]
    # Exact one-gate equivalence of section 3.
    if t==1:return min(z,min(cs[1:]))
    return min(z,min(max(cs[a],cs[b],cs[c]) for a,b,c in planes(n)))

def fixture():
    f=0xe99bb66eb98f26e0
    for x in range(64):
        bs=[1]+[(x>>i)&1 for i in range(5)]
        for u,v in ([(52,61),(89,31)] if x<32 else [(53,46),(83,25)]):
            bs.append(lin(u,bs)&lin(v,bs))
        assert lin(255 if x<32 else 191,bs)==(f>>x&1)
    a=[f>>x&1 for x in range(64)]
    for i in range(6):
        for x in range(64):
            if x>>i&1:a[x]^=a[x^(1<<i)]
    assert max(x.bit_count() for x in range(64) if a[x])==4
    assert all(len({(f>>x^f>>(x^v))&1 for x in range(64)})==2 for v in range(1,64))
    scores=[0]+[sum(err(rest(f,6,h,b),5,2) for b in (0,1)) for h in range(1,64)]
    assert [h for h in range(1,64) if scores[h]==0]==[32,58]
    assert scores[26]==4 and [scores[1:].count(k) for k in (0,4,8)]==[2,45,16]
    assert len(planes(6))==651 and min(max(scores[a],scores[b],scores[c]) for a,b,c in planes(6))==4
    assert err(f,6,3)==4
    print("PASS fixture: 64 upper witness inputs; degree=4; essential=6; 63 slopes; 651 planes; scores 0:2 4:45 8:16; viable [32,58], sum 26 score 4; error floor 4/64",flush=True)

def cubic():
    rng=Random(202612071)
    transitions=0
    def check(f,n,p,bs,v):
        nonlocal transitions
        W=span(bs); V=span(bs+[v]); N=1<<n
        def D(a,b):return (f>>p^f>>(p^a)^f>>(p^b)^f>>(p^a^b))&1
        def T(a,b,c):return (f>>p^f>>(p^a)^f>>(p^b)^f>>(p^a^b)^f>>(p^c)^f>>(p^a^c)^f>>(p^b^c)^f>>(p^a^b^c))&1
        def K(ws):return [z for z in range(N) if all(not T(a,b,z) for a,b in combinations(ws,2))]
        assert all(not D(a,b) for a,b in combinations(V,2))
        old,new=K(bs),K(bs+[v])
        assert new==[z for z in old if all(not T(u,v,z) for u in bs)]
        rho=rank([sum(T(u,v,z)<<i for i,u in enumerate(bs)) for z in old])
        assert len(old)==len(new)*(1<<rho)
        def data(K,W,bs):
            reps=[]; seen=set(W)
            for z in K:
                if z not in seen:
                    seen|={z^w for w in list(seen)}
                    reps.append(z)
            assert len(seen)==len(K)
            H=span(reps)
            assert len(H)*len(W)==len(K)
            Q=[sum(D(u,z)<<j for j,z in enumerate(H)) for u in bs]
            L=[sum(((j>>i)&1)<<j for j in range(len(H))) for i in range(len(reps))]
            s=rank(Q); l=s+len(L)-rank(Q+L)
            return len(reps),2*s-l
        d,sigma=data(old,W,bs)
        dp,sigmap=data(new,V,bs+[v])
        assert dp==d-rho-1 and sigmap<=sigma+2
        for z in new:
            for w in V:
                assert all(D(u,z)==D(u,z^w) for u in bs+[v])
        transitions+=1
        return (d,sigma,rho,dp,sigmap)
    for n in (3,4,5):
        mon=[sum(1<<i for i in ix) for k in range(1,4) for ix in combinations(range(n),k)]
        for _ in range(12):
            ms=[m for m in mon if rng.randrange(2)]
            f=sum(parity(sum(1<<j for j,m in enumerate(ms) if x&m==m))<<x for x in range(1<<n))
            for p in rng.sample(range(1<<n),min(4,1<<n)):
                bs=[]
                while True:
                    W=span(bs)
                    ok=[v for v in range(1<<n) if v not in W and all(not ((f>>p^f>>(p^u)^f>>(p^v)^f>>(p^u^v))&1) for u in W)]
                    if not ok:break
                    v=rng.choice(ok);check(f,n,p,bs,v);bs.append(v)
    qs=[(16516,1344,2305)]
    pairs=list(combinations(range(6),2))
    def q(mask,x):return sum((x>>i&1)*(x>>j&1) for k,(i,j) in enumerate(pairs) if mask>>k&1)&1
    f=sum(parity((sum(q(m,x&63)<<i for i,m in enumerate(qs[0])))&(x>>6))<<x for x in range(512))
    bs=[]; profile=[]
    for v in [1,2,4,32]:
        profile.append(check(f,9,75,bs,v));bs.append(v)
    print(f"PASS cubic transport edges={transitions}; fixture (d,sigma,rho,d',sigma')={profile}",flush=True)

def actual():
    rng=Random(202612072)
    tests=0
    # General region/feature game; no affine assumption on acquired features.
    for case in range(20):
        n=3; N=1<<n; full=(1<<N)-1
        V=set(aff(n))
        if case%2:
            g=rng.choice(sorted(V))&rng.choice(sorted(V))
            V|={a^g for a in list(V)}
        weights=[rng.randrange(1,4) for _ in range(N)]
        f=rng.randrange(1<<N)
        def wt(mask):return sum(weights[x] for x in range(N) if mask>>x&1)
        def game(V):
            @lru_cache(None)
            def E(C,t):
                if not C:return 0
                R={a&C for a in V}; z=min(wt((f^a)&C) for a in R)
                if not z or not t:return z
                anchor=C&-C
                S=sorted(a for a in R if a and not a&anchor)
                costs={a:E(C^a,t-1)+E(a,t-1) for a in S}
                return min([z]+[max(costs[a],costs[b],costs[a^b])
                    for a in S for b in S if a<b<a^b])
            return E
        E=game(V)
        for _ in range(4):
            C=rng.randrange(1,full+1); D=C&rng.randrange(full+1)
            u,v=rng.choice(sorted(V)),rng.choice(sorted(V));g=u&v
            Vp=V|{a^g for a in V};Ep=game(Vp)
            old={a&C for a in V};new={a&C for a in Vp}
            if old!=new:
                assert len({0,C,u&C,(u^C)&C,v&C,(v^C)&C,(u^v)&C,(u^v^C)&C})==8
                for h in (u,v,u^v):
                    for B in (C&h,C&~h):
                        assert {a&B for a in V}=={a&B for a in Vp}
            for t in (0,1,2):
                assert E(D,t)<=E(C,t) and Ep(C,t)<=E(C,t)
                if Ep(C,t)==0:assert E(C,t+1)==0
            # Exact one-round error over every possible legal product and label.
            assert E(C,1)==min(wt((f^a^(u&v))&C) for a in V for u in V for v in V)
            # actual two-gate output from V, with arbitrary nonlinear reuse
            u2,v2=rng.choice(sorted(Vp)),rng.choice(sorted(Vp))
            a=rng.choice(sorted(Vp))^(u2&v2)
            assert E(C,2)<=wt((a^f)&C)
            tests+=1
    print(f"PASS weighted arbitrary-region and actual-gate tests={tests}",flush=True)

if __name__=='__main__':
    assert __debug__
    fixture(); cubic(); actual()
