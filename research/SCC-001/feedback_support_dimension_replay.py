"""Exact truth-table/ANF regression for the shared feedback support bound."""
from collections import Counter
from random import Random
from target_ideal_replay import Space, kernel, coords
from spectral_strata_replay import anf, require, values
from switched_bent_synthesis import target


def bits(x):
    while x:
        b=x&-x
        yield b.bit_length()-1
        x^=b


def lin(mask, vv):
    z=0
    for j in bits(mask):
        z^=vv[j]
    return z


def leading(f,n):
    a=anf([(f>>i)&1 for i in range(1<<n)])
    d=max((i.bit_count() for i,v in enumerate(a) if v),default=-1)
    return d,[i for i,v in enumerate(a) if v and i.bit_count()==d]


def contraction(H,v):
    out=0
    for m in H:
        for i in bits(m&v):
            out^=1<<(m^(1<<i))
    return out


def check_target():
    f=sum(target(x)<<x for x in range(1<<16))
    d,H=leading(f,16)
    C=Space(contraction(H,1<<i) for i in range(16))
    require(d==4 and len(C)==14,"literal quartic essential dimension")
    require(len(H)==4,"literal four leading monomials")
    print("target",1<<16,"values, degree",d,"essential dimension",len(C),flush=True)


def check_history(rng,n,t,k4,ct):
    if k4:
        # Four chronologically ordered feedback positions, not necessarily adjacent.
        J=sorted(rng.sample(range(t-1),4))
        v=[(1<<J[0])^(1<<i) for i in J[1:]]
        # Ensure the last pair of the history consumes all remaining directions.
        masks=[]
        for i in range(t):
            allowed=[m for m in values(v) if m<1<<i]
            masks.append(tuple(rng.choice(allowed) for _ in range(2)))
        masks[-2]=(v[0],v[1]) if J[-1]<t-2 else (v[0],0)
        masks[-1]=(v[1],v[2])
    else:
        allowed_support=sum(1<<i for i in range(t-1) if rng.randrange(2))
        masks=[tuple(rng.randrange(1<<i)&allowed_support for _ in range(2))
               for i in range(t)]
    forms=[tuple(rng.randrange(1<<(n+1)) for _ in range(2)) for _ in range(t)]
    V=Space(m for pair in masks for m in pair)
    basis=list(V);k=len(basis)
    Jmask=0
    for v in basis:Jmask|=v
    r=Jmask.bit_count()
    coeff={m:i for i,m in enumerate(values(basis))}
    if k4:require(k==3 and r==4,"actual K4 support")
    # Affine form encoding: slope in low n bits, constant at bit n.
    allones=(1<<(1<<n))-1
    xs=coords(n)
    av=xs+[allones]
    g=[]
    for (a,b),(p,q) in zip(forms,masks):
        g.append((lin(a,av)^lin(p,g))&(lin(b,av)^lin(q,g)))
    h=[lin(v,g) for v in basis]
    S=Space(a&((1<<n)-1) for i in bits(Jmask) for a in forms[i])
    # Kernel of evaluation on S: all supported gates invariant in its directions.
    U=kernel(Space(1<<i for i in range(n)),
             lambda v:sum(((v&s).bit_count()%2)<<j for j,s in enumerate(S)))
    for u in U:
        for i in bits(Jmask):
            require(all(((g[i]>>x)^(g[i]>>(x^u)))&1==0
                        for x in range(1<<n)),"source gate depends only on S")
            ct["source_invariance_checks"]+=1
    for out in (rng.randrange(1<<t),(1<<t)-1):
        f=lin(out,g)
        P=0;A=[0]*k;B=set()
        for i in bits(out):
            a,b=forms[i];p,q=map(coeff.get,masks[i])
            P^=lin(a,av)&lin(b,av)
            for j in bits(p):A[j]^=b
            for j in bits(q):A[j]^=a
            for j in bits(p):
                for l in bits(q):
                    if j==l:A[j]^=1<<n
                    else:B^={tuple(sorted((j,l)))}
        reconstruct=P
        for a,hj in zip(A,h):reconstruct^=lin(a,av)&hj
        for j,l in B:reconstruct^=h[j]&h[l]
        require(f==reconstruct,"exact common-feature expansion")
        T=Space([*S,*(a&((1<<n)-1) for a in A)])
        require(len(T)<=2*r+k,"shared slope span")
        d,H=leading(f,n)
        if d>=3:
            rank=len(Space(contraction(H,1<<i) for i in range(n)))
            require(rank<=len(T)<=2*r+k,"essential dimension bound")
            Z=kernel(Space(1<<i for i in range(n)),
                     lambda v:sum(((v&s).bit_count()%2)<<j for j,s in enumerate(T)))
            for z in Z:require(not contraction(H,z),"actual common slope annihilator")
            ct["leading_symbol_checks"]+=1
            ct["annihilator_checks"]+=len(Z)
            if 2*r+k<n:ct["nontrivial_numeric_bound"]+=1
            if k4:ct["K4_high_degree_outputs"]+=1
        ct["outputs"]+=1
    ct["histories"]+=1
    ct["K4_histories"]+=k4


def main():
    check_target()
    rng=Random(20261211);ct=Counter()
    for i in range(240):
        check_history(rng,5+i%6,4+i%7,False,ct)
    for i in range(48):
        check_history(rng,12,10,True,ct)
    require(ct["histories"]==288 and ct["outputs"]==576
            and ct["K4_high_degree_outputs"]>0 and ct["nontrivial_numeric_bound"]>0,
            "nonvacuous regression")
    print("support regression",dict(ct),flush=True)
    print("PASS",flush=True)


if __name__=="__main__":main()
