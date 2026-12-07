"""Exact finite regression for common-kernel rigidity and same-rank separation."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def parity(x):return x.bit_count()&1

def basis(xs):
    B={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in B:x^=B[j]
            else:B[j]=x;break
    return B


def walsh(bits):
    a=[1-2*x for x in bits];h=1
    while h<len(a):
        for i in range(0,len(a),2*h):
            for j in range(i,i+h):a[j],a[j+h]=a[j]+a[j+h],a[j]-a[j+h]
        h*=2
    return a


def rank_real(rows):
    B={}
    for row in rows:
        R=list(map(Fraction,row))
        for j,b in sorted(B.items()):
            if R[j]:
                a=R[j];R=[x-a*y for x,y in zip(R,b)]
        j=next((i for i,x in enumerate(R) if x),None)
        if j is not None:B[j]=[x/R[j] for x in R]
    return len(B)


def truth(s,a,b,c):
    F=[]
    for x in range(1<<(2*s)):
        g=0
        for j in range(s):
            u=(x>>(2*j)&1)^parity(a[j]&g);v=(x>>(2*j+1)&1)^parity(b[j]&g)
            g|=(u&v)<<j
        F.append(parity(c&g))
    return F


def anf(bits):
    a=bits.copy();h=1
    while h<len(a):
        for i in range(0,len(a),2*h):
            for j in range(i,i+h):a[j+h]^=a[j]
        h*=2
    return a


def derivatives(bits):
    N=len(bits)
    return Counter(abs(sum(1-2*(v^bits[x^h]) for x,v in enumerate(bits))) for h in range(1,N))


def hist_test(s,a,b,c):
    N=1<<(2*s);D=[v for p in zip(a,b) for v in p];R=basis(D);k=len(R)
    F=truth(s,a,b,c);W=walsh(F);nz=sum(w!=0 for w in W)
    assert nz*nz*8**k<=N*N*5**k
    if k==2:assert 32*nz<=15*N
    if k>=2:assert 8*nz<5*N
    if k==1 and 8*nz>=5*N:
        v=next(iter(R.values()));assert v.bit_count()==1 and c|v==((1<<s)-1)
        assert 8*nz==5*N
        assert max(i.bit_count() for i,w in enumerate(anf(F)) if w)==3
        assert derivatives(F)==Counter({0:N-7,N//2:6})
        return 1
    return 0


def histories():
    rng=Random(202612071);cases=saturated=rank2=0
    for s in range(1,4):
        for masks in product(*(range(1<<j) for j in range(s) for _ in range(2))):
            a,b=masks[::2],masks[1::2]
            for c in range(1<<s):
                saturated+=hist_test(s,a,b,c);cases+=1;rank2+=len(basis(masks))==2
    for s in (4,5):
        for _ in range(150):
            a=[rng.randrange(1<<j) for j in range(s)];b=[rng.randrange(1<<j) for j in range(s)];c=rng.randrange(1<<s)
            saturated+=hist_test(s,a,b,c);cases+=1;rank2+=len(basis(a+b))==2
        # Force rank-one saturation including arbitrary single feedback source and multiple consumers.
        for p in range(s-1):
            for _ in range(8):
                a=[(rng.randrange(2)<<p) if j>p else 0 for j in range(s)]
                b=[(rng.randrange(2)<<p) if j>p else 0 for j in range(s)]
                a[-1]=1<<p;c=((1<<s)-1)^(rng.randrange(2)<<p)
                assert hist_test(s,a,b,c)==1;saturated+=1;cases+=1
    print('PASS common histories',cases,'rank-two cases',rank2,'rank-one saturation cases',saturated)


def H(z):
    u,v,p,q=(z>>i&1 for i in range(4));return ((u&v)^p)&q

def edge(i,j,d,g):return i|(g<<2)|(d<<3)|((i^j)<<4)


def base_tables():
    A=[edge(i,j,0,0) for i in range(3) for j in range(3)]+[edge(i,j,1,0) for i in range(2) for j in range(3)]+[edge(0,0,1,1)]
    B=[(x&3)|(x&12)|((x&3)<<4 if x&4 else 0) for x in range(16)]
    assert len(set(A))==len(set(B))==16 and len(basis(A))==len(basis(B))==6 and 0 in A and 0 in B
    T0=[sum(H(x^y)<<y for y in range(16)) for x in range(16)]
    T1=[sum(parity(a&b)<<j for j,b in enumerate(B)) for a in A]
    return T0,T1,A,B


def center(rows,N):return [r^rows[0]^(((1<<N)-1) if (r^rows[0])&1 else 0) for r in rows]
def cols(rows,N):return [sum((r>>j&1)<<i for i,r in enumerate(rows)) for j in range(N)]
def distances(rows,N):return Counter(abs(N-2*(u^v).bit_count()) for i,u in enumerate(rows) for v in rows[:i])


def canonical(z,s):
    return H(z&15)^parity(sum((((z>>(2*i))&3)==3)<<i for i in range(2,s)))


def normal_form(s,a,b,c,F):
    # Construct the affine coordinate change on the actual raw operands.
    v=next(iter(basis(a+b).values()));j=v.bit_length()-1
    pairs=[i for i in range(s) if i!=j];D=2*(s-1)
    L=sum(((b[i]==v)<<(2*h))|((a[i]==v)<<(2*h+1)) for h,i in enumerate(pairs))
    C=parity(c&v)^parity(sum((int(a[i]==v and b[i]==v))<<h for h,i in enumerate(pairs)))
    def polar(u,v):return parity(sum((((u>>(2*i)&1)*(v>>(2*i+1)&1))^((u>>(2*i+1)&1)*(v>>(2*i)&1)))<<i for i in range(s-1)))
    q=L;p=next(1<<i for i in range(D) if polar(1<<i,q));forms=[p,q]
    B=list(basis((1<<i)^ (p if polar(1<<i,q) else 0) ^ (q if polar(1<<i,p) else 0) for i in range(D)).values())
    while B:
        u=B.pop();w=next(v for v in B if polar(u,v));B.remove(w);forms.extend([u,w]);B=list(basis(x^(u if polar(x,w) else 0)^(w if polar(x,u) else 0) for x in B).values())
    assert len(forms)==D and len(basis(forms))==D
    rem=[];trans=[]
    for x,f in enumerate(F):
        z=sum(((x>>(2*i))&3)<<(2*h) for h,i in enumerate(pairs));y=((x>>(2*j))&3)|sum(parity(l&z)<<(2+h) for h,l in enumerate(forms));y^=C<<3
        trans.append(y);rem.append(f^canonical(y,s))
    assert len(set(trans))==len(F) and all(not v or i.bit_count()<=1 for i,v in enumerate(anf(rem)))
    return len(F)


def maps_and_families():
    rng=Random(202612072);T0,T1,A,B=base_tables();maps=points=checks=flips=0
    for s in range(2,7):
        for _ in range(24):
            p=rng.randrange(s-1);a=[(rng.randrange(2)<<p) if j>p else 0 for j in range(s)];b=[(rng.randrange(2)<<p) if j>p else 0 for j in range(s)];a[-1]=1<<p;c=((1<<s)-1)^(rng.randrange(2)<<p)
            points+=normal_form(s,a,b,c,truth(s,a,b,c));maps+=1
    for t in (T0,T1):
        assert len(basis(center(t,16)))==6 and rank_real([[1-2*(r>>j&1) for j in range(16)] for r in t])==10
        assert len(set(center(t,16)))==16 and len(set(center(cols(t,16),16)))==16
    assert distances(T0,16)==Counter({0:72,8:48}) and distances(T1,16)==Counter({0:90,8:30})
    # Exact depth-one construction for the six-factor target (three mixed gates).
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            z=0
            for k in (0,2,4):
                u,v=(a>>k)&1,(a>>(k+1))&1;w,h=(b>>k)&1,(b>>(k+1))&1
                z^=((u^h)&(v^w))^(u&v)^(w&h)
            assert z==(T1[i]>>j&1);checks+=1
    for r in range(4):
        K=1<<(2*r);N=16*K
        for b0,target in ((48,T0),(30,T1)):
            rows=[sum((((target[x&15]>>(y&15))&1)^parity((x>>4)&(y>>4)))<<y for y in range(N)) for x in range(N)]
            assert len(basis(center(rows,N)))==6+2*r
            assert len(set(center(rows,N)))==N and len(set(center(cols(rows,N),N)))==N
            assert distances(rows,N)==Counter({0:N*(N-1)//2-b0*K,N//2:b0*K})
            if r<=1:assert rank_real([[1-2*(u>>j&1) for j in range(N)] for u in rows])==10*K
            # Arbitrary local sign changes and row/column permutations preserve the incidence invariant.
            xx=list(range(N));yy=list(range(N));rng.shuffle(xx);rng.shuffle(yy);mask=rng.randrange(1<<N)
            R=[sum(((rows[i]>>j)&1)<<k for k,j in enumerate(yy))^mask^(((1<<N)-1) if rng.randrange(2) else 0) for i in xx]
            assert distances(R,N)==distances(rows,N);flips+=1
    print('PASS explicit affine normal forms',maps,'map point checks',points,'base depth-one upper checks',checks,'tensor families',8,'local equivalence checks',flips)

if __name__=='__main__':
    assert __debug__;histories();maps_and_families()
