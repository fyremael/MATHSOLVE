"""Exact finite tests for lossy collective residue and packet truncation."""
from math import comb
from fractions import Fraction
from random import Random
from target_ideal_replay import Space
from spectral_strata_replay import make_strata, gauss, anf, affine_basis, bit_poly, values
from fourier_fibre_replay import truth, walsh, parity
from horizon_safe_simulation_replay import require

def degree(bits):
    return max((i.bit_count() for i,v in enumerate(anf(bits)) if v),default=0)

def check(rng):
    cases=packets_count=deficient=truncations=bits_checked=lossy=positive=0
    for t in range(1,6):
        for rep in range(20):
            alpha=[rng.randrange(1<<(j+1)) for j in range(t)]
            beta=[rng.randrange(1<<(j+1)) for j in range(t)]
            c=rng.randrange(1<<(t+1))
            strata=make_strata(t,alpha,beta,c)
            lifted=truth(t,alpha,beta,c)
            for r in sorted({1,t,min(8,2*t+1),rng.randrange(1,min(8,2*t+1)+1)}):
                cols=[rng.randrange(1<<(2*t)) for _ in range(r)]
                # values() intentionally enumerates inputs even with dependent columns.
                deficient+=len(Space(cols))<r
                proj=[sum(parity(b&v)<<i for i,v in enumerate(cols)) for b in range(len(lifted))]
                ell=rng.randrange(1<<r);const=rng.randrange(2)
                F=[lifted[x]^parity(i&ell)^const for i,x in enumerate(values(cols))]
                W=walsh(F);N=1<<r
                packets=[]
                for A,P in strata.items():
                    e,D,_=gauss(t,A,P,proj,r,alpha,beta,c,ell,const)
                    require(e>=t-A.bit_count(),"packet valuation")
                    if D:
                        _,B=affine_basis(D)
                        packets.append((e,D,r-len(B)))
                        packets_count+=1
                Z=[sum(D.get(a,0) for e,D,codim in packets) for a in range(N)]
                require(all(z*N==w*(1<<t) for z,w in zip(Z,W)),"exact packet reconstruction including rank deficient maps")
                target=F.copy()
                if r<=t+1:
                    for _ in range(rng.randrange(1,1+max(1,N//4))):target[rng.randrange(N)]^=1
                else:
                    # Add an affine phase; preserves granularity even at a long input dimension.
                    shift=rng.randrange(N)
                    target=[v^parity(a&shift) for a,v in enumerate(F)]
                E=Fraction(sum(a!=b for a,b in zip(F,target)),N)
                lossy+=E>0
                V=walsh(target)
                # Determine exact target denominator, including affine cases.
                gamma=max((Fraction(v,N).denominator.bit_length()-1 for v in V),default=0)
                require(gamma<=t,"target on tested grid")
                s=t-gamma
                O=[(v*(1<<gamma)//N)&1 for v in V]
                B=[(z>>s)&1 for z in Z]
                err=sum(a!=b for a,b in zip(O,B))
                require(Fraction(err,N)<=4*E*Fraction(1<<(2*t),N),"residue transport")
                positive+=err>0
                # Independently verify scaled Parseval.
                require(sum((v-w)**2 for v,w in zip(V,W))==4*E*N*N,"exact error budget")
                for j in sorted({0,s,min(t,2)}):
                    M=sum(comb(t,i) for i in range(min(t,j)+1))
                    low=[(e,D,cd) for e,D,cd in packets if e<=j]
                    require(len(low)<=M,"packet count")
                    if j==0:
                        require(len(low)<=1,"all-active odd packet")
                    for d in sorted({0,1,r//2,r}):
                        kept=[(e,D,cd) for e,D,cd in low if cd<=d]
                        discarded=[D for e,D,cd in low if cd>d]
                        union=set().union(*(set(D) for D in discarded))
                        P=[]
                        for a,z in enumerate(Z):
                            terms=[D.get(a,0) for e,D,cd in kept]
                            v=bit_poly(terms,j)
                            require(v==(sum(terms)>>j)&1,"signed bit carry")
                            require(a in union or v==(z>>j)&1,"whole-packet support containment")
                            P.append(v);bits_checked+=1
                        require(degree(P)<=((d+2)*(1<<j) if j else d),"truncated polynomial degree")
                        require(Fraction(len(union),N)<=Fraction(M,1<<(d+1)),"packet union mass")
                        if j==s:
                            mismatch=Fraction(sum(a!=b for a,b in zip(O,P)),N)
                            require(mismatch<=4*E*Fraction(1<<(2*t),N)+Fraction(M,1<<(d+1)),"joint transport inequality")
                        truncations+=1
                cases+=1
    print("projected histories",cases,"rank deficient maps",deficient,"nonzero packets",packets_count,
          "lossy targets",lossy,"positive residue disagreements",positive,
          "truncations",truncations,"bit checks",bits_checked,flush=True)

def finite_family():
    count=flats=qualifying=0
    for m in range(2,8):
        gamma=m+1;N=1<<gamma;r=2*gamma
        S=lambda u:int(u.bit_count()%3!=0)
        pi=[(y&((1<<m)-1))|(((y>>m)&S(y&((1<<m)-1)))<<m) for y in range(N)]
        W=walsh([parity(x&a) for a in pi for x in range(N)])
        O=[(v//N)&1 for v in W]
        require(all(v%N==0 for v in W) and any((v//N)&1 for v in W),"exact family granularity")
        require(all(o==S(a&((1<<m)-1)) for a,o in enumerate(O)),"target odd mask")
        b=0
        for a in range(0,1<<r,4):
            q=sum(O[a:a+4]);flats+=1
            require(q in (2,3),"two-plane MOD3 pattern")
            if q==3:b+=1
        require(b*2>=1<<(r-2),"half of planes violate affine closure")
        require(Fraction(b,1<<r)>=Fraction(1,8),"finite robust separation")
        qualifying+=b;count+=1
    print("MOD3 families",count,"disjoint planes",flats,"violating planes",qualifying,flush=True)

def dual_witness(rng):
    cases=checks=0
    for r in range(2,7):
        N=1<<r
        for h in range(r):
            for _ in range(16):
                A=Space()
                while len(A)<h+1:A.add(rng.randrange(1,N))
                flat=values(list(A))
                cosets={frozenset(a^x for x in flat) for a in range(N)}
                O=[rng.randrange(2) for _ in range(N)]
                viol=[T for T in cosets if sum(O[a] for a in T)%2]
                # Disjoint flats, uniform point weights; test multiple polynomials.
                for _ in range(8):
                    coeff=[rng.randrange(2) if j.bit_count()<=h else 0 for j in range(N)]
                    P=anf(coeff) # binary Mobius transform is its own inverse
                    require(degree(P)<=h,"sampled polynomial degree")
                    require(all(sum(P[a] for a in T)%2==0 for T in cosets),"dual affine check")
                    require(sum(a!=b for a,b in zip(O,P))>=len(viol),"packed distance certificate")
                    checks+=1
                cases+=1
    print("dual witness packings",cases,"polynomial checks",checks,flush=True)

if __name__=="__main__":
    rng=Random(120126)
    check(rng);finite_family();dual_witness(rng);print("PASS",flush=True)
