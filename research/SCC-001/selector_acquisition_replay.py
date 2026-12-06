"""Exact GF(2) checks of synchronized versus selector-revealed rank."""
from itertools import combinations, product
from random import Random

def rank(rows):
    piv = {}
    for x in rows:
        while x:
            i = x.bit_length() - 1
            if i in piv:
                x ^= piv[i]
            else:
                piv[i] = x
                break
    return len(piv)

def coords_basis(rows):
    """Keep original basis, with elimination pivots for coordinates."""
    b, piv = [], {}
    for v in rows:
        x, c = v, 0
        while x:
            i = x.bit_length() - 1
            if i not in piv:
                piv[i] = (x, c ^ (1 << len(b)))
                b.append(v)
                break
            p, q = piv[i]
            x ^= p
            c ^= q
    def coords(x):
        c = 0
        while x:
            i = x.bit_length() - 1
            if i not in piv:
                return None
            p, q = piv[i]
            x ^= p
            c ^= q
        return c
    return b, coords

def bxor(xs):
    x = 0
    for y in xs:
        x ^= y
    return x

def wedge(a, b, d):
    return sum((((a >> i & 1)*(b >> j & 1)) ^
                ((a >> j & 1)*(b >> i & 1))) << p
               for p, (i,j) in enumerate(combinations(range(d),2)))

def axes(n):
    N = 1 << n
    one = (1 << N) - 1
    xs = [sum((x >> i & 1) << x for x in range(N))
          for i in range(n)]
    return one, xs

def lin(coeff, values):
    return bxor(v for i,v in enumerate(values) if coeff >> i & 1)

def histories():
    rng = Random(202612062)
    cases = gates = pairs = observations = wedges = 0
    for n in range(1,5):
      N = 1 << n
      unit, xs = axes(n)
      for m in range(1,5):
        Y = 1 << m
        for _ in range(16):
          U = [unit]+xs
          vals = [[unit]+xs+[(unit if y>>i&1 else 0) for i in range(m)]
                  for y in range(Y)]
          probes = []
          tests = [rng.getrandbits(N) for _ in range(7)]
          def observe(v):
              return sum(((v&w).bit_count()&1)<<i for i,w in enumerate(tests))
          for j in range(6):
            a,b = [rng.getrandbits(n+m+j+1) for _ in range(2)]
            probes += [(a>>1)&(N-1),(b>>1)&(N-1)]
            As = [lin(a,v) for v in vals]
            Bs = [lin(b,v) for v in vals]
            G = [u&v for u,v in zip(As,Bs)]
            basis, co = coords_basis(U)
            D = len(basis)
            assert basis[0] == unit and co(unit)==1
            A = [co(v)>>1 for v in As]
            C = [co(v)>>1 for v in Bs]
            ra,rc = rank(A),rank(C)
            s = ra+rc-rank(A+C)
            w = [wedge(u,v,D-1) for u,v in zip(A,C)]
            full = [wedge(u,v,D-1) for u in A for v in C]
            assert rank(full) == ra*rc-s*(s+1)//2
            assert rank(w) <= min(Y,rank(full),(D-1)*(D-2)//2)
            products = [basis[i+1]&basis[j+1]
                        for i,j in combinations(range(D-1),2)]
            images = [lin(q,products) for q in w]
            for g,h in zip(G,images):
                assert co(g^h) is not None
                pairs+=1
            assert rank(U+G)==rank(U+images)
            assert rank(list(map(observe,U+G)))==rank(list(map(observe,U+images)))
            assert rank(U+G)-D <= rank(w)
            observations+=1
            wedges+=1
            U = coords_basis(U+G)[0]
            r = rank(probes)
            assert len(U)<=2**r+n-r and r<=min(n,2*(j+1))
            for v,g in zip(vals,G):
                v.append(g)
            for v in vals:
                seen={}
                for x in range(N):
                    key=tuple((x&p).bit_count()&1 for p in probes)
                    data=tuple((h>>x)&1 for h in v[n+m+1:])
                    assert seen.setdefault(key,data)==data
            gates+=1
          cases+=1
    print(f'PASS histories={cases} gates={gates} paired_wedges={pairs} '
          f'joint_observations={observations} wedge_capacity={wedges}')

def equality_event():
    count=0
    for k in range(2,6):
        n=2*k
        unit,xs=axes(n)
        N=1<<k
        U=[unit]+xs
        # Two actual independent product chains on the full split input.
        for offset in (0,k):
            residuals=[]
            for selector in range(N):
                v=unit ^ xs[offset] if not selector&1 else xs[offset]
                for j in range(1,k):
                    bit=xs[offset+j] if selector>>j&1 else unit^xs[offset+j]
                    v &= bit
                    U.append(v)
                residuals.append(v)
            if offset==0: A=residuals
            else: C=residuals
        B,co=coords_basis(U)
        D=len(B)
        assert D==2*N-1
        G=[a&c for a in A for c in C]
        assert all(g.bit_count()==1 for g in G) and len(set(G))==N*N
        assert rank(U+G)==N*N
        assert N*N-D==(N-1)**2
        # Exact wedge image is checked on the full paired selector range.
        aa=[co(a)>>1 for a in A]
        cc=[co(c)>>1 for c in C]
        assert rank(aa)==rank(cc)==N-1 and rank(aa+cc)==2*N-2
        if k<=4:
            W=[wedge(a,c,D-1) for a in aa for c in cc]
            assert rank(W)==(N-1)**2
        count+=len(G)
    for k in (64,128,1024):
        D=2**(k+1)-1
        assert 2**(2*k)-D==(2**k-1)**2
        # log_2(D')-log_2(D)>k-1, without floating point.
        assert 2**(2*k)>D*2**(k-1)
    print(f'PASS equality selectors={count} finite depths=4 large arithmetic controls=3')

def wrapper():
    rng=Random(202612063)
    count=0
    for n in range(1,5):
        unit,xs=axes(n)
        N=1<<n
        fs=range(1<<N) if n<=3 else [rng.getrandbits(N) for _ in range(32)]
        for f in fs:
            rows=[]
            for y in range(N):
                eq=unit
                for j in range(n):
                    eq &= xs[j] if y>>j&1 else unit^xs[j]
                assert eq==1<<y
                rows.extend((f,f^eq))
            assert rank(rows)==N
            for _ in range(3):
                tests=[rng.getrandbits(N) for _ in range(7)]
                def obs(v):
                    return sum(((v&w).bit_count()&1)<<i for i,w in enumerate(tests))
                assert rank(map(obs,rows))==rank(tests)
            count+=1
    for n in range(12,101):
        t=2**(n//3)
        assert t*t+2*n*t+2*t+n+1<2**n
    print(f'PASS saturation wrappers={count} observation maps={3*count} counting controls=89')

if __name__=='__main__':
    assert __debug__
    histories(); equality_event(); wrapper()
