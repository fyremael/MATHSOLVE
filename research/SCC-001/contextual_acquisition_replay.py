"""Exact GF(2) replay of semantic mixed-gate demand and materialization."""
from math import comb
from random import Random
from itertools import product
from selector_acquisition_replay import rank, axes, bxor, lin
from target_ideal_replay import Space
from collective_obstruction_replay import monomials
from horizon_safe_simulation_replay import require
from spectral_strata_replay import anf

def B(d,k):
    return sum(comb(d,i) for i in range(min(d,k)+1))

def liftx(f,n,m):
    return sum(f<<(y*(1<<n)) for y in range(1<<m))

def lifty(f,n,m):
    N=1<<n;one=(1<<N)-1
    return sum(one<<(y*N) for y in range(1<<m) if f>>y&1)

def rows(f,n,m):
    N=1<<n;one=(1<<N)-1
    return [(f>>(y*N))&one for y in range(1<<m)]

def transpose(f,n,m):
    return sum(((f>>(x+y*(1<<n)))&1)<<(y+x*(1<<m))
               for x in range(1<<n) for y in range(1<<m))

def degree(f,n):
    return max((i.bit_count() for i,a in enumerate(anf([(f>>x)&1 for x in range(1<<n)])) if a),default=0)

def products(V,k):
    W=Space([max(V,key=int.bit_count)])
    for _ in range(k):
        if len(W)==len(V) and k==1:return Space(V)
        U=Space([*W,*(a&b for a in W for b in V)])
        if U.equal(W):return U
        W=U
    return W

def run_history(n,m,ops,out):
    N=1<<n;Y=1<<m;one=(1<<N)-1;unit=(1<<(N*Y))-1
    _,X=axes(n);_,Z=axes(m)
    vs=[unit,*[liftx(a,n,m) for a in X],*[lifty(b,n,m) for b in Z]]
    types=['x']*(n+1)+['y']*m
    mixed=[];xs=[];ys=[];Vx=Space([one,*X]);Vy=Space([(1<<Y)-1,*Z])
    jx=jy=0;pure_after=0
    # A semantic split of an actual affine operand into local banks and mixed gates.
    def split(c):
        p=lin(c,[v if tag=='x' else 0 for v,tag in zip(vs,types)])&one
        q=lin(c,[v if tag=='y' else 0 for v,tag in zip(vs,types)])
        q=sum(((q>>(y*N))&1)<<y for y in range(Y))
        mask=sum(((c>>i)&1)<<j for j,i in enumerate(mixed))
        return p,q,mask
    specs=[]
    for a,b in ops:
        g=lin(a,vs)&lin(b,vs)
        gx=g&one;gy=sum(((g>>(y*N))&1)<<y for y in range(Y))
        if g==liftx(gx,n,m):
            tag='x';Vx.add(gx);jx+=1;pure_after+=bool(mixed)
        elif g==lifty(gy,n,m):
            tag='y';Vy.add(gy);jy+=1;pure_after+=bool(mixed)
        else:
            tag='m';sa,sb=split(a),split(b)
            specs.append((sa,sb))
            xs.extend((sa[0],sb[0]));ys.extend((sa[1],sb[1]))
            mixed.append(len(vs))
        vs.append(g);types.append(tag)
    f=lin(out,vs);A,C,mask=split(out);s=len(mixed);t=len(ops)
    require(jx+jy+s==t,"actual semantic partition")
    R=rank(rows(f,n,m))
    Dx,Dy=len(Vx)-1,len(Vy)-1
    require(Dx<=n+jx and Dy<=m+jy,"pure bank charge")
    Wx=products(Vx,s+1);Wy=products(Vy,s+1)
    require(all(v in Wx for v in rows(f,n,m)),"common x continuation")
    require(all(v in Wy for v in rows(transpose(f,n,m),m,n)),"common y continuation")
    require(R<=min(len(Wx),len(Wy),B(Dx,s+1),B(Dy,s+1)),"binomial capacity")
    require(R<=min((1<<(2*s))+1,B(2*s,s+1)+1),"signature ceiling")
    require(B(2*s+1,s+1)>=(1<<(2*s))+1,"uniform inverse ceiling")
    f0=rows(f,n,m)[0]
    centered=[r^f0^(one if (r^f0)&1 else 0) for r in rows(f,n,m)]
    require(rank(centered)<=B(2*s,s+1)-1,"centered signature bound")
    # Independently rebuild all mixed gates using just local signatures.
    def signature(y):
        return tuple((v>>y)&1 for v in ys)
    sigs={}
    V=Space([one,*X]);baseline=rows(f,n,m)[0]
    # actual baseline circuit evaluates every gate on y=0
    for g in vs[n+m+1:]:V.add(g&one)
    require(all(g in V for g in Vx),"baseline obtains pure bank")
    actual=t
    for y in range(Y):
        z=signature(y);gs=[]
        for (p,q,c),(p2,q2,c2) in specs:
            u=p^(one if q>>y&1 else 0)^lin(c,gs)
            v=p2^(one if q2>>y&1 else 0)^lin(c2,gs)
            gs.append(u&v)
        residual=A^(one if C>>y&1 else 0)^lin(mask,gs)
        require(residual==rows(f,n,m)[y],"indexed reconstruction")
        if z not in sigs:
            sigs[z]=y
            if y:
                for g in gs:V.add(g);actual+=1
        require(residual in V,"materialized residual")
    require(baseline in V and len(sigs)<=1<<(2*s),"signature count")
    require(actual<=t+s*((1<<(2*s))-1),"materialization gate cap")
    require(len(V)<=n+1+actual,"materialization rank charge")
    require(all(degree(r,n)<=jx+s+1 for r in rows(f,n,m)),"specialized degree x")
    require(all(degree(r,m)<=jy+s+1 for r in rows(transpose(f,n,m),m,n)),"specialized degree y")
    return t,s,pure_after,Y,R

def histories():
    rng=Random(202612064);cases=gates=mixed=interleaved=residuals=positive=0
    for n,m in product(range(1,5),repeat=2):
        for rep in range(24):
            t=rng.randrange(1,8);ops=[]
            for i in range(t):
                d=1+n+m+i
                if rep%3==0 and i%3!=1:
                    # Deliberate pure products interleaved with mixed gates.
                    mask=(1<<(n+1))-1 if i%3==0 else ((1<<m)-1)<<(n+1)
                    a,b=rng.getrandbits(d)&mask,rng.getrandbits(d)&mask
                else:a,b=rng.getrandbits(d),rng.getrandbits(d)
                ops.append((a,b))
            v=run_history(n,m,ops,rng.getrandbits(1+n+m+t))
            cases+=1;gates+=v[0];mixed+=v[1];interleaved+=v[2];residuals+=v[3];positive+=v[4]>1
    print("histories",cases,"gates",gates,"mixed gates",mixed,"pure gates after mixed",interleaved,
          "indexed reconstructions",residuals,"nontrivial response ranks",positive,flush=True)

def calibrate():
    cases=responses=arith=0
    for n in range(1,8):
        N=1<<n;M=monomials(n)
        require(rank([1<<x for x in range(N)])==N,"equality rank")
        for k in range(1,n+1):
            sizes=[n//k+(i<n%k) for i in range(k)]
            masks=[];offset=0
            for b in sizes:
                masks.append(((1<<b)-1)<<offset);offset+=b
            V=Space(M[i] for i in range(N) if any(i&mask==i for mask in masks))
            D=sum((1<<b)-1 for b in sizes)
            require(len(V)==D+1,"exact block bank dimension")
            require(B(D,k)>=N,"block bank bound")
            if k==1:require(D-n==N-n-1,"materialization exact")
            for y in range(N):
                fs=[sum(1<<x for x in range(N) if x&mask==y&mask) for mask in masks]
                require(all(f in V for f in fs),"block response readout")
                z=(1<<N)-1
                for f in fs:z&=f
                require(z==1<<y,"selected equality")
                responses+=1
            cases+=1
    for s in range(129):
        require(B(2*s+1,s+1)>=(1<<(2*s))+1,"inverse rank ceiling")
        arith+=1
    print("block bank cases",cases,"selected responses",responses,"arithmetic ceilings",arith,flush=True)

def robust():
    rng=Random(202612065);cases=0;positive=0
    for n in (2,4,8,16,32):
        tables=range(1<<(n*n)) if n<=4 else (rng.getrandbits(n*n) for _ in range(100))
        for A in tables:
            rs=[(A>>(i*n))&((1<<n)-1) for i in range(n)]
            M=sum((r>>i)&1 for i,r in enumerate(rs))
            H=A.bit_count()-M
            if M:
                lb=(M*M+M+2*H-1)//(M+2*H)
                require(rank(rs)>=lb,"robust diagonal rank")
                positive+=lb>1
            cases+=1
    print("error table cases",cases,"rank lower bound above one",positive,flush=True)

def counting():
    rng=Random(202612066);arithmetic=upper=0
    require(2**19<3**12,"entropy rational bound")
    for n in range(6,25):
        for m in range(n,25):
            N,M=1<<n,1<<m;s=N//64;Q=N*M
            A=(2*s+1)*(N+M)+s*s
            require(8*A<Q and 16*A+13*Q<15*Q,"robust count exclusion")
            arithmetic+=1
    for n,m in product(range(1,6),repeat=2):
        N,M=1<<n,1<<m;one=(1<<(N*M))-1
        for _ in range(12):
            f=rng.getrandbits(N*M)
            r=rows(transpose(f,n,m),m,n)
            z=lifty(r[0],n,m)
            for a in range(1,N):
                z^=liftx(1<<a,n,m)&lifty(r[a]^r[0],n,m)
            require(z==f and z&one==f,"unrestricted local-bank reconstruction")
            upper+=1
    print("robust count arithmetic",arithmetic,"local-bank upper reconstructions",upper,flush=True)

if __name__=="__main__":
    histories()
    calibrate()
    robust()
    counting()
    print("PASS",flush=True)
