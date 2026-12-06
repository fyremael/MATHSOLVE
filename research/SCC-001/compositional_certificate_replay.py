#!/usr/bin/env python3
"""Exact replay of rank-tight frame, join, safe saturation and tensor schemas."""
from itertools import product
from random import Random
from collections import deque,Counter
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
def rem(b,x):
    for y in b:x=min(x,x^y)
    return x
def contained(a,b):return all(rem(b,x)==0 for x in a)
def elements(b):
    a=[0]
    for x in b:a += [y^x for y in a]
    return a
def coords(n):
    one=(1<<(1<<n))-1
    return one,[sum(1<<x for x in range(1<<n) if x>>i&1) for i in range(n)]
def successors(V):
    a=elements(V);seen={}
    for i,u in enumerate(a):
        for v in a[:i]:
            g=u&v
            r=rem(V,g)
            if r and r not in seen:seen[r]=(u,v)
    return [(basis((*V,u&v)),(u,v)) for u,v in seen.values()]
def replay(S,cert):
    initial=len(S);count=0
    for u,v in cert:
        assert rem(S,u)==rem(S,v)==0
        g=u&v
        if rem(S,g):
            S=basis((*S,g));count+=1
    assert count==len(S)-initial
    return S,count
def saturate(V,W):
    assert contained(V,W)
    cert=[]
    while True:
        old=V
        for T,(u,v) in successors(V):
            if rem(W,u&v)==0 and rem(V,u&v):
                cert.append((u,v));V=basis((*V,u&v))
        if V==old:return V,cert
def meet(A,B):return basis(x for x in elements(A) if not rem(B,x))

def exhaustive(stats):
    one,x=coords(3);V=basis([one]+x)
    # All 67 subspaces of the four-dimensional quotient B_3/V.
    universe={V};q=deque([V])
    while q:
        S=q.popleft()
        for a in range(256):
            T=basis((*S,a))
            if T not in universe:universe.add(T);q.append(T)
    assert len(universe)==67
    # Independent BFS over actual products, not the saturation rule.
    reach={V:[]};q=deque([V])
    while q:
        S=q.popleft()
        for T,gate in successors(S):
            if T not in reach:reach[T]=reach[S]+[gate];q.append(T)
    stats["all_three_bit_interfaces"]=len(universe)
    stats["reachable_three_bit_interfaces"]=len(reach)
    for W in universe:
        S,c=saturate(V,W)
        all_inside=[T for T in reach if contained(T,W)]
        assert S in reach and all(contained(T,S) for T in all_inside)
        assert (S==W)==(W in reach)
        assert replay(V,c)==(S,len(S)-len(V))
        # Closure is greatest reachable subspace, not merely a maximal one.
        stats["safe_saturation_checks"]+=1
    for W,c in reach.items():
        for S in universe:
            T,paid=replay(S,c)
            assert T==basis((*S,*W)) and paid==len(T)-len(S)
            stats["arbitrary_frame_checks"]+=1
        for U,d in reach.items():
            T,paid=replay(W,d)
            assert T==basis((*W,*U)) and T in reach
            assert len(c)+paid==len(T)-len(V)
            M=meet(W,U);N,_=saturate(V,M)
            assert N in reach and contained(N,M)
            assert all(contained(X,N) for X in reach if contained(X,M))
            stats["join_and_internal_meet_checks"]+=1
    a,b,c=x;W1=basis((*V,a&b,a&b&c));W2=basis((*V,a&c,a&b&c))
    M=meet(W1,W2);assert M==basis((*V,a&b&c))
    assert W1 in reach and W2 in reach and M not in reach
    assert saturate(V,M)[0]==V
    stats["meet_counterexample"]=1

def tensor_fixture(blocks,rng,stats):
    n=sum(blocks);one,x=coords(n);local=[];start=0
    for size in blocks:
        # A unital local bank including all its coordinate functions.
        allmon=[]
        for a in range(1<<size):
            m=one
            for i in range(size):
                if a>>i&1:m&=x[start+i]
            allmon.append(m)
        bank=basis([one]+x[start:start+size]+[v for v in allmon if rng.randrange(2)])
        # Extend 1 to a basis (the canonical elimination basis need not contain it).
        b=[one]
        for v in bank:
            if len(basis((*b,v)))>len(b):b.append(v)
        local.append(b);start+=size
    S=basis(v for b in local for v in b)
    initial=len(S);B=local[0];total=0
    for C in local[1:]:
        before=len(S);gates=[(u,v) for u in B[1:] for v in C[1:]]
        S,cost=replay(S,gates)
        assert cost==(len(B)-1)*(len(C)-1)
        assert len(S)-before==cost
        B=[u&v for u in B for v in C]
        assert B[0]==one and len(basis(B))==len(B)
        total+=cost
        stats["tensor_merge_checks"]+=1
    from math import prod
    target=prod(map(len,local))
    assert len(B)==target and S==basis(B)
    assert total==target-1-sum(len(b)-1 for b in local)
    assert total==len(S)-initial
    stats["tensor_family_checks"]+=1

def hidden_fixture(n):
    one,x=coords(n);V=basis([one]+x);g=x[0];cert=[]
    for a in x[1:]:
        cert.append((g,a));g&=a
    W,cost=replay(V,cert);interface=basis((*V,g))
    assert cost==n-1 and len(interface)-len(V)==1
    assert contained(interface,W)
    # Independent degree calculation from the truth table.
    values=[g>>a&1 for a in range(1<<n)]
    for i in range(n):
        for a in range(1<<n):
            if a>>i&1:values[a]^=values[a^(1<<i)]
    assert max(a.bit_count() for a,v in enumerate(values) if v)==n
    return {"n":n,"rank_gap":1,"actual_cost":cost,"private_dimension":n-2}

def full_bank(n):
    one,x=coords(n);S=basis([one]+x);cert=[];bank=[one]
    for a in x:
        cert.extend((a,v) for v in bank[1:])
        bank += [a&v for v in bank]
    W,cost=replay(S,cert)
    assert len(W)==1<<n and cost==(1<<n)-n-1
    return {"n":n,"dimension":len(W),"gates":cost}

if __name__=="__main__":
    stats=Counter();exhaustive(stats);rng=Random(202612067)
    for blocks in [(1,1),(1,2),(2,2),(1,2,2),(2,2,2),(3,3),(1,1,1,1,1,1)]:
        for _ in range(12):tensor_fixture(blocks,rng,stats)
    print(json.dumps({"status":"PASS","stats":dict(stats),"full_banks":[full_bank(n) for n in range(1,8)],"hidden_interfaces":[hidden_fixture(n) for n in range(3,9)]},indent=2))
