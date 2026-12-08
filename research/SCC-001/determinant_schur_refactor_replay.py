"""Actual determinant gate rewrites and finite Schur chart checks."""
from itertools import combinations
from random import Random
from determinant_rank_one_cancellation_replay import (
    Circuit, gaussian, masked, rank, basis, lin, parity, det
)

def lowbits(x,n): return x&((1<<n)-1)

def compose(c,n,coords,pre=None):
    """Each old input is an affine form in new inputs and optional pre-gates."""
    z=pre if pre is not None else Circuit(n)
    mp=[1]+coords
    for u,v in c.gates: mp.append(z.AND(lin(u,mp),lin(v,mp)))
    z.out=lin(c.out,mp)
    return z

def triangular_chart(c,m,k):
    n=m-k; core=n*n; coords=[]; s=0
    for i in range(m):
        for j in range(m):
            if i>=k and j>=k: a=1<<(1+(i-k)*n+j-k)
            elif i<k and j>i: s+=1; a=1<<(core+s)
            else: a=int(i==j)
            coords.append(a)
    assert s==k*n+k*(k-1)//2
    return compose(c,core+s,coords),core,s

def s_rank(c,core,s):
    return rank(lowbits(z>>(core+1),s) for p in c.gates for z in p)

def eliminate(c,core,s):
    """Earliest spectator factor -> zero, substituting a free affine form
    in earlier gate outputs. Rebuild the actual triangular circuit."""
    initial=s_rank(c,core,s); e=nonlinear=0; losses=[]
    while True:
        r=s_rank(c,core,s)
        if not r: break
        sm=((1<<s)-1)<<(core+1)
        j,u=next((j,u) for j,p in enumerate(c.gates) for u in p if u&sm)
        q=(u&sm)&-(u&sm); bit=q.bit_length()-1
        # u=0 solves old input bit as u XOR q; all earlier gates
        # have zero spectator slopes, so this is a legal substitution.
        rhs=u^q
        assert all(not(z&sm) for p in c.gates[:j] for z in p)
        z=Circuit(c.n-1)
        mp=[1]+[0 if i==bit else 1<<(i-(i>bit)) for i in range(1,c.n+1)]
        for i,(a,b) in enumerate(c.gates):
            if i==j:
                nonlinear+=int(bool(rhs>>(c.n+1)))
                mp[bit]=lin(rhs,mp)
                assert lin(u,mp)==0
                mp.append(0)
            else: mp.append(z.AND(lin(a,mp),lin(b,mp)))
        z.out=lin(c.out,mp)
        c=z; s-=1; e+=1
        loss=r-s_rank(c,core,s)
        assert 1<=loss<=2
        losses.append(loss)
    assert (initial+1)//2<=e<=initial and sum(losses)==initial
    # Residual spectator variables have no raw operand occurrence;
    # specialize them to zero, preserving the target.
    c=compose(c,core,[1<<(i+1) if i<core else 0 for i in range(c.n)])
    return c,e,nonlinear

def raw_rank(c):
    return rank(lowbits(z>>1,c.n) for p in c.gates for z in p)

def simplify(c):
    # Free affine reductions and exact duplicate pair reuse.
    z=Circuit(c.n); mp=[1]+[1<<(i+1) for i in range(c.n)]; seen={}
    for a,b in c.gates:
        a,b=lin(a,mp),lin(b,mp)
        if not a or not b: v=0
        elif a==1: v=b
        elif b==1 or a==b: v=a
        elif a^b==1: v=0
        else:
            key=tuple(sorted((a,b)))
            if key not in seen: seen[key]=z.AND(a,b)
            v=seen[key]
        mp.append(v)
    z.out=lin(c.out,mp)
    # Remove syntactically unused gates by backwards reachability.
    live=z.out
    for i,(a,b) in reversed(list(enumerate(z.gates))):
        if live>>(z.n+1+i)&1: live|=a|b
    zz=Circuit(z.n); mm=[1]+[1<<(i+1) for i in range(z.n)]
    for i,(a,b) in enumerate(z.gates):
        mm.append(zz.AND(lin(a,mm),lin(b,mm)) if live>>(z.n+1+i)&1 else 0)
    zz.out=lin(z.out,mm)
    return zz

def circuit_checks():
    rng=Random(20261208); checks=0; records=[]
    for name,m,c in [('gaussian',m,gaussian(m)) for m in (2,3,4,6,8)]+[
            ('masked',m,masked(gaussian(m),m,rng)) for m in (8,10)]:
        assert raw_rank(c)==m*m
        for k in sorted({1,m//2,m-1}):
            if k<1: continue
            chart,core,s=triangular_chart(c,m,k)
            assert s_rank(chart,core,s)==s
            z,e,nl=eliminate(chart,core,s)
            assert len(z.gates)==len(c.gates)-e
            refined=simplify(z)
            fixed=simplify(compose(chart,core,[1<<(i+1) if i<core else 0 for i in range(chart.n)]))
            assert len(refined.gates)<=len(z.gates)
            xs=list(range(1<<core)) if core<=9 else [0]+[rng.getrandbits(core) for _ in range(100)]
            for x in xs:
                assert z.value(x)==refined.value(x)==fixed.value(x)==det(x,m-k)
                y=rng.getrandbits(s)
                assert chart.value(x|(y<<core))==det(x,m-k)
            checks+=4*len(xs)
            records.append((name,m,k,s,e,nl,len(c.gates),len(z.gates),len(refined.gates),len(fixed.gates)))
    assert any(r[5]>0 for r in records)
    assert any(r[6]-r[8]>r[3] for r in records)
    print("columns: circuit m k spectators selected_eliminations feedback_substitutions original residual simplified fixed_zero_simplified")
    for row in records: print("PASS actual refactor",*row)
    print("PASS determinant comparisons",checks)

def mul(C,B,k,n):
    # C n by k, B k by n, both packed row-major.
    mask=(1<<n)-1
    return sum(lin(lowbits(C>>(i*k),k),[lowbits(B>>(j*n),n) for j in range(k)])<<(i*n)
               for i in range(n))

def correction_trace(z,k,n):
    q=k*n
    B=lowbits(z,q); C=z>>q
    return parity(sum(((mul(C,B,k,n)>>(i*n+i))&1)<<i for i in range(n)))

def chart_checks():
    rng=Random(2026120804); checks=0; spaces=0
    for k,n in ((1,1),(1,2),(2,1),(2,2),(2,3),(3,3)):
        q=k*n
        # Exact scalar polar matrix on the paired rectangular blocks.
        pol=[sum((correction_trace((1<<i)^(1<<j),k,n)^
                  correction_trace(1<<i,k,n)^correction_trace(1<<j,k,n))<<j
                 for j in range(2*q)) for i in range(2*q)]
        assert rank(pol)==2*q
        for s in range(2*q+1):
            for _ in range(16):
                T=[]
                while len(T)<s:T=basis(T+[rng.getrandbits(2*q)])
                restricted=[sum(parity(lin(u,pol)&v)<<j for j,v in enumerate(T)) for u in T]
                r=rank(restricted)
                assert r%2==0 and r>=2*max(0,s-q)
                if r==0: assert s<=q
                spaces+=1
        # Check exact Schur identity, including an incorrect correction
        # whose failure is witnessed by an invertible residual.
        for _ in range(100):
            B=rng.getrandbits(q); C=rng.getrandbits(q); D=rng.getrandbits(n*n)
            R=mul(C,B,k,n)
            def block(E):
                return sum(((1<<i)|(lowbits(B>>(i*n),n)<<k))<<(i*(k+n)) for i in range(k)) | sum(
                    (lowbits(C>>(i*k),k)|(lowbits(E>>(i*n),n)<<k))<<((i+k)*(k+n)) for i in range(n))
            assert det(block(D^R),k+n)==det(D,n)
            checks+=1
        if n<=2:
            for H in range(1,1<<(n*n)):
                assert any(det(D,n)!=det(D^H,n) for D in range(1<<(n*n)))
    print("PASS Schur comparisons",checks,"restricted correction polar spaces",spaces)

def chart_leaf(pre,coords,k,n,s):
    # Residual unit-upper-triangular chart, all spectator variables free.
    d=n*(n-1)//2; ell=d+s; idx=0; mp=[1]
    for i in range(n):
        for j in range(n):
            if j>i: idx+=1; a=1<<idx
            else: a=int(i==j)
            mp.append(a)
    assert idx==d
    mp.extend(1<<(d+i+1) for i in range(s))
    for a,b in pre.gates:
        u,v=lin(a,mp),lin(b,mp)
        if not u or not v: g=0
        elif u==1: g=v
        elif v==1 or u==v: g=u
        elif u^v==1: g=0
        else:
            q=(u&~1)&-(u&~1); bit=q.bit_length()-1; rhs=u^q
            assert bit>=1
            remap=[1]+[0 if j==bit else 1<<(j-(j>bit)) for j in range(1,ell+1)]
            remap[bit]=lin(rhs,remap)
            mp=[lin(z,remap) for z in mp]; ell-=1; g=0
        mp.append(g)
    outputs=[lin(a,mp) for a in coords]
    assert rank([a>>1 for a in outputs])==ell
    assert ell>=d+s-len(pre.gates) and ell<=(k+n)*(k+n-1)//2
    for x in range(1<<ell) if ell<=10 else (0,1,(1<<ell)-1):
        A=sum(parity(a&(1|(x<<1)))<<i for i,a in enumerate(outputs))
        assert det(A,k+n)==1
    return ell

def charged_controls():
    rng=Random(2026120805); checked=0
    for k,n in ((1,1),(2,1),(1,2),(2,2),(1,3)):
        m=k+n; q=k*n; core=n*n; s=2*q
        c=gaussian(m); pre=Circuit(core+s)
        B=[[1<<(core+1+i*n+j) for j in range(n)] for i in range(k)]
        C=[[1<<(core+q+1+i*k+j) for j in range(k)] for i in range(n)]
        R=[[lin((1<<k)-1,[pre.AND(C[i][l],B[l][j]) for l in range(k)]) for j in range(n)] for i in range(n)]
        p=len(pre.gates)
        coords=[]
        for i in range(m):
            for j in range(m):
                if i<k and j<k: a=int(i==j)
                elif i<k: a=B[i][j-k]
                elif j<k: a=C[i-k][j]
                else: a=(1<<(1+(i-k)*n+j-k))^R[i-k][j-k]
                coords.append(a)
        leaf=chart_leaf(pre,coords,k,n,s)
        assert s-p<=k*n+k*(k-1)//2
        chart=compose(c,core+s,coords,pre)
        assert s_rank(chart,core,s)==s
        z,e,nl=eliminate(chart,core,s)
        assert len(z.gates)==len(c.gates)+p-e and p>=s-q and e-p<=q
        for x in range(1<<core) if core<=4 else [rng.getrandbits(core) for _ in range(100)]:
            assert z.value(x)==det(x,n)
            assert chart.value(x|(rng.getrandbits(s)<<core))==det(x,n)
            checked+=2
        print("PASS charged chart",k,n,"spectators",s,"correction gates",p,"selected eliminations",e,"affine nonsingular image dim",leaf)
    print("PASS charged chart evaluations",checked)

def varying_pivot():
    # P = I + strictly upper triangular, all of its entries and the B,C
    # blocks vary independently. Invert via triangular forward expansion.
    rng=Random(2026120806); count=0
    for k,n in ((1,1),(2,1),(2,2),(3,1),(3,2)):
        q=k*n; d=k*(k-1)//2
        for _ in range(100):
            P=[1<<i for i in range(k)]
            for i,j in combinations(range(k),2): P[i]|=rng.randrange(2)<<j
            B=rng.getrandbits(q); C=rng.getrandbits(q); D=rng.getrandbits(n*n)
            Brow=[lowbits(B>>(i*n),n) for i in range(k)]
            Y=Brow[:]
            for i in reversed(range(k)):
                Y[i]^=lin(P[i]&~(1<<i),Y)
            assert all(lin(P[i],Y)==Brow[i] for i in range(k))
            R=mul(C,sum(row<<(i*n) for i,row in enumerate(Y)),k,n)
            A=sum((P[i]|(Brow[i]<<k))<<(i*(k+n)) for i in range(k)) | sum(
                (lowbits(C>>(i*k),k)|(lowbits((D^R)>>(i*n),n)<<k))<<((i+k)*(k+n)) for i in range(n))
            assert det(A,k+n)==det(D,n)
            # The upper triangular P with C=0 and R=0 attains the affine
            # capacity d+q, and these d+q coordinates are independent.
            A0=sum((P[i]|(Brow[i]<<k))<<(i*(k+n)) for i in range(k)) | sum(
                (lowbits(D>>(i*n),n)<<k)<<((i+k)*(k+n)) for i in range(n))
            assert det(A0,k+n)==det(D,n)
            count+=2
    print("PASS varying pivot determinant identities",count)

if __name__=="__main__":
    assert __debug__
    chart_checks()
    circuit_checks()
    charged_controls()
    varying_pivot()
