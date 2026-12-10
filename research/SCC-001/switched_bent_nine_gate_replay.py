"""Exact author-side regression for one-slack bent feedback rigidity."""
from collections import Counter
from itertools import combinations, product
from random import Random
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
from switched_bent_synthesis import (
    block, target, truth, lin, dot, first_planes, symmetry_group, CNF,
    evaluate, full_eval, initial_points,
)
from fourier_fibre_replay import walsh, require
from target_ideal_replay import Space, kernel

def columns(t):
    for j in range(t):
        yield j, range(1 << j)
        yield j, range(1 << j)

def flag_counts(t,D):
    vals=[0]
    for col in D: vals += [x^col for x in vals]
    S=Counter(vals)
    Z=[Counter(v for b,v in enumerate(vals) if not (b>>(2*j)&3))
       for j in range(t)]
    return S,Z

def flag_census():
    rng=Random(20261210);ct=Counter()
    for t in (4,5,6,9):
        domains=[r for j,r in columns(t)]
        mats=product(*domains) if t==4 else (
            tuple(rng.choice(r) for r in domains) for _ in range(24 if t==9 else 80))
        # t=9 only enumerate image and row-space ranks, not raw points.
        for D in mats:
            W=Space(D);kappa=len(W)
            if kappa<3:continue
            rows=Space(sum((v>>j&1)<<i for i,v in enumerate(D)) for j in range(t))
            image={0}
            for x in W:image |= {v^x for v in image}
            if t<9:S,Z=flag_counts(t,D)
            for offset in range(1<<t):
                J=[j for j in range(t) if offset^(1<<j) in image]
                d=[2-len(Space([*(rows),1<<(2*j),1<<(2*j+1)]))+len(rows) for j in J]
                require(all(0<=a<=2 for a in d),"local redundancy")
                if t<9:
                    for j,a in zip(J,d):
                        z=Z[j][offset^(1<<j)]
                        require(z in (0,1<<(2*t-kappa-2+a)),"exact raw stratum size")
                        ct["strata"]+=1
                if offset in image:
                    require(len(J)<=kappa,"independent unit flags")
                    bound=1<<(2*t-kappa-1)
                    # The all-active odd mask must vanish; any image has
                    # at most bound points. Refine by local pair rank.
                    total=bound+sum(min(bound,1<<(2*t-kappa-2+a)) for a in d)
                    if kappa==3 and len(J)==3:
                        j=min(J)
                        require(D[2*j:2*j+2]==(0,0),"earliest columns vanish")
                    require(total<1<<(2*t-2),"all-active exclusion")
                    ct["all_active"]+=1
                else:
                    require(len(J)<=kappa+1,"affine unit flags")
                    if len(J)>=2:
                        require(sum(d)<=kappa-1,"last row reserves rank")
                    require(sum(1<<a for a in d)<1<<kappa,"one-inactive exclusion")
                    ct["no_all_active"]+=1
            ct["matrices"]+=1
    print("flag census",dict(ct),flush=True)

def projected_cases():
    rng=Random(20261211);ct=Counter()
    for t in range(2,7):
        n=2*t-2;N=1<<n
        for _ in range(100):
            D=tuple(rng.randrange(1<<j) for j in range(t) for k in range(2))
            cols=[rng.randrange(1<<n) for _ in range(2*t)]
            if len(Space(cols))!=n:continue
            c=rng.randrange(1<<t)
            k=len(Space(D));Z=[0]*N
            for b in range(1<<(2*t)):
                I=((1<<t)-1)^c^lin(b,D)
                if any(b>>(2*j)&3 for j in range(t) if I>>j&1):continue
                sign=1-2*dot(b&(b>>1),sum(1<<(2*j) for j in range(t)))
                Z[lin(b,cols)]+=sign*(1<<I.bit_count())
            if all(abs(z)==2 for z in Z):
                require(k<=2,"actual bent feedback rank")
                ct["bent"]+=1
            ct["projected"]+=1
            if k>=3:
                require(any(z%4!=2 for z in Z),"actual residue obstruction")
                ct["high_rank"]+=1
    # Positive controls: quadratic with zero padding, and a cubic MM
    # phase realized by one feedback gate and m quadratic terms.
    for m in range(3,7):
        n=2*m;N=1<<n
        X=[truth(n,lambda x,j=j:x>>j&1) for j in range(n)]
        Q=0
        for i in range(m):Q^=X[i]&X[m+i]
        for F in (Q,Q^(X[m]&X[m+1]&X[m+2])):
            W=walsh([(F>>x)&1 for x in range(N)])
            require(set(map(abs,W))=={1<<m},"bent positive control")
            ct["controls"]+=1
    print("projected spectra",dict(ct),flush=True)

def degree_and_divisor():
    N=1<<16;F=truth(16,target)
    W=walsh([(F>>x)&1 for x in range(N)])
    require(set(map(abs,W))=={256},"literal target bent")
    A=F
    for i in range(16):
        step=1<<i
        mask=truth(16,lambda x,i=i:x>>i&1)
        A^=(A<<step)&mask
    H=[16|14,16|224,(16|14)<<8,(16|224)<<8]
    coeff=[i for i in range(N) if (A>>i)&1]
    require(max(i.bit_count() for i in coeff)==4,"degree four")
    require(set(i for i in coeff if i.bit_count()==4)==set(H),"quartic target symbol")
    B=[(1<<i)|(1<<j) for i,j in combinations(range(16),2)]
    cols=[sum(1<<(p|h) for h in H if not p&h) for p in B]
    K=kernel(Space(1<<i for i in range(len(B))),lambda m:lin(m,cols))
    require(len(K)==1 and next(iter(K))==1<<B.index(16|4096),"quadratic annihilator")
    require(all(h&(16|4096)!=(16|4096) for h in H),"not divisible by annihilator")
    # Direct 18-gate construction in a shared truth-table bank.
    X=[truth(16,lambda x,j=j:x>>j&1) for j in range(16)]
    one=(1<<N)-1;out=0;gates=0
    for j in (0,8):
        P=0
        for i in range(4):P^=X[j+i]&X[j+4+i];gates+=1
        U=(one^X[j+5])&(one^X[j+6]);U&=one^X[j+7]
        V=(one^X[j+1])&(one^X[j+2]);V&=one^X[j+3];gates+=4
        out^=P^U^(X[j+4]&(U^V));gates+=1
    require(gates==18 and out==F,"upper witness")
    print("target: 65536 Walsh entries, 119 exterior rank, 18 gate upper witness PASS",flush=True)

def first_gate():
    W={}
    for h in range(256):
        if not h&16:continue
        a=walsh([block(x)^block(x^h) for x in range(256)])
        S={i for i,w in enumerate(a) if (w//16)&1}
        # Sign coefficients at scale 2^4: raw Walsh /16.
        require(all(w%16==0 for w in a) and len(S)==64,"top derivative support")
        v=min(S);U={x^v for x in S}
        require(U=={x for x in range(256) if not dot(x,h) and not x&1},"top direction")
        W[h]=U
    bad=0
    for l in range(1,65536):
        a,b=l&255,l>>8
        if a and b:
            h=next(h for h in W if dot(h,a))
            k=next(h for h in W if dot(h,b))
            require(not dot(l,h|(k<<8)) and a not in W[h],"mixed restriction witness")
            bad+=1
        elif (a|b)&1:
            z=a|b;h=next(h for h in W if not dot(h,z))
            require(z not in W[h],"w restriction witness")
            bad+=1
    require(bad==65281,"exact excluded linear directions")
    for i,M in enumerate(symmetry_group()):
        for x in range(256):
            y=x&1
            for j in range(1,8):y|=dot(M[1<<j],x)<<j
            if i&1:y^=16
            require(block(y)==block(x)^((x&1) if i&1 else 0),"target affine symmetry")
    require(len(first_planes())==34,"orbit representatives")
    print("first gate: 128 derivative masks, 65281 excluded forms, 86016 symmetry points, 34 planes PASS",flush=True)

def checkpoint():
    path=Path(__file__).with_name("switched_bent_nine_gate_search.json")
    data=json.loads(path.read_text())
    f=CNF(16,9,True)
    require(data["final_points"][:len(initial_points(data["seed"]))]==initial_points(data["seed"]),"initial sample")
    for x in data["final_points"]:f.point(x,target(x))
    with TemporaryDirectory() as tmp:
        cnf=Path(tmp)/"search.cnf";f.write(cnf)
        require(sha256(cnf.read_bytes()).hexdigest()==data["cnf_sha256"],"exact sampled CNF identity")
    F=truth(16,target)
    for rec in data["records"]:
        if rec["result"] is not True:continue
        C=rec["candidate"];G=C["gates"];out=C["out"]
        require(all(evaluate(16,G,out,x)==target(x) for x in rec["sample_points"]),"sample agreement")
        require((full_eval(16,G,out)^F).bit_count()==rec["errors"],"full candidate disagreement count")
    require(data["verdict"]=="OPEN","search did not resolve target")
    print("search checkpoint CNF and candidate full-table errors PASS",flush=True)

if __name__=='__main__':
    flag_census();projected_cases();degree_and_divisor();first_gate();checkpoint();print('PASS',flush=True)
