"""Exact regression for joint real/binary rank constraints on mixed histories."""
from fractions import Fraction as Q
from random import Random
from math import comb


def parity(x):return x.bit_count()&1

def xor(xs):
    r=0
    for x in xs:r^=x
    return r


def basis(xs):
    B={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j not in B:B[j]=x;break
            x^=B[j]
    return B


def rank_real(rows):
    # Small exact rational elimination, no numerical rank tolerance.
    B={}
    for row in rows:
        R=list(map(Q,row))
        for j,b in sorted(B.items()):
            if R[j]:
                a=R[j];R=[x-a*y for x,y in zip(R,b)]
        j=next((i for i,x in enumerate(R) if x),None)
        if j is not None:B[j]=[x/R[j] for x in R]
    return len(B)


def mat_rows(z,N,M):return [(z>>(i*M))&((1<<M)-1) for i in range(N)]
def center(rows,M):
    unit=(1<<M)-1
    return [r^rows[0]^(unit if (r^rows[0])&1 else 0) for r in rows]

def sign_rank(rows,M):return rank_real([[1-2*(r>>i&1) for i in range(M)] for r in rows])
def ball(n,p):return sum(comb(n,j) for j in range(min(n,p)+1))

def lift(t,a,b,c,z):
    k=0;sgn=1
    for i in reversed(range(t)):
        u,v=(z>>(2*i))&1,(z>>(2*i+1))&1
        if not c>>i&1:
            if u or v:return 0
            continue
        c^=(1<<i)^(a[i] if u else 0)^(b[i] if v else 0)
        sgn*=(-1)**(u&v);k+=1
    return sgn*(1<<(t-k))


def check_history(n,m,t,rng):
    N,M=1<<n,1<<m;unit=(1<<(N*M))-1
    X=[sum(((x>>i)&1)<<(x*M+y) for x in range(N) for y in range(M)) for i in range(n)]
    Y=[sum(((y>>i)&1)<<(x*M+y) for x in range(N) for y in range(M)) for i in range(m)]
    V=[unit]+X+Y;G=[];kind=[];mixed=[];a=[];b=[];L=[];purelate=0
    def classify(g):
        rows=mat_rows(g,N,M)
        if all(r in (0,(1<<M)-1) for r in rows):return 'x'
        if len(set(rows))==1:return 'y'
        return 'm'
    def terms(mask):
        local=xor(v for i,v in enumerate(V) if mask>>i&1)
        hist=mask>>len(V);px=local;py=0;fb=0
        # Raw y terms may be moved to their local side.
        raw_y=xor(v for i,v in enumerate(Y,1+n) if mask>>i&1)
        px^=raw_y;py^=raw_y
        for j,g in enumerate(G):
            if not hist>>j&1:continue
            if kind[j]=='x':px^=g
            elif kind[j]=='y':py^=g
            else:fb^=1<<mixed.index(j)
        assert classify(px)=='x' and classify(py) in ('x','y')
        assert px^py^xor(G[j] for i,j in enumerate(mixed) if fb>>i&1)==xor(v for i,v in enumerate(V+G) if mask>>i&1)
        return px,py,fb
    for j in range(t):
        u,v=[rng.randrange(1<<len(V+G)) for _ in range(2)]
        U=xor(z for i,z in enumerate(V+G) if u>>i&1);W=xor(z for i,z in enumerate(V+G) if v>>i&1);g=U&W
        ty=classify(g)
        if ty=='m':
            p,q,r=terms(u);P,Q0,R=terms(v);a.append(r);b.append(R);L.extend([p^q,P^Q0]);mixed.append(j)
        elif mixed:purelate+=1
        kind.append(ty);G.append(g)
    c0=rng.randrange(1<<len(V+G));px,py,c=terms(c0);F=xor(v for i,v in enumerate(V+G) if c0>>i&1)
    s=len(mixed);k=len(basis(a+b));A=[lift(s,a,b,c,z) for z in range(1<<(2*s))];nz=[(i,v) for i,v in enumerate(A) if v]
    assert Q(len(nz)**2)<=2**(4*s)*Q(5,8)**k
    # Reconstruct using one common signed-frequency expansion; each local operand term is separated.
    for j in range(N*M):
        z=sum(((v>>j)&1)<<i for i,v in enumerate(L));W0=sum(v*(-1)**((i&z).bit_count()&1) for i,v in nz)
        assert W0==(-1)**(((F^px^py)>>j)&1)*(1<<s)
    rows=mat_rows(F,N,M);S=sign_rank(rows,M);R=len(basis(center(rows,M)));p=(k+2)//2
    assert S<=len(nz) and R<=2*(ball(2*s,p)-1)
    # Direct target-specific rectangle restrictions must obey the same history bound.
    ii=rng.sample(range(N),rng.randint(1,N));jj=rng.sample(range(M),rng.randint(1,M));rs=[sum((rows[i]>>j&1)<<l for l,j in enumerate(jj)) for i in ii]
    assert sign_rank(rs,len(jj))<=len(nz) and len(basis(center(rs,len(jj))))<=2*(ball(2*s,p)-1)
    return s,k,purelate,len(nz),S,R,N*M


def histories():
    rng=Random(202612067);stats=[0]*7;count=strict=nonzero=0
    for n in range(1,5):
      for m in range(1,5):
       for _ in range(24):
        s,k,late,nz,S,R,N=check_history(n,m,rng.randrange(1,7),rng)
        for i,v in enumerate((s,k,late,nz,S,R,N)):stats[i]+=v
        count+=1;strict+=k>0 and nz<2**(2*s);nonzero+=R>0
    print('PASS actual histories',count,'mixed gates',stats[0],'mixed feedback rank sum',stats[1],'late pure gates',stats[2],'lifted terms',stats[3],'point reconstructions',stats[6],'strict sign capacity',strict,'nonzero centered rank',nonzero)


def family():
    rng=Random(202612068);pairs=points=rankchecks=0
    for k in range(1,6):
        N=1<<k;M=N*N;rows=[]
        for x in range(M):
            a,b=x%N,x//N
            row=sum((int(a==d)^((a&c).bit_count()&1)^((b&d).bit_count()&1))<<(c+N*d) for d in range(N) for c in range(N));rows.append(row)
        for i,j in ([(i,j) for i in range(M) for j in range(i)] if k<=3 else [tuple(rng.sample(range(M),2)) for _ in range(500)]):
            assert (rows[i]^rows[j]).bit_count()==M//2;pairs+=1
        R=len(basis(center([sum((rows[a]>>(N*d)&1)<<d for d in range(N)) for a in range(N)],N)))
        assert R==N-2;rankchecks+=1
        # k products implement two cross terms each, after subtracting free local terms.
        for x,y in ([(x,y) for x in range(M) for y in range(M)] if k<=3 else [tuple(rng.randrange(M) for _ in range(2)) for _ in range(1000)]):
            a,b=x%N,x//N;c,d=y%N,y//N
            dot=0;eq=1
            for i in range(k):
                A,B,C,D=[z>>i&1 for z in (a,b,c,d)];dot^=((A^D)&(B^C))^(A&B)^(D&C);eq&=1^A^D
            assert dot^eq==(rows[x]>>y&1);points+=1
    print('PASS explicit orthogonal family row pairs',pairs,'centered equality ranks',rankchecks,'direct mixed construction point checks',points)


def exclusions():
    assert Q(8,5)**3>4 and Q(9,8)**11<4
    count=robust=0
    for k in range(100,1001):
        s=17*k//16;K=6*(s-k);p=(K+2)//2
        # Using the weaker kappa<=K suffices, checked with exact integer generating-function bound.
        assert 2*(ball(2*s,p)-1)<2**k-2
        assert 2*8**p*Q(9,8)**(2*s)<2**(k-1)
        count+=1
        if k>=200:
            # At E<=2^(-k-2), real rank > half, so kappa<6(s-k)+3.
            # At least one fixed b,c slice incurs <=2^(k-2) bit errors.
            p2=(K+2+2)//2
            assert 2*(ball(2*s,p2)-1)<2**k-2-2**(k-2)
            robust+=1
    print('PASS exact rational explicit budget exclusions',count,'small-error exclusions',robust)

def error_transport():
    rng=Random(202612069);real_checks=binary_checks=0
    for k in range(1,4):
        N=1<<k;M=N*N
        rows=[sum((int((x%N)==(y//N))^parity((x%N)&(y%N))^parity((x//N)&(y//N)))<<y for y in range(M)) for x in range(M)]
        for mistakes in (0,1,2,M//2,M,2*M):
            G=rows.copy()
            for pos in rng.sample(range(M*M),mistakes):
                i,j=divmod(pos,M);G[i]^=1<<j
            assert sign_rank(G,M)>=M-Q(4*mistakes,M);real_checks+=1
            for b in range(N):
                for c in range(N):
                    f=[sum(((rows[a+N*b]>>(c+N*d))&1)<<d for d in range(N)) for a in range(N)]
                    g=[sum(((G[a+N*b]>>(c+N*d))&1)<<d for d in range(N)) for a in range(N)]
                    e=sum((u^v).bit_count() for u,v in zip(f,g));R=len(basis(center(g,N)))
                    assert R>=N-2-e;binary_checks+=1
    print('PASS exact perturbed sign-rank transports',real_checks,'slice binary rank transports',binary_checks)

if __name__=='__main__':
    assert __debug__;histories();family();exclusions();error_transport()
