#!/usr/bin/env python3
"""Exact replay of parity matching, support trade, and determinant consequences."""
from itertools import combinations, product, permutations
from random import Random
from math import factorial
from collections import defaultdict
from target_ideal_replay import Space, affine, coords
from correlation_identity_replay import sparse
from fourier_fibre_replay import parity

def require(ok,msg):
    if not ok:raise AssertionError(msg)

def span_with_witness(columns,target):
    rows={}
    for i,x in enumerate(columns):
        w=1<<i
        while x:
            h=x.bit_length()-1
            if h not in rows:
                rows[h]=(x,w);break
            y,v=rows[h];x^=y;w^=v
    w=0
    while target:
        h=target.bit_length()-1
        require(h in rows,"target in column span")
        y,v=rows[h];target^=y;w^=v
    return w,len(rows)

def matching():
    rng=Random(291126);cases=gates=refined=0
    for n in range(1,9):
        N=1<<n
        U=list(affine(n))
        for _ in range(36):
            k=rng.randrange(0,min(N+3,24))
            masks=[rng.getrandbits(N) for _ in range(k)]
            R=lambda f:sum(parity(m&f)<<i for i,m in enumerate(masks))
            columns=[R(1<<x) for x in range(N)]
            f=rng.getrandbits(N);y=R(f)
            s,r=span_with_witness(columns,y)
            require(r==len(Space(masks)) and s.bit_count()<=r and R(s)==y,"parity matching")
            v,g=sparse(n,[x for x in range(N) if s>>x&1],rng)
            require(v==s and g<=n+4*r,"sparse matching circuit")
            cases+=1;gates+=g
            # Use a column basis modulo the affine background image.
            H=Space(R(u) for u in U);h=len(H)
            ss,q=span_with_witness([H.reduce(a) for a in columns],H.reduce(y))
            require(q==r-h and ss.bit_count()<=r-h,"quotient correction")
            uw,_=span_with_witness([R(u) for u in U],y^R(ss))
            u=0
            for i,v in enumerate(U):
                if uw>>i&1:u^=v
            require(R(u^ss)==y,"affine background match")
            refined+=1
    print("parity matching",cases,"charged gates",gates,"background refinements",refined,flush=True)

def fw(a):
    a=list(a);d=1
    while d<len(a):
        for i in range(0,len(a),2*d):
            for j in range(i,i+d):
                x,y=a[j],a[j+d];a[j],a[j+d]=x+y,x-y
        d*=2
    return a

def support_trade():
    # Exhaust all signed ternary coefficient vectors in truth-table dimension 3
    # (8 characters); check every Hamming ball and hitting radius.
    cases=vanish=0
    for a in product((-1,0,1),repeat=8):
        L=sum(v!=0 for v in a)
        if not L:continue
        v=fw(a)
        hit=min(i.bit_count() for i,z in enumerate(v) if z)
        require(hit<=L.bit_length()-1,"character hitting radius")
        for d in range(4):
            if all(not z for i,z in enumerate(v) if i.bit_count()<=d):
                require(d<3 and L>=1<<(d+1),"trade support")
                vanish+=1
        cases+=1
    sharp=0
    for N in range(1,10):
        for d in range(N):
            a=[(-1)**i.bit_count() if i<(1<<(d+1)) else 0 for i in range(1<<N)]
            v=fw(a)
            require(sum(x!=0 for x in a)==1<<(d+1),"sharp support")
            require(min(i.bit_count() for i,z in enumerate(v) if z)==d+1,"sharp radius")
            sharp+=1
    print("ternary character sums",cases,"vanishing balls",vanish,"sharp fixtures",sharp,flush=True)

def backgrounds():
    rng=Random(291126);cases=blocks=syndromes=0
    # n=2 and n=3: construct functions vanishing on affine/quadratic
    # backgrounds plus a sparse ball; transform to character coefficients.
    for n in (2,3):
        N=1<<n;U=list(affine(n));xs=coords(n)
        for quadratic in (False,True):
            V=Space(U+([x&y for x,y in combinations(xs,2)] if quadratic else []))
            vs=[0]
            for u in V:vs += [v^u for v in vs]
            for d in range(3):
                ball=[s for s in range(1<<N) if s.bit_count()<=d]
                domain={u^s for u in vs for s in ball}
                for _ in range(8):
                    vals=[0 if f in domain else rng.randrange(-5,6) for f in range(1<<N)]
                    a=fw(vals);groups=defaultdict(list)
                    for T,c in enumerate(a):
                        key=tuple(parity(T&v) for v in V)
                        if not quadratic:
                            # Affine syndrome independent of chosen basis.
                            z=0
                            for x in range(N):
                                if T>>x&1:z^=x
                            direct=(T.bit_count()&1,z)
                            # Compare equivalence via a separate canonical row list.
                            expected=(parity(T&((1<<N)-1)),*[parity(T&x) for x in xs])
                            require(expected==(direct[0],*[direct[1]>>i&1 for i in range(n)]),"affine syndrome")
                            syndromes+=1
                        if c:groups[key].append((T,c))
                    for C,terms in groups.items():
                        if not terms:continue
                        require(len(terms)>=1<<(d+1),"coset block support")
                        require(all(sum(c*(-1)**parity(T&s) for T,c in terms)==0 for s in ball),"block vanishing")
                        blocks+=1
                    cases+=1
    print("background examples",cases,"nonzero blocks",blocks,"affine syndromes",syndromes,flush=True)

def determinant():
    rng=Random(291126);cases=evals=0
    N=4
    for k in range(1,5):
        for m in range(1,4):
            for _ in range(12):
                A=[[[(rng.randrange(1<<N),rng.choice((-2,-1,1,2))) for i in range(m)] for j in range(k)] for i in range(k)]
                vals=[]
                for f in range(1<<N):
                    mat=[[sum(c*(-1)**parity(T&f) for T,c in terms) for terms in row] for row in A]
                    v=0
                    for p in permutations(range(k)):
                        term=(-1)**sum(p[i]>p[j] for i in range(k) for j in range(i+1,k))
                        for i in range(k):term*=mat[i][p[i]]
                        v+=term
                    vals.append(v);evals+=1
                L=sum(c!=0 for c in fw(vals))
                require(L<=factorial(k)*m**k,"determinant support count")
                if L:
                    require(min(i.bit_count() for i,z in enumerate(vals) if z)<=L.bit_length()-1,"minor sparse hit")
                cases+=1
    # Explicit high-degree subcube parity identity; degree bound tested on
    # every three-bit function of degree <=2, and cubic monomial violation.
    for f in range(256):
        coeff=list((f>>i)&1 for i in range(8))
        for j in range(3):
            for i in range(8):
                if i>>j&1:coeff[i]^=coeff[i^(1<<j)]
        require(parity(f)==coeff[7],"top ANF parity")
    print("determinants",cases,"evaluations",evals,"subcube parities",256,flush=True)

if __name__=="__main__":
    matching();support_trade();backgrounds();determinant();print("PASS")
