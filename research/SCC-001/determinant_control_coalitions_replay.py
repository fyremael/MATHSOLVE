#!/usr/bin/env python3
"""Exact filtered cancellation coalition replay and sharp determinant row-expansion witness."""
from itertools import combinations, permutations
from random import Random
from collections import Counter
import json

def basis(xs):
    B={}
    for v in xs:
        for p,b in sorted(B.items(),reverse=True):
            if v>>p&1:v^=b
        if v:
            p=v.bit_length()-1
            for j in list(B):
                if B[j]>>p&1:B[j]^=v
            B[p]=v
    return tuple(B[p] for p in sorted(B,reverse=True))
def red(B,v):
    for b in B:v=min(v,v^b)
    return v
def rank(xs):return len(basis(xs))
def lin(xs,a):
    v=0
    for i,b in enumerate(xs):
        if a>>i&1:v^=b
    return v
def extend(B,xs):
    out=[]
    for x in xs:
        if red(B,x):out.append(x);B=basis((*B,x))
    return out
def kernel_reps(xs,images):
    B={};out=[]
    for x,v in zip(xs,images):
        for p,(b,w) in sorted(B.items(),reverse=True):
            if v>>p&1:v^=b;x^=w
        if v:B[v.bit_length()-1]=(v,x)
        else:out.append(x)
    return out
def model(m):
    n=m*m;N=1<<n;one=(1<<N)-1
    x=[sum(1<<a for a in range(N) if a>>i&1) for i in range(n)]
    mon=[one]
    for a in x:mon += [a&v for v in mon]
    def minor(I,J):
        f=0
        for P in permutations(J):
            f^=mon[sum(1<<(i*m+j) for i,j in zip(I,P))]
        return f
    M=[minor(I,J) for d in range(m+1) for I in combinations(range(m),d) for J in combinations(range(m),d)]
    return n,one,x,mon,minor,M
def degree(v,n):
    a=v
    for i in range(n):
        step=1<<i;mask=sum(1<<x for x in range(1<<n) if x&step)
        a^=(a<<step)&mask
    return max((x.bit_count() for x in range(1<<n) if a>>x&1),default=0)
def collapse(reps,P,I):
    B=basis(p&I for p in P)
    return kernel_reps(reps,[red(B,v&I) for v in reps])
def verify(m,rng,stats):
    n,one,x,mon,minor,M=model(m)
    for k in range(2,m+1):
        P=basis(v for i,v in enumerate(mon) if i.bit_count()<k)
        MP=basis((*P,*M))
        for trial in range(28):
            V=[one,*x];innov=[];span=P;controls=list(x)
            for gidx in range(9):
                # Mix affine and nonlinear controls; retain the actual history.
                u=lin(V,rng.randrange(1<<len(V))) if rng.randrange(3) else rng.choice(x)
                v=lin(V,rng.randrange(1<<len(V)))
                g=u&v
                if red(span,g):innov.append((g,u,v));span=basis((*span,g))
                V.append(g);controls.extend([u,v])
            reps=extend(P,V);h=rank(red(MP,v) for v in reps)
            assert len(reps)==len(innov)
            controls=list(set(c for c in controls if 0<degree(c,n)<k))
            for _ in range(10):
                a=rng.randrange(1<<n);Q=[];cost=0
                for q in rng.sample(controls,len(controls)):
                    d=degree(q,n)
                    if cost+d<k:Q.append(q);cost+=d
                    if rng.randrange(3)==0:break
                if not Q:continue
                I=one;Ks=[]
                for q in Q:
                    Iq=q if q>>a&1 else q^one
                    I&=Iq;Ks+=collapse(reps,P,Iq)
                assert I>>a&1 and degree(I,n)<=cost<k
                J=collapse(reps,P,I)
                assert all(red(basis((*P,*J)),v)==0 for v in Ks)
                R=rank(red(P,v) for v in Ks)
                assert R==rank(red(MP,v) for v in Ks)<=h
                assert rank(red(P,v) for v in J)==rank(red(MP,v) for v in J)
                chosen=[]
                for g,u,v in innov:
                    if u in Q or v in Q:
                        q,w=(u,v) if u in Q else (v,u)
                        chosen.append(g^(w if q>>a&1 else 0))
                assert rank(red(P,v) for v in chosen)==len(chosen)
                assert rank(red(MP,v) for v in chosen)==len(chosen)<=h
                stats["coalitions"]+=1;stats["collapse_directions"]+=len(Ks)
                stats["covered_innovations"]+=len(chosen)
                stats["multi_control_coalitions"]+=len(Q)>1
            stats["histories"]+=1
    # Actual row-expansion products: all cofactors have degree m-1.
    k=m;P=basis(v for i,v in enumerate(mon) if i.bit_count()<k);MP=basis((*P,*M))
    gs=[x[j]&minor(tuple(range(1,m)),tuple(i for i in range(m) if i!=j)) for j in range(m)]
    f=minor(tuple(range(m)),tuple(range(m)))
    assert lin(gs,(1<<m)-1)==f
    assert rank(red(P,v) for v in gs)==m
    assert rank(red(MP,v) for v in gs)==m-1
    for s in range(1,1<<m):
        Q=[j for j in range(m) if s>>j&1];G=[gs[j] for j in Q]
        assert rank(red(MP,v) for v in G)==min(len(Q),m-1)
        I=one
        for j in Q:I&=one^x[j]
        assert all((g&I)==0 for g in G)
        assert degree(I,n)==len(Q)
        stats["row_coalitions"]+=1
    return {"m":m,"high_directions":m,"hidden_directions":m-1}

if __name__=="__main__":
    rng=Random(20261209);stats=Counter()
    fixtures=[verify(m,rng,stats) for m in (2,3)]
    print(json.dumps({"status":"PASS","stats":dict(stats),"row_expansion":fixtures},indent=2))
