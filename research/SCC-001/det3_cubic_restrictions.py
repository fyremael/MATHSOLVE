#!/usr/bin/env python3
"""Exact det3 minimum cubic-killing linear constraint spaces and depth-two obstruction."""
from det3_exact import basis, elements, planes, gen_det, canon
from itertools import combinations,permutations
from collections import Counter
import json
N=9
H={sum(1<<(3*i+j) for i,j in enumerate(p)) for p in permutations(range(3))}
def multiply(v,b):
    out=0
    while v:
        l=v&-v;v^=l
        s=l.bit_length()-1
        for i in range(N):
            if (b>>i&1) and not (s>>i&1):
                out^=1<<(s|(1<<i))
    return out
Hmask=sum(1<<s for s in H)
pre=[multiply(Hmask,a) for a in range(512)]
def kernel(a,b):
    v=multiply(pre[a],b)
    return N-len(basis(multiply(v,1<<i) for i in range(N)))
def matrix_rank(a):
    return len(basis((a>>(3*i))&7 for i in range(3)))
def compressions():
    out=set()
    for a in range(1,8):
        out.add(basis(sum((1<<(3*i+j)) for i in range(3) if a>>i&1) for j in range(3)))
        out.add(basis(sum((1<<(3*j+i)) for i in range(3) if a>>i&1) for j in range(3)))
    assert len(out)==14
    return out
def run():
    spaces=compressions()
    # All 2D planes inside all 14 compression spaces, each has unique extension.
    expected={}
    for S in spaces:
        assert not multiply(multiply(pre[S[0]],S[1]),S[2])
        for a,b in combinations(elements(S)[1:],2):
            P=canon(a,b)
            assert P not in expected or expected[P]==S
            expected[P]=S
    assert len(expected)==98
    # Independently enumerate all 2D spaces with no orbit reduction.
    cases={canon(a,b) for a,b in combinations(range(1,512),2)}
    assert len(cases)==43435
    hist=Counter()
    for a,b in sorted(cases):
        d=kernel(a,b)
        assert d==2+((a,b) in expected)
        hist[d]+=1
    # Every 3-space with H wedge volume zero contains seven 2-spaces.
    assert hist[3]//7==14 and hist[3]%7==0
    # Any two distinct compression spaces intersect in dimension at most one.
    for A,B in combinations(spaces,2):
        assert len(A)+len(B)-len(basis((*A,*B)))<=1
    # Rank-one form check and list exact compression planes.
    assert all(matrix_rank(v)==1 for A in spaces for v in elements(A) if v)
    print(json.dumps({"status":"PASS","plane_count":len(cases),"kernel_dimensions":dict(hist),"minimum_cubic_killing_spaces":len(spaces),"unique_extension_planes":len(expected),"pairwise_intersections":91,"compression_bases":sorted(spaces)},indent=2))
if __name__=="__main__":run()
