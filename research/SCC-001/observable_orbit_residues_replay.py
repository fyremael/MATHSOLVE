"""Exact checks of signed orbit conservation and observable target residues."""
from collections import Counter
from random import Random
from shift_orbit_cancellation_replay import span_basis, orbit_map, exact_structure
from multishift_interaction_replay import direct_cells, modified, profiles, gamma
from derivative_transcript_replay import (
    history, random_history, lin, masks, one, parity, shift, require, walsh,
)

def fw(I,n):
    W=walsh([(I>>x)&1 for x in range(1<<n)])
    return [((1<<n if a==0 else 0)-v)//2 for a,v in enumerate(W)]

def grid(W,n,q):
    require(all((v<<q)%(1<<n)==0 for v in W),"integer Fourier grid")

def signed(I,F,n):
    return [a-2*b for a,b in zip(fw(I,n),fw(I&F,n))]

def orbit_tests():
    rng=Random(2026121001);ct=Counter()
    for n,t,raw in [(2,1,True),(4,2,True),(6,3,True),(8,4,True),
                    (4,4,False),(6,5,False),(7,6,False)]:
        for _ in range(12):
            ops=random_history(rng,n,t,raw)
            gs,*_=history(n,ops)
            # Include arbitrary original affine output and arbitrary demodulation.
            F=lin(rng.randrange(1<<t),gs)^lin(rng.randrange(1<<(n+1)),[*masks(n),one(n)])
            for b in range(1,min(n,3)+1):
                L=span_basis(rng,n,b);C=direct_cells(n,gs,L);todo=set(C)
                ct["groups"]+=1
                # Find actual orbits on which F has an affine shift profile.
                H=[]
                while todo:
                    D=min(todo);I=C[D];O={orbit_map(D,L,s) for s in L};todo-=O
                    J=0
                    for d in O:J|=C[d]
                    x=(I&-I).bit_length()-1
                    ds={h:((F>>x)^(F>>(x^h)))&1 for h in L}
                    if any(ds[u^v]!=ds[u]^ds[v] for u in L for v in L):continue
                    # Extend slope by any affine linear form, deterministically.
                    ell=next(a for a in range(1<<n) if all(parity(a&h)==ds[h] for h in L))
                    phase=F^lin(ell,masks(n))
                    require(all(not ((phase^shift(phase,h,n))&J) for h in L),"demodulation invariant")
                    _,rs=modified(n,ops,L,D)
                    r2=rs.count(2);k=len(O).bit_length()-1;q=t+r2-k
                    grid(fw(J,n),n,q)
                    grid(signed(J,phase,n),n,q)
                    A=signed(I,phase,n);Z=signed(J,phase,n)
                    require(all(v==((1<<k)*u if all(not parity(w&h) for h in L) else 0)
                                for w,(u,v) in enumerate(zip(A,Z))),"signed orbit transport")
                    # Any affine graph restriction preserves the same grid.
                    nn=min(3,n);base=rng.randrange(1<<n);cols=[rng.randrange(1<<n) for _ in range(nn)]
                    pts=[base^lin(y,cols) for y in range(1<<nn)]
                    JJ=sum((J>>u&1)<<y for y,u in enumerate(pts))
                    PP=sum((phase>>u&1)<<y for y,u in enumerate(pts))
                    grid(signed(JJ,PP,nn),nn,q)
                    ct["affine_orbits"]+=1;ct["signed_entries"]+=1<<n
                    H.append((J,phase,q,tuple(ds[h] for h in L)))
                # Group actual affine-response orbits by slope, then split by q.
                for pattern in sorted({v[3] for v in H}):
                    selected=[v for v in H if v[3]==pattern]
                    for B in range(1,2*t+2):
                        coarse=fine=P=0
                        for J,phase,q,_ in selected:
                            P|=J&phase
                            if q<B:coarse|=J
                            else:fine|=J
                        U=coarse|fine
                        A=fw(U,n);V=fw(fine,n);Z=signed(U,P,n);Y=signed(fine,P,n)
                        grid([a-v for a,v in zip(A,V)],n,B-1)
                        grid([a-v for a,v in zip(Z,Y)],n,B-1)
                        ct["thresholds"]+=1
    print("signed orbit regression",dict(ct),flush=True)

def target_tests():
    rng=Random(2026121002);ct=Counter()
    for m,b,reps in [(4,1,24),(5,1,12),(4,2,10)]:
        k=m-1;D=2*b*k;B=b*(2*m-3);N=1<<D
        for _ in range(reps):
            rows=[rng.randrange(N) for i in range(b)];offset=rng.randrange(1<<b)
            Phi=[0]*(1<<b);F=0
            for z in range(N):
                c=a=0
                for i in range(b):
                    x=z>>(2*i*k)&((1<<k)-1);y=z>>((2*i+1)*k)&((1<<k)-1)
                    U=int(y==0);V=int(x==0)
                    c|=(parity(rows[i]&z)^(offset>>i&1)^U^V)<<i
                    a^=parity(x&y)^U
                Phi[c]|=1<<z;F|=a<<z
            for I in Phi:
                W=fw(I,D);Z=signed(I,F,D)
                require(all((v<<B)%N==0 and ((v<<B)//N)&1 for v in W),"all target residues odd")
                grid(Z,D,b*m)
                # All-fine selection is an actual partition calibration, not a circuit claim.
                for J in [I&F,I&~F]:
                    require(all((v<<(B+1))%N==0 and ((v<<(B+1))//N)&1
                                for v in fw(J,D)),"both sign residues odd")
                    require(J.bit_count()%(1<<b)==1<<(b-1),"signed mass congruence")
                zeta=(I.bit_count()<<B)//N
                require(zeta>=1+(1<<b),"fine mass bound calibration")
                ct["response_graphs"]+=1;ct["target_entries"]+=N
    # Exhaustively check the mass implication for all 3-bit indicators at every grid.
    for I in range(256):
        W=fw(I,3)
        for B in range(1,4):
            if not all((v<<B)%8==0 for v in W):continue
            M=sum(bool(((v<<B)//8)&1) for v in W[1:])
            p=I.bit_count()
            require((p*8-p*p)*(1<<(2*B))>=64*M,"integer Parseval residue bound")
            ct["mass_controls"]+=1
    print("target and mass regression",dict(ct),flush=True)

if __name__=="__main__":
    orbit_tests();target_tests();print("PASS",flush=True)
