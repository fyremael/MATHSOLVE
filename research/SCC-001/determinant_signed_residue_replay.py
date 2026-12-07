"""Exact regression for signed-residue rigidity and linear-cost weighted readout."""
from itertools import combinations
from math import prod

def rank(rows):
    p={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k in p: x^=p[k]
            else: p[k]=x; break
    return len(p)

def fwht(a):
    a=list(a); h=1
    while h<len(a):
        for i in range(0,len(a),2*h):
            for j in range(i,i+h):
                x,y=a[j],a[j+h]; a[j],a[j+h]=x+y,x-y
        h*=2
    return a

def gate_bank(x,m):
    t=0
    def AND(a,b):
        nonlocal t
        t+=1
        return a&b
    def product(a):
        it=iter(a); y=next(it)
        for z in it: y=AND(y,z)
        return y
    rows=[[x>>(i*m+j)&1 for j in range(m)] for i in range(m)]
    r=[1^product([1^a for a in row]) for row in rows]
    pref=[1,1^r[0]]
    for b in r[1:]: pref.append(AND(pref[-1],1^b))
    sel=[pref[i]^pref[i+1] for i in range(m)]
    v=[sum(AND(sel[i],rows[i][j]) for i in range(m))&1 for j in range(m)]
    eq=product([1^rows[i][j]^AND(r[i],v[j]) for i in range(m) for j in range(m)])
    p=pref[-1]; h=AND(eq,1^p)
    assert t==4*m*m-1
    return h,p

def gauss(n,k):
    if k<0 or k>n: return 0
    return prod((1<<(n-i))-1 for i in range(k))//prod((1<<(k-i))-1 for i in range(k))

def mu(d): return (-1)**d*(1<<(d*(d-1)//2))

def check(m):
    n=m*m; size=1<<n; M=m*(m-1)//2; gamma=n-M-1
    ranks=[]; hs=[]; ps=[]
    for x in range(size):
        r=rank([(x>>(i*m))&((1<<m)-1) for i in range(m)])
        h,p=gate_bank(x,m)
        assert (h,p)==(int(r==1),int(x==0))
        ranks.append(r); hs.append(h); ps.append(p)
    S=fwht(hs); P=fwht(ps)
    W=fwht([1-2*(r==m) for r in ranks])
    H=fwht([1-2*h for h in hs])
    c=mu(m-1); a=(1<<(m-1))-1
    T=[c*(h+a*p) for h,p in zip(hs,ps)]
    WT=fwht([1-2*t for t in T])
    Z=[]; R=[]; zh=[]
    for x,r in enumerate(ranks):
        k=m-r
        assert S[x]==(1<<(m+k))-(1<<(m+1))+1
        assert P[x]==1
        assert H[x]//2==(1<<(n-1))*int(x==0)-S[x]
        assert (H[x]//2>>m)&1==int(r<m)
        assert W[x]%(1<<(M+1))==0
        assert WT[x]%(1<<(M+1))==0
        z=W[x]//(1<<(M+1)); q=WT[x]//(1<<(M+1))
        assert q==int(x==0)*(1<<gamma)+(-1)**m*((1<<(k+1))-3)
        assert (z-q)%4==0
        assert q&1 and ((q>>1)&1)==((r==m)^(m&1))
        Z.append(z); R.append(q); zh.append(H[x]//2)
    assert any(t not in (0,1) for t in T)
    assert W!=WT
    if m>=3:
        # Full residue agreement need not force an arbitrary Boolean output.
        g=[int(r==m)^int((x&((1<<m)-1))==0) for x,r in enumerate(ranks)]
        WG=fwht([1-2*v for v in g])
        assert all((u-v)%(1<<(M+3))==0 for u,v in zip(W,WG))
        assert sum(v!=int(r==m) for v,r in zip(g,ranks))==1<<(n-m)
        assert len({g[x] for x,r in enumerate(ranks) if r==1})==2
    # Single-frequency rigidity among rank-invariant Boolean outputs.
    b=sum(1<<(i*m+i) for i in range(m))
    parity_census=0
    for mask in range(1<<(m+1)):
        vals=[(mask>>k)&1 for k in range(m+1)] # index by nullity
        v=[vals[m-r] for r in ranks]
        coeff=sum(z*(-1 if (x&b).bit_count()&1 else 1) for x,z in enumerate(v))
        formula=sum(gauss(m,i)*mu(i)*vals[m-i] for i in range(m+1))
        assert coeff==formula
        if (coeff-mu(m))%(1<<(M+2))==0:
            assert mask==1
            parity_census+=1
    assert parity_census==1
    print(f"PASS order={m} matrices={size} shared_gates={4*n-1} normalized_mod4={size} symmetric_candidates={1<<(m+1)}")

def symbolic_checks():
    for m in range(2,65):
        M=m*(m-1)//2
        c=0
        for k in range(m):
            c+=gauss(m,k)*mu(k)
            assert c==(-1)**k*(1<<(k*(k+1)//2))*gauss(m-1,k)
            assert gauss(m-1,k)&1
        assert c+mu(m)==0
        for k,l in combinations(range(m+1),2):
            # Rank-one spectrum with exceptional zero-frequency correction.
            N=m*m
            u=-(1<<(m+k))+(1<<(m+1))-1
            v=-(1<<(m+l))+(1<<(m+1))-1
            if l==m: v+=1<<(N-1)
            if m>=3: assert (abs(u-v)&-abs(u-v))==1<<(m+k)
        for k in range(m+1):
            z=(-1)**(m+1)*prod(1-(1<<i) for i in range(1,k+1))
            q=(-1)**m*((1<<(k+1))-3)
            assert (z-q)%4==0
    print("PASS symbolic arithmetic m=2..64")

if __name__=="__main__":
    assert __debug__
    for m in (2,3,4): check(m)
    symbolic_checks()
