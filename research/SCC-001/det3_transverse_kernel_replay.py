#!/usr/bin/env python3
"""Det3 rank-three feedback: exact label census and signed packet degree replay."""
from itertools import combinations,product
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
def rem(B,v):
    for b in B:v=min(v,v^b)
    return v
def span(B):
    E=[0]
    for b in B:E += [x^b for x in E]
    return E
def lin(B,a):
    y=0
    for i,b in enumerate(B):
        if a>>i&1:y^=b
    return y
def extend(B,vs):
    O=[]
    for v in vs:
        if rem(B,v):O.append(v);B=basis((*B,v))
    return O
def deg(v):
    v=list(v)
    n=(len(v)-1).bit_length()
    for i in range(n):
        for x in range(len(v)):
            if x>>i&1:v[x]^=v[x^(1<<i)]
    return max((x.bit_count() for x,c in enumerate(v) if c),default=-1)
def pol(a,b):
    return sum(((a>>(i^1)&1)*(b>>i&1)) for i in range(12))&1
def labels(stats):
    U={basis(v) for v in combinations(range(1,32),3) if rank(v)==3}
    assert len(U)==155
    for u in U:
        E=span(u)
        for a in {rem(u,x) for x in range(32)}:
            for J in {basis(v) for v in combinations(E[1:],2)}:
                t=next(x for x in u if rem(J,x))
                cells=[[a^x for x in span(J)],[a^t^x for x in span(J)]]
                c=[(sum(x.bit_count()<=1 for x in z),sum(x.bit_count()==2 for x in z)) for z in cells]
                stats["affine_label_partitions"]+=1
                if min(x[0] for x in c)==0:continue
                stats["both_cells_low"]+=1
                if min(x[1] for x in c)>=2:
                    assert c==[(1,2),(1,2)]
                    stats["exceptional_label_partitions"]+=1
    assert stats["affine_label_partitions"]==4340
    assert stats["both_cells_low"]==1365
    assert stats["exceptional_label_partitions"]==120

def profiles(stats):
    # Necessary relation defect / bit-one coverage; sum delta<=2.
    for ds in product(range(3),repeat=6):
        if sum(ds)>2:continue
        for labels in range(1,32):
            # Every eligible delta=0 packet is viable, others may be empty.
            for active in range(1,32):
                if active&~labels:continue
                if any(labels>>i&1 and ds[i]==0 and not(active>>i&1) for i in range(5)):continue
                q,p,z=[sum((active>>i&1) and ds[i]==v for i in range(5)) for v in range(3)]
                if q==1 or q>3-sum(ds):continue
                if 4*z+2*p+q<4:continue
                if z:
                    # Other active packets: q=0 by defect, at most one half.
                    if q or p or z!=1:continue
                if not z and q==0 and p!=2:continue
                assert (labels.bit_count(),q,p,z,sum(ds)) in [(1,0,0,1,2),(2,0,2,0,2),(3,2,1,0,1)]
                stats["surviving_transverse_profiles"]+=1
    assert stats["surviving_transverse_profiles"]>0

def kernel_list(cols):
    B={};K=[]
    for i,v in enumerate(cols):
        a=1<<i
        for p,(w,b) in sorted(B.items(),reverse=True):
            if v>>p&1:v^=w;a^=b
        if v:B[v.bit_length()-1]=(v,a)
        else:K.append(a)
    return K

def transverse_quartic_kernel(stats):
    pairs=list(combinations(range(5),2))
    for R in range(1,1024):
        support={i for i in range(5) if R&(3<<(2*i))}
        if len(support)<2:continue
        cols=[]
        for T in pairs:
            s=sum(3<<(2*i) for i in T)
            cols.append(sum(1<<(s|(1<<j)) for j in range(10) if (R>>j&1) and not(s>>j&1)))
        K=kernel_list(cols)
        expected=[1<<i for i,T in enumerate(pairs) if support<=set(T)]
        assert basis(K)==basis(expected)
        stats["five_pair_quartic_relation_cases"]+=1
    assert stats["five_pair_quartic_relation_cases"]==1008

def actual_packets(d,rng,stats):
    while True:
        D=[rng.randrange(1<<j) for j in range(6) for _ in range(2)]
        if rank(D)==3:break
    KD=basis(x for x in range(4096) if lin(D,x)==0)
    assert len(KD)==9
    K0=basis(rng.sample(span(KD)[1:],d))
    while len(K0)!=d:K0=basis(rng.sample(span(KD)[1:],d))
    K=list(K0)
    while len(K)<3:
        v=rng.randrange(4096)
        if rem(basis(lin(D,x) for x in K),lin(D,v)):K.append(v)
    J=basis(lin(D,x) for x in K)
    assert len(J)==3-d
    U=basis(D);A=rng.randrange(32)
    labelset=[A^u for u in span(U)]
    C=extend(J,U);assert len(C)==d
    B=extend(K0,KD);assert len(B)==9-d
    phase=rng.randrange(4096);constant=rng.randrange(2)
    def Q(z):return constant^((z&phase).bit_count()&1)^(sum((z>>(2*i)&1)*(z>>(2*i+1)&1) for i in range(6))&1)
    # Choose a reference lift for each syndrome. All other labels on it
    # are obtained by a fixed K-translation; the same affine section is used.
    for c in span(C):
        flag=c
        z0=next(z for z in range(4096) if lin(D,z)==flag)
        Z=[z0^w for w in span(B)]
        cell=[I for I in labelset if rem(J,I^A)==rem(J,c)]
        assert len(cell)==1<<(3-d)
        packets=[];low=[]
        for I in cell:
            j=I.bit_count()
            if j>2:continue
            h=next(k for k in span(K) if lin(D,k)==(I^A^flag))
            mask=sum(3<<(2*i) for i in range(5) if I>>i&1)
            vals=[(1<<j)*sum(1-2*Q(z^h^k) for k in span(K0) if not((z^h^k)&mask)) for z in Z]
            assert all(v%2==0 for v in vals)
            bits1=[(v>>1)&1 for v in vals]
            bits2=[(v>>2)&1 for v in vals]
            if j<=1:low.append(bits1)
            if d==2:
                assert deg(bits1)<=0 and deg(bits2)<=2
                stats["d2_packet_degree_checks"]+=1
            else:
                assert deg(bits1)<=1
                if j<=1:
                    gauged=[(((-1 if Q(z) else 1)*v)>>2)&1 for z,v in zip(Z,vals)]
                    # cubic symbol divisible by common linear polar L:
                    # restrict to ker L (in section coordinates).
                    L=sum(pol(w,K0[0])<<i for i,w in enumerate(B))
                    if L:
                        p=L.bit_length()-1
                        R=[(1<<i)^(((L>>i)&1)<<p) for i in range(len(B)) if i!=p]
                        assert deg(gauged[x] for x in span(R))<=2
                    else:assert deg(gauged)<=2
                    stats["d1_common_polar_checks"]+=1
                    if all(bits1):assert deg(bits2)<=2
                else:
                    assert deg(bits2)<=3
                    # Weight-two packet's bit-two support is empty or an affine flat.
                    S=[i for i,b in enumerate(bits2) if b]
                    if S:assert len(S)==1<<rank(x^S[0] for x in S)
                    stats["d1_double_packet_checks"]+=1
            packets.append(vals)
        # Carries across actual shared packets.
        sums=[sum(vs) for vs in zip(*packets)] if packets else [0]*len(Z)
        if d==2:assert deg((v>>2)&1 for v in sums)<=2
        else:
            L=sum(pol(w,K0[0])<<i for i,w in enumerate(B))
            if L:
                p=L.bit_length()-1
                R=[(1<<i)^(((L>>i)&1)<<p) for i in range(len(B)) if i!=p]
                S=span(R)
            else:S=list(range(len(Z)))
            # After subtracting all weight-two bits (XOR), gauge + carry
            # leave no cubic on the common polar hyperplane.
            V=[]
            for i,z in enumerate(Z):
                low_sum=0
                for I in cell:
                    if I.bit_count()>1:continue
                    h=next(k for k in span(K) if lin(D,k)==(I^A^flag))
                    mask=sum(3<<(2*j) for j in range(5) if I>>j&1)
                    low_sum+=(1<<I.bit_count())*sum(1-2*Q(z^h^k) for k in span(K0) if not((z^h^k)&mask))
                V.append((((-1 if Q(z) else 1)*low_sum)>>2)&1)
            assert deg(V[x] for x in S)<=2
        stats[f"d{d}_syndrome_cells"]+=1
    stats[f"d{d}_histories"]+=1

if __name__=="__main__":
    stats=Counter();labels(stats);profiles(stats);transverse_quartic_kernel(stats)
    rng=Random(2026121101)
    for d in (1,2):
        for _ in range(64):actual_packets(d,rng,stats)
    print(json.dumps({"status":"PASS","stats":dict(stats)},indent=2))
