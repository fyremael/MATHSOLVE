"""Exact binary certificate for the single-output cubic extension obstruction."""
from collections import Counter
from itertools import combinations
from math import prod

N = 9
SIZE = 1 << N
PAIRS = list(combinations(range(6), 2))
FORMS = (16516, 1344, 2305)

def q(mask, x):
    return sum((x >> i & 1)*(x >> j & 1)
               for k,(i,j) in enumerate(PAIRS) if mask >> k & 1) & 1

def parity(x):
    return x.bit_count() & 1

QS = [sum(q(m,x)<<i for i,m in enumerate(FORMS)) for x in range(64)]
F = [parity(QS[z & 63] & (z >> 6)) for z in range(SIZE)]

def rank(rows):
    piv = {}
    for x in rows:
        while x:
            k = x.bit_length()-1
            if k in piv:
                x ^= piv[k]
            else:
                piv[k] = x
                break
    return len(piv)

def subspaces(n,d):
    """Exactly one leftmost-pivot RREF basis per d-space."""
    for piv in combinations(range(n),d):
        free = [(i,j) for i,p in enumerate(piv)
                for j in range(p+1,n) if j not in piv]
        for bits in range(1 << len(free)):
            a = [1<<p for p in piv]
            for k,(i,j) in enumerate(free):
                if bits>>k&1:
                    a[i] |= 1<<j
            yield tuple(a)

def span(bs):
    out = [0]
    for b in bs:
        out += [x^b for x in out]
    return out

def gaussian(n,d):
    return prod(2**(n-i)-1 for i in range(d))//prod(2**(d-i)-1 for i in range(d))

def D(p,a,b):
    return F[p]^F[p^a]^F[p^b]^F[p^a^b]

def T(a,b,c):
    return D(0,a,b)^D(c,a,b)

def selector():
    B = [[QS[x^z]^QS[x]^QS[z] for z in range(64)] for x in range(64)]
    mins = [9]*8
    counts = Counter()
    total=0
    for d in range(7):
        seen=0
        for u in subspaces(6,d):
            seen+=1
            bs=[B[a][b] for a,b in combinations(u,2)]
            r=rank(bs)
            for y in range(8):
                if all(not parity(y&z) for z in bs):
                    mins[y]=min(mins[y],6-d+r)
                    if d==3 and y==3:
                        counts[r]+=1
        assert seen==gaussian(6,d)
        total+=seen
    assert mins==[3,4,3,4,3,4,3,4] and counts=={1:51,2:84}
    print(f"PASS selector subspaces={total} minima={mins} rank6_isotropic_profile={dict(counts)}",flush=True)

def local_quotient():
    p=75; bs=(1,2,4,32); W=span(bs)
    assert all(D(p,a,b)==0 for a,b in combinations(bs,2))
    assert all(T(a,b,c)==0 for a,b,c in combinations(bs,3))
    K=[v for v in range(SIZE)
       if all(T(a,b,v)==0 for a,b in combinations(bs,2))]
    assert len(K)==128
    reps=sorted({min(v^w for w in W) for v in K})
    assert reps==[0,8,16,24,64,72,80,88]
    def beta(v):
        return sum(D(p,a,v)<<i for i,a in enumerate(bs))
    values=[beta(v) for v in reps]
    assert values==[0,1,10,11,1,1,1,1]
    assert all(beta(v)==beta(v^w) for v in K for w in W)
    for a,b in combinations(W,2):
        assert all(D(p,a^b,v)==D(p,a,v)^D(p,b,v) for v in K)
    for i,v in enumerate(reps):
        a,b,c=i&1,(i>>1)&1,(i>>2)&1
        Q=a^c^(a&c); R=b^(b&c)
        assert values[i]==Q|(R<<1)|(R<<3)
    scalar=[sum(not parity(h&z) for z in values) for h in range(16)]
    assert min(scalar)>=2 and values.count(0)==1
    assert sum(2*x-len(reps) for x in scalar)//16==1
    assert [2*scalar[h]-8 for h in (1,2,3)]==[-4,4,-4]
    print(f"PASS quotient reps={reps} beta={values} scalar_zero_counts={scalar} joint=1",flush=True)

def global_certificate():
    # D[a][b] is the exact affine function of p represented as a bit mask.
    coeff=[[0]*SIZE for _ in range(SIZE)]
    for a in range(SIZE):
        for b in range(a+1,SIZE):
            c=D(0,a,b)
            mask=(c<<N)|sum((D(1<<i,a,b)^c)<<i for i in range(N))
            coeff[a][b]=coeff[b][a]=mask
    # Bitset of every affine equation's zero locus on all centers.
    zeros=[sum((not parity(m&(p|SIZE)))<<p for p in range(SIZE))
           for m in range(2*SIZE)]
    ALL=(1<<SIZE)-1
    visited=tri=valid=covered=0
    for w in subspaces(N,5):
        visited+=1
        a,b,c,d,e=w
        # Triple condition; repeated directions vanish identically.
        if any(parity(coeff[w[i]][w[j]]&w[k])
               for i,j,k in combinations(range(5),3)):
            continue
        tri+=1
        mask=ALL
        for u,v in combinations(w,2):
            mask &= zeros[coeff[u][v]]
        if mask:
            valid+=1
            covered |= mask
            # independent direct check of one successful translate per direction
            p=(mask&-mask).bit_length()-1
            vals=span(w)
            linear=[F[p]^F[p^u] for u in w]
            assert all(F[p^x]==(F[p]^parity(sum(b<<i for i,b in enumerate(linear))&j))
                       for j,x in enumerate(vals))
    assert visited==gaussian(N,5)==3309747
    assert (tri,valid,covered.bit_count())==(3595,1056,467)
    bad=[p for p in range(SIZE) if not (covered>>p&1)]
    assert len(bad)==45 and 75 in bad
    # Every bad cell has size a multiple of 32; degree-three min weight.
    min_bad_mass=((len(bad)+31)//32)*32
    assert min_bad_mass==64 and min_bad_mass//8==8
    print(f"PASS all5spaces={visited} triple_compatible={tri} nonempty_centers={valid} covered={covered.bit_count()} bad={bad} error_floor_entries={min_bad_mass//8}",flush=True)

def independent_local():
    # Direct pair compatibility on the whole subspace at the fixed point.
    # If W is affine and D_p(u,v)=0 for ALL u in W, the doubled
    # space is affine: f(p+u+v)=f(p+u)+f(p+v)+f(p).
    p=75
    ALL=(1<<SIZE)-1
    okay=[sum((not D(p,u,v))<<v for v in range(SIZE)) for u in range(SIZE)]
    levels={1}   # bitsets of the direction subspaces, containing 0
    sizes=[1]
    for d in range(5):
        nex=set()
        for W in levels:
            members=[]
            a=W
            while a:
                bit=a&-a
                members.append(bit.bit_length()-1)
                a^=bit
            candidates=ALL^W
            for u in members:
                candidates &= okay[u]
            while candidates:
                v=(candidates&-candidates).bit_length()-1
                coset=sum(1<<(v^u) for u in members)
                nex.add(W|coset)
                candidates &= ~coset
        levels=nex
        sizes.append(len(levels))
    assert sizes==[1,511,21371,45615,2668,0],sizes
    print(f"PASS independent direct extension levels={sizes} p={p}",flush=True)

def upper():
    for z in range(SIZE):
        x=[z>>j&1 for j in range(6)]
        y=[z>>(6+j)&1 for j in range(3)]
        a=x[0]*x[3]; b=x[4]*(x[1]^x[5])
        c=x[1]*(x[3]^x[5]); d=x[2]*x[4]
        e=x[0]*x[1]; g=(x[1]^x[2])*x[5]
        out=(y[0]*(a^b))^(y[1]*(c^d))^(y[2]*(e^g))
        assert out==F[z]
    print("PASS nine-gate upper bound on 512 inputs",flush=True)

if __name__=="__main__":
    assert __debug__
    selector()
    local_quotient()
    global_certificate()
    independent_local()
    upper()
