"""Exact checks of partial joint spectral certificates under lossy gate reuse."""
from fractions import Fraction as F
from random import Random
from target_ideal_replay import Space, coords
from horizon_safe_simulation_replay import require
from fourier_fibre_replay import parity, walsh

def spectrum(f,k):
    N=1<<k
    return [F(a,N) for a in walsh([f>>j&1 for j in range(N)])]

def grid_error(w,t):
    u=w*(1<<t)
    j=u.numerator//u.denominator
    return min(abs(u-j),abs(u-j-1))**2/F(1<<(2*t))

def xor_mask(mask,values):
    z=0
    for j,v in enumerate(values):
        if mask>>j&1:z^=v
    return z

def pairs_bound(blocks,budget,t):
    used={}
    bound=F(0)
    for B in blocks:
        require(len(Space(a^b for i,a,b,c in B))==len(B),"independent pair directions")
        for i,a,b,c in B:
            require(a!=b and c>=0,"valid pair")
            for v in (a,b):
                used[i,v]=used.get((i,v),F(0))+c
        bound+=sum(sorted(c for i,a,b,c in B)[:max(0,len(B)-2*t)])
    require(all(v<=budget.get(key,0) for key,v in used.items()),"endpoint allocation")
    return bound

def random_certificate(W,Q,k,outputs,rng):
    # Greedy disjoint blocks with half-weight endpoint allocations, so the
    # same endpoint can participate in distinct blocks.
    remaining={key:W[key]-Q[key] for key in W}
    blocks=[]
    for _ in range(3):
        D=Space();B=[]
        pairs=[(i,a,b) for i in range(outputs) for a in range(1<<k) for b in range(a+1,1<<k)
               if remaining[i,a]>0 and remaining[i,b]>0]
        rng.shuffle(pairs)
        for i,a,b in pairs:
            if a^b in D:continue
            c=min(remaining[i,a],remaining[i,b])/2
            if not c:continue
            D.add(a^b);B.append((i,a,b,c))
            remaining[i,a]-=c;remaining[i,b]-=c
        blocks.append(B)
    return blocks

def transport(rng):
    cases=queries=prefixes=reuse=positive=0
    for k in range(1,7):
        for _ in range(60):
            h=rng.randrange(3);n=k+h;N=1<<n;M=1<<k;one=(1<<N)-1
            t=rng.randrange(0,7);outputs=rng.randrange(1,4)
            base=[one,*coords(n)];ideal=list(base);lossy=list(base)
            controls=Space();errors=[]
            for j in range(t):
                a,b=rng.randrange(1<<len(ideal)),rng.randrange(1<<len(ideal))
                # Deliberate fan-out, reusing a previous nonlinear gate twice.
                if j and j%2:
                    bit=1<<(len(base)+j-1);a|=bit;b|=bit;reuse+=1
                for u in (a,b):controls.add((u>>1)&(M-1))
                g=xor_mask(a,ideal)&xor_mask(b,ideal)
                p=xor_mask(a,lossy)&xor_mask(b,lossy)
                e=0
                for __ in range(rng.randrange(0,max(2,N//8))):e|=1<<rng.randrange(N)
                if errors and rng.randrange(3)==0:e^=errors[0]
                ideal.append(g);lossy.append(p^e);errors.append(e)
                union=0
                for v in errors:union|=v
                require(not ((ideal[-1]^lossy[-1])&~union),"reuse-safe support propagation")
                require(len(controls)<=2*(j+1),"control capacity");prefixes+=1
            raw=[rng.randrange(1,6) for __ in range(outputs*(1<<h))]
            total=sum(raw);qidx=0;E=F(0);actual=F(0);hybrid=F(0);outside=F(0)
            W={(i,a):F(0) for i in range(outputs) for a in range(M)}
            Q=dict(W);offsets=[]
            for i in range(outputs):
                mask=rng.randrange(1<<len(ideal));offset=(mask>>1)&(M-1);offsets.append(offset)
                f=xor_mask(mask,ideal);fhat=xor_mask(mask,lossy)
                eout=0 if rng.randrange(2) else 1<<rng.randrange(N)
                fhat^=eout
                for y in range(1<<h):
                    p=F(raw[qidx],total);qidx+=1
                    sl=lambda v:(v>>(M*y))&((1<<M)-1)
                    E+=p*sum(F(sl(e).bit_count(),M) for e in [*errors,eout])
                    dif=F(sl(f^fhat).bit_count(),M);actual+=p*dif
                    A=spectrum(sl(fhat),k);B=spectrum(sl(f),k)
                    require(sum((a-b)**2 for a,b in zip(A,B))==4*dif,"exact Parseval mismatch")
                    for a,(u,v) in enumerate(zip(A,B)):
                        inside=(a^offset) in controls
                        require(inside or v==0,"common coset support")
                        require((v*(1<<t)).denominator==1,"exact dyadic grid")
                        w=p*u*u;q=p*grid_error(u,t)
                        W[i,a]+=w;Q[i,a]+=q
                        hybrid+=q if inside else w
                        if not inside:outside+=w
                    # Partial coefficient intervals contain exact coefficient.
                    known=rng.randrange(1<<M)
                    a=rng.randrange(M)
                    s=sum((-1)**((sl(fhat)>>x&1)^parity(a&x)) for x in range(M) if known>>x&1)
                    r=M-known.bit_count()
                    require(F(s-r,M)<=A[a]<=F(s+r,M),"partial interval")
                    queries+=1
            qtotal=sum(Q.values())
            require(hybrid==qtotal+sum(W[key]-Q[key] for key in W if key[1]^offsets[key[0]] not in controls),"no double-counting")
            require(hybrid<=4*actual<=4*E and outside<=hybrid,"hybrid inequality")
            blocks=random_certificate(W,Q,k,outputs,rng)
            bound=qtotal+pairs_bound(blocks,{key:W[key]-Q[key] for key in W},t)
            require(bound<=hybrid,"partial certificate lower bound")
            positive+=bound>0;cases+=1
    print("lossy histories",cases,"prefixes",prefixes,"forced fan-out",reuse,"weighted slices",queries,"positive partial bounds",positive,flush=True)

def sharp_cases():
    geo=arith=joint=0
    for k in range(2,13,2):
        xs=coords(k)
        f=0
        for j in range(0,k,2):f^=xs[j]&xs[j+1]
        W=spectrum(f,k)
        require(all(w*w==F(1,1<<k) for w in W),"bent calibration")
        for t in range(k//2+1):
            L=Space(1<<j for j in range(2*t))
            for offset in (0,(1<<k)-1):
                err=sum(w*w for a,w in enumerate(W) if a^offset not in L)
                require(err==1-F(1<<min(2*t,k),1<<k),"sharp coset energy")
                if t<k//2:require(err>0,"geometric rejection")
                else:require(all(grid_error(w,t)==0 for w in W),"sharp geometric attainment")
                geo+=1
    for k in range(2,13):
        W=spectrum(1<<((1<<k)-1),k)
        E=F(1,1<<k)
        for t in range(k-1):
            Q=sum(grid_error(w,t) for w in W)
            require(Q==4*E,"sharp arithmetic threshold")
            arith+=1
        require(not any(grid_error(w,k-1) for w in W),"sharp arithmetic attainment")
    for k in range(2,17):
        # One output, k+1 contexts, each slice is a single character.
        W={(0,0):F(1,2)}
        W.update({(0,1<<j):F(1,2*k) for j in range(k)})
        B=[(0,0,1<<j,F(1,2*k)) for j in range(k)]
        for t in range(k//2+1):
            lb=pairs_bound([B],W,t)
            require(lb==F(max(0,k-2*t),2*k),"context demand")
            # Distinct outputs with separate unknown affine phases share L.
            C=[(j,0,1<<j,F(1,2*k)) for j in range(k)]
            V={(j,a):F(1,2*k) for j in range(k) for a in (0,1<<j)}
            require(pairs_bound([C],V,t)==lb,"joint output demand")
            joint+=2
        # Splitting allocation across blocks cannot double charge a common endpoint.
        H=[[(i,a,b,c/2) for i,a,b,c in B]]*2
        require(pairs_bound(H,W,0)==F(1,2),"overlapping witness budget")
        try:pairs_bound([B,B],W,0)
        except AssertionError:pass
        else:raise AssertionError("overallocated endpoint accepted")
    # A strict example of invalid arithmetic/geometric double charging.
    W=spectrum(1<<7,3);t=1;E=F(1,8)
    Q=sum(grid_error(w,t) for w in W)
    outside=sum(w*w for w in W[1:])
    hybrid=outside+grid_error(W[0],t)
    require(Q+outside>4*E==hybrid,"double-charge counterexample")
    # Projection to the constant coefficient loses the entire discrepancy.
    x=coords(2)[0];one=(1<<4)-1
    require(spectrum(x,2)[0]==spectrum(x^one,2)[0]==0,"hidden projected error")
    require(spectrum(x^x,2)[0]-spectrum(x^one^x,2)[0]==2,"free XOR reveals error")
    print("sharp geometric cases",geo,"arithmetic thresholds",arith,"joint witness comparisons",joint,"allocation rejection cases",15,"strict double-charge and projected-error examples",2,flush=True)

if __name__=="__main__":
    rng=Random(120126)
    transport(rng)
    sharp_cases()
    print("PASS",flush=True)
