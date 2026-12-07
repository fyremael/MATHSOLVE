"""Exact finite checks of hidden-selector localization and shared defect accounting."""
from collections import Counter
from itertools import combinations, product
from random import Random
from direct_sum_acquisition_replay import sets,tr,parity
from target_ideal_replay import Space,kernel
from fourier_fibre_replay import require
from selector_acquisition_replay import lin,rank

def certificate():
    A,B,A0,B0=sets();checks=pairs=0
    for name,S in [('A',A),('B',B),('A0',A0),('B0',B0)]:
        vs=[tr(parity(x&c) for x in S) for c in range(64)]
        hist=Counter()
        for q in range(0,1<<16,2):
            a=rank(i for i,v in enumerate(vs) if not v&q)
            b=rank(i for i,v in enumerate(vs) if not v&~q)
            hist[a,b]+=1;checks+=1
        require(max(min(a,b) for a,b in hist)==2,"split capacity")
        balanced={k:n for k,n in hist.items() if min(k)>=2}
        require(balanced==({(2,2):8} if name=='A' else {(2,2):48,(2,3):2,(3,2):2}),"complete balanced profiles")
        require(max(a+b for a,b in hist if a and b)==(6 if name=='A' else 5),"positive split total")
        planes={tuple(sorted((a,b,a^b))):vs[a]|vs[b] for a,b in combinations(range(1,64),2)}
        require(len(planes)==651,"all coefficient planes")
        disjoint=[(a,b) for a,b in combinations(planes,2) if not planes[a]&planes[b]]
        require(len(disjoint)==(1 if name=='A' else 7),"disjoint plane pairs")
        if name=='A':
            require(set(disjoint[0])=={(1,12,13),(2,4,6)},"unique row plane pair")
            require({planes[a] for a in disjoint[0]}=={0x7e38,0x81c0},"exact supports")
        pairs+=len(disjoint)
        print(name,"balanced profiles",balanced,"disjoint plane pairs",len(disjoint))
    print("complete selector masks",checks,"disjoint plane pairs",pairs)

def localization():
    cases=positive=0
    # full centered local banks: every choice of local functions, not just monomials
    for sizes in [(3,3),(4,4),(3,3,3),(2,3,4)]:
        pts=list(product(*(range(d) for d in sizes)))
        cols=[];groups=[];pos=0
        for i,d in enumerate(sizes):
            cols.extend(tr(p[i]==j for p in pts) for j in range(1,d))
            groups.append(((1<<(d-1))-1)<<pos);pos+=d-1
        vs=[lin(c,cols) for c in range(1<<pos)]
        for a in range(1,1<<pos):
            for b in range(1,1<<pos):
                if not vs[a]&vs[b]:
                    require(any((a|b)&~mask==0 for mask in groups),"disjoint support localization")
                    positive+=1
                cases+=1
    print("localization pairs",cases,"nonzero disjoint pairs",positive)

def defect(Ss,C,M,R,beta=None):
    E=Space(1<<i for i in range(R))
    V=Space(M(c) for c in C)
    e=R-len(C);delta=R-len(V)
    K=kernel(C,M)
    require(delta==e+len(K),"total defect identity")
    chosen=[];lost=0;allranks=[];projected=[];eval_losses=0
    for S0,S1 in Ss:
        candidates=[]
        for S in (S0,S1):
            S_C=kernel(S,C.reduce)
            W=Space(M(c) for c in S_C)
            P=Space(C.reduce(c) for c in S)
            d=len(S)-len(W);k=len(S_C)-len(W)
            require(d==len(P)+k,"branch loss identity")
            candidates.append((len(W),S,P,d,k,W))
            require(d<=delta,"individual loss")
        best=min(candidates,key=lambda c:c[0])
        allranks.append(tuple(c[0] for c in candidates))
        if beta is not None:require(best[0]<=beta,"intrinsic split demand")
        _,S,P,d,k,_=best;chosen.extend(S);projected.extend(P);lost+=d;eval_losses+=k
        # Cross-side extremal implication, even on arbitrary linear factorizations.
        if all(c[3]==delta for c in candidates):require(len(K)==0,"double exhaustion forces opposite tightness")
    require(len(Space(chosen))==len(chosen),"independent coefficient slots")
    Q=Space(C.reduce(c) for c in chosen)
    omega=sum(len(Space(C.reduce(c) for c in S)) for S in [min((S0,S1),key=lambda S:len(Space(M(c) for c in kernel(S,C.reduce)))) for S0,S1 in Ss])-len(Q)
    require(omega>=0 and lost<=delta+omega and eval_losses<=len(K),"shared quotient overlap charge")
    if Ss:require(omega<=(len(Ss)-1)*e,"overlap ceiling")
    return delta,omega,allranks,len(V)

def abstract():
    rng=Random(20261207);cases=overlap=tight=0
    for _ in range(1200):
        sizes=[rng.randrange(1,4) for _ in range(rng.randrange(1,4))]
        R=2*sum(sizes)+rng.randrange(3);p=0;Ss=[]
        for d in sizes:
            Ss.append((Space(1<<i for i in range(p,p+d)),Space(1<<i for i in range(p+d,p+2*d))))
            p+=2*d
        C=Space(rng.getrandbits(R) for _ in range(rng.randrange(R+1)))
        cols=[rng.getrandbits(R) for _ in range(R)]
        delta,omega,_,_=defect(Ss,C,lambda c:lin(c,cols),R)
        cases+=1;overlap+=omega>0;tight+=delta==0
    # One hidden quotient coordinate can be shared by every branch.
    R=6;Ss=[(Space([1<<(2*j)]),Space([1<<(2*j+1)])) for j in range(3)]
    C=kernel(Space(1<<i for i in range(R)),lambda v:parity(v))
    delta,omega,_,_=defect(Ss,C,lambda c:c,R)
    require((delta,omega)==(1,2),"shared hidden direction witness")
    print("abstract factorizations",cases,"positive overlaps",overlap,"rank tight",tight,"shared hidden witness",delta,omega)

def kernel_tests():
    rng=Random(2026120701);cases=points=lossy=overlaps=0
    for _ in range(320):
        rs=[rng.randrange(1,4) for _ in range(rng.randrange(1,4))]
        a=rng.randrange(3);r=sum(rs);h=len(rs);s=r+h+a
        raw=2*s;R=2*s+2*r
        cs=[[rng.randrange(2) for _ in range(rj)] for rj in rs]
        def features(x,side):
            z=0;f=[];bs=[];pos=0
            for rj,c in zip(rs,cs):
                uv=[((x>>(z+2*i))&1,(x>>(z+2*i+1))&1) for i in range(rj)]
                z+=2*rj;p,q=(x>>z)&1,(x>>(z+1))&1;z+=2
                # split row features ((1+q)u,(1+q)v,qu,qv)
                # paired column factors (vQ,v(Q+1)) with c correction
                for (u,v),ci in zip(uv,c):
                    if side==0:f.extend((u&(1^q),v&(1^q),u&q,v&q))
                    else:f.extend((v&(q^ci),u&(q^ci),v&(q^ci^1),u&(q^ci^1)))
                S0=Space(1<<(pos+4*i+j) for i in range(rj) for j in (0,1))
                S1=Space(1<<(pos+4*i+j) for i in range(rj) for j in (2,3))
                bs.append((S0,S1));pos+=4*rj
                t=p^parity(sum((u&v)<<i for i,(u,v) in enumerate(uv)))
                f.extend((q,t) if side==0 else (t,q));pos+=2
            for _ in range(a):
                u,v=(x>>z)&1,(x>>(z+1))&1;z+=2
                f.extend((u,v) if side==0 else (v,u))
            require(z==raw and len(f)==R,"feature slots")
            return sum(v<<i for i,v in enumerate(f)),bs
        def H(x):
            z=0;out=0
            for rj,c in zip(rs,cs):
                p=0
                for ci in c:
                    g=((x>>z)&1)&((x>>(z+1))&1);z+=2;p^=g;out^=ci*g
                out^=(p^((x>>z)&1))*((x>>(z+1))&1);z+=2
            for _ in range(a):out^=((x>>z)&1)&((x>>(z+1))&1);z+=2
            return out
        X=[0]+[rng.getrandbits(raw) for _ in range(rng.randrange(1,15))]
        Y=[0]+[rng.getrandbits(raw) for _ in range(rng.randrange(1,15))]
        A=[features(x,0)[0] for x in X];B=[features(y,1)[0] for y in Y]
        for x,u in zip(X,A):
            for y,v in zip(Y,B):
                require(parity(u&v)==H(x^y)^H(x)^H(y),"actual centered kernel factorization")
                points+=1
        C=Space(B);Ss=features(0,0)[1]
        M=lambda c:tr(parity(u&c) for u in A)
        delta,omega,_,v=defect(Ss,C,M,R)
        require(v==rank(tr(H(x^y)^H(x)^H(y) for x in X) for y in Y),"actual target bank")
        cases+=1;lossy+=delta>0;overlaps+=omega>0
    print("actual selector kernels",cases,"point identities",points,"rank loss",lossy,"positive shared overlap",overlaps)

if __name__=="__main__":
    certificate();localization();abstract();kernel_tests();print("PASS")
