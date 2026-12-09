"""Seeded regression and exact independent recurrence control."""
from random import Random
from math import prod
from affine_continuation_sat import Circuit,basis,count,solve,width,compile_rows,reduce_coset

def brute(c):
    return sum(c.evaluate(x) for x in range(1<<c.n))

def dense_basis(n,rng):
    a=[1<<(i+1) for i in range(n)]
    for _ in range(12*n):
        i,j=rng.sample(range(n),2)
        a[i]^=a[j]
    assert len(basis(a))==n
    return a

def chain(n,rng):
    c=Circuit(n); x=dense_basis(n,rng); state=0
    for i in range(0,n,4):
        a,b,d,e=x[i:i+4]
        g=c.AND(a^state,b)
        h=c.AND(d^g,e)
        j=c.AND(a^h,b^d)
        k=c.AND(g^j,e^h)
        state=c.AND(k^d,a^j^state)
    c.out=state
    return c,x

def chain_count(n):
    # Independent 2-state recurrence, raw linear basis is bijective.
    M=[[0,0],[0,0]]
    for s in (0,1):
        for y in range(16):
            a,b,d,e=[y>>i&1 for i in range(4)]
            g=(a^s)&b; h=(d^g)&e; j=(a^h)&(b^d)
            k=(g^j)&(e^h); z=(k^d)&(a^j^s)
            M[s][z]+=1
    v=[1,0]
    for _ in range(n//4): v=[sum(v[i]*M[i][j] for i in (0,1)) for j in (0,1)]
    return v[1]

def wide(n,interleaved=False):
    c=Circuit(n); a=[1<<(2*i+1) for i in range(n//2)]
    b=[v<<1 for v in a]; h=len(a); out=0
    # Two passes: every raw input already observed, every input appears again.
    if not interleaved:
        g=[c.AND(a[i],b[i]) for i in range(h)]
        p=[c.AND(a[i],b[(i+1)%h]) for i in range(h)]
        for i in range(h): out^=c.AND(g[i],p[i])
    else:
        for i in range(h):
            g=c.AND(a[i],b[i]); p=c.AND(a[i],b[(i+1)%h])
            out^=c.AND(g,p)
    c.out=out
    return c

def forced_order(n):
    # Every gate consumes its immediate predecessor; the middle bridge is
    # the sole recipient of a prefix gate in the suffix operand list.
    c=Circuit(n)
    a=[1<<(2*i+1) for i in range(n//2)]
    b=[v<<1 for v in a]
    state=0
    for u,v in zip(a,b):
        state=c.AND(u^state,v)
    state=c.AND(state,a[0]^b[-1])
    for u,v in zip(a,b):
        state=c.AND(u^state,v)
    c.out=state
    for j,(u,v) in enumerate(c.gates):
        if j: assert (u|v)&(1<<(n+j))
    return c

def direct_state_check(c):
    # Independent truth enumeration of raw-prefix groups and their effective
    # suffix values. Each coset is counted once per raw-prefix pattern.
    a,M,F=compile_rows(c); t=len(c.gates)
    snapshots={}
    for x in range(1<<c.n):
        raw=a
        for j,col in enumerate(M):
            if x>>j&1: raw^=col
        z=raw
        for i in range(t+1):
            key=(i,raw&((1<<(2*i))-1))
            snapshots.setdefault(key,set()).add(z>>(2*i))
            if i<t and (z>>(2*i))&3==3: z^=F[i]
    def observe(i,W,states):
        expected={}
        for (j,_),group in snapshots.items():
            if j!=i: continue
            keys={reduce_coset(v,W) for v in group}
            assert len(keys)==1 and len(group)==1<<len(W)
            key=next(iter(keys))
            expected[key]=expected.get(key,0)+1
        assert expected==states
    count(c,observe=observe)
    return len(snapshots)

def determinant_controls():
    from determinant_rank_one_cancellation_replay import gaussian
    for m in (2,3,4):
        old=gaussian(m); c=Circuit(m*m)
        for a,b in old.gates: c.AND(a,b)
        c.out=old.out
        z,st,work=count(c)
        assert z==prod((1<<m)-(1<<i) for i in range(m))
        print("DET",m,c.n,len(c.gates),"solutions",z,"width",max(width(c)),"peak",max(s[3] for s in st),"transitions",work)

def main():
    rng=Random(20261209); tests=cuts=0
    for n in range(0,11):
        for t in (0,1,2,n,2*n,3*n):
            for _ in range(7):
                c=Circuit(n)
                for j in range(t): c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
                c.out=rng.getrandbits(n+t+1)
                z,stats,_,wit=solve(c)
                assert z==brute(c)
                assert (wit is None)==(z==0)
                if wit is not None: assert c.evaluate(wit)==1
                assert [s[2] for s in stats]==width(c)
                assert max(width(c))<=min(n,t)
                tests+=1;cuts+=len(stats)
    print("PASS random/degenerate exact counts and witnesses",tests,"cut certificates",cuts)
    groups=0
    for n in range(1,7):
        for _ in range(10):
            c=Circuit(n)
            for j in range(2*n): c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
            c.out=rng.getrandbits(3*n+1)
            groups+=direct_state_check(c)
    print("PASS independent full state histograms",60,"prefix groups",groups)
    for n in (4,8,12,16,32,64,128,256):
        c,x=chain(n,rng); z,stats,work,wit=solve(c)
        assert wit is not None and c.evaluate(wit)==1
        assert z==chain_count(n)
        if n<=16: assert z==brute(c)
        assert max(width(c))<=6 and max(s[3] for s in stats)<=32
        print("CHAIN",n,len(c.gates),"rank width",max(width(c)),"peak",max(s[3] for s in stats),"transitions",work,"raw mean weight",sum(v.bit_count() for v in x)/n)
    for n in (4,8,12,16):
        c=wide(n);d=wide(n,True); z,st,work=count(c)
        zz,ss,ww=count(d)
        assert z==zz==brute(c)==brute(d)
        assert st[n//2][3]==1<<n and max(width(c))==n
        assert max(width(d))<=5
        print("ORDER",n,"two-pass peak",max(s[3] for s in st),"transitions",work,"interleaved peak",max(s[3] for s in ss),"transitions",ww)
    for n in (32,64,128):
        assert max(width(wide(n)))==n and max(width(wide(n,True)))<=5
        print("ORDER polynomial rank certificate",n)
    for n in (4,8,12,16):
        c=forced_order(n); z,st,w=count(c)
        assert z==brute(c) and st[n//2][3]==1<<n
        assert max(width(c))==n
        print("FORCED ORDER",n,len(c.gates),"middle states",st[n//2][3],"transitions",w)
    for n in (32,64,128):
        assert max(width(forced_order(n)))==n
        print("FORCED ORDER polynomial rank certificate",n)
    try: count(wide(12),cap=10)
    except OverflowError: pass
    else: raise AssertionError("cap must not return a false answer")
    determinant_controls()
    print("PASS all continuation controls")
if __name__=="__main__": main()
