#!/usr/bin/env python3
"""Exact finite replay of terminal dual rank and weighted collapse."""
from itertools import combinations
from random import Random
from target_ideal_replay import Space, kernel, affine
from fourier_fibre_replay import parity

def require(ok,msg):
    if not ok:raise AssertionError(msg)

def span(B):
    out=[0]
    for b in B:out += [v^b for v in out]
    return out

def brank(rows,base):
    return len(Space(sum(parity(y&combine(rows,x))<<j for j,y in enumerate(base)) for x in base))

def combine(rows,x):
    z=0
    while x:
        b=x&-x;x^=b;z^=rows[b.bit_length()-1]
    return z

def classification():
    forms=terminal=retention=0
    for d in range(1,5):
        U=list(range(0,1<<d,2))
        planes={tuple(sorted(span(Space([u,v])))) for u in U for v in U if u or v}
        bases=[list(Space(P)) for P in planes]
        for mat in range(1<<(d*d)):
            rows=[(mat>>(i*d))&((1<<d)-1) for i in range(d)]
            zero=all(not brank(rows,P) for P in bases)
            expected=all(not (row&~1) for row in rows[1:])
            require(zero==expected,"terminal classification")
            forms+=1
            if not zero:continue
            r=len(Space(rows));require(r<=2,"initial rank ceiling")
            ranks=[brank(rows,list(Space([1,u]))) for u in U]
            require(2*sum(ranks)>=r*len(U),"weighted retention")
            for j in range(1,r+1):
                require(4*sum(k>=j for k in ranks)>=len(U),"token retention")
                retention+=1
            terminal+=1
    print("bilinear forms",forms,"terminal forms",terminal,"rank token checks",retention,flush=True)

def linear_and_weighted():
    rng=Random(291126);linear=aggregates=coverage=0
    for d in range(1,12):
        U=list(range(0,1<<d,2))
        for _ in range(24):
            y=rng.randrange(256);rows=[y]+[0]*(d-1)
            require(all(len(Space(combine(rows,x) for x in Space([1,u])))==int(bool(y)) for u in U),"linear rank")
            linear+=1
            mats=[]
            for i in range(12):
                c=rng.randrange(2);L=rng.randrange(1<<(d-1))<<1
                R=rng.randrange(1<<(d-1))
                rows=[c|L]+[(R>>j)&1 for j in range(d-1)]
                mats.append(rows)
            ranks=[len(Space(M)) for M in mats];weights=[rng.randrange(1,100) for _ in mats]
            total=sum(w*r for w,r in zip(weights,ranks))
            # Coverage is a nontrivial monotone submodular aggregator.
            tokens=[[rng.randrange(1,1<<20) for j in range(r)] for r in ranks]
            allcov=0
            for row in tokens:
                for mask in row:allcov|=mask
            val=cov=0
            for u in U:
                rr=[brank(M,list(Space([1,u]))) for M in mats]
                val+=sum(w*r for w,r in zip(weights,rr))
                cv=0
                for row,r in zip(tokens,rr):
                    for mask in row[:r]:cv|=mask
                cov+=cv.bit_count()
            require(2*val>=len(U)*total,"weighted aggregate")
            require(4*cov>=len(U)*allcov.bit_count(),"submodular coverage aggregate")
            aggregates+=1;coverage+=1
    print("linear maps",linear,"weighted aggregates",aggregates,"coverage aggregates",coverage,flush=True)

def reachable():
    rng=Random(291126);histories=gates=completions=0
    for n in (2,3,4):
        N=1<<n;A=affine(n);basis=list(kernel(Space(1<<i for i in range(N)),lambda v:sum(parity(v&a)<<j for j,a in enumerate(A))))
        W=span(basis)
        if n<=3:
            duals={tuple(sorted(span(Space([u,v])))) for u in W for v in W if u or v}
        else:
            duals={tuple(sorted(span(Space([rng.choice(W[1:]),rng.choice(W)])))) for _ in range(12)}
        for S in sorted(duals):
            P=list(Space(S));H={v for v in range(1<<N) if all(not parity(v&u) for u in P)}
            V=set(span(A))
            while V!=H:
                vals=sorted(V);g=None
                if n==4:
                    for _ in range(5000):
                        w=rng.choice(vals)&rng.choice(vals)
                        if w in H and w not in V:g=w;break
                if g is None:g=next((a&b for a in vals for b in vals if a&b in H and a&b not in V),None)
                require(g is not None,"safe reachability")
                V|={a^g for a in V};gates+=1
            require(len(V)==1<<(N-len(P)),"reachable codimension")
            vals=sorted(V)
            # Every possible nonzero quotient target (one or three)
            # must be accessible in one gate. Find products directly.
            synd=lambda x:sum(parity(x&u)<<i for i,u in enumerate(P))
            missing=set(range(1,1<<len(P)))
            for _ in range(5000):
                a,b=rng.choice(vals),rng.choice(vals);s=synd(a&b)
                missing.discard(s)
                if not missing:break
            if missing:
                for a in vals:
                    for b in vals:
                        missing.discard(synd(a&b))
                        if not missing:break
                    if not missing:break
            require(not missing,"all terminal quotient classes reached by one gate")
            completions+=(1<<len(P))-1;histories+=1
    print("reachable late states",histories,"safe gates",gates,"one-gate terminal quotient classes",completions,flush=True)

if __name__=="__main__":
    classification();linear_and_weighted();reachable();print("PASS")
