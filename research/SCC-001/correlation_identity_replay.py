#!/usr/bin/env python3
"""Exact sparse lookup, polynomial interpolation, and finite-field moments."""
from itertools import combinations, product
from random import Random
from math import comb
from functools import reduce
from operator import xor
from target_ideal_replay import Space, coords
from fourier_fibre_replay import parity, walsh

def check(ok,msg):
    if not ok:raise AssertionError(msg)

def bits(mask):
    while mask:
        b=mask&-mask;mask^=b;yield b.bit_length()-1

def sparse(n,S,rng):
    one=(1<<(1<<n))-1;xs=coords(n);k=len(S);gates=0
    def AND(a,b):
        nonlocal gates
        gates+=1;return a&b
    if not k:return 0,0
    if k==1:
        x=next(iter(S));ls=[v if x>>i&1 else one^v for i,v in enumerate(xs)]
        return reduce(AND,ls),gates
    m0=comb(k,2).bit_length()
    if m0>=n:rows=[1<<i for i in range(n)]
    else:
        for attempt in range(10000):
            rows=[rng.randrange(1<<n) for _ in range(m0)]
            if len({sum(parity(x&r)<<i for i,r in enumerate(rows)) for x in S})==k:break
        else:raise AssertionError("separating projection not found")
    B=Space(rows);rows=list(B);m=len(rows)
    for i in range(n):
        v=1<<i
        if v not in B:B.add(v);rows.append(v)
    check(len(rows)==n,"full coordinate basis")
    def encode(x):return sum(parity(x&r)<<i for i,r in enumerate(rows))
    ys=[reduce(xor,(xs[i] for i in bits(v)),0) for v in rows]
    labelled=[encode(x) for x in S]
    check(len({v&((1<<m)-1) for v in labelled})==k,"injectivity")
    def dictionary(vs):
        if not vs:return [one]
        result=[one^vs[0],vs[0]]
        for v in vs[1:]:
            new=[AND(p,v) for p in result]
            result=[p^g for p,g in zip(result,new)]+new
        return result
    h=m//2;A=dictionary(ys[:h]);D=dictionary(ys[h:m])
    es=[AND(A[v&((1<<h)-1)],D[(v>>h)&((1<<(m-h))-1)]) for v in labelled]
    f=reduce(xor,es,0)
    for i in range(m,n):
        z=reduce(xor,(e for e,v in zip(es,labelled) if v>>i&1),0)
        f=AND(f,one^ys[i]^z)
    cap=n-m+k+max(0,(1<<h)-2)+max(0,(1<<(m-h))-2)
    check(gates==cap and cap<=n+4*k,"sparse lookup bound")
    return f,gates

def local(n,labels):
    one=(1<<(1<<n))-1;xs=coords(n);gates=0
    def rec(P):
        nonlocal gates
        if len(set(P.values()))==1:return one if next(iter(P.values())) else 0
        j=next(j for j in range(n) if len({p>>j&1 for p in P})==2)
        a=rec({p:y for p,y in P.items() if not p>>j&1})
        b=rec({p:y for p,y in P.items() if p>>j&1})
        gates+=1;return a^(xs[j]&(a^b))
    f=rec(labels)
    check(gates<=len(labels)-1,"point interpolation budget")
    check(all((f>>p&1)==y for p,y in labels.items()),"point interpolation")
    return gates

def lookup_checks():
    rng=Random(281126);cases=ops=pointcases=0
    for n in range(1,11):
        N=1<<n
        fs=range(1<<N) if n<=3 else [sum(1<<x for x in rng.sample(range(N),k)) for k in
            [1,2,3,4,5,7,8,9,15,16,17,31,32,33,63,64] if k<=N]
        for f in fs:
            S=list(bits(f));v,g=sparse(n,S,rng)
            check(v==f,"exact sparse truth table")
            check(g<=n+4*len(S),"global ceiling")
            cases+=1;ops+=g
            if S:
                local(n,{p:rng.randrange(2) for p in S});pointcases+=1
        for _ in range(12):
            P=rng.sample(range(N),rng.randrange(1,min(N,40)+1))
            local(n,{p:rng.randrange(2) for p in P});pointcases+=1
    print("sparse targets",cases,"charged gates",ops,"point transcripts",pointcases,flush=True)

def polynomial_checks():
    rng=Random(281126);polys=evals=coeffs=0
    for n in (1,2,3):
        N=1<<n
        spectra=[walsh([(f>>x)&1 for x in range(N)]) for f in range(1<<N)]
        for d in range(min(5,N)+1):
            supports=[f for f in range(1<<N) if f.bit_count()<=d]
            check(len(supports)==sum(comb(N,j) for j in range(d+1)),"dimension")
            for _ in range(12):
                terms=[(rng.randrange(-5,6),[rng.randrange(N) for _ in range(rng.randrange(d+1))]) for i in range(10)]
                def P(w):
                    out=0
                    for c,ix in terms:
                        v=c
                        for j in ix:v*=w[j]
                        out+=v
                    return out
                vals=[P(w) for w in spectra];c=vals[:]
                # Independent truth-table Mobius transform.
                for j in range(N):
                    for s in range(1<<N):
                        if s>>j&1:c[s]-=c[s^(1<<j)]
                check(all(not a for s,a in enumerate(c) if s.bit_count()>d),"degree preservation")
                for T in supports:
                    sub=T;v=0
                    while True:
                        v+=(-1)**(T.bit_count()-sub.bit_count())*vals[sub]
                        if not sub:break
                        sub=(sub-1)&T
                    check(v==c[T],"sparse coefficient recovery");coeffs+=1
                for f,y in enumerate(vals):
                    check(y==sum(c[T] for T in supports if T&f==T),"full polynomial reconstruction")
                    evals+=1
                polys+=1
    print("spectral polynomials",polys,"Mobius coefficients",coeffs,"full values",evals,flush=True)

MOD={1:3,2:7,3:11,4:19}
def fm(n,a,b):
    out=0
    while b:
        if b&1:out^=a
        b>>=1;a<<=1
        if a>>n:a^=MOD[n]
    return out

def transform(a):
    d=1
    while d<len(a):
        for i in range(0,len(a),2*d):
            for j in range(i,i+d):
                x,y=a[j],a[j+d];a[j],a[j+d]=x+y,x-y
        d*=2
    return a

def moment_checks():
    distributions=instances=moments=gatechecks=0
    rng=Random(281126)
    for n in (1,2,3,4):
        N=1<<n
        table=[[fm(n,a,b) for b in range(N)] for a in range(N)]
        check(all(len(set(row))==N for row in table[1:]),"field multiplication")
        for d in range(1,min(N,4 if n<=3 else 3)+1):
            hist=[0]*(1<<N)
            for a in product(range(N),repeat=d):
                mask=0
                for x in range(N):
                    v=0
                    for b in reversed(a):v=table[x][v]^b
                    mask|=(v&1)<<x
                hist[mask]+=1;instances+=1
            T=transform(hist)
            check(T[0]==N**d,"distribution mass")
            for i,v in enumerate(T):
                if 0<i.bit_count()<=d:
                    check(v==0,"exact sign moment");moments+=1
            # Actual bit-vector field-Horner circuit, first multiply free.
            one=(1<<N)-1;xs=coords(n)
            for _ in range(8):
                a=[rng.randrange(N) for _ in range(d)]
                count=0
                if d==1:y=[one if a[0]>>i&1 else 0 for i in range(n)]
                else:
                    y=[reduce(xor,(xs[j] for j in range(n) if table[1<<j][a[-1]]>>i&1),one if a[-2]>>i&1 else 0) for i in range(n)]
                    for b in reversed(a[:-2]):
                        z=[one if b>>i&1 else 0 for i in range(n)]
                        for j in range(n):
                            for k in range(n):
                                g=xs[j]&y[k];count+=1
                                for i in bits(table[1<<j][1<<k]):z[i]^=g
                        y=z
                check(count==n*n*max(d-2,0),"Horner gate budget")
                for x in range(N):
                    v=0
                    for b in reversed(a):v=table[x][v]^b
                    check((y[0]>>x&1)==(v&1),"field circuit output")
                gatechecks+=1
            distributions+=1
    print("moment distributions",distributions,"coefficient vectors",instances,
          "exact zero moments",moments,"Horner circuits",gatechecks,flush=True)

if __name__=="__main__":
    lookup_checks();polynomial_checks();moment_checks();print("PASS")
