"""Exact checks of common flag feedback, primal degree and residue density."""
from math import comb
from fractions import Fraction
from random import Random
from target_ideal_replay import Space, kernel
from spectral_strata_replay import values, anf, flags, make_strata, gauss
from fourier_fibre_replay import parity, truth, walsh
from horizon_safe_simulation_replay import require

def B(k,s):
    return sum(comb(k,j) for j in range(min(k,s)+1))

def degree(bits):
    return max((j.bit_count() for j,v in enumerate(anf(bits)) if v), default=0)

def feedback(alpha,beta):
    columns=[m>>1 for a,b in zip(alpha,beta) for m in (a,b)]
    U=Space(columns)
    basis=[U.p[i] for i in sorted(U.p)]
    piv=[v.bit_length()-1 for v in basis]
    def encode(v):
        z=0
        for i in range(len(basis)-1,-1,-1):
            if v>>piv[i]&1:v^=basis[i];z|=1<<i
        require(v==0,"feedback expansion")
        return z
    C=[encode(v) for v in columns]
    for j in range(len(alpha)):
        for v in C[2*j:2*j+2]:
            require(all(piv[i]<j for i in range(len(piv)) if v>>i&1),"triangular echelon expansion")
    return columns,basis,piv,C

def replay(rng):
    histories=rank_def=bits_count=classes_count=feedback_checks=losses=0
    for t in range(1,7):
        for rep in range(18):
            alpha=[(rng.randrange(1<<(j+1)) if rep%3 else rng.randrange(2)) for j in range(t)]
            beta=[(rng.randrange(1<<(j+1)) if rep%3 else rng.randrange(2)) for j in range(t)]
            c=rng.randrange(1<<(t+1))
            D,U,piv,C=feedback(alpha,beta);k=len(U)
            lifted=truth(t,alpha,beta,c)
            strata=make_strata(t,alpha,beta,c)
            for r in sorted({1,t,min(8,2*t+1),rng.randrange(1,min(8,2*t+1)+1)}):
                cols=[rng.randrange(1<<(2*t)) for _ in range(r)]
                M=lambda b:sum(parity(b&v)<<i for i,v in enumerate(cols))
                proj=[M(b) for b in range(len(lifted))]
                q=len(Space(proj));rank_def+=q<r
                K=kernel(Space(1<<i for i in range(2*t)),M)
                def dmap(b):
                    z=0
                    for i,col in enumerate(D):
                        if b>>i&1:z^=col
                    return z
                J=Space(dmap(v) for v in K);e=k-len(J)
                require(len(K)==2*t-q and e>=0,"kernel and quotient ranks")
                syndrome={}
                for b,a in enumerate(proj):
                    z=J.reduce(dmap(b))
                    if a in syndrome:require(syndrome[a]==z,"common quotient map")
                    syndrome[a]=z
                require(len(set(syndrome.values()))==1<<e,"quotient rank")
                require(all(sum(z==v for v in syndrome.values())==1<<(q-e) for z in set(syndrome.values())),"syndrome class size")
                ell=rng.randrange(1<<r);const=rng.randrange(2)
                F=[]
                for x,b in enumerate(values(cols)):
                    g=0;h=0
                    def gate(j):
                        a=((b>>(2*j))&1)^(alpha[j]&1)^parity(C[2*j]&h)
                        b1=((b>>(2*j+1))&1)^(beta[j]&1)^parity(C[2*j+1]&h)
                        return a&b1
                    for i,u in enumerate(U):
                        v=0
                        for j in range(piv[i]+1):
                            if u>>j&1:v^=gate(j)
                        h|=v<<i
                    for j in range(t):g|=gate(j)<<j
                    require(all(parity(u&g)==(h>>i&1) for i,u in enumerate(U)),"feedback equations")
                    val=(c&1)^parity((c>>1)&g)
                    require(val==lifted[b],"feedback evaluation")
                    F.append(val^parity(x&ell)^const);feedback_checks+=1
                deg=degree(F);require(deg<=k+2,"degree by feedback rank")
                W=walsh(F);N=1<<r
                require(all(w*(1<<t)%N==0 for w in W),"grid")
                Z=[w*(1<<t)//N for w in W]
                packets=[]
                for A,P in strata.items():
                    v,E,_=gauss(t,A,P,proj,r,alpha,beta,c,ell,const)
                    if E:
                        require(all(syndrome[a^ell]==J.reduce(A^(c>>1)) for a in E),"packet syndrome")
                        packets.append((v,E))
                require(all(z==sum(E.get(a,0) for v,E in packets) for a,z in enumerate(Z)),"packet reconstruction")
                all_labels=set(flags(b,t,alpha,beta,c) for b in range(1<<(2*t)))
                for s in range(t+1):
                    labels={a for a in all_labels if a.bit_count()>=t-s}
                    require(len(labels)<=B(k,s),"affine label information set")
                    low={a for v,E in packets if v<=s for a in E}
                    present={a for a,z in enumerate(Z) if z>>s&1}
                    require(present<=low,"low packet coverage")
                    require(len(present)<=len(labels)*(1<<(q-e)),"syndrome capacity")
                    require(len(present)*(1<<k)<=B(k,s)*(1<<(2*t)),"joint density bound")
                    if present:
                        d0=max(2,deg)
                        require(len(present)*(1<<(d0-2))<=B(d0-2,s)*(1<<(2*t)),"eliminated rank")
                    bits_count+=1;classes_count+=len(labels)
                f=F.copy()
                if r<=t+1:
                    f[rng.randrange(N)]^=1
                else:
                    sh=rng.randrange(1,N)
                    f=[v^parity(x&sh) for x,v in enumerate(f)]
                E=Fraction(sum(a!=b for a,b in zip(f,F)),N)
                V=walsh(f)
                gamma=max(Fraction(v,N).denominator.bit_length()-1 for v in V)
                require(gamma<=t,"on-grid target")
                s=t-gamma;rho=Fraction(sum((v*(1<<gamma)//N)&1 for v in V),N)
                rho0=rho-4*E*Fraction(1<<(2*t),N)
                if rho0>0:
                    require(rho0<=Fraction(sum((z>>s)&1 for z in Z),N),"robust density")
                    require(rho0*(1<<k)*N<=B(t,s)*(1<<(2*t)),"robust rank ceiling")
                    losses+=1
                histories+=1
    print("projected circuits",histories,"rank deficient",rank_def,"feedback point evaluations",feedback_checks,
          "bit density checks",bits_count,"label class counts",classes_count,"positive robust density tests",losses,flush=True)

def calibrations():
    chains=0
    for t in range(1,10):
        alpha=[0]+[1<<j for j in range(1,t)];beta=[0]*t
        D,U,piv,C=feedback(alpha,beta)
        require(len(U)==t-1,"chain feedback rank")
        bits=[]
        for x in range(1<<(t+1)):
            g=x&1
            for j in range(1,t+1):g&=x>>j&1
            bits.append(g)
        require(degree(bits)==len(U)+2,"sharp chain degree")
        chains+=1
    # A quadratic bent function on 2t bits, modified on a small affine
    # flat on which its sign is constant. The modified target remains on
    # the t-grid and has a genuinely positive, nonvacuous loss budget.
    robust=0
    for t in range(3,8):
        r=2*t;N=1<<r
        F=[parity(sum((((x>>(2*j))&1)*((x>>(2*j+1))&1))<<j for j in range(t))) for x in range(N)]
        f=[v^int(x&sum(1<<(2*j+1) for j in range(t))==0 and x&1==0) for x,v in enumerate(F)]
        E=Fraction(sum(a!=b for a,b in zip(F,f)),N)
        V=walsh(f);W=walsh(F)
        gamma=max(Fraction(v,N).denominator.bit_length()-1 for v in V)
        require(gamma<=t and 0<E==Fraction(1,1<<(t+1)),"loss fixture")
        s=t-gamma;rho=Fraction(sum((v*(1<<gamma)//N)&1 for v in V),N)
        rho0=rho-4*E
        rhoF=Fraction(sum((w*(1<<t)//N>>s)&1 for w in W),N)
        require(0<rho0<=rhoF,"nonvacuous robust density")
        require(rho0*N<=B(0,s)*(1<<(2*t)),"robust refined density")
        require(degree(F)<=2,"robust feedback degree")
        require(degree(f)>2,"loss changes primal degree")
        robust+=1
    mod3=0
    for m in range(2,17):
        S=[int(x.bit_count()%3!=0) for x in range(1<<m)]
        A=anf(S)
        require(all(v==int(j.bit_count()%3!=0) for j,v in enumerate(A)),"MOD3 exact ANF")
        require(degree(S)==m-int(m%3==0),"MOD3 degree")
        require(sum(S)*2>=len(S),"MOD3 density")
        mod3+=1
    require(10*14580**22<3*15625**22,"uniform linear improvement base")
    bounds=0
    for m in range(132,513):
        s=m//6;t=m+1+s;k=m-1
        require(2*(1<<(2*s))*B(k,s)<1<<k,"exact binomial exclusion")
        require(2*20**s*3**k<5**k,"rational exclusion")
        bounds+=1
    monotone=0
    for k in range(64):
        for s in range(64):
            require(B(k+1,s)<=2*B(k,s),"binomial tail monotonicity")
            monotone+=1
    print("sharp chains",chains,"nonvacuous lossy fixtures",robust,"MOD3 ANF tables",mod3,
          "linear exclusions",bounds,"binomial monotonicity",monotone,flush=True)

if __name__=="__main__":
    replay(Random(120226))
    calibrations()
    print("PASS",flush=True)
