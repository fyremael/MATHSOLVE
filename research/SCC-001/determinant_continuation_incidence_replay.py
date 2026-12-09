#!/usr/bin/env python3
"""Exact determinant row-space continuation incidence and common-map ceiling."""
from itertools import combinations
from collections import defaultdict,Counter
from random import Random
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
def rank(xs):return len(basis(xs))
def rows(y,m,r):return [(y>>(i*m))&((1<<m)-1) for i in range(r)]
def label(y,m,r):
    b=basis(rows(y,m,r))
    return b if len(b)==r else ()
def parity(x):return x.bit_count()&1
def apply(A,y):return sum(parity(a&y)<<i for i,a in enumerate(A))
def gauss(m,r):
    num=den=1
    for i in range(r):
        num*=2**m-2**i;den*=2**r-2**i
    assert num%den==0
    return num//den
def allvec(B):
    out=[0]
    for b in B:out += [x^b for x in out]
    return out

def fixture(m,r,rng,stats):
    k=m-r;N=m*r
    fibres=defaultdict(list)
    for y in range(1<<N):fibres[label(y,m,r)].append(y)
    G=gauss(m,r);assert len(fibres)==G+1
    gl=1
    for i in range(r):gl*=2**r-2**i
    assert all(len(v)==gl for U,v in fibres.items() if U)
    # At small orders compare entire data continuations; their homogeneous
    # degree-k supports determine the class modulo translation and affine.
    if m==4 and r==2:
        fs={}
        for U,ys in fibres.items():
            Y=rows(ys[0],m,r)
            f=[int(rank(rows(x,m,k)+Y)==m) for x in range(1<<(k*m))]
            coeff=f[:]
            for i in range(k*m):
                for x in range(len(f)):
                    if x>>i&1:coeff[x]^=coeff[x^(1<<i)]
            assert all(not c or x.bit_count()==k for x,c in enumerate(coeff))
            fs[U]=tuple(coeff)
            for y in ys:
                assert all(v==(rank(rows(x,m,k)+rows(y,m,r))==m) for x,v in enumerate(f))
                stats["continuation_point_checks"]+=len(f)
        assert len(set(fs.values()))==G+1
        for h in range(1,1<<(k*m)):
            assert any(len({c[x]^c[x^h] for x in range(len(c))})>1
                       for U,ys in fibres.items() if U
                       for c in [[int(rank(rows(x,m,k)+rows(ys[0],m,r))==m) for x in range(1<<(k*m))]])
            stats["nonconstant_direction_checks"]+=1
    for a in range(N+1):
        for trial in range(8):
            A=[]
            while len(A)<a:
                v=rng.randrange(1<<N)
                if rank(A+[v])>len(A):A.append(v)
            cells=defaultdict(set);sums=0;rs=0
            for U,ys in fibres.items():
                vals={apply(A,y) for y in ys}
                for z in vals:cells[z].add(U)
                if not U:continue
                d=rank(apply(A,v<<(i*m)) for v in U for i in range(r));rs+=d
                assert len(vals)*(1<<(r*r))>=gl*(1<<d)
                sums+=len(vals);stats["full_rank_image_checks"]+=1
            assert rs*m>=r*a*G
            # Jensen lower bound with rational p=gl/2^(r*r).
            # (sum incidences/G/p)^m >= 2^(r*a)
            assert (sums*(1<<(r*r)))**m >= (G*gl)**m*(1<<(r*a))
            rho=max(map(len,cells.values()))
            assert (rho*(1<<(r*r)))**m*(1<<(k*a)) >= (G*gl)**m
            stats["affine_profile_checks"]+=1
    return {"m":m,"data_rows":k,"context_rows":r,"classes":G+1,"context_inputs":N}

def dense(m,rng,stats):
    N=m*m;assert N%2==0
    while True:
        B=[]
        while len(B)<N:
            v=rng.randrange(1<<N)
            if rank(B+[v])>len(B):B.append(v)
        masks=[((1<<m)-1)<<(i*m) for i in range(m)]
        if all((B[2*j]|B[2*j+1])&R for j in range(N//2) for R in masks):break
    # One real depth-one bank, raw map invertible, every gate touches every row.
    for k in range(1,m):
        for S in combinations(range(m),k):
            X=[i*m+j for i in S for j in range(m)]
            Y=[i for i in range(N) if i not in X]
            cols=[sum(((a>>i)&1)<<j for j,a in enumerate(B)) for i in range(N)]
            L=basis(cols[i] for i in X)
            assert len(L)==len(X)
            assert rank([*L,*(cols[i] for i in Y)])-len(L)==len(Y)
            stats["simultaneous_row_cuts"]+=1
    return {"m":m,"gates":N//2,"raw_rank":rank(B)}

if __name__=="__main__":
    rng=Random(20261208);stats=Counter()
    fs=[fixture(m,r,rng,stats) for m,r in [(4,2),(5,2),(5,3)]]
    ds=[dense(m,rng,stats) for m in (4,6,8)]
    print(json.dumps({"status":"PASS","stats":dict(stats),"fixtures":fs,"dense_banks":ds},indent=2))
