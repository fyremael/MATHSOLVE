#!/usr/bin/env python3
"""Seven-AND rank-five d=3: exact necessary exceptional-cell packet envelopes."""
from det3_seven_rank4_exceptional_replay import (
    basis, rank, span, lin, mrank, cubic, cubic_support, annihilator,
    degree, subspaces, par
)
from itertools import combinations, product
from collections import Counter
import json, subprocess, sys

def deg(t,n):
    return degree(list(t),n)

def kernel(cols):
    B={};K=[]
    for i,v in enumerate(cols):
        a=1<<i
        while v:
            k=v.bit_length()-1
            if k in B:
                b,c=B[k];v^=b;a^=c
            else:B[k]=(v,a);break
        if not v:K.append(a)
    return K

def anf(t,n):
    A=list(t)
    for i in range(n):
        for x in range(1<<n):
            if x>>i&1:A[x]^=A[x^(1<<i)]
    return [i for i,v in enumerate(A) if v]

def hyperplane(a):
    j=a.bit_length()-1
    return [1<<i ^ (((a>>i)&1)<<j) for i in range(6) if i!=j],1<<j

def two_low(S,B,rs,L,stats):
    W=span(B);Lset=set(span(L))
    # With high magnitudes 4 and 8/16, the smaller support is precisely
    # rank <= 1. Its affine nature forces that set to be a subspace.
    if all(rs[x]<=1 for x in Lset):
        stats["rank_one_set_linear_orbits"]+=1
        # Both highs invisible modulo 4; cubic must have a linear factor.
        for a in range(1,64):
            E,_=hyperplane(a)
            assert cubic([lin(B,x) for x in E])
            stats["high_pair_hyperplanes"]+=1
    # With magnitudes 2,8, the large packet is the exceptional singleton.
    # Enumerate every possible middle support and both complementary halves.
    good=[]
    for k in range(max(3,len(L)),7):
        for V in subspaces(6,k):
            F=span(V);Fset=set(F)
            if not Lset<=Fset:continue
            stats["middle_supports"]+=1
            neg=[int(rs[x]==2) for x in F]
            if deg(neg,k)>2:continue
            stats["quadratic_middle_sign"]+=1
            signs=[int(rs[x]==2)^int(x in Fset and rs[x]>=2) for x in range(64)]
            for a in range(1,64):
                A,shift=hyperplane(a);E=span(A)
                stats["halfspace_pairs"]+=1
                if all(deg((signs[x^(b*shift)] for x in E),5)<=2 for b in (0,1)):
                    good.append((V,a))
                    # All 64 signed values, not only a residue bit.
                    for x in range(64):
                        T=[11,3,-1,1][rs[x]]
                        low=1-2*signs[x]
                        mid=2*(1-2*int(rs[x]==2)) if x in Fset else 0
                        high=8 if x==0 else 0
                        assert low+mid+high==T
                        stats["relaxed_packet_value_checks"]+=1
    return good

def three_low(B,rs,L,stats):
    # The three low supports contain the span of the rank-one points.
    Y=[lin(B,x) for x in L];n=len(L);r=[rs[x] for x in span(L)]
    if cubic(Y):return False
    stats["cubic_free_span"]+=1
    assert max(r)<=2
    # On L all three signs vanish at rank <=1, have even parity, and
    # must have exactly two negatives at rank 2. Test q1 OR q2 = 1_rank2,
    # with q3=q1+q2. All quadratic signs, not an assumed cofactor basis.
    pts=[i for i,v in enumerate(r) if v<=1]
    mon=[m for m in range(1,1<<n) if m.bit_count()<=2]
    K=kernel([sum(1<<j for j,x in enumerate(pts) if x&m==m) for m in mon])
    tt=[sum(1<<x for x in range(1<<n)
            if sum(x&m==m for j,m in enumerate(mon) if a>>j&1)%2) for a in K]
    Q=span(tt);R=sum(1<<x for x,v in enumerate(r) if v==2)
    stats["three_low_sign_pairs"]+=len(Q)**2
    return any((a|b)==R for a in Q for b in Q)

def flags(stats):
    J=(0,7,25,30);high=31
    assert {high^j for j in J}=={1,6,24,31}
    Fs={tuple(sorted({high^j^x^y^z for j in J for x in (0,a)
                     for y in (0,b) for z in (0,c)}))
        for a,b,c in combinations(range(64),3)}
    Fs=sorted(F for F in Fs if len(F)==32);assert len(Fs)==15
    out=[]
    for F in Fs:
        C=sorted({tuple(sorted(x^j for j in J)) for x in F});assert len(C)==8
        P=[sorted(x.bit_count() for x in cell) for cell in C]
        stats["flag_cells"]+=len(C)
        if any(w[0]>2 for w in P):continue
        # A unique possible low must be full. Every other packet with
        # weight <=3 could supply at most one decomposable cubic.
        cap=min([6]+[3*sum(x<=3 for x in w[1:]) for w in P if w[1]>2])
        out.append((F,cap))
    assert sorted(cap for _,cap in out)==[0,0,3,6]
    return out

def witness():
    S=(1,10,68);B=annihilator(S);assert B==(256,128,68,32,16,10)
    rs=[mrank(x) for x in span(B)]
    V=(1,2,8,16);F=span(V);a=4;A,shift=hyperplane(a)
    signs=[int(rs[x]==2)^int(x in F and rs[x]>=2) for x in range(64)]
    E=span(A)
    assert anf([int(rs[x]==2) for x in F],4)==[6,9]
    assert anf([signs[x] for x in E],5)==[16,17]
    assert anf([signs[x^shift] for x in E],5)==[0,8,17,18,20]
    for x in range(64):
        t=1-2*signs[x]
        if x in F:t+=2*(1-2*int(rs[x]==2))
        if x==0:t+=8
        assert t==[11,3,-1,1][rs[x]]
    return {"constraints":S,"frequency_basis":B,"middle_support":V,
            "low_normal":a,"middle_sign_ANF":[6,9],
            "low_sign_ANF_0":[16,17],"low_sign_ANF_1":[0,8,17,18,20]}

def main(exe):
    stats=Counter();orbits=[]
    for line in subprocess.check_output([exe],text=True).splitlines():
        *S,size=map(int,line.split());orbits.append((tuple(S),size))
    orbits.sort();assert len(orbits)==68 and sum(s for _,s in orbits)==788035
    assert len({S for S,_ in orbits})==68
    F=flags(stats);two=[];three=[]
    for S,size in orbits:
        B=annihilator(S);assert len(B)==6
        rs=[mrank(x) for x in span(B)]
        L=basis(i for i,v in enumerate(rs) if v==1)
        good=two_low(S,B,rs,L,stats)
        if good:two.append((S,size,len(good)))
        if three_low(B,rs,L,stats):
            h=cubic_support(B)
            three.append((S,size,h,sum(h<=cap for _,cap in F)))
    assert stats["rank_one_set_linear_orbits"]==3
    assert stats["high_pair_hyperplanes"]==189
    assert stats["middle_supports"]==2800
    assert stats["quadratic_middle_sign"]==838
    assert stats["halfspace_pairs"]==52794
    assert len(two)==5 and sum(n for _,_,n in two)==155
    assert stats["relaxed_packet_value_checks"]==155*64
    assert stats["cubic_free_span"]==21 and stats["three_low_sign_pairs"]==6339
    assert len(three)==19 and sum(n for *_,n in three)==21
    print(json.dumps({"status":"PASS","scope":"rank five d=3 necessary envelopes only",
         "constraint_spaces":788035,"orbits":68,"two_low_survivors":two,
         "three_low_survivors":three,"flag_caps":[cap for _,cap in F],
         "relaxed_witness":witness(),"stats":dict(stats)},indent=2))

if __name__=="__main__":
    assert __debug__
    main(sys.argv[1])
