"""Exact regression: semantic mixed depth, centered rank, block construction."""
from itertools import product
from random import Random
from contextual_acquisition_replay import B, liftx, lifty, rows, transpose, degree
from selector_acquisition_replay import axes, rank, lin, coords_basis
from target_ideal_replay import Space
from horizon_safe_simulation_replay import require

def centered(f,n,m,x0=0,y0=0):
    rs=rows(f,n,m);one=(1<<(1<<n))-1
    return [r^rs[y0]^(one if ((r^rs[y0])>>x0)&1 else 0) for r in rs]

def reconstruct_depth_one(f,n,m,x0=0,y0=0):
    N=1<<n;Y=1<<m;one=(1<<N)-1
    C=centered(f,n,m,x0,y0)
    basis,coord=coords_basis(C)
    R=len(basis)
    co=[coord(r) for r in C]
    other=[sum(((v>>i)&1)<<y for y,v in enumerate(co)) for i in range(R)]
    a=rows(f,n,m)[y0]
    b=sum((((r>>x0)&1)^((a>>x0)&1))<<y for y,r in enumerate(rows(f,n,m)))
    g=0;s=0
    for i in range(0,R,2):
        p,q=basis[i],other[i]
        r,w=(basis[i+1],other[i+1]) if i+1<R else (0,0)
        h=(liftx(p,n,m)^lifty(w,n,m))&(liftx(r,n,m)^lifty(q,n,m))
        require(rank(centered(h,n,m,x0,y0))==min(2,R-i),"rank-pair gate")
        g^=h;a^=p&r;b^=q&w;s+=1
    require(g^liftx(a,n,m)^lifty(b,n,m)==f,"exact depth-one reconstruction")
    require(s==(R+1)//2,"exact depth-one optimum")
    return R,s

def semantic_history(n,m,ops,out):
    N,Y=1<<n,1<<m;one=(1<<N)-1;unit=(1<<(N*Y))-1
    _,X=axes(n);_,Z=axes(m)
    vs=[unit,*[liftx(a,n,m) for a in X],*[lifty(b,n,m) for b in Z]]
    tags=['x']*(n+1)+['y']*m
    depths=[0]*len(vs);xs=[];ys=[];s=0
    # Independently retain actual operand-local functions and direct mixed edges.
    for a,b in ops:
        g=lin(a,vs)&lin(b,vs)
        gx=g&one;gy=sum(((g>>(y*N))&1)<<y for y in range(Y))
        if g==liftx(gx,n,m):tag='x';d=0
        elif g==lifty(gy,n,m):tag='y';d=0
        else:
            tag='m';s+=1
            d=1+max((depths[i] for i in range(len(vs)) if (a|b)>>i&1),default=0)
            for c in (a,b):
                xs.append(lin(c,[v if tag=='x' else 0 for v,tag in zip(vs,tags)])&one)
                q=lin(c,[v if tag=='y' else 0 for v,tag in zip(vs,tags)])
                ys.append(sum(((q>>(y*N))&1)<<y for y in range(Y)))
        vs.append(g);tags.append(tag);depths.append(d)
    d=max(depths);a=rank([one,*xs])-1;b=rank([(1<<Y)-1,*ys])-1
    f=lin(out,vs);R=rank(centered(f,n,m))
    require(a<=2*s and b<=2*s,"slot ranks")
    if d==0:require(R==0,"local output")
    else:
        k=1<<(d-1)
        require(R<=min(B(a,k)+B(b,k-1),B(b,k)+B(a,k-1))-2,"balanced bidegree rank")
        require(R<=B(2*s,k)+B(2*s,k-1)-2,"uniform mixed-depth bound")
        if d==1:require(R<=2*s,"depth-one bound")
    return s,d,R

def histories():
    rng=Random(202612067);cases=gates=mixed=depthone=positive=0;levels=set()
    for n,m in product(range(1,5),repeat=2):
        for rep in range(32):
            t=rng.randrange(1,9);ops=[]
            for i in range(t):
                l=1+n+m+i
                mask=(1<<(1+n+m))-1 if rep%4==0 else (1<<l)-1
                if rep%4==1 and i%3==0:mask=(1<<(n+1))-1
                ops.append((rng.getrandbits(l)&mask,rng.getrandbits(l)&mask))
            s,d,R=semantic_history(n,m,ops,rng.getrandbits(1+n+m+t))
            cases+=1;gates+=t;mixed+=s;depthone+=d==1;positive+=R>0;levels.add(d)
    print("histories",cases,"gates",gates,"mixed",mixed,"depth-one histories",depthone,
          "positive centered ranks",positive,"depth levels",sorted(levels),flush=True)

def tables():
    rng=Random(202612068);cases=rankpairs=0
    for n,m in product(range(1,5),repeat=2):
        Q=1<<(n+m)
        fs=range(1<<Q) if Q<=8 else (rng.getrandbits(Q) for _ in range(64))
        for f in fs:
            R,s=reconstruct_depth_one(f,n,m,rng.randrange(1<<n),rng.randrange(1<<m))
            cases+=1;rankpairs+=s
    print("arbitrary tables",cases,"actual rank-pair products",rankpairs,flush=True)

def equality():
    cases=blocks=responses=0
    for n in range(1,9):
        N=1<<n;f=sum(1<<(i*N+i) for i in range(N))
        R,s=reconstruct_depth_one(f,n,n)
        require(R==N-2 and s==N//2-1,"sharp depth-one equality")
        k=1
        while k<=n:
            sizes=[n//k+(i<n%k) for i in range(k)]
            pos=0;gs=[];budget=0
            for b in sizes:
                mask=((1<<b)-1)<<pos;pos+=b
                g=sum(1<<(x+N*y) for x in range(N) for y in range(N) if x&mask==y&mask)
                gs.append(g)
                R,s=reconstruct_depth_one(g,n,n)
                require(R==(1<<b)-2 and s==(1<<(b-1))-1,"block optimum")
                budget+=s;blocks+=1
            z=(1<<(N*N))-1
            for g in gs:z&=g
            require(z==f,"actual block equality")
            budget+=k-1
            require(budget==sum(1<<(b-1) for b in sizes)-1,"block budget")
            require(N<=B(2*budget,k)+B(2*budget,k-1) if n>1 else True,"necessary capacity for construction")
            cases+=1;responses+=N*N;k*=2
    print("equality depth cases",cases,"blocks",blocks,"truth entries",responses,flush=True)

def arithmetic():
    cases=0
    for n in range(2,257):
        k=1
        while k<n:
            q=n//k;r=n%k
            s=(k-r)*(1<<(q-1))+r*(1<<q)-1
            require((1<<n)<=B(2*s,k)+B(2*s,k-1),"integer size-depth upper consistency")
            cases+=1;k*=2
    print("integer capacity comparisons",cases,flush=True)

if __name__=="__main__":
    histories();tables();equality();arithmetic();print("PASS",flush=True)
