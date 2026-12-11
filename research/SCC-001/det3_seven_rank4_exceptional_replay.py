#!/usr/bin/env python3
"""Det3 seven-AND rank-four d=3: exact exceptional-cell geometry and flag census."""
from itertools import combinations, permutations, product
from collections import Counter
import json

def par(x):return x.bit_count()&1

def basis(xs):
    B={}
    for v in xs:
        while v:
            k=v.bit_length()-1
            if k in B:v^=B[k]
            else:B[k]=v;break
    return tuple(B[k] for k in sorted(B,reverse=True))

def rank(xs):return len(basis(xs))

def span(B):
    A=[0]
    for b in B:A += [a^b for a in A]
    return A

def lin(B,a):
    z=0
    for i,b in enumerate(B):
        if a>>i&1:z^=b
    return z

def canon(a,b):return tuple(sorted((a,b,a^b)))

def mrank(a):return rank((a>>(3*i))&7 for i in range(3))

H=[tuple(3*i+p[i] for i in range(3)) for p in permutations(range(3))]
Hperm=[P for h in H for P in permutations(h)]

def contract(a,b):
    z=0
    for i,j,k in Hperm:
        if (a>>i&1) and (b>>j&1):z^=1<<k
    return z

def cubic(B):
    return sum(par(contract(a,b)&c)<<i for i,(a,b,c) in enumerate(combinations(B,3)))

def cubic_support(B):
    return rank(sum(par(contract(a,b)&c)<<i for i,(b,c) in enumerate(combinations(B,2))) for a in B)

def annihilator(S):
    return basis(x for x in range(512) if not any(par(x&a) for a in S))

def degree(t,n):
    A=list(t)
    for i in range(n):
        for x in range(1<<n):
            if x>>i&1:A[x]^=A[x^(1<<i)]
    return max((x.bit_count() for x,v in enumerate(A) if v),default=-1)

def orbits():
    G=[]
    for i,j in permutations(range(3),2):
        for tr in (0,1):
            C=[1<<k for k in range(9)]
            for k in range(3):
                C[3*i+k if not tr else 3*k+i]^=1<<(3*j+k if not tr else 3*k+j)
            G.append(C)
    G.append([1<<(3*j+i) for i in range(3) for j in range(3)])
    maps=[[lin(C,x) for x in range(512)] for C in G]
    unseen={canon(a,b) for a,b in combinations(range(1,512),2)}
    assert len(unseen)==43435
    out=[]
    while unseen:
        p=min(unseen);unseen.remove(p);Q=[p]
        for a,b,c in Q:
            for M in maps:
                q=canon(M[a],M[b])
                if q in unseen:unseen.remove(q);Q.append(q)
        out.append((p[:2],len(Q)))
    assert len(out)==14 and sum(s for _,s in out)==43435
    return out

def subspaces(n,k):
    # Unique reduced-echelon representatives with highest-index pivots.
    for piv in combinations(range(n),k):
        free=[(i,j) for i,p in enumerate(piv) for j in range(p) if j not in piv]
        for a in range(1<<len(free)):
            B=[1<<i for i in piv]
            for h,(i,j) in enumerate(free):
                if a>>h&1:B[i]|=1<<j
            yield tuple(B)

def volume(B,n):
    return sum((rank(sum((a>>j&1)<<k for k,j in enumerate(I)) for a in B)==len(B))<<i for i,I in enumerate(combinations(range(n),len(B))))

def coordinates(x,B):
    return sum(par(x&a)<<i for i,a in enumerate(B))

def geometry(stats):
    D={volume(B,7):B for B in subspaces(7,3)}
    assert 0 not in D and len(D)==11811
    info=[];special=[];radical=[]
    for p,size in orbits():
        B=annihilator(p);assert len(B)==7
        W=span(B);H=cubic(B);support=cubic_support(B);rad=7-support
        assert H and support>3 and H not in D
        R=[i for i,x in enumerate(W) if mrank(x)==1]
        L=basis(W[i] for i in R);assert len(L)>=5
        deg=degree([int(mrank(x)==2) for x in span(L)],len(L))
        assert deg>=4
        hL=cubic(L)
        rec={"plane":p,"size":size,"radical":rad,"rank1_points":len(R),"rank1_span":len(L),"rank2_degree_on_span":deg,"cubic_nonzero_on_span":bool(hL)}
        if not hL:
            special.append(p)
            assert p==(10,19) and size==98 and rad==0
            for l in range(1,128):
                j=l.bit_length()-1
                T=[lin(B,(1<<i)^(((l>>i)&1)<<j)) for i in range(7) if i!=j]
                assert len(T)==6 and cubic_support(T)>3
                stats["special_hyperplanes"]+=1
        if rad:
            radical.append(p)
            pairs=[(U,D[H^v]) for v,U in D.items() if v<(H^v) and (H^v) in D]
            rec["two_volume_decompositions"]=len(pairs)
            for U,V in pairs:
                for a,b in product(range(8),repeat=2):
                    assert any(coordinates(x,U)!=a and coordinates(x,V)!=b for x in R)
                    stats["affine_cover_checks"]+=1
            stats["decompositions"]+=len(pairs)
            assert len(pairs)==(10 if p==(1,2) else 0)
        info.append(rec)
    assert special==[(10,19)] and radical==[(1,2),(1,10)]
    assert stats["special_hyperplanes"]==127 and stats["decompositions"]==10 and stats["affine_cover_checks"]==640
    return info

def arithmetic(stats):
    # a<=9 from weight <=6 and dim K0=3, normalized exponent <=7.
    S=[s*2**i for i in range(1,8) for s in (-1,1)]
    assert not any(l+x==11 for l in (-1,1) for x in S)
    found=set()
    for l,x,y in product((-1,1),S,S):
        if l+x+y==11:found.add(tuple(sorted((abs(x),abs(y)))))
        stats["two_low_arithmetic"]+=1
    assert found=={(2,8),(4,8),(4,16)}
    # Low amplitudes: on a cell with two lows exactly one signed unit occurs.
    for A,B in ((4,8),(4,16)):
        for l,x,y in product((-1,1),(0,-A,A),(0,-B,B)):
            if x or y:assert abs(l+x+y)>=3
            if l+x+y==3:assert abs(x)==A
            stats["two_high_pointwise"]+=1
    for l,x in product((-1,1),(0,-2,2)):
        if l+x in (-1,1) and x:assert (x<0)==(l+x==-1)
        if l+x==3:assert x==2
    # With three low packets their signed sums at zero are odd, in [-3,3].
    found={(l,x) for l in (-3,-1,1,3) for x in S if l+x==11}
    assert found=={(3,8)}
    assert 8-3>3 and 4+1+2+2<11

def flag_completions(stats):
    J=(0,7,25,30);high=31
    # Three disjoint low groups 1,6,24 and their xor.
    assert {high^j for j in J}=={1,6,24,31}
    U={tuple(sorted({j^x^y for j in J for x in (0,a) for y in (0,b)}))
       for a,b in combinations(range(64),2)}
    U=[u for u in U if len(u)==16]
    assert len(U)==35
    hist=Counter()
    for u in U:
        cells=sorted({tuple(sorted(high^x^j for j in J)) for x in u})
        assert len(cells)==4
        bad=[]
        for C in cells:
            w=sorted(x.bit_count() for x in C)
            # Every cell with a weight >=4 label requires three LOW candidates.
            if w[-1]>=4 and w[2]>2:bad.append(tuple(w))
            stats["flag_cells"]+=1
        assert bad
        hist[len(bad)]+=1
        stats["flag_completions_excluded"]+=1
    assert stats["flag_completions_excluded"]==35 and stats["flag_cells"]==140
    return dict(hist)

if __name__=="__main__":
    assert __debug__
    stats=Counter()
    info=geometry(stats);arithmetic(stats);bad=flag_completions(stats)
    print(json.dumps({"status":"PASS","scope":"rank four d=3 only","constraint_planes":43435,"orbits":info,"three_plane_volumes":11811,"stats":dict(stats),"bad_cells_per_completion":bad},indent=2))
