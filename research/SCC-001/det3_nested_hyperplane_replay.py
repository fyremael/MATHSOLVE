#!/usr/bin/env python3
"""Exact hyperplane annihilator and radical checks for nested det3 exclusion."""
from det3_cubic_restrictions import *
from det3_depth_two_replay import contract2,kernel_list
from det3_exact import rem

def replay():
    counts=Counter()
    spaces=compressions()
    for a in range(1,512):
        I=[i for i in range(9) if i!=a.bit_length()-1]
        pairs=list(combinations(I,2))
        K=kernel_list([multiply(multiply(pre[a],1<<i),1<<j) for i,j in pairs])
        r=matrix_rank(a)
        assert len(K)==(2 if r==1 else 0)
        if r==1:
            S=[S for S in spaces if rem(S,a)==0]
            assert len(S)==2
            def ext2(b,c):
                return sum((((b>>i&1)*(c>>j&1))^((b>>j&1)*(c>>i&1)))<<k for k,(i,j) in enumerate(pairs))
            W=[]
            for B in S:
                C=basis(rem((a,),b) for b in B)
                assert len(C)==2
                W.append(ext2(*C))
            assert len(basis((*K,*W)))==2
            assert len(basis(rem((a,),b) for B in S for b in B))==4
        U=[(1<<i)^(((a>>i)&1)<<(a.bit_length()-1)) for i in I]
        cols=[sum(rem((a,),contract2(v,w))<<(j*9) for j,w in enumerate(U)) for v in U]
        assert len(basis(cols))==8
        counts[r]+=1
    # Exhaustive relation support classification for 4 blocks and 3-block products.
    triples=list(combinations(range(4),3))
    relations=Counter()
    for R in range(1,256):
        support={i for i in range(4) if R&(3<<(2*i))}
        if len(support)<2:continue
        cols=[]
        for T in triples:
            s=sum(3<<(2*i) for i in T)
            cols.append(sum(1<<(s|(1<<j)) for j in range(8) if (R>>j&1) and not (s>>j&1)))
        K=kernel_list(cols)
        expected=[1<<i for i,T in enumerate(triples) if support<=set(T)]
        assert len(K)==len(expected) and len(basis((*K,*expected)))==len(K)
        relations[len(support)]+=1
    print(json.dumps({"status":"PASS","hyperplanes":dict(counts),"relation_support_cases":dict(relations),"radical_zero":511},indent=2))
if __name__=="__main__":replay()
