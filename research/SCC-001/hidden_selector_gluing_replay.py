"""Exact tests of one-hidden-selector compatibility and two-selector gluing."""
from collections import defaultdict
from itertools import product
from random import Random

def basis(xs):
    B={}
    for x in xs:
        while x:
            k=x.bit_length()-1
            if k in B:x^=B[k]
            else:B[k]=x;break
    return list(B.values())
def rank(xs):return len(basis(xs))
def span(xs):
    S={0}
    for x in xs:S|={v^x for v in S}
    return S
def mask(xs):return sum(1<<i for i,x in enumerate(xs) if x)
def parity(x):return x.bit_count()&1

def small():
    cases=both=trivial=0
    for n,m in ((2,2),(2,3),(3,3),(3,4),(4,4)):
        N=n*m;one=(1<<N)-1
        L=[mask(i==k for i in range(n) for j in range(m)) for k in range(1,n)]
        R=[mask(j==k for i in range(n) for j in range(m)) for k in range(1,m)]
        A=span([one]+L+R);AL=span([one]+L);AR=span([one]+R)
        for h in range(1<<(N-1)):
            h<<=1
            if h in A:continue
            K0={v for v in A if not v&h};K1={v for v in A if v&h==v}
            U={v for v in A if (v&h) in A or ((v&h)^h) in A}
            assert U=={a^b^c for a in (0,one) for b in K0 for c in K1}
            assert len(U)==2*len(K0)*len(K1)
            if len(K0)>1 and len(K1)>1:
                assert U<=AL or U<=AR;both+=1
            else:
                if len(K1)==1:assert all((h&v) in (0,h) for v in U)
                if len(K0)==1:assert all((h&v) in (v,v^one^h) for v in U)
                trivial+=1
            cases+=1
    assert both and trivial
    print('PASS complete anchored hidden selectors',cases,'localized split',both,'trivial action',trivial)

def base():
    A=[i|(g<<2)|(d<<3)|((i^j)<<4) for d,g,ii,jj in [(0,0,range(3),range(3)),(1,0,range(2),range(3)),(1,1,[0],[0])] for i in ii for j in jj]
    B=[(x&3)|(x&12)|((x&3)<<4 if x&4 else 0) for x in range(16)]
    vals=[mask(parity(x&a) for a in A) for x in range(64)];inv={a:x for x,a in enumerate(vals)};cores=[];fibres=0
    for q in range(1,64):
        U=[u for u in range(1,64) if vals[u]&vals[q] in inv]
        for i,u in enumerate(U):
            for v in U[i+1:]:
                qu,qv=inv[vals[u]&vals[q]],inv[vals[v]&vals[q]];W=span((q,u,v,qu,qv))
                if len(W)!=16:continue
                Ds=[span((q,qu^(z*u),qv^(z*v))) for z in (0,1)];cells=defaultdict(list)
                for b in B:cells[min(b^w for w in W)].append(b)
                assert all(not any(all(a^b in D for a in C for b in C) for D in Ds) for C in cells.values())
                cores.append((q,u,v,qu,qv));fibres+=len(cells)
    assert len(cores)==36 and fibres==144
    return vals,cores

def gluing():
    rng=Random(2026120907);vals,cores=base();N=256;one=(1<<N)-1
    banks=[[mask((v>>k)&1 for i in range(16) for j in range(16) for k in [i if t==0 else j]) for v in vals] for t in range(2)]
    V=span([bank[1<<k] for bank in banks for k in range(6)])
    checks=sat=offsets=hidden_sources=0
    for _ in range(6000):
        c=rng.randrange(2);eps=[0]*4 if c else [rng.randrange(2) for _ in range(4)]
        loc=[[banks[i][a] for a in rng.choice(cores)] for i in range(2)]
        S=0
        for i,(q,u,v,qu,qv) in enumerate(loc):S|=(u^(eps[2*i]*one))|(v^(eps[2*i+1]*one))
        h=(c*S)^ (rng.getrandbits(N)&(one^S)&(one^1))
        if h in V:continue
        Q=[loc[i][0]^h for i in range(2)];W=V|{v^h for v in V};K=[];local=[]
        for i,(q,u,v,qu,qv) in enumerate(loc):
            qi=Q[i];a,b=eps[2*i:2*i+2]
            assert qi not in V and (qi&u)==qu^(c*u)^(a*h) and (qi&v)==qv^(c*v)^(b*h)
            # Original sources may also be hidden. Adding the selector leaves each core and each fixed-bit variation space unchanged.
            e,f=rng.randrange(2),rng.randrange(2);U=u^(e*qi);T=v^(f*qi);hidden_sources+=e+f
            K+= [qi,U,T,qi&U,qi&T]
            local+= [q,u,v,qu,qv]
            assert all(k in W for k in K)
            for z in (0,1):
                assert span((qi,(qi&U)^(z*U),(qi&T)^(z*T)))==span((qi,(qi&u)^(z*u),(qi&v)^(z*v)))
                # Projection along h gives the local D_(z+c), since h is independent of V.
                def proj(x):return x if x in V else x^h
                assert {proj(x) for x in span((qi,(qi&U)^(z*U),(qi&T)^(z*T)))}==span((q,qu^((z^c)*u),qv^((z^c)*v)))
                checks+=1
        assert rank(K)<=9
        if rank(K)==9:assert span(K)==span(local+[h]);sat+=1
        offsets+=c
    assert sat and offsets and hidden_sources
    print('PASS two hidden selector gluing fixtures',checks//4,'fixed-bit projection checks',checks,'rank-nine core spans',sat,'offset-one fixtures',offsets,'hidden original sources',hidden_sources)

if __name__=='__main__':
    assert __debug__;small();gluing()
