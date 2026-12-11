#!/usr/bin/env python3
"""Seven-AND det3: signed Gauss packet support and exceptional-value regression."""
from itertools import product
from random import Random
from collections import Counter
import json

def basis(xs):
    B={}
    for v in xs:
        for p,w in sorted(B.items(),reverse=True):
            if v>>p&1:v^=w
        if v:
            p=v.bit_length()-1
            for j in list(B):
                if B[j]>>p&1:B[j]^=v
            B[p]=v
    return tuple(B[p] for p in sorted(B,reverse=True))
def rank(xs):return len(basis(xs))
def red(B,v):
    for b in B:v=min(v,v^b)
    return v
def span(B):
    E=[0]
    for b in B:E += [x^b for x in E]
    return E
def lin(B,x):
    y=0
    for i,b in enumerate(B):
        if x>>i&1:y^=b
    return y
def extend(B,vs):
    O=[]
    for v in vs:
        if red(B,v):O.append(v);B=basis((*B,v))
    return O
def polar(a,b):
    return sum((a>>i&1)*(b>>(i^1)&1) for i in range(14))&1
def degree(v):
    v=list(v);n=(len(v)-1).bit_length()
    for i in range(n):
        for x in range(len(v)):
            if x>>i&1:v[x]^=v[x^(1<<i)]
    return max((x.bit_count() for x,c in enumerate(v) if c),default=-1)
def target(stats):
    W=[1-2*int(rank((x>>(3*i))&7 for i in range(3))==3) for x in range(512)]
    for s in (1,2,4,8,16,32,64,128,256):
        for i in range(0,512,2*s):
            for j in range(i,i+s):
                a,b=W[j],W[j+s];W[j]=a+b;W[j+s]=a-b
    for x,v in enumerate(W):
        assert v%4==0 and v//4==[44,12,-4,4][rank((x>>(3*i))&7 for i in range(3))]
        stats["target_coefficients"]+=1
    P=[0]+[s*(1<<e) for e in range(15) for s in (-1,1)]
    for a,b in product(P,repeat=2):
        assert abs(a+b)!=44
        stats["two_packet_arithmetic"]+=1
    for a,b,c in product((0,-4,4),repeat=3):
        for h in P:
            if abs(a+b+c+h)==44:
                assert abs(h)==32 and a==b==c and abs(a)==4 and (a>0)==(h>0)
            stats["three_low_arithmetic"]+=1
def sample(kappa,d,rng,stats):
    while True:
        D=[rng.randrange(1<<j) for j in range(7) for _ in range(2)]
        if rank(D)==kappa:break
    U=basis(D)
    KD=basis(x for x in range(1<<14) if lin(D,x)==0)
    assert len(KD)==14-kappa
    while True:
        K0=basis(rng.sample(span(KD)[1:],d))
        if len(K0)==d:break
    K=list(K0)
    while len(K)<5:
        v=rng.randrange(1<<14)
        if red(basis(lin(D,x) for x in K),lin(D,v)):K.append(v)
    J=basis(lin(D,x) for x in K)
    assert len(J)==5-d
    C=extend(J,U);B=extend(K0,KD)
    e=len(C);n=len(B)
    assert e==kappa-5+d and n==9-e
    A=rng.randrange(64);phase=rng.randrange(1<<14);const=rng.randrange(2)
    def Q(x):
        return const^((phase&x).bit_count()&1)^ (sum((x>>(2*i)&1)*(x>>(2*i+1)&1) for i in range(7))&1)
    flags={lin(D,z):z for z in range(1<<14)}
    translates={lin(D,h):h for h in span(K)}
    for c in span(C):
        z0=flags[c];Z=[z0^v for v in span(B)]
        cell=[I^A for I in span(U) if red(J,I)==red(J,c)]
        assert len(cell)==1<<(5-d)
        for I in cell:
            w=I.bit_count();h=translates[I^A^c]
            mask=sum(3<<(2*i) for i in range(6) if I>>i&1)
            b=rank(v&mask for v in KD);p=rank(v&mask for v in K0)
            R=basis(v for v in span(K0) if not(v&mask))
            dim=len(R);assert dim==d-p
            rr=rank(sum(polar(v,u)<<i for i,u in enumerate(R)) for v in R)
            assert rr%2==0
            exp=w+dim-rr//2
            S={}
            for i,z in enumerate(Z):
                val=(1<<w)*sum(1-2*Q(z^h^v) for v in span(K0) if not((z^h^v)&mask))
                if val:S[i]=val
            if S:
                assert all(abs(v)==1<<exp for v in S.values())
                origin=next(iter(S));T=basis(i^origin for i in S)
                assert len(S)==1<<len(T)
                codim=n-len(T)
                assert codim<=b-p+dim-rr<=2*exp-d
                assert degree(int(S[origin^v]<0) for v in span(T))<=2
                if d==3:
                    assert exp>=2
                    if exp==2:assert codim<=1
                    if exp==3:assert codim<=3
                    if exp==5:assert codim<=7
                stats["nonzero_gauss_packets"]+=1
            stats["packet_checks"]+=1
        stats["syndrome_cells"]+=1
    stats[f"rank_{kappa}_d_{d}"]+=1

if __name__=="__main__":
    stats=Counter();target(stats);rng=Random(20261211)
    for k in range(3,7):
        for d in (3,4,5):
            for _ in range(4):sample(k,d,rng,stats)
    print(json.dumps({"status":"PASS","stats":dict(stats)},indent=2))
