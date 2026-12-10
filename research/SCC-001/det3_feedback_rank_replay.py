#!/usr/bin/env python3
"""Det3 six-AND feedback-rank exclusion: exact finite regression."""
from itertools import product, combinations
from collections import Counter
from random import Random
import json
from det3_cubic_restrictions import matrix_rank, compressions, basis
from det3_depth_two_replay import contract2, kernel_list
from det3_nested_hyperplane_replay import replay as hyperplane_replay

def rank(xs):
    return len(basis(xs))

def span(xs):
    a=[0]
    for x in xs:a += [z^x for z in a]
    return a

def lin(x,cols):
    y=0
    while x:
        a=x&-x;y^=cols[a.bit_length()-1];x^=a
    return y

def parity(x):
    return x.bit_count()&1

def wht(vals):
    a=list(vals); n=len(a);s=1
    while s<n:
        for i in range(0,n,2*s):
            for j in range(i,i+s):
                u,v=a[j],a[j+s];a[j]=u+v;a[j+s]=u-v
        s*=2
    return a

def target():
    W=wht([1-2*int(matrix_rank(x)==3) for x in range(512)])
    assert sum(matrix_rank(x)==3 for x in range(512))==168
    assert all(w%16==0 and (w//8)%4==2 for w in W)
    assert all(((w//8)>>2&1)==(1^int(matrix_rank(i)==3)) for i,w in enumerate(W))
    print("PASS determinant scaled spectrum all 512 frequencies",dict(Counter(w//8 for w in W)),flush=True)

def control_geometry():
    spaces=compressions()
    assert len(spaces)==14
    for A,B in combinations(spaces,2):
        assert rank((*A,*B))>=5
    for a in range(1,512):
        K=kernel_list([contract2(a,1<<i) for i in range(9)])
        r=matrix_rank(a)
        assert len(K)=={1:5,2:3,3:1}[r]
        if r==2:assert any(contract2(b,c) for b,c in combinations(K,2))
    print("PASS 511 mixed kernels, 91 compression-space intersections",flush=True)
    hyperplane_replay()

def profile_counts():
    cnt=Counter()
    for ds in product(range(3),repeat=5):
        if sum(ds)<=4:
            assert sum(2**d for d in ds)<=11
            cnt["rank5"]+=1
    for L in range(1,6):
        for ds in product(range(3),repeat=L):
            if sum(ds)>3:continue
            cap=sum(2**d if d<2 else 0 for d in ds)
            if L<=4 and cap>=6:
                assert ds.count(1)==3 or (L==4 and ds.count(1)==2 and ds.count(0)==2)
                cnt["rank4_all_active_d1_surviving_profiles"]+=1
            if cap>=8:
                assert L==5 and ds.count(1)==3
                cnt["rank4_absent_d1_surviving_profiles"]+=1
            if sum(2**d for d in ds)>=8:
                if 2 not in ds:
                    assert L==5 and ds.count(1)==3
                else:
                    assert ds.count(2)==1 and ds.count(1)<=1
                    assert sum(2**d for d in ds if d!=2)<8
                    assert sum(2**d for d in ds if d==1)<4
                cnt["rank4_absent_d0_surviving_profiles"]+=1
    print("PASS complete small loss profiles",dict(cnt),flush=True)

def pair_polar(x,n):
    return sum(((x>>(i^1))&1)<<i for i in range(n))

def single_relation_polar():
    checks=0
    for q in range(1,6):
        n=2*q
        for R in range(1,1<<n):
            pivot=R.bit_length()-1
            T=[(1<<i)^(((R>>i)&1)<<pivot) for i in range(n) if i!=pivot]
            B=[sum(parity(pair_polar(x,n)&y)<<j for j,y in enumerate(T)) for x in T]
            assert rank(B)>=2*q-2
            if q>=2:assert rank(B)>0
            checks+=1
    # Two relations really can cancel two disjoint quadratic pairs.
    T=[5,10]
    assert all(parity(pair_polar(x,4)&y)==0 for x in T for y in T)
    print("PASS",checks,"single-relation polar restrictions; sharp two-relation cancellation control",flush=True)

def actual_spectra():
    rng=Random(2026121006)
    stats=Counter()
    # Include a spread of feedback ranks, plus fixed full and low-rank examples.
    for case in range(160):
        if case<16:
            D=[0,0,1,0,2,0,4,0,8,0,16,0]
        elif case<32:
            D=[0,0,0,0,1,2,0,0,4,0,16,0]
        elif case<48:
            D=[0,0,0,0,1,2,0,0,4,0,0,0]
        else:
            D=[rng.randrange(1<<j) for j in range(6) for _ in range(2)]
        k=rank(D)
        while True:
            M=[rng.randrange(512) for _ in range(12)]
            if rank(M)==9:break
        c=32|rng.randrange(32);phase=rng.randrange(1<<12);shift=rng.randrange(512);sign=rng.randrange(2)
        Z=[0]*512
        stats[f"rank_{k}"]+=1
        # Direct formal function on twelve independent raw operand bits.
        def F(b):
            g=0
            for j in range(6):
                a=(b>>(2*j)&1)^parity(D[2*j]&g)
                t=(b>>(2*j+1)&1)^parity(D[2*j+1]&g)
                g|=(a&t)<<j
            return parity(c&g)
        formal=wht([1-2*F(b) for b in range(4096)])
        losses=[]
        for i in range(6):
            di=k-rank(D[:2*i]+D[2*i+2:])
            losses.append(di)
        assert sum(losses)<=k
        if sum(losses)==k:
            assert [rank(D[2*i:2*i+2]) for i in range(6)]==losses
        if any(x&16 for x in D):
            assert losses[-1]>=1
        if sum(losses)>=k-1:
            assert sum(2-x for x in losses)-(12-k)<=1
        for z in range(4096):
            active=c^lin(z,D);inactive=63^active
            valid=all(not (z>>(2*i)&3) for i in range(6) if inactive>>i&1)
            Q=parity(sum(((z>>(2*i)&1)*(z>>(2*i+1)&1))<<i for i in range(6)))
            expected=(1-2*Q)*(1<<inactive.bit_count()) if valid else 0
            assert formal[z]==64*expected
            if valid:
                Z[lin(z,M)^shift]+=expected*(1-2*(parity(z&phase)^sign))
        direct=[]
        for x in range(512):
            raw=phase^sum(parity(x&a)<<i for i,a in enumerate(M))
            direct.append(1-2*(F(raw)^parity(x&shift)^sign))
        W=wht(direct)
        assert W==[8*a for a in Z]
        # Exact dimensions of each one-inactive support in the formal lift.
        for i in range(5):
            packet=[z for z in range(4096) if not (z>>(2*i)&3) and lin(z,D)==(c^63^(1<<i))]
            assert not packet or len(packet)==1<<(10-k+losses[i])
        stats["projected_frequencies"]+=512
        stats["formal_frequencies"]+=4096
    print("PASS actual feedback spectra and packet dimensions",dict(stats),flush=True)

if __name__=="__main__":
    target()
    profile_counts()
    single_relation_polar()
    control_geometry()
    actual_spectra()
    print(json.dumps({"status":"PASS","scope":"author-side exact finite regression; rank-three class unresolved"}))
