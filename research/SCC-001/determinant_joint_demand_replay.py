"""Exact finite regression for determinant-specific demand and its scalar ceiling."""
from itertools import combinations, permutations
from math import comb
from random import Random

def parity(x): return x.bit_count() & 1

def rank(rows):
    p={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k in p: x^=p[k]
            else: p[k]=x; break
    return len(p)

def matrix_rank(x,m):
    return rank((x>>(i*m))&((1<<m)-1) for i in range(m))

def fwht(a):
    a=list(a); h=1
    while h<len(a):
        for i in range(0,len(a),2*h):
            for j in range(i,i+h):
                x,y=a[j],a[j+h]; a[j],a[j+h]=x+y,x-y
        h*=2
    return a

def perm_mask(p,m):
    return sum(1<<(i*m+j) for i,j in enumerate(p))

def isolating_matching(s,m):
    rowsets=[(s>>(i*m))&((1<<m)-1) for i in range(m)]
    order=sorted(range(m),key=lambda i: not rowsets[i])
    p=[-1]*m; used=0
    for z,i in enumerate(order):
        remaining=0
        for j in order[z:]: remaining|=rowsets[j]
        free=((1<<m)-1)&~(used|remaining)
        assert free
        bit=free&-free; used|=bit; p[i]=bit.bit_length()-1
    return perm_mask(p,m)

def check_matching(m):
    allp=[perm_mask(p,m) for p in permutations(range(m))]
    rng=Random(72817+m); count=0
    for j in range(m):
        cases=combinations(range(m*m),j) if m<=4 else (
            rng.sample(range(m*m),j) for _ in range(200))
        for case in cases:
            s=sum(1<<x for x in case); p=isolating_matching(s,m)
            assert not (s&p)
            assert sum(q&(s|p)==q for q in allp)==1
            count+=1
    print("PASS unique matching",m,count)

def check_walsh(m):
    n=m*m; gamma=(n+m)//2-1
    ranks=[matrix_rank(x,m) for x in range(1<<n)]
    vals=fwht([1-2*(r==m) for r in ranks])
    scale=1<<(n-gamma)
    z=[]
    for x,(r,w) in enumerate(zip(ranks,vals)):
        k=m-r; expected=(-1)**(m+1)
        for i in range(1,k+1): expected*=1-(1<<i)
        if x==0: expected+=1<<gamma
        assert w==expected*scale
        assert expected&1
        assert ((expected>>1)&1)==((r==m)^(m&1))
        z.append(expected)
    if m>=3:
        representatives={m-r:w for r,w in zip(ranks,z)}
        for k,l in combinations(range(m+1),2):
            diff=representatives[k]-representatives[l]
            assert (abs(diff)&-abs(diff))==1<<(k+1)
    print("PASS determinant Walsh",m,len(vals),"gamma",gamma)

def hybrid(m):
    b=m//2
    off=[perm_mask([2*((i//2+s)%b)+((i%2)^e) for i in range(m)],m)
         for s in range(1,b) for e in range(2)]
    inner=[perm_mask([2*(i//2)+((i%2)^flips[i//2]) for i in range(m)],m)
           for flips in __import__('itertools').product(range(2),repeat=b)]
    return off,inner

def check_hybrid(m):
    off,inner=hybrid(m); h=off+inner; n=m*m; b=m//2
    assert len(set(h))==m-2+2**b
    block=0
    for v in inner: block|=v
    off_union=0
    for v in off:
        assert not (v&(off_union|block)); off_union|=v
    assert (off_union|block)==(1<<n)-1
    rng=Random(91019+m); count=0
    for j in range(m):
        cases=combinations(range(n),j) if m==4 else (
            rng.sample(range(n),j) for _ in range(200))
        for case in cases:
            s=sum(1<<x for x in case)
            p=next((v for v in off if not (v&s)),None)
            if p is None: p=next(v for v in inner if not (v&s))
            assert sum(v&(s|p)==v for v in h)==1
            count+=1
    if m==4:
        a=[sum(1 for v in h if x&v==v)&1 for x in range(1<<n)]
        gamma=(m-2)*(m-1)+3*b-1
        vals=fwht([1-2*x for x in a]); scale=1<<(n-gamma)
        assert all(w%scale==0 and (w//scale)&1 for w in vals)
        # Direct coefficient submatrix: first row of each block versus second.
        cuts=[]
        for bits in range(1<<b):
            cuts.append(sum(1<<((2*i)*m+2*i+(bits>>i&1)) for i in range(b)))
        rs=[]
        for a0 in cuts:
            row=0
            for bits in range(1<<b):
                c=sum(1<<((2*i+1)*m+2*i+(bits>>i&1)) for i in range(b))
                if (a0|c) in h: row|=1<<bits
            rs.append(row)
        assert rank(rs)==1<<b
    print("PASS linear-cost hybrid",m,count)

def thresholds():
    assert 1105**8<2**81
    count=0
    for m in range(3,301):
        k=m-2+(m-1)//2
        s=(m-2)//15
        # Squared ordered capacity at x=1/16, exact rational comparison.
        # 2^(2*(m-2+6s))*(1105/4096)^k < 1.
        assert (1<<(2*(m-2+6*s)))*1105**k < 4096**k
        # At slack m the relaxed bound is already >=1 (choose x=1;
        # even the exact weighted truncated count contains constant 1).
        assert m-2+2*m-k>=0
        count+=1
    print("PASS joint feedback thresholds",count)

if __name__=="__main__":
    assert __debug__
    for m in (2,3,4,5,6): check_matching(m)
    for m in (2,3,4): check_walsh(m)
    for m in (4,6,8,10): check_hybrid(m)
    thresholds()
