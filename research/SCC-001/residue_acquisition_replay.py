#!/usr/bin/env python3
"""Exact joint residue evaluator, coefficient lattice, and cubic inverse-chain fixtures."""
from collections import defaultdict
from math import comb
from random import Random
import json
from common_gauge_residue_replay import parity,rank,lin,walsh

def mobius(a,binary=False):
    a=list(a)
    for i in range((len(a)-1).bit_length()):
        for x in range(len(a)):
            if x>>i&1:
                if binary:a[x]^=a[x^(1<<i)]
                else:a[x]-=a[x^(1<<i)]
    return a

def degree(a):
    return max((x.bit_count() for x,v in enumerate(mobius(a,True)) if v),default=-1)

def basis(xs):
    b=[]
    for x in xs:
        if rank(b+[x])>len(b):b.append(x)
    return b

def v2(x):
    return (abs(x)&-abs(x)).bit_length()-1

def sample(t,r,rng,stats):
    alpha=[rng.randrange(1<<j) for j in range(t)]
    beta=[rng.randrange(1<<j) for j in range(t)]
    ca=[rng.randrange(2) for _ in range(t)]
    cb=[rng.randrange(2) for _ in range(t)]
    c=rng.randrange(1<<t)
    D=[v for p in zip(alpha,beta) for v in p]
    kappa=rank(D);cols=[]
    while len(cols)<r:
        a=rng.randrange(1<<(2*t))
        if rank(cols+[a])>len(cols):cols.append(a)
    M=lambda w:sum(parity(w&b)<<i for i,b in enumerate(cols))
    Q=lambda w:parity(sum((((w>>(2*i)&1)&(w>>(2*i+1)&1))^((w>>(2*i)&1)&ca[i])^((w>>(2*i+1)&1)&cb[i]))<<i for i in range(t)))
    allw=list(range(1<<(2*t)));K=[w for w in allw if M(w)==0]
    k=rank(K);assert k==2*t-r
    J=basis(lin(D,z) for z in K)
    C=[]
    for x in D:
        if rank(J+C+[x])>len(J)+len(C):C.append(x)
    e=len(C);assert e+len(J)==kappa
    Cspace={lin(C,x) for x in range(1<<e)}
    B=[next(w for w in allw if M(w)==1<<i and lin(D,w) in Cspace) for i in range(r)]
    E=[lin(D,w) for w in B]
    assert rank(E)==e
    full=(1<<t)-1
    def H(w):
        z=0
        for i in range(t):
            a=(w>>(2*i)&1)^parity(alpha[i]&z)^ca[i]
            b=(w>>(2*i+1)&1)^parity(beta[i]&z)^cb[i]
            z|=(a&b)<<i
        return parity(c&z)
    W=walsh([(-1)**H(lin(cols,x)) for x in range(1<<r)])
    assert all((w<<t)%(1<<r)==0 for w in W)
    Z=[(w<<t)//(1<<r) for w in W]
    G=[(-1 if Q(lin(B,a)) else 1)*z for a,z in enumerate(Z)]
    s=min(v2(z) for z in G if z)
    # Fixed syndrome bank: one selector, one validity and one sign per term.
    syndromes=sorted(Cspace);terms=[]
    for q in syndromes:
        for z in K:
            I=full^c^q^lin(D,z);i=I.bit_count()
            mask=sum(3<<(2*h) for h in range(t) if I>>h&1)
            terms.append((q,z,i,mask))
    counts=[sum(i<=j for q,z,i,mask in terms) for j in range(t+2)]
    for j,N in enumerate(counts):
        assert N<= (1<<(e+k-kappa))*sum(comb(kappa,h) for h in range(min(j,kappa)+1))
    p=t+2
    # Bit-major carry computation: fixed term order, state per term.
    for a in range(1<<r):
        b=lin(B,a);q0=lin(E,a)
        bank=[]
        for q,z,i,mask in terms:
            valid=int(q==q0 and not ((b^z)&mask))
            neg=Q(b^z)^Q(b)
            bank.append((valid,i,valid&neg))
        assert sum(((-1 if neg else 1)*valid)<<i for valid,i,neg in bank)==G[a]
        carries=[0]*len(bank);out=0
        for j in range(p):
            running=0
            for h,(valid,i,negative) in enumerate(bank):
                if i>j:
                    assert carries[h]==0
                    continue
                bit=valid if i==j else negative
                carry=carries[h]
                # Two AND full-adder; preserve carry for the next plane.
                carries[h]=(running&bit)^((running^bit)&carry)
                running^=bit^carry
            out|=running<<j
            assert out==G[a]%(1<<(j+1))
            stats["carry_plane_checks"]+=1
        stats["signed_sum_checks"]+=1
    # Same kernel-direction coordinates on every syndrome slice.
    ker=basis(a for a in range(1<<r) if lin(E,a)==0)
    for q in syndromes:
        a0=next(a for a in range(1<<r) if lin(E,a)==q)
        vals=[G[a0^lin(ker,x)] for x in range(1<<len(ker))]
        cs=mobius(vals)
        for x,v in enumerate(cs):
            d=x.bit_count()
            assert v%(1<<((d+1)//2))==0
            assert (v>>s)%(1<<max(0,(d+1)//2-s))==0
            stats["integer_coefficients"]+=1
        norm=[v>>s for v in vals]
        for j in range(p-s):
            if all(v%(1<<j)==norm[0]%(1<<j) for v in norm):
                assert degree([(v>>j)&1 for v in norm])<=2*(s+j)
                stats["constant_lower_plane_checks"]+=1
        stats["syndrome_slices"]+=1
    # Verify advertised cumulative and incremental constructed costs.
    selector=max(0,(1<<e)-2)
    prev=0;cum=selector
    for j,N in enumerate(counts):
        cum+=(2*j+1)*(N-prev)+2*N
        assert cum==selector+(2*j+3)*N
        prev=N
        stats["acquisition_accounting_checks"]+=1
    if r%2==0 and all(abs(w)==1<<(r//2) for w in W):
        s=t-r//2
        dual=[int(z<0) for z in Z]
        assert degree(dual)<=max(2,e+2*s+2)
        if s:
            assert kappa<5*s and e<4*s
            assert degree(dual)<=6*s+1
        else:assert degree(dual)<=2
        stats["bent_checks"]+=1

def inverse_fixture(l):
    m=2*l+1;mask=(1<<m)-1
    def pi(y):
        w=y>>(l+1);z=y&((1<<(l+1))-1)
        return y^((z<<1)&(w<<1))
    def inv(a):
        w=a>>(l+1);z=a&1
        for i in range(1,l+1):
            v=((a>>i)&1)^(((w>>(i-1))&1)&((z>>(i-1))&1))
            z|=v<<i
        return (w<<(l+1))|z
    assert all(pi(inv(a))==a and inv(pi(a))==a for a in range(1<<m))
    f=[parity((x&mask)&pi(x>>m)) for x in range(1<<(2*m))]
    dual=[parity((x>>m)&inv(x&mask)) for x in range(1<<(2*m))]
    W=walsh([(-1)**v for v in f])
    assert all(w==(-1 if d else 1)*(1<<m) for w,d in zip(W,dual))
    assert degree(f)==3 and degree(dual)==l+2
    return {"ell":l,"inputs":2*m,"primal_degree":3,"dual_degree":l+2,"lower":m+(l+6)//6,"upper":m+l}

if __name__=="__main__":
    rng=Random(202612062);stats=defaultdict(int)
    for t in range(1,6):
        for _ in range(20):
            r=rng.randrange(1,2*t+1)
            sample(t,r,rng,stats);stats["circuits"]+=1
    print(json.dumps({"status":"PASS","seed":202612062,"stats":dict(stats),"fixtures":[inverse_fixture(l) for l in range(1,4)]},indent=2))
