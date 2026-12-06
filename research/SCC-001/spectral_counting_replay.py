#!/usr/bin/env python3
"""Exact finite graph-fibre and four-mask tests for the counting-spectrum reduction."""
from itertools import combinations_with_replacement
from random import Random
import json

def bit(x,i): return (x>>i)&1
def op(kind,a,b):
    if kind=="and": return a&b
    if kind=="xor": return a^b
    if kind=="not": return 1^a
    raise ValueError(kind)

def extend(u,w,p,k,gates):
    y=u|(w<<p)
    for j,(kind,a,b) in enumerate(gates):
        y|=op(kind,bit(y,a),bit(y,b))<<(p+k+j)
    return y

def H(y,p,k,gates):
    a=y&((1<<p)-1)
    for j,(kind,i,h) in enumerate(gates):
        a|=(bit(y,p+k+j)^op(kind,bit(y,i),bit(y,h)))<<(p+j)
    return a|(bit(y,p+k+len(gates)-1)<<(p+len(gates)))

def walsh(a):
    a=list(a);step=1
    while step<len(a):
        for j in range(0,len(a),2*step):
            for i in range(j,j+step):
                x,y=a[i],a[i+step];a[i]=x+y;a[i+step]=x-y
        step*=2
    return a

def full(p,k,gates,stats):
    l=len(gates);ny=p+k+l;nx=p+l+1;n=nx+ny;out=1<<(nx-1)
    mask=(1<<nx)-1
    hv=[H(y,p,k,gates) for y in range(1<<ny)]
    counts=[sum(bit(extend(u,w,p,k,gates),ny-1) for w in range(1<<k)) for u in range(1<<p)]
    # Complete graph-fibre histogram and independent unique-extension check.
    fibre=[0]*(1<<nx)
    for y,h in enumerate(hv):
        fibre[h]+=1
        if not (h&((out-1)^((1<<p)-1))):
            assert y==extend(y&((1<<p)-1),(y>>p)&((1<<k)-1),p,k,gates)
            stats["valid_extensions"]+=1
    # Actual circuit truth tables, then complete integer Walsh transforms.
    base=[((a&mask)&(hv[a>>nx]&(out-1))).bit_count()&1 for a in range(1<<n)]
    alpha=[bit(a,nx-1) for a in range(1<<n)]
    beta=[bit(a,n-1) for a in range(1<<n)]
    old=[walsh([(-1)**(f^(u if c&1 else 0)^(v if c&2 else 0)) for f,u,v in zip(base,alpha,beta)]) for c in range(4)]
    new=walsh([(-1)**(f^(u&v)) for f,u,v in zip(base,alpha,beta)])
    for a,v in enumerate(new):
        assert 2*v==old[0][a]+old[1][a]+old[2][a]-old[3][a]
        stats["four_mask_frequency_checks"]+=1
    # All frequencies also verify the complete fibre-character formula.
    # Accumulate signed histograms in the y-frequency direction, by H labels.
    rows=[[0]*(1<<ny) for _ in range(1<<nx)]
    for y,h in enumerate(hv):rows[h][y]=1
    for a,row in enumerate(rows):
        for b,v in enumerate(walsh(row)):
            assert new[a|(b<<nx)]==v*(1<<nx)
            stats["full_fibre_frequency_checks"]+=1
    for u,c in enumerate(counts):
        a=u|out
        assert fibre[a]==c and fibre[u]==(1<<k)-c
        assert [w[a]//(1<<nx) for w in old]==[0,1<<k,0,(1<<k)-2*c]
        assert new[a]//(1<<nx)==c
        # Any sign gauge, using sufficient signed residue precision.
        for s in (0,1,3):
            mod=1<<(s+k+2)
            for sign in (-1,1):
                z=(sign*(c<<s))%mod
                signed=z if z<mod//2 else z-mod
                assert abs(signed)>>s==c
                assert ((z>>s)&1)==c%2
                stats["gauge_residue_checks"]+=1
        stats["instance_counts"]+=1
    # Singleton fibres imply granularity ny by an odd integer numerator.
    vals=[abs(v)//(1<<nx) for v in new if v]
    if 1 in counts:
        assert any(v&1 for v in vals)
        stats["singleton_granularity_fixtures"]+=1
    stats["full_circuits"]+=1
    return {"p":p,"witness_bits":k,"gates":l,"input_bits":n,"counts":counts}

def programmable_catalog(k,stats):
    # Every clause is a multiset of three signed literals, including repeats.
    catalog=list(combinations_with_replacement(range(2*k),3))
    p=len(catalog);gates=[]
    def emit(kind,a,b=0):
        i=p+k+len(gates);gates.append((kind,a,b));return i
    violations=[]
    # literal 2i is x_i; 2i+1 is not x_i.
    neg=[emit("not",p+i) for i in range(k)]
    for c,lits in enumerate(catalog):
        zeros=[neg[l//2] if l%2==0 else p+l//2 for l in lits]
        v=emit("and",zeros[0],zeros[1]);v=emit("and",v,zeros[2])
        violations.append(emit("and",c,v))
    # No enabled clause may be violated.
    cur=emit("not",violations[0])
    for v in violations[1:]:cur=emit("and",cur,emit("not",v))
    l=len(gates);ny=p+k+l;out=1<<(p+l)
    rng=Random(202612063+k)
    masks=list(range(1<<p)) if p<=8 else [rng.randrange(1<<p) for _ in range(128)]
    # An explicit mask whose sole witness is all zero.
    unique=sum(1<<catalog.index((2*i+1,)*3) for i in range(k))
    masks += [0,unique,(1<<p)-1]
    for u in masks:
        expected=0;actual=0
        for w in range(1<<k):
            sat=all(not bit(u,c) or any(bit(w,a//2)^(a%2) for a in lits) for c,lits in enumerate(catalog))
            y=extend(u,w,p,k,gates);h=H(y,p,k,gates)
            assert h==(u|(out if sat else 0))
            expected+=sat;actual+=bool(h&out)
            stats["catalog_witness_extensions"]+=1
        assert actual==expected
        if u==unique:assert actual==1
        stats["catalog_instances"]+=1
    return {"witness_bits":k,"clause_catalog":p,"verifier_nodes":l,"graph_variables":ny,"multiplier_bits":p+l+1,"tested_masks":len(masks)}

if __name__=="__main__":
    from collections import Counter
    stats=Counter()
    fixtures=[
        full(1,1,[("and",0,1)],stats),
        full(1,2,[("xor",0,1),("and",2,3)],stats),
        full(2,1,[("not",0,0),("and",1,2),("xor",3,4)],stats),
        full(1,2,[("and",1,2),("xor",0,3),("not",4,0)],stats),
        full(2,2,[("and",0,2),("and",1,3),("xor",4,5)],stats),
    ]
    catalogs=[programmable_catalog(k,stats) for k in (1,2,3)]
    print(json.dumps({"status":"PASS","stats":dict(stats),"full_fixtures":fixtures,"catalogs":catalogs},indent=2))
