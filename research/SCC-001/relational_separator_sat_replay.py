"""Differential counts, separator algebra, dense tree controls."""
from random import Random
from affine_continuation_sat import Circuit,basis,span
from affine_continuation_sat_replay import brute,dense_basis,forced_order
from relational_separator_sat import *

def tree_circuit(h,rng,dense=True):
    # Top-down first pass; bottom-up second pass. The input is a
    # dense invertible transformation of independent local pairs.
    n=2*h;c=Circuit(n);X=dense_basis(n,rng) if dense else [1<<(i+1) for i in range(n)]
    g=[];q={}
    for i in range(h):
        a,b=X[2*i:2*i+2]
        g.append(c.AND(a^(g[(i-1)//2] if i else 0),b))
    for i in reversed(range(h)):
        a,b=X[2*i:2*i+2]
        q[i]=c.AND(a^g[i],b^q.get(2*i+1,0)^q.get(2*i+2,0))
    c.out=q[0]
    def build(i):
        tr=(i,2*h-1-i)
        for j in (2*i+1,2*i+2):
            if j<h:tr=(tr,build(j))
        return tr
    return c,(build(0),2*h)

def tree_count(h):
    # independent conditional recurrence for original coordinate tree
    memo={}
    for i in reversed(range(h)):
        for p in (0,1):
            ans=[0,0]
            for a in (0,1):
                for b in (0,1):
                    g=(a^p)&b
                    L=memo.get((2*i+1,g),(1,0))
                    R=memo.get((2*i+2,g),(1,0))
                    for j in (0,1):
                        for k in (0,1):
                            q=(a^g)&(b^j^k)
                            ans[q]+=L[j]*R[k]
            memo[i,p]=ans
    return memo[0,0][1]

def grid_circuit(k):
    n=k*k;c=Circuit(n);out=0;edges=[]
    for i in range(k):
        for j in range(k):
            u=i*k+j
            for v in ([u+1] if j+1<k else [])+([u+k] if i+1<k else []):
                edges.append((u,v));out^=c.AND(1<<(u+1),1<<(v+1))
    c.out=out;return c,edges

def quadratic_count(n,edges):
    # Exact independent count via sequential quadratic elimination.
    # Summing over x,y with coefficient 1 gives a signed contribution
    # 2*(-1)^(a(z)b(z)+q(z)).
    rows=[0]*n;lin=const=0;factor=1
    for i,j in edges:rows[i]^=1<<j;rows[j]^=1<<i
    live=(1<<n)-1
    while any(rows[i]&live for i in range(n) if live>>i&1):
        i=next(i for i in range(n) if live>>i&1 and rows[i]&live)
        j=((rows[i]&live)&-(rows[i]&live)).bit_length()-1
        live^=(1<<i)|(1<<j);a=rows[i]&live;b=rows[j]&live
        ai=lin>>i&1;bj=lin>>j&1
        const^=ai&bj
        lin^=(a if bj else 0)^(b if ai else 0)^(a&b)
        for u in range(n):
            if live>>u&1:
                rows[u]^=((b if a>>u&1 else 0)^(a if b>>u&1 else 0))&~(1<<u)
        factor*=2
    sign=0 if lin&live else (-1 if const else 1)*factor*(1<<live.bit_count())
    return ((1<<n)-sign)//2

def exact_small_width(F):
    # Exponential oracle only for finite heuristic comparison.
    m=len(F);full=(1<<m)-1;spans=[basis(f[0]) for f in F]
    ranks=[len(basis(v for j in range(m) if mask>>j&1 for v in spans[j]))
           for mask in range(full+1)]
    cut=[ranks[mask]+ranks[full^mask]-ranks[full] for mask in range(full+1)]
    best=[0]*(full+1)
    for mask in range(1,full+1):
        if mask&(mask-1)==0:best[mask]=cut[mask];continue
        lo=mask&-mask;a=(mask-1)&mask;z=1000000
        while a:
            if a&lo:z=min(z,max(cut[mask],best[a],best[mask^a]))
            a=(a-1)&mask
        best[mask]=z
    return best[full]

def raw_support_edges(c):
    edges=set();mask=(1<<c.n)-1
    for a,b in c.gates:
        x=((a|b)>>1)&mask
        vs=[i for i in range(c.n) if x>>i&1]
        edges.update((i,j) for i in vs for j in vs if i<j)
    return len(edges)

def main():
    rng=Random(20261210)
    for n in range(1,9):
        for _ in range(50):
            A=basis(rng.getrandbits(n) for _ in range(rng.randrange(n+1)))
            B=basis(rng.getrandbits(n) for _ in range(rng.randrange(n+1)))
            C=intersection(A,B)
            assert set(span(C))==set(span(A))&set(span(B))
    print("PASS 400 exhaustive subspace intersection checks",flush=True)
    cases=0; misses=0; worst=0
    for n in range(9):
        for t in (0,1,4,8):
            for _ in range(6):
                c=Circuit(n)
                for j in range(t):c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
                c.out=rng.getrandbits(n+t+1)
                tr,w=greedy_tree(factors(c));z,x,s=contract(c,tr)
                ids=list(range(t+1));rng.shuffle(ids)
                zz,y,ss=contract(c,balanced(ids))
                assert z==zz==brute(c)
                assert (x is None)==(y is None)==(z==0)
                if t<=8:
                    opt=exact_small_width(factors(c))
                    assert s["width"]>=opt and ss["width"]>=opt
                    misses+=int(s["width"]>opt)
                    worst=max(worst,s["width"]-opt)
                cases+=1
    print("PASS",cases,"random circuits, two trees and exact optimum; greedy misses",misses,"max gap",worst,flush=True)
    for h in (1,3,7,15,31,63):
        c,known=tree_circuit(h,rng);expected=tree_count(h)
        z,x,s=contract(c,known,cap=6);assert z==expected
        if h<=7:assert z==brute(c)
        tr,w=greedy_tree(factors(c));zz,y,ss=contract(c,tr,cap=10)
        assert zz==z and w==(len(c.gates))**2
        if h<=31:
            sparse,_=tree_circuit(h,rng,dense=False)
            st,sw=greedy_tree(factors(sparse));assert st==tr and sw==w
        print("TREE",h,"known",s,"discovered",ss,"rank tests",w,
              "raw support pairs",raw_support_edges(c),"of",c.n*(c.n-1)//2,flush=True)
    for h in (127,):
        c,known=tree_circuit(h,rng);z,x,s=contract(c,known,cap=6)
        assert z==tree_count(h)
        print("TREE supplied certificate",h,s,flush=True)
    for n in (4,8,16,32):
        c=forced_order(n);tr,w=greedy_tree(factors(c));z,x,s=contract(c,tr,cap=10)
        if n<=16:assert z==brute(c)
        print("FORCED",n,s,"rank tests",w,flush=True)
    for k in (2,3,4,5):
        c,edges=grid_circuit(k);tr,w=greedy_tree(factors(c));z,x,s=contract(c,tr,cap=14)
        assert z==quadratic_count(c.n,edges)
        if k<=3:assert z==brute(c)
        print("GRID",k,s,"rank tests",w,flush=True)
    c,_=grid_circuit(3)
    try:contract(c,balanced(list(range(len(c.gates)+1))),cap=0)
    except OverflowError:pass
    else:raise AssertionError("cap")
    try:contract(c,(0,0))
    except ValueError:pass
    else:raise AssertionError("invalid factor tree")
    print("PASS relational separator replay",flush=True)
if __name__=="__main__":main()
