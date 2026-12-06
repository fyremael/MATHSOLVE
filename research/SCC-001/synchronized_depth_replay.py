"""Exact binary regression for synchronized mixed-depth profile capacity."""
from collections import Counter
from itertools import product
from math import comb
from random import Random
from selector_acquisition_replay import rank, coords_basis, bxor, lin

def tables(n,m):
    N,M=1<<n,1<<m
    unit=(1<<(N*M))-1
    xs=[sum(((1<<M)-1)<<(x*M) for x in range(N) if x>>i&1)
        for i in range(n)]
    ys=[sum(1<<(x*M+y) for x in range(N) for y in range(M) if y>>i&1)
        for i in range(m)]
    return N,M,unit,xs,ys

def rows(v,N,M):
    return [(v>>(x*M))&((1<<M)-1) for x in range(N)]

def center(rs,M,x0=0,y0=0):
    unit=(1<<M)-1
    return [(r^rs[x0]) ^ (unit if (r^rs[x0])>>y0&1 else 0) for r in rs]

def kind(v,N,M):
    rs=rows(v,N,M)
    if all(r in (0,(1<<M)-1) for r in rs):return 'x'
    if len(set(rs))==1:return 'y'
    return 'm'

def mul(P,Q):
    R=set()
    for p in P:
        for q in Q:
            r=p|q
            if r in R:R.remove(r)
            else:R.add(r)
    return R

def xorpolys(ps):
    R=set()
    for p in ps:R^=p
    return R

def B(D,k):
    return sum(comb(D,i) for i in range(min(D,k)+1))

def profile_count(profile,q):
    a=[1]+[0]*q
    for d,s in profile.items():
        w=1<<(d-1)
        for _ in range(2*s):
            for i in range(q,w-1,-1):
                a[i]+=a[i-w]
    return sum(a)

def evaluate(P,values,unit):
    def term(p):
        v=unit
        while p:
            b=p&-p
            v &= values[b.bit_length()-1]
            p ^= b
        return v
    return bxor(term(p) for p in P)

def histories():
    rng=Random(202612067)
    cases=gates=mixed=late_pure=cuts=identities=strict=0
    for n,m in product(range(1,5),repeat=2):
      N,M,unit,xs,ys=tables(n,m)
      for trial in range(12):
        vs=[unit]+xs+ys
        types=['x']*(n+1)+['y']*m
        polys={};depth={};profile=Counter()
        sig=[];weights=[];sides=[]
        def local(mask,side):
            return bxor(v for i,v in enumerate(vs)
                        if mask>>i&1 and types[i]==side)
        def earlier(mask):
            return [i for i in polys if mask>>i&1]
        def weight(p,side=None):
            return sum(w for i,w in enumerate(weights)
                       if p>>i&1 and (side is None or sides[i]==side))
        def formal(mask,d):
            P=xorpolys(polys[i] for i in earlier(mask))
            for side in ('x','y'):
                i=len(sig)
                sig.append(local(mask,side))
                weights.append(1<<(d-1));sides.append(side)
                P^={1<<i}
            return P
        for j in range(5):
            # Include nonadaptive, sequential and arbitrary reuse histories.
            if trial%4==0:
                a,b=[rng.getrandbits(n+m+1) for _ in range(2)]
            elif trial%4==1 and j:
                a=(1<<(len(vs)-1))^rng.getrandbits(n+m+1)
                b=rng.getrandbits(n+m+1)
            elif trial%4==2 and j==4:
                a,b=[rng.getrandbits(n+1) for _ in range(2)]
            else:
                a,b=[rng.getrandbits(len(vs)) for _ in range(2)]
            g=lin(a,vs)&lin(b,vs)
            t=kind(g,N,M);idx=len(vs)
            if t=='m':
                d=1+max((depth[i] for i in earlier(a|b)),default=0)
                P=mul(formal(a,d),formal(b,d))
                assert all(weight(p)<=1<<d for p in P)
                assert evaluate(P,sig,unit)==g
                polys[idx]=P;depth[idx]=d;profile[d]+=1
                mixed+=1
            elif polys:
                late_pure+=1
            vs.append(g);types.append(t);gates+=1
            mask=rng.getrandbits(len(vs))
            F=lin(mask,vs); rs=rows(F,N,M)
            R=rank(center(rs,M))
            assert rank(center(rs,M,N-1,M-1))==R
            if not polys:
                assert R==0
                continue
            P=xorpolys(polys[i] for i in earlier(mask))
            assert evaluate(P,sig,unit)^local(mask,'x')^local(mask,'y')==F
            h=max(depth.values());k=1<<(h-1);s=sum(profile.values())
            assert all(weight(p)<=1<<h for p in P)
            # Group actual terms at every admissible degree cut.
            # Avoid redundant huge q loops on exceptional deep cases.
            for q in sorted({0,k-1,k,(1<<h)-1}):
                grouped={}
                xmask=sum(1<<i for i,side in enumerate(sides) if side=='x')
                for p in P:
                    a=p&xmask;b=p^a
                    if not a or not b:continue
                    if weight(a)<=q:
                        key=('x',a);other=b
                    else:
                        assert weight(b)<=(1<<h)-q-1
                        key=('y',b);other=a
                    grouped.setdefault(key,set()).symmetric_difference_update({other})
                total=0
                for (_,p),Q in grouped.items():
                    total ^= evaluate({p},sig,unit)&evaluate(Q,sig,unit)
                assert center(rows(total,N,M),M)==center(rs,M)
                cap=profile_count(profile,q)+profile_count(profile,(1<<h)-q-1)-2
                assert R<=len(grouped)<=cap
                cuts+=1
            cap=profile_count(profile,k)+profile_count(profile,k-1)-2
            assert cap<=B(2*s,k)+B(2*s,k-1)-2
            strict+=cap<B(2*s,k)+B(2*s,k-1)-2
            identities+=1
        cases+=1
    assert late_pure and strict
    print(f'PASS actual histories={cases} gates={gates} mixed={mixed} pure_after_mixed={late_pure} formal_outputs={identities} joint_cuts={cuts} strict_profile={strict}')

def depth_one(rs,M):
    """Exact common depth-one compiler; local terms uncharged."""
    C=center(rs,M)
    bs,co=coords_basis(C)
    cs=[co(r) for r in C]
    assert all(c is not None for c in cs)
    N=len(rs);r=len(bs)
    A=[sum(((c>>j)&1)<<x for x,c in enumerate(cs)) for j in range(r)]
    unit=(1<<M)-1
    out=[0]*N;gates=0
    for i in range(0,r,2):
        for x in range(N):
            a=(A[i]>>x)&1
            if i+1<r:
                b=(A[i+1]>>x)&1
                # Actual product of two sums of local functions.
                g=((unit if a else 0)^bs[i+1])&((unit if b else 0)^bs[i])
                out[x]^=g^(unit if a&b else 0)^(bs[i]&bs[i+1])
            else:
                out[x]^=bs[i] if a else 0
        gates+=1
    assert out==C
    assert gates==(r+1)//2
    restored=[v^rs[0]^(unit if (rs[x]^rs[0])&1 else 0)
              for x,v in enumerate(out)]
    assert restored==rs
    return restored,gates

def depth_one_tests():
    rng=Random(202612068)
    count=0
    for N,M in [(2,2),(4,4),(4,8),(8,4),(8,8),(16,16)]:
        samples=range(1<<(N*M)) if N*M<=16 else (rng.getrandbits(N*M) for _ in range(128))
        for v in samples:
            rs=rows(v,N,M)
            _,s=depth_one(rs,M)
            r=rank(center(rs,M))
            assert r<=2*s and (not s or r>2*(s-1))
            count+=1
    print(f'PASS exact depth-one factorization={count}')

def block_equality(n,h):
    N=1<<n;k=1<<(h-1)
    bs=[n//k+(i<n%k) for i in range(k)]
    sizes=[];flags=[];profile=Counter();offset=0
    for b in bs:
        K=1<<b
        local,s=depth_one([1<<x for x in range(K)],K)
        assert s==(1<<(b-1))-1
        sizes.append(s);profile[1]+=s
        flags.append(([sum(((local[(x>>offset)&(K-1)]>>((y>>offset)&(K-1)))&1)<<y
                           for y in range(N)) for x in range(N)],int(bool(s))))
        offset+=b
    while len(flags)>1:
        new=[]
        for i in range(0,len(flags),2):
            (A,d),(B_,e)=flags[i:i+2]
            f=[a&b for a,b in zip(A,B_)]
            q=1+max(d,e)
            profile[q]+=1
            new.append((f,q))
        flags=new
    F,d=flags[0]
    assert F==[1<<x for x in range(N)] and d<=h
    s=sum(profile.values())
    assert s==sum(sizes)+k-1==sum(1<<(b-1) for b in bs)-1
    assert profile_count(profile,k)+profile_count(profile,k-1)>=N
    return s

def arithmetic():
    eq=0;large=0
    for n in range(2,9):
        for h in range(1,n.bit_length()+1):
            k=1<<(h-1)
            if k>n:continue
            s=block_equality(n,h)
            assert B(2*s,k)+B(2*s,k-1)>=1<<n
            eq+=1
    for n in (16,32,64,128,256,512,1024):
        for h in range(1,n.bit_length()+1):
            k=1<<(h-1)
            if k>n:continue
            b=n//k
            rem=n%k
            upper=(k-rem)*(1<<(b-1))+rem*(1<<b)-1
            # Avoid huge binomial arithmetic beyond the needed count:
            # test the exact inequality at the constructive size.
            assert B(2*upper,k)+B(2*upper,k-1)>=1<<n
            # Exact integer threshold (no floating point estimates).
            lo,hi=0,upper
            while hi-lo>1:
                mid=(lo+hi)//2
                if B(2*mid,k)+B(2*mid,k-1)>=1<<n:hi=mid
                else:lo=mid
            assert B(2*hi,k)+B(2*hi,k-1)>=1<<n
            assert B(2*(hi-1),k)+B(2*(hi-1),k-1)<1<<n
            assert upper<=11*hi
            if h==1:assert hi==upper==(1<<(n-1))-1
            large+=1
    print(f'PASS balanced equality constructions={eq} exact arithmetic thresholds={large}')

if __name__=='__main__':
    assert __debug__
    histories();depth_one_tests();arithmetic()
