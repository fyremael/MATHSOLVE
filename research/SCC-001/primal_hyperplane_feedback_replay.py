"""Exact exterior certificates and bounded common-kernel regression."""
from itertools import combinations
from collections import Counter
from random import Random
from target_ideal_replay import Space, kernel
from fourier_fibre_replay import require
from switched_bent_synthesis import target
from spectral_strata_replay import anf, values

def monomials(n,d):
    return [sum(1<<i for i in t) for t in combinations(range(n),d)]

def wedge(A,B):
    o=set()
    for a in A:
        for b in B:
            if not a&b:
                c=a|b
                if c in o:o.remove(c)
                else:o.add(c)
    return o

def bits(x):
    while x:
        b=x&-x;yield b.bit_length()-1;x^=b

def encode(A,indices):return sum(1<<indices[a] for a in A)

def restrict(H,l):
    p=l.bit_length()-1
    out=set()
    for a in H:
        out ^= (wedge({a^(1<<p)},{1<<j for j in bits(l^(1<<p))})
                if a>>p&1 else {a})
    return {(x&((1<<p)-1))|((x>>(p+1))<<p) for x in out}

def kind(a):
    if not a:return 0
    if a==1:return 1
    return 3 if a&14 and a&112 else 2

def exterior():
    # canonical order s,x2..4,y2..4 in each block, then the two w bits.
    order=[4,1,2,3,5,6,7,12,9,10,11,13,14,15,0,8]
    raw=anf([target(x) for x in range(1<<16)])
    H={sum(1<<i for i,j in enumerate(order) if a>>j&1)
       for a,v in enumerate(raw) if v and a.bit_count()==4}
    require(H=={15,113,15<<7,113<<7},"actual target quartic")
    require(max(a.bit_count() for a,v in enumerate(raw) if v)==4,"degree four")
    reps=[0,1,2,18];counts=Counter()
    for l in range(1,1<<16):
        cls=(4,4) if l>>14 else tuple(sorted((kind(l&127),kind((l>>7)&127))))
        counts[cls]+=1
    expected=[(23,99),(4,0),(2,0),(14,0),(4,0),(2,0),(1,0),(1,0),(1,0),(1,0)]
    Q=monomials(15,2);four={m:i for i,m in enumerate(monomials(15,4))}
    six={m:i for i,m in enumerate(monomials(15,6))}
    classes=[(a,b) for a in range(4) for b in range(a,4) if a or b]+[(4,4)]
    for (a,b),(d,r) in zip(classes,expected):
        l=(reps[a]|(reps[b]<<7)) if a!=4 else 1<<14
        h=restrict(H,l)
        require(h,"nonzero quartic")
        images=[encode(wedge({q},h),six) for q in Q]
        A=kernel(Space(1<<i for i in range(len(Q))),
                 lambda x: __import__('functools').reduce(int.__xor__,(images[i] for i in bits(x)),0))
        basis=[{Q[i] for i in bits(x)} for x in A]
        S=Space(encode(wedge(a,b),four) for a,b in combinations(basis,2))
        require((len(A),len(S))==(d,r),"annihilator and product ranks")
        require(encode(h,four) not in S,"quartic not in annihilator product span")
        print("hyperplane class",a,b,"slopes",counts[a,b],"ranks",d,r,flush=True)
    require(sum(counts.values())==65535 and len(counts)==10,"slope classes")

def apply(D,x):
    a=0
    for i in bits(x):a^=D[i]
    return a

def polar_row(z,t):
    return sum(((z>>(2*i)&1)<<(2*i+1))|((z>>(2*i+1)&1)<<(2*i)) for i in range(t))

def quadratic(x,t):
    return sum((x>>(2*i)&1)*(x>>(2*i+1)&1) for i in range(t))&1

def dot(a,b):return (a&b).bit_count()&1
def circ(a):return min(a%8,(-a)%8)

def regression():
    rng=Random(20261211);ct=Counter()
    # Triangle and disjoint-edge earlier feedback spaces. Test actual projected
    # low-weight spectra, not independent signs. Every kernel has dimension 4.
    for t,V0,j in [(5,[3,6],3),(6,[3,12],4),(6,[3,6],4)]:
        early=values(V0);V=Space([*V0,1<<j]);labels=values(V)
        for rep in range(20):
            D=[]
            for i in range(t):
                allowed=[v for v in labels if v<1<<i]
                D.extend(V0 if i==j else [rng.choice(allowed),rng.choice(allowed)])
            if len(Space(D))!=3:continue
            R=Space(sum((v>>i&1)<<p for p,v in enumerate(D)) for i in range(t))
            U=kernel(Space(1<<i for i in range(2*t)),lambda x:apply(D,x))
            edges=[v for v in early if v.bit_count()==2]
            require(all(len(Space(D[p] for p in range(2*t) if not v>>(p//2)&1))==3 for v in edges),
                    "earlier edges have zero row loss")
            ct["matrices"]+=1
            strata={v:[] for v in labels if v.bit_count()<=2}
            for b in range(1<<(2*t)):
                v=apply(D,b)
                if v in strata and not any((b>>(2*i)&3) for i in bits(v)):
                    strata[v].append(b)
            for k in (1,2,3,4):
                for trial in range(6):
                    K0=Space()
                    while len(K0)<k:
                        K0.add(rng.choice(values(U)))
                    K=Space(K0)
                    while len(K)<4:
                        b=rng.randrange(1<<(2*t))
                        if apply(D,b) not in Space(apply(D,x) for x in K):K.add(b)
                    require(len(kernel(K,lambda x:apply(D,x)))==k,"actual intersection")
                    phase=rng.randrange(1<<(2*t));Z=Counter();mass={}
                    for v,P in strata.items():
                        packet=Counter()
                        for b in P:
                            packet[K.reduce(b)]+=(-1)**(quadratic(b,t)^dot(phase,b))*(1<<v.bit_count())
                        Z.update(packet);mass[v]=sum(map(circ,packet.values()))
                    N=1<<len(U)
                    require(all(4*m<=N for v,m in mass.items() if v.bit_count()==2),
                            "raw mass for earlier edges")
                    flat=(len(Z)==1<<(2*t-4) and all(v%8==4 for v in Z.values()))
                    if k>=2:require(not flat,"rank-three one-unit sector excluded for k>=2")
                    if k==1 and flat:
                        z=next(iter(K0));d=3-len(Space(D[p] for p in range(2*t) if p//2!=j))
                        require(d==(1 if z>>(2*j)&3 else 2),"one-kernel necessary row loss")
                    ct["spectra"]+=1;ct["flat_controls"]+=flat
    print("projected regression",dict(ct),flush=True)

if __name__=="__main__":
    exterior();regression();print("PASS",flush=True)
