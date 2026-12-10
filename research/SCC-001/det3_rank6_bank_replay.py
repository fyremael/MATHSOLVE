#!/usr/bin/env python3
"""Exact quadratic symbol endpoint census for the four-source nested det3 case."""
from det3_exact import elements, rem
def basis(xs):
    B={}
    for v in xs:
        for k,w in sorted(B.items(),reverse=True):
            if v>>k&1:v^=w
        if v:
            k=v.bit_length()-1
            for j in list(B):
                if B[j]>>k&1:B[j]^=v
            B[k]=v
    return tuple(B[k] for k in sorted(B,reverse=True))
from itertools import combinations
from collections import Counter
import json
pairs=list(combinations(range(6),2))
def ext(a,b):
    return sum((((a>>i&1)*(b>>j&1))^((a>>j&1)*(b>>i&1)))<<k for k,(i,j) in enumerate(pairs))
def edge(i,j):return 1<<pairs.index(tuple(sorted((i,j))))
D={ext(a,b) for a,b in combinations(range(1,64),2)}
assert len(D)==651 and 0 not in D
T=[edge(1,5)^edge(2,4),edge(0,5)^edge(2,3),edge(0,4)^edge(1,3)]
T2=basis(T[:2]);T3=T[2]
def run():
    Wset=set()
    # Quotient by the forced 2-dimensional bank of cofactors.
    R=sorted({rem(T2,q) for q in D}-{0})
    for a,b in combinations(R,2):
        Wset.add(basis([a,b]))
    stats=Counter();stats["quotient_pairs"]=len(Wset)
    hits=[]
    for Q in Wset:
        W=basis((*T2,*Q));assert len(W)==4
        E=set(elements(W));B=E&D
        if len(basis(B))<4:continue
        stats["attainable_four_banks"]+=1
        assert T3 not in E
        G={T3^w for w in E}&D
        for g in G:
            A={a for a in B if a^g in D}
            for a,b in combinations(A,2):
                if a^b in A: # all 7 nonzero vectors decomposable
                    hits.append((W,g,a,b));break
            else:continue
            break
    stats["possible_nonlinear_new_product_banks"]=len(hits)
    assert not hits
    print(json.dumps({"status":"PASS","stats":dict(stats),"first_hits":hits[:5]},indent=2))
if __name__=="__main__":run()
