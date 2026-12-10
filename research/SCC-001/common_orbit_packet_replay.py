"""Exact common operand-type packet and projected orbit residue regression."""
from collections import Counter
from random import Random
from itertools import product
from multishift_interaction_replay import direct_cells, profiles
from shift_orbit_cancellation_replay import span_basis, orbit_map
from observable_orbit_residues_replay import fw, signed
from derivative_transcript_replay import (
    history, random_history, lin, masks, one, parity, require,
)

def permitted(ops,L,D):
    C=[]
    for j,d in enumerate(D):
        A,B=profiles(ops,L,D[:j],j)
        C.append(tuple(v for v in range(4)
                 if (((v&1)*B)^((v>>1)*A)^(A&B))==d))
    require(all(C),"nonempty local operand set")
    return C

def typ(C):
    return tuple(v if len(v)!=1 else (-1,) for v in C)

def raw_spectrum(ops,C,c):
    t=len(ops);n=2*t;R=sum(2-(len(v).bit_length()-1) for v in C)
    top=R+sum(len(v)==4 for v in C)
    Z=[];pack={}
    for xi in range(1<<n):
        a=c;num=1;act=0
        for j in reversed(range(t)):
            u=xi>>(2*j)&3;d=a>>j&1
            W=sum(1-2*parity((d&v&(v>>1))^parity(u&v)) for v in C[j])
            if not W:num=0;break
            num*=W
            if len(C[j])==4 and d:act|=1<<j
            if u&1:a^=ops[j][0]
            if u&2:a^=ops[j][1]
        # scaled by 2^top, exact from local normalization 4^-t
        require((num<<top)%(1<<n)==0,"local dyadic scale")
        z=(num<<top)//(1<<n);Z.append(z)
        if z:pack.setdefault(act,set()).add(xi)
    for A,P in pack.items():
        w=next(iter(P));U={p^w for p in P}
        require(all(x^y in U for x in U for y in U),"affine raw packet")
        require(all(abs(Z[p])==1<<(top-R-A.bit_count()) for p in P),"packet magnitude")
    return Z,top,pack

def project(Z,ops,n,ell=0):
    forms=[r for _,_,a,b in ops for r in (a,b)]
    M=[r&((1<<n)-1) for r in forms];off=sum((r>>n&1)<<j for j,r in enumerate(forms))
    W=[0]*(1<<n)
    for xi,z in enumerate(Z):
        W[lin(xi,M)^ell]+=(1-2*parity(xi&off))*z
    return W

def odd(W,scale,n):
    require(all((v<<scale)%(1<<n)==0 for v in W),"exact grid")
    return {i for i,v in enumerate(W) if ((v<<scale)//(1<<n))&1}

def direction(S):
    if not S:return None
    a=next(iter(S));U=frozenset(x^a for x in S)
    require(all(x^y in U for x in U for y in U),"affine odd support")
    return U

def tests():
    rng=Random(2026121003);ct=Counter()
    for n,t,raw in [(2,1,True),(4,2,True),(6,3,True),(8,4,True),
                    (3,2,False),(4,3,False),(5,4,False)]:
        for _ in range(8):
            ops=random_history(rng,n,t,raw)
            G,P,Q=history(n,ops)
            rops=[(a,b,1<<(2*j),1<<(2*j+1)) for j,(a,b,_,_) in enumerate(ops)]
            RG,RP,RQ=history(2*t,rops)
            out=rng.randrange(1<<t);ell=rng.randrange(1<<n);F=lin(out,G)^lin(ell,masks(n))
            for b in range(1,min(n,3)+1):
                L=span_basis(rng,n,b);C=direct_cells(n,G,L);todo=set(C);seen={}
                ct["groups"]+=1
                while todo:
                    D=min(todo);I=C[D];O={orbit_map(D,L,s) for s in L};todo-=O
                    CJ=permitted(ops,L,D);T=typ(CJ)
                    require(all(typ(permitted(ops,L,d))==T for d in O),"type orbit invariance")
                    J=0
                    for d in O:J|=C[d]
                    # Independently construct formal fibre truth table.
                    K=one(2*t)
                    for j,V in enumerate(CJ):
                        U=0
                        for v in V:
                            U|=(RP[j] if v&1 else one(2*t)^RP[j])&(RQ[j] if v&2 else one(2*t)^RQ[j])
                        K&=U
                    A,top,pack=raw_spectrum(ops,CJ,0)
                    B,top2,pack2=raw_spectrum(ops,CJ,out)
                    require(top==top2,"shared scale")
                    for Z,mask in [(A,0),(B,out)]:
                        W=signed(K,lin(mask,RG),2*t)
                        require(all((v<<top)==(z<<(2*t)) for v,z in zip(W,Z)),"full raw spectrum")
                        ct["raw_entries"]+=len(W)
                    # Actual affine projection, including input-map constants.
                    for Z,mask,phase in [(A,0,0),(B,out,ell)]:
                        W=signed(I,lin(mask,G)^lin(phase,masks(n)),n)
                        V=project(Z,ops,n,phase)
                        require(all((v<<top)==(z<<n) for v,z in zip(W,V)),"exact projected spectrum")
                        ct["projected_entries"]+=len(W)
                    plane=sum(1<<j for j,v in enumerate(CJ) if len(v)==4)
                    U=direction(pack.get(plane,set()));V=direction(pack2.get(plane,set()))
                    if U is not None and V is not None:require(U==V,"common raw top directions")
                    k=len(O).bit_length()-1;q=top-k
                    U=odd(fw(J,n),q,n)
                    require(U=={a for a,z in enumerate(project(A,ops,n)) if z&1 and all(not parity(a&h) for h in L)},"unsigned orbit parity")
                    direction(U)
                    if T in seen:require(seen[T]==U,"identical unsigned top mask by type")
                    seen[T]=U
                    x=(I&-I).bit_length()-1
                    ds={h:((F>>x)^(F>>(x^h)))&1 for h in L}
                    if all(ds[h^s]==ds[h]^ds[s] for h in L for s in L):
                        dem=next(a for a in range(1<<n) if all(parity(a&h)==ds[h] for h in L))
                        phase=F^lin(dem,masks(n));V=odd(signed(J,phase,n),q,n)
                        require(V=={a for a,z in enumerate(project(B,ops,n,ell^dem)) if z&1 and all(not parity(a&h) for h in L)},"signed orbit parity")
                        W=direction(V)
                        if U and V:
                            require(direction(U)==W,"parallel projected orbit masks")
                            ct["nonzero_pairs"]+=1
                        ct["affine_response_orbits"]+=1
                        if all(len(v)<4 for v in CJ):
                            require(J.bit_count()&(J.bit_count()-1)==0,"constrained affine orbit cardinality")
                            d=n-(J.bit_count().bit_length()-1)
                            require(d<=q,"affine codimension budget")
                            if d==q:require(U and V and len(U)==len(V)==1<<d,"constrained paired exact support")
                            else:require(not U and not V,"both coarse")
                            ct["constrained_orbits"]+=1
                    ct["orbits"]+=1
    print("packet replay",dict(ct),flush=True)

def target_tests():
    rng=Random(2026121004);ct=Counter()
    for m,b in [(4,1),(5,1),(4,2)]:
        k=m-1;D=2*b*k;B=b*(2*m-3);n=D+b;N=1<<n
        Phi=[0]*(1<<b);F=0
        def response(z):
            u=a=0
            for i in range(b):
                x=z>>(2*i*k)&((1<<k)-1)
                y=z>>((2*i+1)*k)&((1<<k)-1)
                u|=(int(x==0)^int(y==0))<<i
                a^=parity(x&y)^int(y==0)
            return u,a
        for z in range(1<<D):
            u,a=response(z)
            for w in range(1<<b):
                j=z|(w<<D);Phi[u^w]|=1<<j;F|=a<<j
        P=set(range(((1<<b)-1)<<D,N))
        for I in Phi:
            require(odd(fw(I,n),B,n)==P,"literal quotient target odd plane")
            require(not odd(signed(I,F,n),B,n),"signed residue zero")
            ct["target_entries"]+=N
        # Sample exact affine subspaces of dimension 2b contained in
        # target response graphs, by fixing a bit in each singleton group.
        # These are geometric calibration pieces, not claimed circuit orbits.
        for _ in range(16):
            base=0;free=[]
            for j in range(2*b):
                i=rng.randrange(k);base|=1<<(j*k+i)
                free.append(j*k+((i+1+rng.randrange(k-1))%k))
            c=rng.randrange(1<<b);v=base|(c<<D)
            J=sum(1<<(v^sum(1<<free[j] for j in range(2*b) if w>>j&1))
                  for w in range(1<<(2*b)))
            require(J&Phi[c]==J,"piece in response graph")
            S=odd(fw(J,n),B,n)
            require(len(S)==1<<B and len(S&P)==1<<(B-b),"direction incidence cardinality")
            ct["affine_incidence_pieces"]+=1
    print("target incidence replay",dict(ct),flush=True)

if __name__=="__main__":
    tests();target_tests();print("PASS",flush=True)
