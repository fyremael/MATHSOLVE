"""Exact regression for determinant proof-spine baseline and projection barrier."""
from itertools import permutations, product
from math import comb

def det(rows,m):
    rows=list(rows)
    for j in range(m):
        p=next((i for i in range(j,m) if rows[i]>>j&1),None)
        if p is None: return 0
        rows[j],rows[p]=rows[p],rows[j]
        for i in range(j+1,m):
            if rows[i]>>j&1: rows[i]^=rows[j]
    return 1

def rows_of(x,m):
    return tuple((x>>(m*i))&((1<<m)-1) for i in range(m))

def cols_of(rows,m):
    return tuple(sum((r>>j&1)<<i for i,r in enumerate(rows)) for j in range(m))

def parity(x): return x.bit_count()&1

def cheap(rows,m):
    return int(all(parity(r) for r in rows) and all(parity(c) for c in cols_of(rows,m)))

def row_sparse(rows): return all(r.bit_count()<=1 for r in rows)

def mobius(values,m):
    a=list(values)
    for j in range(m*m):
        bit=1<<j
        for i in range(len(a)):
            if i&bit: a[i]^=a[i^bit]
    return a

def rank(rows):
    b={}
    for r in rows:
        while r:
            j=r.bit_length()-1
            if j in b: r^=b[j]
            else: b[j]=r; break
    return len(b)

def flattening_rank(m,k):
    # Row-block tensor, including duplicate column assignments (zero rows/columns).
    left=list(product(range(m),repeat=k))
    right=list(product(range(m),repeat=m-k))
    def support(xs): return sum(1<<i for i in set(xs))
    rows=[]
    for a in left:
        if len(set(a))!=k: rows.append(0); continue
        sa=support(a)
        rows.append(sum(1<<j for j,b in enumerate(right)
                        if len(set(b))==m-k and sa&support(b)==0))
    return rank(rows)

def check(m):
    size=1<<(m*m)
    ds=[]; cs=[]; nrow=ncol=union=bad=0
    for x in range(size):
        r=rows_of(x,m); c=cols_of(r,m)
        d=det(r,m); q=cheap(r,m)
        ds.append(d); cs.append(q)
        rs=row_sparse(r); cl=row_sparse(c)
        nrow+=rs; ncol+=cl; union+=rs or cl; bad+=d!=q
        if rs or cl: assert d==q
        if m<=3:
            p=sum(all(r[i]>>j&1 for i,j in enumerate(perm))
                  for perm in permutations(range(m)))&1
            assert p==d
    da=mobius(ds,m); ca=mobius(cs,m)
    for x,(d,q) in enumerate(zip(da,ca)):
        r=rows_of(x,m)
        if row_sparse(r) or row_sparse(cols_of(r,m)): assert d==q
    assert nrow==ncol==(m+1)**m
    assert sum(da)==__import__('math').factorial(m)
    if m>=3:
        example=tuple([7]*3+[1<<i for i in range(3,m)])
        assert cheap(example,m)==1 and det(example,m)==0
        assert bad>0
    # Verify every nonzero direction is nonconstant for orders 2 and 3.
    if 2<=m<=3:
        for h in range(1,size):
            d0=ds[0]^ds[h]
            assert any((ds[x]^ds[x^h])!=d0 for x in range(size))
    ranks=[flattening_rank(m,k) for k in range(m+1)]
    assert ranks==[comb(m,k) for k in range(m+1)]
    print(f"PASS m={m} matrices={size} row_sparse={nrow} col_sparse={ncol} union={union} cheap_disagreements={bad} ranks={ranks}")

if __name__=="__main__":
    assert __debug__
    for m in range(1,5): check(m)
