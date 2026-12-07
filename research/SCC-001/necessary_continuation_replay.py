#!/usr/bin/env python3
"""Replay necessary common continuation cosets and affine refinement charge."""
from random import Random
from collections import Counter,defaultdict
from itertools import product
import json

def basis(xs):
    b={}
    for x in xs:
        for p,y in sorted(b.items(),reverse=True):
            if x>>p&1:x^=y
        if x:
            p=x.bit_length()-1
            for q in list(b):
                if b[q]>>p&1:b[q]^=x
            b[p]=x
    return tuple(b[p] for p in sorted(b,reverse=True))
def red(b,x):
    for y in b:x=min(x,x^y)
    return x
def rank(xs):return len(basis(xs))
def parity(x):return x.bit_count()&1
def coord(n,i):return sum(((x>>i)&1)<<x for x in range(1<<n))
def affine(n):return [(1<<(1<<n))-1]+[coord(n,i) for i in range(n)]
def lin(v,m):
    z=0
    for i,a in enumerate(v):
        if m>>i&1:z^=a
    return z
def transpose(rows,width):return [sum(((r>>i)&1)<<j for j,r in enumerate(rows)) for i in range(width)]
def translate(f,h,n):return sum(((f>>(x^h))&1)<<x for x in range(1<<n))
def cls(f,n,A):return min(red(A,translate(f,h,n)) for h in range(1<<n))
def subspaces(n):
    levels=[{()}]
    for i in range(n):
        levels.append({basis((*S,v)) for S in levels[-1] for v in range(1,1<<n) if red(S,v)})
    return levels
def profile(labels,m,levels):
    out=[]
    for level in levels:
        best=len(set(labels))
        for A in level:
            cells=defaultdict(set)
            for y,P in enumerate(labels):
                k=sum(parity(a&y)<<i for i,a in enumerate(A))
                cells[k].add(P)
            best=min(best,max(map(len,cells.values())))
        out.append(best)
    return out

def check(n,m,t,rng,stats):
    N=n+m;V=affine(N);gates=[]
    for i in range(t):
        u=rng.randrange(1<<len(V));v=rng.randrange(1<<len(V))
        g=lin(V,u)&lin(V,v)
        gates.append((u,v,g));V.append(g)
    out=rng.randrange(1<<len(V));f=lin(V,out)
    X=(1<<n)-1
    pure=lambda g: all(((g>>(y<<n))&1)==((g>>((y<<n)|x))&1) for y in range(1<<m) for x in range(1<<n))
    I=[i for i,(_,_,g) in enumerate(gates) if pure(gates[i][2])]
    J=[i for i in range(t) if i not in I];s=len(J);j=len(I)
    raw=[];fb=[]
    for i in J:
        for u in gates[i][:2]:
            raw.append((u>>1)&X)
            fb.append(sum(((u>>(1+N+h))&1)<<k for k,h in enumerate(J)))
    cols=transpose(raw,n);L=basis(cols);r=len(L)
    Ymask=sum(1<<i for i in [0,*range(n+1,N+1),*(1+N+h for h in I)])
    R=[]
    for y in range(1<<m):
        R.append(sum(((lin(V,u&Ymask)>>(y<<n))&1)<<k for k,u in enumerate(u for i in J for u in gates[i][:2])))
    C=[red(L,v) for v in R]
    aX=(out>>1)&X
    for y in range(1<<m):
        for x in range(1<<n):
            w=lin(cols,x)^R[y];g=0
            for i in range(s):
                a=((w>>(2*i))&1)^parity(fb[2*i]&g)
                b=((w>>(2*i+1))&1)^parity(fb[2*i+1]&g)
                g|=(a&b)<<i
            ans=parity(aX&x)^((lin(V,out&Ymask)>>(y<<n))&1)^parity(g&sum(((out>>(1+N+h))&1)<<k for k,h in enumerate(J)))
            assert ans==((f>>((y<<n)|x))&1)
            stats["common_history_point_checks"]+=1
    fs=[(f>>(y<<n))&((1<<(1<<n))-1) for y in range(1<<m)]
    A=basis(affine(n));labels=[cls(fy,n,A) for fy in fs]
    for y in range(1<<m):
        for z in range(y):
            if C[y]==C[z]:
                assert labels[y]==labels[z]
                stats["equal_coset_checks"]+=1
    K=[h for h in range(1<<n) if all(translate(fy,h,n)^fy in (0,(1<<(1<<n))-1) for fy in fs)]
    assert len(K)==1<<rank(K)
    d=n-rank(K);assert d<=r
    Cbank=basis([affine(m)[0]]+transpose(C,2*s));ell=len(Cbank)-1
    Ay=basis(affine(m));a=len(Cbank)+len(Ay)-len(basis((*Cbank,*Ay)))-1
    assert ell<=2*s-r and a>=ell-j
    P=profile(labels,m,subspaces(m))
    assert P[a]<=1<<(ell-a)
    assert len(set(labels))<=1<<ell
    if len(set(labels))==1<<ell:
        constant=[u for u in Ay] # explicit full affine span below
        values=[0]
        for u in Ay:values += [z^u for z in values]
        common=[]
        for u in values:
            seen={};ok=True
            for y,p in enumerate(labels):
                b=(u>>y)&1
                if p in seen and seen[p]!=b:ok=False;break
                seen[p]=b
            if ok:common.append(u)
        aP=rank(common)-1
        assert j>=ell-aP
        stats["saturated_class_checks"]+=1
    stats["histories"]+=1
    stats["actual_gates"]+=t
    stats["pure_context_gates"]+=j
    stats["interleaved_pure_gates"]+=sum(any(h<i for h in J) for i in I)
    stats["profile_checks"]+=1

def fixture(q,stats):
    m=2*q;labels=[sum(int((y>>(2*i)&3)==3)<<i for i in range(q)) for y in range(1<<m)]
    levels=subspaces(m)
    P=profile(labels,m,levels)
    # Squared form of the average lower bound; avoid floating arithmetic.
    for a,v in enumerate(P):
        assert v*v*(1<<a)>=1<<(2*q)
    for a,level in enumerate(levels):
        for A in level:
            cells=defaultdict(set)
            for y,p in enumerate(labels):
                z=sum(parity(u&y)<<i for i,u in enumerate(A))
                cells[z].add(p)
            tot=sum(map(len,cells.values()))
            assert tot*tot>=1<<(2*q+a)
            stats["affine_partition_checks"]+=1
    # Explicit target with q data triples: a_i (b_i + c_i u_i v_i).
    # Polar labels are distinct, and their common radical is zero.
    n=3*q;polars=[]
    for y in range(1<<m):
        p=labels[y];rows=[0]*n
        for i in range(q):
            a,b,c=3*i,3*i+1,3*i+2
            rows[a]|=1<<b;rows[b]|=1<<a
            if p>>i&1:rows[a]|=1<<c;rows[c]|=1<<a
        polars.append(tuple(rows))
    assert len(set(polars))==1<<q and rank(r for P0 in polars for r in P0)==n
    for x in range(1<<n):
        for y in range(1<<m):
            expected=0;computed=0
            for i in range(q):
                a,b,c=[(x>>(3*i+h))&1 for h in range(3)]
                u,v=[(y>>(2*i+h))&1 for h in range(2)]
                expected^=(a&b)^(a&c&u&v)
                h=u&v;g=c&h;computed^=a&(b^g)
            assert expected==computed
            stats["explicit_witness_points"]+=1
    return {"blocks":q,"profile":P,"data_gate_minimum":2*q,"context_gates_at_minimum":q,"no_context_gate_lower":(5*q+1)//2}

if __name__=="__main__":
    rng=Random(202612068);stats=Counter()
    for n,m in product(range(1,4),repeat=2):
        for _ in range(24):check(n,m,rng.randrange(0,7),rng,stats)
    print(json.dumps({"status":"PASS","stats":dict(stats),"fixtures":[fixture(q,stats) for q in range(1,4)],"final_stats":dict(stats)},indent=2))
