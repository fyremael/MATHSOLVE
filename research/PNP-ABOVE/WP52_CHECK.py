"""Exact incremental rank vs distinct response profiles; arbitrary reuse."""
from random import Random
rng=Random(291126)
def rank(rows):
    basis={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i in basis: x^=basis[i]
            else:
                basis[i]=x
                break
    return len(basis)
def profile(rows,a):
    return tuple((a&q).bit_count()%2 for q in rows)
checks=fibres=0
for m in range(1,9):
    for _ in range(64):
        old=[rng.randrange(1<<m) for _ in range(rng.randrange(m+2))]
        new=old+[rng.randrange(1<<m) for _ in range(rng.randrange(m+2))]
        groups={}
        for a in range(1<<m):
            groups.setdefault(profile(old,a),set()).add(profile(new,a))
        r0,r1=rank(old),rank(new)
        assert len(groups)==2**r0
        assert all(len(s)==2**(r1-r0) for s in groups.values())
        assert sum(map(len,groups.values()))==2**r1
        # Reusing any stored response leaves the independent rank unchanged.
        redundant=0
        for q in new:
            if rng.randrange(2): redundant^=q
        assert rank(new+[redundant]*10)==r1
        checks+=1; fibres+=len(groups)
for L in range(12):
    allstates=[(i,k) for k in range(L+1) for i in range(2**k)]
    packed={2**k+i for i,k in allstates}
    assert len(packed)==2**(L+1)-1 and 0 not in packed
print(f"PASS {checks} rank-extension systems, {fibres} exact conditional fibres, 12 variable-length state counts")

for m in range(1,9):
    N=1<<m
    # Independent columns of the Boolean zeta matrix; only N profiles.
    cols=[sum(1<<a for a in range(N) if a&i==i) for i in range(N)]
    assert rank(cols)==N
    profiles={tuple(a&i==i for i in range(N)) for a in range(N)}
    assert len(profiles)==N
    assert all(all(((a&i)==i)==all((a>>j)&1 for j in range(m) if (i>>j)&1)
                   for i in range(N)) for a in range(N))
print("PASS 8 nonlinear closure controls: full monomial function rank, m-bit acquired state")
