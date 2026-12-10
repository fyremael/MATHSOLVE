"""Exact finite checks of shared geometry extension, integer carry transport, and reuse."""
from collections import Counter, defaultdict
from fractions import Fraction
from random import Random
from itertools import combinations
from target_ideal_replay import Space, kernel
from derivative_transcript_replay import history, random_history, lin, masks, one, parity, require, shift, walsh
from common_orbit_packet_replay import permitted, direction
from multishift_interaction_replay import direct_cells, gamma, profiles
from shift_orbit_cancellation_replay import span_basis, orbit_map
from observable_orbit_residues_replay import signed, fw

def sub(A,B):
    return all(x in B for x in A)

def image(U,M):
    return Space(lin(x,M) for x in U)

def orth(U,R,beta):
    return kernel(U, lambda x: sum(beta(x,y)<<j for j,y in enumerate(R)))

def polar(A):
    return lambda x,y: parity(((x&(y>>1))^((x>>1)&y))&A)

# Types: plane-active, plane-inactive, the six lines, point.
TYPES=[('a',()),('i',()),('p',())]+[('l',v) for v in combinations(range(4),2)]
def active_mask(types):
    return sum(1<<(2*j) for j,(kind,_) in enumerate(types) if kind=='a')

def hom(ops,types):
    t=len(ops);rows=[]
    for j,(kind,C) in enumerate(types):
        a=sum(((ops[k][0]>>j&1)<<(2*k))|((ops[k][1]>>j&1)<<(2*k+1)) for k in range(j+1,t))
        if kind in ('a','i'):rows.append(a)
        if kind=='i':rows += [1<<(2*j),1<<(2*j+1)]
        if kind=='l':
            v,w=C;u=v^w
            lam=((v&1)*(v>>1))^((w&1)*(w>>1))
            rows.append((u<<(2*j))^(a if lam else 0))
    return kernel(Space(1<<j for j in range(2*t)),lambda x:sum(parity(x&r)<<j for j,r in enumerate(rows)))

def geom(U,M,beta):
    K=kernel(U,lambda x:lin(x,M));R=orth(K,K,beta)
    return K,R,image(orth(U,R,beta),M)

def geometry_cases():
    rng=Random(2026121005);ct=Counter()
    for j in range(6):
        for _ in range(100):
            n=rng.randrange(1,2*j+4);ops=random_history(rng,n,j+1,False)
            M=[r&((1<<n)-1) for _,_,a,b in ops for r in (a,b)]
            types=[rng.choice(TYPES) for k in range(j)]
            U=hom(ops[:-1],types);Umax=hom(ops,types)
            beta=polar(active_mask(types))
            K,R,T=geom(U,M[:-2],beta)
            Kmax=kernel(Umax,lambda x:lin(x,M))
            delta=len(Umax)-len(U);kappa=len(Kmax)-len(K)
            require(0<=kappa<=delta<=2 and sub(U,Umax),"common extension")
            require(kernel(Umax,lambda x:x>>(2*j)).equal(U),"exact old slice")
            J=orth(Kmax,K,beta);R0=orth(R,Kmax,beta)
            C=image(orth(U,J,beta),M);E=image(orth(Umax,R0,beta),M)
            require(sub(C,T) and sub(T,E) and len(T)-len(C)<=kappa and len(E)-len(T)<=delta,"prefix interval")
            for ty in TYPES:
                child=types+[ty];V=hom(ops,child);b=polar(active_mask(child))
                K1,R1,S=geom(V,M,b)
                require(sub(U,V) and sub(V,Umax),"same raw graph extension")
                require(sub(R0,R1) and sub(R1,J),"common radical sandwich")
                require(sub(C,S) and sub(S,E),"all child directions in interval")
                ct["child_intervals"]+=1
                # Actual quadratic signed sum on an arbitrary affine raw packet.
                if j<=3:
                    a=rng.randrange(1<<(2*j+2));ell=rng.randrange(1<<(2*j+2))
                    vs=[0]
                    for v in V:vs += [x^v for x in vs]
                    W=defaultdict(int)
                    mask=active_mask(child)
                    for u in vs:
                        x=u^a;W[lin(x,M)]+=1-2*(parity(x&(x>>1)&mask)^parity(x&ell))
                    P={x for x,v in W.items() if v}
                    if P:
                        require(S.equal(Space(direction(P))),"actual Gauss support direction")
                        ct["nonzero_gauss"]+=1
                    ct["gauss_checks"]+=1
            ct["prefix_intervals"]+=1
            ct["nontrivial_radical_loss"]+=int(len(T)>len(C))
            ct["nontrivial_envelope_gain"]+=int(len(E)>len(T))
    print("geometry",dict(ct),flush=True)

def scale(I,psi,n,s):
    W=signed(I,psi,n)
    require(all((v<<s)%(1<<n)==0 for v in W),"integer scale")
    return [(v<<s)//(1<<n) for v in W]

def odds(W):
    return sum((z&1)<<i for i,z in enumerate(W))

def group(C,L):
    todo=set(C);O=[]
    while todo:
        D=min(todo);labels={orbit_map(D,L,s) for s in L}
        require(labels<=todo,"orbit partition")
        todo-=labels
        O.append((D,labels))
    return O

def ranks(ops,L,D):
    return [2-(len(C).bit_length()-1) for C in permitted(ops,L,D)]

def orbit_arithmetic():
    rng=Random(2026121006);ct=Counter()
    for n,t,raw in [(2,1,True),(4,2,True),(6,3,True),(8,4,True),(3,3,False),(5,4,False),(6,5,False)]:
        for _ in range(8):
            ops=random_history(rng,n,t,raw);G,P,Q=history(n,ops)
            for b in range(1,min(n,3)+1):
                L=span_basis(rng,n,b)
                D0=direct_cells(n,[],L);O0=group(D0,L)
                for j in range(t):
                    D1=direct_cells(n,G[:j+1],L);O1=group(D1,L)
                    for D,labels in O0:
                        rs=ranks(ops[:j],L,D);s=j+rs.count(2);k=len(labels).bit_length()-1
                        kids=[(E,V) for E,V in O1 if E[:-1] in labels]
                        A,B=profiles(ops,L,D,j)
                        r=0 if not(A|B) else 1 if not A or not B or A==B else 2
                        es={len(V).bit_length()-1-k for _,V in kids}
                        require(len(es)==1,"common stabilizer loss")
                        e=next(iter(es));require(len(kids)<=1<<(r-e),"weighted child bound")
                        if raw:require(len(kids)==1<<(r-e),"formal exact branching")
                        ct["parent_orbits"]+=1
                        for E,V in kids:
                            r1=ranks(ops[:j+1],L,E);k1=len(V).bit_length()-1
                            require(j+1+r1.count(2)-k1==s-k+max(1,r)-e,"prefix capacity increment")
                            ct["capacity_increments"]+=1
                        psi=lin(rng.randrange(1<<(n+1+j)),[*masks(n),one(n),*G[:j]])
                        quartet=[scale(D0[D],psi^(P[j] if a&1 else 0)^(Q[j] if a&2 else 0),n,s) for a in range(4)]
                        bank=Space()
                        for E in D1:
                            if E[:-1]!=D:continue
                            C=permitted(ops[:j+1],L,E)[-1];w=max(1,r);ss=s+w
                            for eps in (0,1):
                                h=[sum(1-2*(parity(a&v)^(eps*(v&1)*(v>>1))) for v in C)*(1<<w) for a in range(4)]
                                require(all(x%4==0 for x in h),"integer local transform")
                                pred=[sum((h[a]//4)*v for a,v in enumerate(vs)) for vs in zip(*quartet)]
                                actual=scale(D1[E],psi^(G[j] if eps else 0),n,ss)
                                require(pred==actual,"full signed carry transport")
                                bank.add(odds(actual));ct["integer_entries"]+=len(actual);ct["phase_rows"]+=1
                        require(len(bank)<=(2 if r==1 else 1),"same-quartet top parity rank")
                        ct["parity_ranks"]+=1
                    total=0
                    for E,V in O1:
                        rs=ranks(ops[:j+1],L,E);k=len(V).bit_length()-1
                        q=j+1+rs.count(2)-k
                        total+=Fraction(1,1<<(q-rs.count(0)))
                    require(total<=1 and (not raw or total==1),"global weighted orbit capacity")
                    ct["levels"]+=1;D0,O0=D1,O1
                # All prefix orbits can be combined at a single integer scale;
                # retain signed and unsigned contributions for affine responses.
                F=lin(rng.randrange(1<<t),G)^lin(rng.randrange(1<<n),masks(n))
                records=defaultdict(list)
                for D,V in O0:
                    rs=ranks(ops,L,D);k=len(V).bit_length()-1
                    q=t+rs.count(2)-k;I=D0[D]
                    J=0
                    for d in V:J|=D0[d]
                    x=(I&-I).bit_length()-1
                    ds={h:((F>>x)^(F>>(x^h)))&1 for h in L}
                    if any(ds[h^u]!=ds[h]^ds[u] for h in L for u in L):continue
                    ell=next(a for a in range(1<<n) if all(parity(a&h)==ds[h] for h in L))
                    phase=F^lin(ell,masks(n))
                    P0=scale(I,0,n,q+k);P1=scale(I,phase,n,q+k)
                    S0=[v if all(not parity(a&h) for h in L) else 0 for a,v in enumerate(P0)]
                    S1=[v if all(not parity(a&h) for h in L) else 0 for a,v in enumerate(P1)]
                    require(S0==scale(J,0,n,q) and S1==scale(J,phase,n,q),"orbit projection at common grid")
                    records[ell].append((q,J,S0,S1))
                for ell,rec in records.items():
                    Qmax=max(q for q,*_ in rec);J=0
                    for q,I,*_ in rec:J|=I
                    for i,phase in [(2,0),(3,F^lin(ell,masks(n)))]:
                        W=[sum((r[i][a]<<(Qmax-r[0])) for r in rec) for a in range(1<<n)]
                        require(W==scale(J,phase,n,Qmax),"exact grouped carries")
                        ct["grouped_carry_entries"]+=len(W)
    print("orbit and exact carry",dict(ct),flush=True)

def reuse_examples():
    ct=Counter()
    for m in range(1,6):
        n=2*m+1;s,*xs=masks(n);x=xs[:m];z=xs[m:]
        G=[(s^a)&b for a,b in zip(x,z)]
        F=s&lin((1<<m)-1,G)
        require(gamma(F^shift(F,1,n),n)==m,"optimal final gate lower bound")
        L=[0,1];C=direct_cells(n,G,L);D=direct_cells(n,G+[F],L)
        Z={a<< (m+1) for a in range(1<<m)}
        require(len(C)==1<<m and len(D)==2*(1<<m)-1,"exact transcript counts")
        before=set();after=set()
        for I in C.values():
            for mask in (0,(1<<m)-1):
                W=signed(I,lin(mask,G),n)
                before.add(direction({i for i,v in enumerate(W) if v}))
        for I in D.values():
            W=fw(I,n);after.add(direction({i for i,v in enumerate(W) if v}))
        require(before=={frozenset(Z)} and len(after-before)==(1<<m)-1,"exponential observable direction birth")
        ct["examples"]+=1;ct["new_directions"]+=len(after-before)
    print("optimal reuse",dict(ct),flush=True)

if __name__=="__main__":
    geometry_cases();orbit_arithmetic();reuse_examples();print("PASS",flush=True)
