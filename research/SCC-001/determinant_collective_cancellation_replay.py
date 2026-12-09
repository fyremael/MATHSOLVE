"""Exact finite checks of determinant collective cancellation laws."""
from itertools import combinations, permutations
from functools import lru_cache
from math import comb
from random import Random
from determinant_rank_one_cancellation_replay import rank, basis, det, lin, span, gaussian

@lru_cache(None)
def masks(n):
    size=1<<n
    full=(1<<size)-1
    low=[full//((1<<(1<<i))+1) for i in range(n)]
    dm=[bytearray((size+7)//8) for _ in range(n+1)]
    for x in range(size):
        dm[x.bit_count()][x//8]|=1<<(x%8)
    return full,low,[int.from_bytes(z,'little') for z in dm]

def anf(t,n):
    for i,L in enumerate(masks(n)[1]):
        t^=(t&L)<<(1<<i)
    return t

def degree(t,n):
    a=anf(t,n)
    return max((i for i,d in enumerate(masks(n)[2]) if a&d),default=0)

def shift(t,h,n):
    for i,L in enumerate(masks(n)[1]):
        if h>>i&1:t=((t&L)<<(1<<i))|((t&~L)>>(1<<i))
    return t

def diff(t,h,n):
    return t^shift(t,h,n)

def pivot_low(rs):
    p={}
    for x in rs:
        while x:
            k=(x&-x).bit_length()-1
            if k in p:x^=p[k]
            else:p[k]=x;break
    return [p[k] for k in sorted(p)]

def minor_anf(m,I,J):
    out=0
    for P in permutations(J):
        out^=1<<sum(1<<(i*m+j) for i,j in zip(I,P))
    return out

@lru_cache(None)
def code(m):
    n=m*m
    bydeg=[[minor_anf(m,I,J) for I in combinations(range(m),k)
             for J in combinations(range(m),k)] for k in range(m+1)]
    polys=[a for group in bydeg for a in group]
    assert rank(polys)==comb(2*m,m)
    return bydeg,polys,[anf(a,n) for a in polys]

def wedge_mono(h,s):
    a=0
    while h:
        t=(h&-h).bit_length()-1
        if not t&s:a^=1<<(s|t)
        h&=h-1
    return a

def minor_injectivity():
    rng=Random(2026120901)
    checks=0
    for m in (1,2,3,4):
        n=m*m;bydeg,_,truth=code(m)
        if m<=2:
            allwords=span(truth)
            D=truth[-1].bit_count()
            assert min(x.bit_count() for x in allwords if x)==D
        for k in range(1,m+1):
            hs=bydeg[k]
            samples=span(hs)[1:] if len(hs)<=9 else [lin(rng.randrange(1,1<<len(hs)),hs) for _ in range(16)]
            for h in samples:
                for j in range(k):
                    ss=[s for s in range(1<<n) if s.bit_count()==j]
                    assert rank(wedge_mono(h,s) for s in ss)==len(ss)
                    checks+=1
                v=0;z=h
                while z:
                    s=(z&-z).bit_length()-1;v^=wedge_mono(h,s);z&=z-1
                assert v==0
        print(f"PASS exterior injectivity m={m} cumulative degree tests={checks}",flush=True)

def fibre_controls():
    rng=Random(2026120902)
    count=0; exact=0
    for m in (2,3,4):
        n=m*m;_,_,C=code(m);f=C[-1];D=f.bit_count()
        assert f==sum(det(a,m)<<a for a in range(1<<n))
        if m==2:
            spaces={frozenset([0])}
            for x in range(1,1<<n):
                spaces|={frozenset(set(S)|{u^x for u in S}) for S in list(spaces)}
            assert len(spaces)==67
            cases=[pivot_low(sorted(S)) for S in spaces if len(S)>1]
        else:
            cases=[pivot_low([rng.randrange(1<<n) for _ in range(r)])
                   for r in range(1,n+1) for _ in range(5 if m==3 else 3)]
        for H in cases:
            if not H:continue
            piv=[(h&-h).bit_length()-1 for h in H]
            matching=max(([i for i,p in enumerate(piv) if (p%m-p//m)%m==s]
                          for s in range(m)),key=len)
            k=len(matching); assert k*m>=len(H)
            I=sorted(piv[i]//m for i in matching);J=sorted(piv[i]%m for i in matching)
            assert len(set(I))==len(set(J))==k
            # Independent coefficient test for selected subminor with chosen K variables.
            coeff=0
            for x in span([H[i] for i in matching]):
                small=sum(((x>>(i*m+j))&1)<<(a*k+b) for a,i in enumerate(I) for b,j in enumerate(J))
                coeff^=det(small,k)
            assert coeff==1
            c=f
            for i in matching:c=diff(c,H[i],n)
            assert degree(c,n)==m-k and rank(C+[c])==len(C)
            assert c.bit_count()>=D
            if m<=3:
                # Exhaust actual parallel fibres by using K directions as truth-table coordinates.
                Z=span(H); covered=set(); worst=0; hi=0; total=0
                for p in range(1<<n):
                    if p in covered:continue
                    covered.update(p^x for x in Z)
                    t=sum(((f>>(p^x))&1)<<i for i,x in enumerate(Z))
                    d=degree(t,len(H));worst=max(worst,d);hi+=d>=k;total+=1
                assert worst>=k and hi*(1<<n)>=D*total
                exact+=total
            count+=1
        print(f"PASS parallel-fibre m={m} cumulative pivot tests={count}, explicit fibres={exact}",flush=True)

def eval_circuit(m,gates,out):
    n=m*m;full,low,_=masks(n)
    fs=[full]+[full^L for L in low]
    actual=[]
    for a,b in gates:
        u,v=lin(a,fs),lin(b,fs);g=u&v
        actual.append((u,v,g));fs.append(g)
    return actual,fs,lin(out,fs)

def leibniz(m):
    n=m*m;gs=[];out=0
    for p in permutations(range(m)):
        a=1<<(1+p[0])
        for i in range(1,m):
            b=1<<(1+i*m+p[i])
            gs.append((a,b));a=1<<(n+len(gs))
        out^=a
    return gs,out

def q_sparse(m):
    n=m*m;gates=[]
    def prod(xs):
        a=xs[0]
        for b in xs[1:]:
            gates.append((a,b));a=1<<(n+len(gates))
        return a
    row=prod([sum(1<<(1+i*m+j) for j in range(m)) for i in range(m)])
    col=prod([sum(1<<(1+i*m+j) for i in range(m)) for j in range(m)])
    gates.append((row,col))
    return gates,1<<(n+len(gates))

def quotient_basis(C):
    p={}
    for x in C:
        while x:
            k=x.bit_length()-1
            if k in p:x^=p[k]
            else:p[k]=x;break
    return p

def insert(p,x):
    while x:
        k=x.bit_length()-1
        if k in p:x^=p[k]
        else:p[k]=x;return 1
    return 0

def record_check(actual,C,n):
    p=quotient_basis(C);h=0;D=1;records=[]
    for _,_,g in actual:
        inc=insert(p,g);h+=inc;d=degree(g,n)
        if d>D:
            assert inc==1 and d<=2*D
            records.append(d);D=d
    assert D<=1<<h
    return h,records

def covers(actual,fs,f,m,C,rng):
    n=m*m;full=fs[0]
    affs=fs[:n+1];D=degree(f,n);tests=0
    # Select actual affine operand functions; arbitrary rank, shared common controls.
    forms=list({z for u,v,g in actual for z in (u,v) if degree(z,n)<=1})
    Ws=[affs,affs[m+1:]+[full], [full]]
    Ws += [[full]+[z for z in forms if rng.randrange(2)] for _ in range(8)]
    for W in Ws:
        W=basis(W);r=len(W)-1;P=quotient_basis(W)
        def has(z):
            while z:
                k=z.bit_length()-1
                if k not in P:return False
                z^=P[k]
            return True
        for b in range(1,m+1):
            s=sum(degree(g,n)>b and not has(u) and not has(v) for u,v,g in actual)
            assert r+m*b*(s+1)>=n
            tests+=1
    return tests

def shared_capacity(actual,fs,C,m,rng):
    n=m*m;full=fs[0];h=rank(C+fs)-len(C);count=0
    # Also verify actual support-shortening dimensions via evaluation rank.
    for q in rng.sample(list(set(fs)),min(8,len(set(fs)))):
        a=len(C)-rank([z&q for z in C])
        b=len(C)-rank([z&(full^q) for z in C])
        assert min(a,b)<=2
        if q not in (0,full) and rank(C+[q])==len(C):assert min(a,b)<=1
        us=[v if u==q else u for u,v,g in actual if u==q or v==q]
        ps=[q&u for u in us];S=[full,q]+us
        R=rank(S+ps)-rank(S)
        assert R<=h+1
        if rank(C+[q])==len(C):assert R<=h
        count+=1
    return count

def histories():
    rng=Random(2026120903);record_tests=cover_tests=star_tests=0
    for m in (2,3,4):
        n=m*m;_,_,C=code(m);f=C[-1]
        g=gaussian(m)
        examples=[(g.gates,g.out),(leibniz(m)[0],leibniz(m)[1]),q_sparse(m)]
        for _ in range(20 if m<4 else 5):
            gs=[]
            for j in range(10):
                gs.append((rng.getrandbits(n+j+1),rng.getrandbits(n+j+1)))
            examples.append((gs,rng.getrandbits(n+len(gs)+1)))
        for idx,(gs,out) in enumerate(examples):
            actual,fs,y=eval_circuit(m,gs,out)
            h,records=record_check(actual,C,n);record_tests+=1
            star_tests+=shared_capacity(actual,fs,C,m,rng)
            if idx<2:
                assert y==f
                assert h>=(m-1).bit_length()
                cover_tests+=covers(actual,fs,f,m,C,rng)
                if idx==1:
                    W=fs[m+1:n+1]+[fs[0]]
                    P=quotient_basis(W)
                    assert all(rank(W+[u])==len(W) or rank(W+[v])==len(W)
                               for u,v,g in actual)
                    assert len(W)-1==n-m
                print(f"PASS actual determinant m={m} {'Gaussian' if idx==0 else 'Leibniz'} gates={len(gs)} hidden_rank={h} records={records}",flush=True)
            if idx==2:
                # Full two sparse projections and all coordinate Schur charts.
                for x in range(1<<n):
                    rows=[(x>>(i*m))&((1<<m)-1) for i in range(m)]
                    cs=[sum(((x>>(i*m+j))&1)<<i for i in range(m)) for j in range(m)]
                    if all(z.bit_count()<=1 for z in rows) or all(z.bit_count()<=1 for z in cs):
                        assert ((y^f)>>x)&1==0
                for k in range(1,m+1):
                    for I in combinations(range(m),k):
                        for J in combinations(range(m),k):
                            Ic=[i for i in range(m) if i not in I];Jc=[j for j in range(m) if j not in J]
                            p=sum(1<<(i*m+j) for i,j in zip(Ic,Jc))
                            hs=[1<<(i*m+j) for i in I for j in J]
                            Z=span(hs)
                            A=[sum(((u>>(p^x))&1)<<i for i,x in enumerate(Z)) for _,_,u in actual]
                            Ck=code(k)[2]
                            fake=[(0,0,a) for a in A]
                            hh,rr=record_check(fake,Ck,k*k)
                            assert hh>=(k-1).bit_length()
                            yy=sum(((y>>(p^x))&1)<<i for i,x in enumerate(Z))
                            assert degree(yy,k*k)>=k
        # Sharp shared multiplier charge on actual same-row products.
        full,low,_=masks(n);x=[full^L for L in low]
        q=x[0];us=x[1:m];products=[q&u for u in us]
        assert rank(C+products)-len(C)==m-1
    print(f"PASS {record_tests} actual history record tests, {cover_tests} common affine control tests, {star_tests} support/shared multiplier tests; all coordinate sparse-surrogate chart controls",flush=True)

if __name__=='__main__':
    assert __debug__
    minor_injectivity();fibre_controls();histories()
