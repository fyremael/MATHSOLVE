"""Exact finite checks of all-budget shared translation elimination and fibres."""
from collections import Counter
from random import Random
from functools import lru_cache
from itertools import product
from translation_bank_replay import masks, one, shift
from fourier_fibre_replay import walsh, require
from hidden_product_incidence_replay import sets, rank, parity
from common_displacement_replay import structured, table

@lru_cache(None)
def degree_masks(n):
    return tuple(sum(1<<x for x in range(1<<n) if x.bit_count()==d) for d in range(n+1))

def degree(f,n):
    for j,c in enumerate(masks(n)):f^=(f<<(1<<j))&c
    return max((d for d,c in enumerate(degree_masks(n)) if f&c),default=-1)

def lin(m,vs):
    z=0
    while m:
        k=(m&-m).bit_length()-1
        z^=vs[k];m^=1<<k
    return z

def history(n,ops):
    G=[];P=[];Q=[]
    for a,b,ra,rb in ops:
        p=lin(ra,[*masks(n),one(n)])^lin(a,G)
        q=lin(rb,[*masks(n),one(n)])^lin(b,G)
        P.append(p);Q.append(q);G.append(p&q)
    return G,P,Q

def random_history(rng,n,t,raw):
    return [(rng.randrange(1<<j),rng.randrange(1<<j),
             1<<(2*j) if raw else rng.randrange(1<<(n+1)),
             1<<(2*j+1) if raw else rng.randrange(1<<(n+1))) for j in range(t)]

def cells(ds,n):
    C={0:one(n)}
    for j,d in enumerate(ds):
        C={a+(b<<j):q for a,v in C.items() for b,q in enumerate((v&~d,v&d)) if q}
    return C

def fourier_grid(f,n,t,indicator):
    N=1<<n
    w=walsh([(f>>x)&1 for x in range(N)])
    if indicator:w=[((N if i==0 else 0)-z)//2 for i,z in enumerate(w)]
    require(all((z*(1<<t))%N==0 for z in w),"exact dyadic grid")
    return len(w)

def fibre_check(n,ops,h,ds,raw):
    t=len(ops);C=cells(ds,n);count=0;freqs=0
    for d in range(1<<t):
        k=0;g=[];I=one(n);possible=True
        for j,(a,b,ra,rb) in enumerate(ops):
            A=parity(ra&h)^parity(a&d);B=parity(rb&h)^parity(b&d)
            e=(d>>j)&1
            p=lin(ra,[*masks(n),one(n)])^lin(a,g)
            q=lin(rb,[*masks(n),one(n)])^lin(b,g)
            if A or B:
                k+=1
                test=(q if A else 0)^(p if B else 0)^(one(n) if (A&B)^e else 0)
                I&=one(n)^test
                g.append((p if A else q) if e else 0)
            else:
                if e:possible=False;break
                g.append(p&q)
        if not possible:I=0
        require(I==C.get(d,0),"modified history fibre equality")
        if raw:require(I.bit_count()==((1<<(2*t-k)) if possible else 0),"exact formal fibre size")
        if I:
            require(degree(I,n)<=t,"fibre degree")
            freqs+=fourier_grid(I,n,t,True);count+=1
    return C,count,freqs

def tests():
    rng=Random(2026120901);counts=Counter()
    # Independent raw cubes, all displacements for first small histories;
    # general affine input histories, including repeated and constant operands.
    cases=[(2*t,t,True,12 if t<=4 else 8) for t in range(1,8)]
    cases += [(n,t,False,8) for n,t in [(3,2),(5,3),(7,4),(8,6),(9,8),(10,12)]]
    for n,t,raw,reps in cases:
        for r in range(reps):
            ops=random_history(rng,n,t,raw);G,P,Q=history(n,ops)
            V=[*masks(n),one(n),*G]
            hs=list(range(1<<n)) if raw and t<=2 and r==0 else [0,rng.randrange(1<<n),rng.randrange(1<<n)]
            for h in hs:
                ds=[g^shift(g,h,n) for g in G]
                for j,g in enumerate(G):
                    A=P[j]^shift(P[j],h,n);B=Q[j]^shift(Q[j],h,n)
                    ra,rb=ops[j][2:];a,b=ops[j][:2]
                    require(A==lin(a,ds)^(one(n) if parity(ra&h) else 0),"operand difference")
                    require(B==lin(b,ds)^(one(n) if parity(rb&h) else 0),"operand difference")
                    require(ds[j]==(P[j]&B)^(Q[j]&A)^(A&B),"paired difference")
                    require(g&ds[j]==g&(A^B^(A&B)),"paired product identity")
                    counts["paired gates"]+=1
                if t<=5:
                    C,k,w=fibre_check(n,ops,h,ds,raw)
                    counts["nonempty fibres"]+=k;counts["fibre Fourier entries"]+=w
                else:C=cells(ds,n)
                phi=0
                for d,I in C.items():
                    if rng.randrange(2):phi^=I
                require(degree(phi,n)<=t,"arbitrary transcript Boolean test")
                require(shift(phi,h,n)==phi,"transcript periodicity")
                counts["transcript Fourier entries"]+=fourier_grid(phi,n,t-1,False)
                counts["transcripts"]+=1
                f=phi
                for k in range(1,4):
                    f&=lin(rng.randrange(1<<len(V)),V)
                    require(degree(f,n)<=t+k,"weighted elimination product")
                    counts["weighted products"]+=1
                a=rng.randrange(1<<n);b=rng.randrange(1<<n)
                f=lin(rng.randrange(1<<len(V)),V);g=lin(rng.randrange(1<<len(V)),V)
                dg=g^shift(g,a,n)
                lhs=shift(f,b,n)&dg
                rhs=shift(f&(g^shift(g,a^b,n)),b,n)^shift(f&(g^shift(g,b,n)),b,n)
                require(lhs==rhs and degree(lhs,n)<=t+1,"rebased derivative product")
                require(degree((f^shift(f,b,n))&dg,n)<=t+1,"two-direction degree")
                counts["rebased products"]+=1
            counts["histories"]+=1
    for t in range(1,9):
        n=t+1
        g=1<<( (1<<n)-1 ) # truth table of product of all n bits
        d=g^shift(g,1,n);e=g^shift(g,2,n)
        require(degree(d,n)==t and degree(d&e,n)==t+1,"sharp degrees")
        w=walsh([(d>>x)&1 for x in range(1<<n)])
        require(any(abs(z)==4 for z in w),"sharp derivative spectrum")
    print(dict(counts),flush=True)

def projection(x,h,p):
    x^=h*((x>>p)&1)
    return (x&((1<<p)-1))|((x>>(p+1))<<p)

def insertion(z,p):
    return (z&((1<<p)-1))|((z>>p)<<(p+1))

def calibration():
    A,B=sets();X=[projection(a,6,2) for a in A];Y=[projection(b,16,4) for b in B]
    for S,Z,h,p,u,v in [(A,X,6,2,1,2),(B,Y,16,4,0,2)]:
        require(len(set(Z))==16 and rank(Z)==5,"nonaffine signature image")
        recovery=lambda z:insertion(z,p)^(h*((z>>u&1)&(z>>v&1)))
        require([recovery(z) for z in Z]==S,"exact quadratic inverse")
        # Both block extensions use the same raw ten coordinates.
        features=[sum(((recovery(x>>(5*j)&31)>>i)&1)<<x for x in range(1024)) for j in range(2) for i in range(6)]
        require(all(degree(f,10)<=2 for f in features),"all features quadratic")
        if h==6:row=features
        else:col=features
    W=[*row,*col,one(10)]
    require(all(degree(u&v,10)<=4 for u in W for v in W),"joint degree-only relaxation")
    require(structured(X,Y,table(A,B))[0]==1,"strict rectangle obstruction")
    require(0 in A and 1 in A and 0 in B and 1 in B,"literal rectangle")
    require(projection(1,6,2)==projection(1,16,4)==1,"shared displacement")
    print("two quadratic inverse maps; 625 common pair products; rectangle obstruction PASS",flush=True)

if __name__=='__main__':
    tests();calibration();print('PASS',flush=True)
