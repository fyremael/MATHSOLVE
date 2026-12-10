#!/usr/bin/env python3
"""Finite linear-algebra checks supporting the det3 AND-depth-two exclusion."""
from det3_cubic_restrictions import *
from itertools import product
def contract2(a,b):
    out=0
    for s in H:
        I=[i for i in range(9) if s>>i&1]
        for i,j,k in permutations(I):
            if a>>i&1 and b>>j&1:out^=1<<k
    return out
def kernel_list(cols):
    B={};K=[]
    for i,v in enumerate(cols):
        x=1<<i
        for p,(w,y) in sorted(B.items(),reverse=True):
            if v>>p&1:v^=w;x^=y
        if v:B[v.bit_length()-1]=(v,x)
        else:K.append(x)
    return K
def ext(a,b,n):
    return sum((((a>>i&1)&(b>>j&1))^((a>>j&1)&(b>>i&1)))<<(i*n+j) for i,j in combinations(range(n),2))
def spanrank(xs):return len(basis(xs))
def replay():
    stats=Counter()
    for d in range(3):
        cols=[]
        for I in combinations(range(9),d):
            v=Hmask
            for i in I:v=multiply(v,1<<i)
            cols.append(v)
        assert spanrank(cols)==len(cols)
        stats["annihilator_columns"]+=len(cols)
    # Full 511-matrix mixed-polar kernel census, no symmetry.
    for a in range(1,512):
        K=kernel_list([contract2(a,1<<i) for i in range(9)])
        r=matrix_rank(a)
        assert len(K)=={1:5,2:3,3:1}[r]
        if r==2:assert any(contract2(b,c) for b,c in combinations(K,2))
        stats[f"rank_{r}_mixed_kernel"]+=1
    # Four formal quadratic feature directions, two terminal products.
    e12=ext(1,2,4)
    for a,b,c,d in product(range(16),repeat=4):
        v=ext(a,b,4)^ext(c,d,4)
        if v==0:
            assert spanrank([a,b,c,d])<=2
            stats["zero_wedge_cases"]+=1
        elif v==e12:
            assert spanrank([z>>2 for z in (a,b,c,d)])<=1
            stats["single_pair_wedge_cases"]+=1
    # Exact rank-seven raw operand dependence. Exterior 4-vectors
    # vanish on the quotient by r iff wedging with r is zero.
    pairs=list(combinations(range(4),2))
    for r in range(1,256):
        k=sum(bool(r&(3<<(2*i))) for i in range(4))
        if k<2:continue
        cols=[]
        for i,j in pairs:
            s=(3<<(2*i))|(3<<(2*j));cols.append(sum(1<<(s|(1<<h)) for h in range(8) if r>>h&1 and not s>>h&1))
        K=kernel_list(cols)
        if k==2:
            p=tuple(i for i in range(4) if r&(3<<(2*i)))
            assert K==[1<<pairs.index(p)]
        else:assert not K
        stats["rank_seven_relation_cases"]+=1
    print(json.dumps({"status":"PASS","stats":dict(stats)},indent=2))
if __name__=="__main__":replay()
