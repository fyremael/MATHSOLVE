"""Finite exact replay of ordered feedback and inactive-coordinate capacity."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from target_ideal_replay import Space
from spectral_strata_replay import flags, values, make_strata
from fourier_fibre_replay import parity, truth, walsh
from common_feedback_rank_replay import feedback, degree, B
from horizon_safe_simulation_replay import require

def profile(D,t,reverse=False):
    U=Space(D)
    R=sorted(U.p)
    C=Space();p=[0]*t
    for i in (range(2*t-1,-1,-1) if reverse else range(2*t)):
        if D[i] not in C:
            C.add(D[i]);p[i//2]+=1
    require(sum(p)==len(R)==len(C),"basis counts")
    require(len(Space(sum(((v>>j)&1)<<i for i,j in enumerate(R)) for v in U))==len(U),"row information set")
    if not reverse:
        for j in range(1,t+1):
            require(sum(p[:j])<=sum(i<j-1 for i in R),"triangular prefix profile")
            require(sum(p[:j])==len(Space(D[:2*j])),"actual prefix rank")
    return R,p

def weighted(R,p):
    C=[Q(1)]
    for j in R:
        w=Q(1,1<<(2-p[j]))
        C.append(Q(0))
        for k in range(len(C)-1,0,-1):
            C[k]+=w*C[k-1]
    return [sum(C[:s+1]) for s in range(len(C))]

def replay():
    rng=Random(120226);histories=projections=prefixes=labels=checks=strict=0
    for t in range(1,7):
        for rep in range(20):
            alpha=[rng.randrange(1<<(j+1)) for j in range(t)]
            beta=[rng.randrange(1<<(j+1)) for j in range(t)]
            if rep%4==0:
                alpha=[a&1 for a in alpha]
                beta=[b&1 for b in beta]
            c=rng.randrange(1<<(t+1))
            D,U,piv,_=feedback(alpha,beta)
            k=len(U)
            R,p=profile(D,t)
            R2,p2=profile(D,t,True)
            require(R==R2==piv,"row echelon profile")
            for j in range(1,t+1):
                a=sum(p[:j])
                out=truth(j,alpha[:j],beta[:j],rng.randrange(1<<(j+1)))
                require(degree(out)<=a+2,"prefix degree capacity")
                prefixes+=1
            strata=make_strata(t,alpha,beta,c)
            all_flags={flags(b,t,alpha,beta,c) for b in range(1<<(2*t))}
            for R,p in ((R,p),(R2,p2)):
                C=weighted(R,p)
                actual=[0]*(t+1)
                for A in all_flags:
                    I=[j for j in range(t) if not A>>j&1]
                    d=len(Space(D[2*j+i] for j in range(t) if A>>j&1 for i in range(2)))
                    count=len(strata.get(A,[]))
                    require(count==0 or count==1<<(2*(t-len(I))-d),"exact active linear system")
                    require(d>=k-sum(p[j] for j in I),"retained column basis")
                    cap=1<<(2*t-k-sum(2-p[j] for j in I))
                    require(count<=cap,"inactive coordinate penalty")
                    actual[len(I)]+=count;labels+=1
                for s in range(t+1):
                    bound=C[min(s,k)]
                    require(sum(actual[:s+1])<=(1<<(2*t-k))*bound,"weighted lifted capacity")
                    require(bound<=B(k,s),"rank-only comparison")
                    strict+=bound<B(k,s)
                    # x=1/2 rational squared uniform upper bound
                    require((bound/(1<<k))**2<= (1<<(2*s))*Q(27,64)**k,"profile elimination")
                    checks+=1
            lifted=truth(t,alpha,beta,c)
            for r in sorted({1,t,min(8,2*t+1)}):
                cols=[rng.randrange(1<<(2*t)) for _ in range(r)]
                ell=rng.randrange(1<<r)
                F=[lifted[b]^parity(x&ell) for x,b in enumerate(values(cols))]
                Z=[w*(1<<t)//(1<<r) for w in walsh(F)]
                for s in range(t+1):
                    n=sum((z>>s)&1 for z in Z)
                    for R,p in (profile(D,t),profile(D,t,True)):
                        require(n<=(1<<(2*t-k))*weighted(R,p)[min(s,k)],"projected weighted density")
                        checks+=1
                    d=max(2,degree(F))
                    require(Q(n,1<<r)**2<=Q(1<<(4*t+2*s),1<<(2*r))*Q(27,64)**(d-2),"target-only degree elimination")
                    checks+=1
                projections+=1
            histories+=1
    print("histories",histories,"prefix degree checks",prefixes,"projected circuits",projections,
          "label checks",labels,"weighted comparisons",checks,"strict profile gains",strict,flush=True)

def calibrations():
    D1=[0,0,1,0,2,0,0,0]
    D2=[0,0,1,0,0,0,4,0]
    require(weighted(*profile(D1,4))[1]==Q(7,4),"first ordered example")
    require(weighted(*profile(D2,4))[1]==Q(3,2),"second ordered example")
    extrema=0
    for k in range(9):
        for p in product(range(3),repeat=k):
            if sum(p)>k:continue
            for x in (Q(1,4),Q(1,2),Q(1)):
                z=Q(1)
                for a in p:z*=1+x*Q(1,1<<(2-a))
                hi=((1+x/4)*(1+x))**(k//2)*(1+x/2)**(k%2)
                require(z<=hi,"extremal profile product")
                extrema+=1
    require(256*27**80<27*64**64,"uniform one fifth threshold")
    bounds=0
    for m in range(80,1001):
        s=m//5
        require(4*(1<<(6*s))*Q(27,64)**(m-1)<1,"exact rational exclusion")
        bounds+=1
    print("profile examples 2","extremal profile comparisons",extrema,"linear exclusions",bounds,flush=True)
if __name__=="__main__":
    replay()
    calibrations()
    print("PASS",flush=True)
