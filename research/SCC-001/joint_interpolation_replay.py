"""Exact shared-prefix interpolation and local/global continuation checks."""
from itertools import combinations
from math import comb
from random import Random
from target_ideal_replay import Space, affine, coords
from collective_obstruction_replay import monomials, rm, dual
from spectral_strata_replay import anf, values
from full_support_measurement_replay import Field
from horizon_safe_simulation_replay import require
from fourier_fibre_replay import parity

def degree(f,n):
    return max((i.bit_count() for i,v in enumerate(anf([(f>>x)&1 for x in range(1<<n)])) if v),default=0)

def field_prefix(n,k):
    field=Field(n);N=1<<n;X=coords(n);one=(1<<N)-1
    V=affine(n);P={0:[one]+[0]*(n-1),1:X}
    power=Space([one,*X]);gates=0;rank_checks=0
    for i in range(2,k):
        if i%2==0:
            factors=P[i//2]
            terms=[field.mul(1<<a,1<<a) for a in range(n)]
            P[i]=[0]*n
            for j in range(n):
                for a,v in enumerate(factors):
                    if terms[a]>>j&1:P[i][j]^=v
        else:
            P[i]=[0]*n
            for a,u in enumerate(P[i-1]):
                for b,v in enumerate(X):
                    require(u in V and v in V,"available multiplication operands")
                    g=u&v;old=len(V);V.add(g);gates+=1
                    require(0<=len(V)-old<=1,"rank capacity")
                    require(degree(g,n)<=i.bit_count(),"actual intermediate degree")
                    rank_checks+=1
                    z=field.mul(1<<a,1<<b)
                    for j in range(n):
                        if z>>j&1:P[i][j]^=g
        for u in P[i]:
            require(u in V,"power available");power.add(u)
        for x in range(N):
            actual=sum(((v>>x)&1)<<a for a,v in enumerate(P[i]))
            expected=1
            for _ in range(i):expected=field.mul(expected,x)
            require(actual==expected,"independent field evaluation")
    require(gates<=n*n*max(0,(k-2)//2),"gate ceiling")
    require(len(power)<=1+n*(k//2) if k>=2 else True,"power rank ceiling")
    D=max(1,k.bit_length()-1)
    require(all(degree(v,n)<=D for v in V),"entire prefix degree")
    return V,gates,rank_checks

def restrict(v,S):
    return sum(((v>>x)&1)<<i for i,x in enumerate(S))

def eval_rows(V,N):
    return [sum(((v>>x)&1)<<i for i,v in enumerate(V)) for x in range(N)]

def interpolation():
    rng=Random(202612061);prefixes=coalitions=syndromes=gates=rankchecks=patterns=separations=0
    for n in range(2,8):
        N=1<<n
        for k in sorted({2,3,min(N,4),min(N,7),min(N,8),min(N,13)}):
            V,g,c=field_prefix(n,k);gates+=g;rankchecks+=c;prefixes+=1
            a=k//2
            L=(sum(comb(N,i) for i in range(a+1))-1).bit_length()
            require(len(V)>=L,"independent sphere packing bound")
            rows=eval_rows(list(V),N)
            D=max(1,k.bit_length()-1)
            for q in range(1,(n-1)//D+1):
                h=q*D;W=product_span(V,q)
                require(all(degree(v,n)<=h for v in W),"actual prefix continuation degree")
                f=monomials(n)[(1<<(h+1))-1]
                require(f not in W,"global obstruction on the actual field prefix")
                if len(W)<=16:
                    require(min((f^w).bit_count() for w in values(list(W)))>=1<<(n-h-1),"actual prefix global distance")
                separations+=1
            for s in sorted({1,min(k,2),min(k,3),k}):
                sets=list(combinations(range(N),s)) if comb(N,s)<=1000 else [tuple(rng.sample(range(N),s)) for _ in range(100)]
                for S in sets:
                    require(len(Space(rows[x] for x in S))==s,"joint interpolation")
                    coalitions+=1
                    if s<=4:
                        C=Space(restrict(v,S) for v in V)
                        require(len(C)==s and len(values(list(C)))==1<<s,"all response assignments")
                        patterns+=1<<s
            if sum(comb(N,i) for i in range(a+1))<=10000:
                seen=set()
                for i in range(a+1):
                    for S in combinations(range(N),i):
                        z=0
                        for x in S:z^=rows[x]
                        require(z not in seen,"distinct low-weight syndromes")
                        seen.add(z);syndromes+=1
    print("prefixes",prefixes,"actual ANDs",gates,"rank increment checks",rankchecks,"coalitions",coalitions,"response assignments",patterns,"distinct syndromes",syndromes,"field-prefix global obstructions",separations,flush=True)

def product_span(V,q):
    W=Space([max(V,key=int.bit_count)])
    # the constant one is in V, and max-weight function is exactly one
    for _ in range(q):W=Space([*W,*(u&v for u in W for v in V)])
    return W

def obstruction():
    cases=distances=collapses=0
    for n in range(2,7):
        N=1<<n;M=monomials(n)
        for d in range(1,n):
            V=rm(M,d)
            for q in range(1,(n-1)//d+1):
                h=q*d;W=product_span(V,q)
                require(W.equal(rm(M,h)),"exact relative continuation code")
                require(dual(n,W).equal(rm(M,n-h-1)),"Reed-Muller dual")
                f=M[(1<<(h+1))-1];S=(1<<(1<<(h+1)))-1
                require(f not in W and parity(S&f) and all(not parity(S&w) for w in W),"exact minimal witness fixture")
                if len(W)<=16:
                    D=min((f^w).bit_count() for w in values(list(W)))
                    require(D==1<<(n-h-1),"exact monomial continuation distance")
                    distances+=1
                g=M[(1<<(d+1))-1]
                require(g==M[(1<<d)-1]&M[1<<d] and g not in V,"one legal new gate")
                V1=Space([*V,g]);W1=product_span(V1,q)
                require(f in W1,"one-gate disappearance of obstruction")
                collapses+=1
                cases+=1
    print("relative code and dual cases",cases,"exhaustive distance checks",distances,"one-gate collapses",collapses,flush=True)

if __name__=="__main__":
    interpolation();obstruction();print("PASS",flush=True)
