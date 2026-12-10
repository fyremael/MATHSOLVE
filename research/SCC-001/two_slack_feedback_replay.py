"""Exact regression of weighted common flag incidence and modulo-eight mass."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter, defaultdict
from random import Random
from target_ideal_replay import Space, kernel
from switched_bent_synthesis import lin, dot, truth, target, full_eval, evaluate
from fourier_fibre_replay import require, walsh

def power(e):
    return F(2)**e

def envelope(kappa, k, active):
    """Exhaust ALL weight multisets and bipartitions, exact rationals."""
    C=power(-k)
    best=F(0)
    for a in range(kappa+1):
        for b in range(kappa-a+1):
            r=kappa-2*a-b
            if r<1:continue
            c=kappa-a-b
            w=[F(1)]*a+[F(1,2)]*b+[F(1,4)]*c
            q=max(F(1,2),power(min(2,r)-2))
            z=F(1,4) if active else max(power(min(2,r)-3),power(min(4,r)-4))
            base=min(C,z)+sum(min(C,q*x) for x in w)
            if active:
                best=max(best,base+sum(min(C,x*y) for x,y in combinations(w,2)))
            else:
                for mask in range(1<<kappa):
                    best=max(best,base+sum(min(C,w[i]*w[j])
                        for i,j in combinations(range(kappa),2) if (mask>>i^mask>>j)&1))
    return best

def bounds():
    expected={7:(F(117,16),F(113,16)),8:(F(151,16),F(37,4)),9:(F(95,8),F(87,8))}
    for kappa, pair in expected.items():
        got=(envelope(kappa,1,True),envelope(kappa,0,False))
        require(got==pair and max(got)<power(kappa-4),"two-slack exclusion")
        print("rank",kappa,"active/absent",str(got[0]),str(got[1]),flush=True)
    for kap,k,act,upper in [(6,3,True,F(11,4)),(6,2,False,F(15,4)),
                          (5,4,True,F(1)),(5,3,False,F(3,2))]:
        require(envelope(kap,k,act)==upper and upper<power(kap-4),"kernel exclusion")
    require(64**4>27**5,"strict slope")
    for s in range(1,65):
        K=max(k for k in range(5*s+1) if 64**k<=27**k*64**s)
        require(K<5*s,"general integer rank cap")
        if s in (2,12):require(K=={2:9,12:57}[s],"example cap")
    print("exact envelopes and 64 general bounds PASS",flush=True)

def info_set(vectors, order):
    S=Space();J=[]
    for j in order:
        if vectors[j] not in S:
            S.add(vectors[j]);J.append(j)
    return J

def circular(x):
    r=x%8
    return min(r,8-r)

def regression():
    rng=Random(2026121008);ct=Counter()
    for t in (3,4,5,6,7):
        n=2*t-4
        for _ in range(32):
            D=[rng.randrange(1<<j) for j in range(t) for i in range(2)]
            rows=[sum((v>>j&1)<<i for i,v in enumerate(D)) for j in range(t)]
            J=info_set(rows,rng.sample(range(t),t))
            C=info_set(D,rng.sample(range(2*t),2*t))
            kap=len(J);N=1<<(2*t-kap)
            require(len(C)==kap,"row-column rank")
            ps=[sum(c//2==j for c in C) for j in range(t)]
            if kap:require(sum(ps[j] for j in J)<=kap-1,"strict triangular budget")
            M=[rng.randrange(1<<n) for i in range(2*t)]
            if len(Space(M))!=n:continue
            U=kernel(Space(1<<i for i in range(2*t)),lambda x:lin(x,D))
            k=len(kernel(U,lambda x:lin(x,M)));cap=power(-k)
            offset=rng.randrange(1<<t)
            phase=rng.randrange(1<<(2*t));active=offset in Space(D)
            P=Counter();Z=defaultdict(Counter);labels=set()
            for x in range(1<<(2*t)):
                I=offset^lin(x,D)
                labels.add(I)
                if any(x>>(2*j)&3 for j in range(t) if I>>j&1):continue
                P[I]+=1
                if I.bit_count()<=2:
                    q=dot(x&(x>>1),sum(1<<(2*j) for j in range(t)))^dot(x,phase)
                    Z[I][lin(x,M)]+=(1-2*q)*(1<<I.bit_count())
            seen=set();bound=F(0);coverage=F(0);mass=F(0);total=Counter()
            for I in labels:
                js=[j for j in range(t) if I>>j&1]
                S=tuple(j for j in J if I>>j&1)
                require(S not in seen,"flag injection");seen.add(S)
                W=[1<<(2*j+i) for j in js for i in (0,1)]
                d=kap+len(W)-len(Space(rows+W))
                require(d<=sum(ps[j] for j in js),"shared pivot bound")
                expected=power(2*t-kap-2*len(js)+d)
                require(P[I] in (0,expected),"exact stratum cardinality")
                ct["strata"]+=1
                if len(js)>2:continue
                w=power(sum(ps[j]-2 for j in js))
                coverage+=w
                local=F(sum(circular(z) for z in Z[I].values()),4*N)
                m=min(cap,power(len(js)-2)*w)
                require(local<=m,"circular mass cap")
                mass+=local;bound+=m
                total.update(Z[I]);ct["residue_strata"]+=1
            require(len(seen)==1<<kap,"flag count")
            actual=F(sum(circular(z) for z in total.values()),4*N)
            require(actual<=mass<=bound,"joint triangle inequality")
            # Exact weighted coverage inequality, regardless of whether bent.
            for s in (1,2,3):
                rhs=sum(power(sum(ps[j]-2 for j in S)) for i in range(min(kap,s)+1)
                        for S in combinations(J,i))
                lhs=sum(power(sum(ps[j]-2 for j in range(t) if I>>j&1))
                        for I in labels if I.bit_count()<=s)
                require(lhs<=rhs,"weighted support bound")
                require(rhs**2<=power(2*s)*F(27,16)**kap,"generating bound")
            if kap and (not active or k>=1):
                require(bound<=envelope(kap,k,active),"common envelope")
            if all(circular(total[x])==4 for x in range(1<<n)):
                require(kap<=6,"two-slack actual residue")
                ct["flat_residue"]+=1
            ct["matrices"]+=1;ct["freqs"]+=1<<n
    print("raw regression",dict(ct),flush=True)

def witness():
    n=16;G=[];out=0
    for j in (0,8):
        # Constants removed from products by later affine substitution.
        # U=(1+y2)(1+y3)(1+y4) = 1+y2+y3+y4+y2y3+(y2+y3+y2y3)y4.
        # Use direct affine mask convention with bit n+len(G) for the new gate.
        def and_gate(p,q):
            G.append((p,q));return 1<<(n+len(G)-1)
        U0=and_gate(1<<(j+5),1<<(j+6))
        U1=and_gate((1<<(j+5))^(1<<(j+6))^U0,1<<(j+7))
        U=(1<<(j+5))^(1<<(j+6))^(1<<(j+7))^U0^U1  # U without constant
        V0=and_gate(1<<(j+1),1<<(j+2))
        V1=and_gate((1<<(j+1))^(1<<(j+2))^V0,1<<(j+3))
        V=(1<<(j+1))^(1<<(j+2))^(1<<(j+3))^V0^V1
        out^=U^and_gate(1<<(j+4),(1<<j)^U^V)
        for i in range(1,4):out^=and_gate(1<<(j+i),1<<(j+4+i))
    require(len(G)==16,"exact gate count")
    # Two omitted U constants cancel between the blocks.
    require(full_eval(n,G,out)==truth(n,target),"bit-parallel witness")
    require(all(evaluate(n,G,out,x)==target(x) for x in range(1<<n)),"pointwise witness")
    print("16-gate witness",G,"out",out,"65536 points PASS",flush=True)

def quotients(n,d):
    for piv in combinations(range(n),d):
        free=[(i,j) for i,k in enumerate(piv) for j in range(k+1,n) if j not in piv]
        for bits in range(1<<len(free)):
            rows=[1<<k for k in piv]
            for z,(i,j) in enumerate(free):
                if bits>>z&1:rows[i]|=1<<j
            L=[]
            for x in range(1<<n):
                y=x
                for k,v in zip(piv,rows):
                    if y>>k&1:y^=v
                L.append(y)
            yield L

def quotient_check(kap,k,active):
    Q=list(quotients(kap,4-k));ct=Counter();good=set()
    for a in range(kap+1):
        for b in range(kap-a+1):
            r=kap-2*a-b
            if r<1:continue
            # Weights times 4.
            w=[4]*a+[2]*b+[1]*(kap-a-b)
            cap=16>>k
            q=2 if r==1 else 4
            z=4 if active else max(2**(min(2,r)+1),2**min(4,r))
            singles=[(1<<i,min(cap,q*v)) for i,v in enumerate(w)]
            pairs=[(i,j,min(cap,w[i]*w[j])) for i,j in combinations(range(kap),2)]
            for mask in ([0] if active else range(1<<kap)):
                terms=[(0,min(cap,z)),*singles,*[((1<<i)|(1<<j),v) for i,j,v in pairs if active or ((mask>>i^mask>>j)&1)]]
                if sum(v for x,v in terms)<(1<<kap):continue
                ct['eligible_profiles']+=1
                for L in Q:
                    totals=Counter()
                    for x,v in terms:totals[L[x]]+=v
                    ct['quotients']+=1
                    if len(totals)==1<<(kap-4+k) and min(totals.values())>=cap:
                        ct['pass']+=1;good.add((a,b,r))
    print(kap,k,active,'Q',len(Q),dict(ct),'surviving_profiles',sorted(good),flush=True)
    return len(Q),ct
def quotient_census():
    # This is a necessary relaxed constraint on the common quotient,
    # NOT an exhaustive enumeration of circuits or signed phases.
    expected={(0,False):(651,368,239568,15620),
              (1,False):(1395,226,315270,1068),
              (1,True):(1395,8,11160,381),
              (2,True):(651,6,3906,18)}
    for (k,act),value in expected.items():
        q,c=quotient_check(6,k,act)
        require((q,c["eligible_profiles"],c["quotients"],c["pass"])==value,"rank-six quotient census")

if __name__=="__main__":
    bounds();regression();quotient_census();witness();print("PASS",flush=True)
