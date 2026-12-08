"""Exact regression for hidden product incidence and shared singleton defects."""
from collections import Counter,defaultdict
from itertools import product
from random import Random

def rank(xs):
    B={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in B:x^=B[j]
            else:B[j]=x;break
    return len(B)
def span(xs):
    S={0}
    for x in xs:S|={s^x for s in S}
    return S
def parity(x):return x.bit_count()&1
def mask(xs):return sum(1<<i for i,x in enumerate(xs) if x)
def basis(xs):
    B={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in B:x^=B[j]
            else:B[j]=x;break
    return list(B.values())
def red(x,B):
    for y in sorted(B,reverse=True):
        if x>>(y.bit_length()-1)&1:x^=y
    return x

def sets():
    A=[i|(g<<2)|(d<<3)|((i^j)<<4) for d,g,ii,jj in [(0,0,range(3),range(3)),(1,0,range(2),range(3)),(1,1,[0],[0])] for i in ii for j in jj]
    B=[(x&3)|(x&12)|((x&3)<<4 if x&4 else 0) for x in range(16)]
    return A,B

def cross(a,b,blocks):
    d=sum(blocks);idx=0;z=0;offset=0
    for n in blocks:
        for i in range(offset,offset+n):
            for j in range(offset+n,d):
                z|=(((a>>i&1)*(b>>j&1))^((b>>i&1)*(a>>j&1)))<<idx;idx+=1
        offset+=n
    return z

def cross_kernel():
    checks=0
    for blocks in [(1,1),(2,2),(2,1,2),(3,2,2)]:
        d=sum(blocks);masks=[];off=0
        for n in blocks:masks.append(((1<<n)-1)<<off);off+=n
        for q in range(1,1<<d):
            images=[cross(q,u,blocks) for u in range(1<<d)]
            supp=[m for m in masks if q&m]
            assert rank(images)==(d-supp[0].bit_count() if len(supp)==1 else d-1)
            if len(supp)>1:assert [u for u,z in enumerate(images) if not z]==[0,q]
            checks+=1
    print('PASS cross-product kernel selectors',checks)

def incidence():
    rng=Random(2026120801);cases=sharp=0
    for b in range(2,7):
        labels=[(i,) for i in range(b)]+[(i,j) for i in range(b) for j in range(i+1,b)]
        masks=[mask(i in label for label in labels) for i in range(b)];n=len(labels)
        for _ in range(160):
            H=basis(rng.randrange(1<<n) for _ in range(rng.randrange(1,8)))
            total=0
            for M in masks:
                # rank-nullity computes intersection with coordinate support.
                total+=len(H)-rank([x&~M for x in H])
            assert total<=2*len(H);cases+=1;sharp+=total==2*len(H)
        # One independent coordinate per edge attains equality.
        H=[1<<j for j,t in enumerate(labels) if len(t)==2]
        assert sum(len(H)-rank(x&~M for x in H) for M in masks)==2*len(H);sharp+=1
    print('PASS hidden incidence subspaces',cases,'sharp cases',sharp)

def fibres():
    A,B=sets();values=[mask(parity(a&u) for a in A) for u in range(64)];inv={v:u for u,v in enumerate(values)};triples=[];n=0
    for q in range(1,64):
        for u in range(1,64):
            for v in range(u+1,64):
                if values[q]&values[u] not in inv or values[q]&values[v] not in inv:continue
                qu,qv=inv[values[q]&values[u]],inv[values[q]&values[v]]
                W=span([q,u,v,qu,qv])
                if len(W)!=16:continue
                Ds=[span([q,qu^(u*z),qv^(v*z)]) for z in (0,1)];cells=defaultdict(list)
                for p in B:cells[min(p^w for w in W)].append(p)
                assert all(not any(all((x^y) in D for x in C for y in C) for D in Ds) for C in cells.values())
                triples.append((q,u,v,qu,qv,W,Ds));n+=len(cells)
    assert len(triples)==36 and n==144
    # Every local four-dimensional core has the stated bad-fibre property;
    # exhaustive two-core shared cross direction coefficient variation.
    tested=0
    for x in triples:
        for y in triples:
            q,u,v,qu,qv,W,Ds=x;Q,U,V,QU,QV,Z,Es=y
            # Raw visible operands may add the other selector independently.
            for e,f,g,h in product(range(2),repeat=4):
                if not (e or f) or not (g or h):continue
                for z,w in product(range(2),repeat=2):
                    # Coefficient columns for U,V,T in each group, after fixed opposite selectors.
                    # 12 local coefficient bits + one shared cross bit.
                    G=[(qu^(z*u)) ^ ((z*e*Q)<<6) ^ (e<<12), (qv^(z*v)) ^ ((z*f*Q)<<6) ^ (f<<12),q,
                       ((QU^(w*U))<<6) ^ (w*g*q) ^ (g<<12), ((QV^(w*V))<<6) ^ (w*h*q) ^ (h<<12), Q<<6]
                    # Any difference localized to one core after cancellation belongs to its D.
                    for a in G[:3]:assert (a&63) in Ds[z]
                    for a in G[3:]:assert (a&63) in (0,q)
                    for a in G[3:]:assert ((a>>6)&63) in Es[w]
                    for a in G[:3]:assert ((a>>6)&63) in (0,Q)
                    tested+=1
    print('PASS complete base fibre triples',len(triples),'bad fibres',n,'two-core shared incidence checks',tested)

if __name__=='__main__':
    assert __debug__;cross_kernel();incidence();fibres()
