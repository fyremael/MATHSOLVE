"""Exact joint transport, transversal rank, and coalition incompatibility."""
from itertools import combinations
from random import Random
from target_ideal_replay import Space, kernel, affine, coords
from horizon_safe_simulation_replay import span, draw, require
from fourier_fibre_replay import parity
from collective_obstruction_replay import (
    dual, syndrome, monomials, rm, all_subspaces, saturate, independent_sample,
)

def intersect(X,Y):
    return kernel(X,Y.reduce)

def relations(systems,V):
    A=Space(x for S in systems for x in S)
    F=lambda x:syndrome(list(V),x)
    R=kernel(A,F)
    locals_=[kernel(S,F) for S in systems]
    L=Space(x for S in locals_ for x in S)
    require(all(x in R for x in L),"marginal relations in joint space")
    return R,L,locals_

def transport(systems,V,g):
    V1=Space([*V,g])
    R,L,P=relations(systems,V);R1,L1,P1=relations(systems,V1)
    e=lambda x:parity(x&g)
    require(R1.equal(kernel(R,e)),"joint cut")
    require(all(S1.equal(kernel(S,e)) for S,S1 in zip(P,P1)),"marginal cuts")
    b=len(R)-len(R1);r=len(L)-len(L1)
    K=intersect(R1,L);C=Space([*R1,*L])
    require(all(x in K for x in L1),"kernel inclusion")
    require(len(R1)-len(L1)-(len(R)-len(L))==r-b,"rank transport")
    require(len(R1)-len(L1)==len(R)-len(L)+len(K)-len(L1)-(len(R)-len(C)),"exact sequence")
    require(0<=b<=1 and r>=0 and r<=sum(any(e(x) for x in S) for S in P),"gate capacity")
    return len(R)-len(L),len(R1)-len(L1)

def check_transport(rng):
    cases=0;ups=downs=0
    for n in range(3,7):
        A0=affine(n)
        for _ in range(32):
            f=rng.getrandbits(1<<n)
            A=dual(n,Space([*A0,f]))
            systems=[independent_sample(A,rng.randrange(1,min(4,len(A))+1),rng)
                     for _ in range(rng.randrange(2,8))]
            V=Space(A0)
            for _ in range(5):
                u,v=draw(V,rng),draw(V,rng);g=u&v
                x,y=transport(systems,V,g)
                ups+=y>x;downs+=y<x;cases+=1
                V.add(g)
    births=[]
    for n in range(4,9):
        a,b,c,d,*_=coords(n);g=a&b;f=c&d;V0=affine(n)
        A=dual(n,Space([*V0,f]));e=lambda x:parity(x&g)
        l=next(x for x in A if e(x));K=kernel(A,e)
        B=Space([l,*[l^x for x in K]])
        # Space elimination changes the basis, so preserve the original
        # list of e-value-one representatives as the measurement lines.
        lines=[Space([x]) for x in [l,*[l^x for x in K]]]
        require(B.equal(A) and all(e(next(iter(S))) for S in lines),"independent active lines")
        x,y=transport(lines,V0,g)
        require(x==0 and y==len(A)-1,"exponential defect birth")
        V=Space([*V0,g])
        require(f not in V,"noncompleted birth")
        z,w=transport(lines,V,f)
        require(z==w==y and f in Space([*V,f]),"nonzero terminal defect")
        births.append((n,y))
    print("joint gate transports",cases,"births",ups,"deaths",downs,"explicit exponential births",births,flush=True)

def key(S):
    return frozenset(span(S))

def subspaces(A):
    B=list(A);out=[]
    for levels in all_subspaces(len(B)):
        for S in levels:
            vals=[]
            for z in S:
                v=0
                for j,b in enumerate(B):
                    if z>>j&1:v^=b
                vals.append(v)
            out.append(frozenset(vals))
    return out

def dim(S):
    return len(S).bit_length()-1

def state_graph():
    initial=key(affine(3));G={};todo=[initial];seen={initial}
    while todo:
        V=todo.pop()
        if len(V)==256:G[V]=set();continue
        products={u&v for u in V for v in V}-V
        succ={V|frozenset(x^g for x in V) for g in products}
        G[V]=succ
        for W in succ-seen:seen.add(W);todo.append(W)
    return initial,G

def check_transversal(rng):
    initial,G=state_graph()
    order=sorted(G,key=len,reverse=True)
    a,b,c=coords(3);targets=span(Space([a&b,a&c,b&c,a&b&c]))[1:]
    systems=obstructions=states=transitions=exact=0
    for f in targets:
        A=dual(3,Space([*initial,f]));subs=subspaces(A)
        bad=set()
        for J in subs:
            L=list(Space(J))
            Z,_=saturate(affine(3),L,8-dim(J),rng,allow_stall=True)
            blocked=f not in Z
            other=not any(f in V and all(not parity(l&v) for l in L for v in Space(V)) for V in G)
            require(blocked==other,"safe closure versus actual history graph")
            if blocked:bad.add(J)
        minimal={J for J in bad if not any(K<J for K in bad)}
        require(all(dim(J)>=3 for J in minimal),"one/two constraint compatibility")
        obstructions+=len(minimal)
        dist={}
        for V in order:dist[V]=0 if f in V else 1+min(dist[W] for W in G[V])
        for AA in subs:
            D={};cost={};Rdim={}
            for V in order:
                R=frozenset(l for l in AA if all(not parity(l&v) for v in Space(V)))
                Rdim[V]=dim(R)
                survivors=[J for J in minimal if J<=R]
                val=dim(R)-max(dim(T) for T in subs if T<=R and not any(J<=T for J in survivors))
                D[V]=val
                if f in V:cost[V]=0
                else:cost[V]=min(Rdim[V]-Rdim[W]+cost[W] for W in G[V])
                require(val==cost[V],"transversal versus exact minimum actual leakage")
                if survivors:
                    h=min(dim(J) for J in survivors);M=len(survivors)
                    r=0
                    while (1<<(r*h))<=M:r+=1
                    require(val<=min(dim(R)-h+1,r),"union bound ceiling")
                else:require(val==0,"empty obstruction family")
                if dim(AA)==len(A):
                    require(val==max(0,dist[V]-1),"full measurement equivalence")
                    exact+=1
                for W in G[V]:
                    require(0<=val-D[W]<=1,"one-gate transversal capacity")
                    transitions+=1
                states+=1
            systems+=1
    print("actual feature states",len(G),"graph edges",sum(map(len,G.values())),
          "target-measurement systems",systems,"minimal obstructions",obstructions,
          "state leakage comparisons",states,"one-gate checks",transitions,
          "full measurement checks",exact,flush=True)

def check_coalitions(rng):
    from constraint_polar_rank_replay import coefficient_mask
    chains=0;gates=0;coalitions=0;safe_gates=0
    for n in range(2,9):
        M=monomials(n);f=M[-1]
        masks=[coefficient_mask(n,tuple(i for i in range(n) if I>>i&1)) for I in range(1<<n)]
        for d in range(1,n):
            V0=rm(M,d);V=Space(V0)
            A=[masks[I] for I in range(1,1<<n) if d<I.bit_count()<n]
            require(len(A)==(1<<n)-len(V0)-1,"full measurement dimension")
            chunks=[sum(1<<i for i in range(j,min(n,j+d))) for j in range(0,n,d)]
            g=M[chunks[0]]
            L=Space(syndrome(A,v) for v in V)
            require(len(L)==0,"initial leakage")
            for j in chunks[1:]:
                h=M[j]
                require(g in V and h in V,"actual chunk operands")
                g=g&h;V.add(g);L.add(syndrome(A,g));gates+=1
            s=(n+d-1)//d-1
            require(g==f and s==len(chunks)-1 and len(L)==s-1,"exact monomial leakage")
            chains+=1
    for d in range(1,4):
        n=2*d+1;M=monomials(n);f=M[-1];V=rm(M,d)
        A=dual(n,Space([*V,f]))
        require(len(A)==(1<<(2*d))-1,"full coalition dimension")
        H=Space([*V,f]);P=Space(u&v for u in V for v in V)
        require(intersect(P,H).equal(V),"full coalition stalls")
        k=2 if d==1 else min((1<<(d+1))-3,((1<<(d+2))-3)//3)
        for _ in range(4):
            J=list(independent_sample(A,k,rng))
            Z,q=saturate(V,J,(1<<n)-k,rng)
            require(f in Z and all(not syndrome(J,z) for z in Z),"proper coalition safe completion")
            coalitions+=1;safe_gates+=q
    print("exact chunk-chain fixtures",chains,"gates",gates,
          "buffered coalition completions",coalitions,"safe gates",safe_gates,flush=True)

if __name__=="__main__":
    rng=Random(301126)
    check_transport(rng);check_transversal(rng);check_coalitions(rng);print("PASS")
