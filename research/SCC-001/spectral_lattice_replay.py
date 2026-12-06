"""Exact integer replay of spectral lattice transport and robust gate bounds."""
from fractions import Fraction as Q
from random import Random


def parity(x):return x.bit_count()&1

def walsh(bits):
    a=[1-2*x for x in bits];h=1
    while h<len(a):
        for i in range(0,len(a),2*h):
            for j in range(i,i+h):a[j],a[j+h]=a[j]+a[j+h],a[j]-a[j+h]
        h*=2
    return a


def basis(xs):
    B={}
    for v in xs:
        while v:
            j=v.bit_length()-1
            if j not in B:B[j]=v;break
            v^=B[j]
    return B


def lift(t,alpha,beta,c,b):
    k=0;sign=1
    for j in reversed(range(t)):
        u,v=b>>(2*j)&1,b>>(2*j+1)&1
        if not c>>(j+1)&1:
            if u or v:return 0
            continue
        c^=(1<<(j+1))^(alpha[j] if u else 0)^(beta[j] if v else 0)
        sign*=(-1)**(u&v);k+=1
    return sign*(-1)**(c&1)*(1<<(t-k))


def evaluate(t,alpha,beta,c,b):
    g=1
    for j in range(t):
        u=(b>>(2*j)&1)^parity(alpha[j]&g)
        v=(b>>(2*j+1)&1)^parity(beta[j]&g)
        g|=(u&v)<<(j+1)
    return parity(c&g)


def cap(D,t,s,reverse=False):
    R=basis(D);B=[];p=[0]*t;k=len(R)
    for i in (range(2*t-1,-1,-1) if reverse else range(2*t)):
        if len(basis(B+[D[i]]))>len(B):B.append(D[i]);p[i//2]+=1
    C=[Q(1)]+[Q(0)]*s
    for j in R:
        for i in range(s,0,-1):C[i]+=C[i-1]*Q(1,2**(2-p[j]))
    assert len(B)==k
    return 2**(2*t-k)*sum(C),k


def dist(z,L):
    a=z%L
    return min(a,L-a)


def histories():
    rng=Random(202612061);ncase=checks=energy=odd=nonvacuous=strict=deficient=0
    for t in range(1,7):
      for _ in range(24):
        alpha=[rng.randrange(1<<(j+1)) for j in range(t)];beta=[rng.randrange(1<<(j+1)) for j in range(t)];c=rng.randrange(1<<(t+1))
        D=[a>>1 for j in range(t) for a in (alpha[j],beta[j])]
        A=[lift(t,alpha,beta,c,b) for b in range(1<<(2*t))]
        for n in sorted({2,min(8,t+2),min(8,2*t+1)}):
            N=1<<n;cols=[rng.randrange(1<<(2*t)) for _ in range(n)];ell=rng.randrange(N)
            deficient+=len(basis(cols))<n
            proj=[sum(parity(b&v)<<j for j,v in enumerate(cols))^ell for b in range(len(A))]
            F=[evaluate(t,alpha,beta,c,reduce_xor(cols,x))^parity(ell&x) for x in range(N)]
            W=walsh(F);Z=[0]*N
            for a,j in zip(A,proj):Z[j]+=a
            assert all(z*N==w*(1<<t) for z,w in zip(Z,W))
            # Perturb the actual function, and also check an unrelated target.
            fs=[F.copy(),[rng.randrange(2) for _ in range(N)]]
            for x in rng.sample(range(N),max(1,N//16)):fs[0][x]^=1
            for f in fs:
                T=walsh(f);E=Q(sum(a!=b for a,b in zip(f,F)),N)
                assert sum((a-b)**2 for a,b in zip(T,W))==4*E*N*N
                for gamma in range(min(t,n)+1):
                    s=t-gamma;mod=1<<(s+1);step=1<<(n-gamma);L=2*step
                    P={j for a,j in zip(A,proj) if a and abs(a)<=1<<s}
                    R={j for j,z in enumerate(Z) if z%mod};B={j for j,z in enumerate(Z) if z>>s&1}
                    assert B<=R<=P
                    for rev in (False,True):
                        C,k=cap(D,t,s,rev);assert len(P)<=C
                        assert Q(len(P),N)**2<=Q(2)**(4*t+2*s-2*n)*Q(27,64)**k;checks+=1
                    # Lattice-energy identity works even if f is not globally on the target lattice.
                    for j in range(N):
                        if j not in R:assert W[j]%L==0
                    assert sum(dist(T[j],L)**2 for j in range(N) if j not in R)<=4*E*N*N;energy+=1
                    O={j for j,z in enumerate(T) if z%L==step}
                    assert Q(len(R),N)>=Q(len(O),N)-4*E*Q(2)**(2*gamma-n);odd+=1
                    nonvacuous+=Q(len(O),N)>4*E*Q(2)**(2*gamma-n);strict+=len(R)>len(B)
            ncase+=1
    assert nonvacuous and strict and deficient
    print('PASS projected histories',ncase,'rank-deficient projections',deficient,'ordered support comparisons',checks,'lattice energy tests',energy,'odd density transfers',odd,'positive margins',nonvacuous,'strict residue versus bit fixtures',strict)


def reduce_xor(cols,x):
    z=0
    for i,c in enumerate(cols):
        if x>>i&1:z^=c
    return z


def bent_fixtures():
    cases=0
    for m in range(2,7):
        N=1<<(2*m);f=[parity((x&((1<<m)-1))&(x>>m)) for x in range(N)];F=f.copy();F[0]^=1
        # Actual circuit: m dot products and 2m-1 ANDs for the zero indicator.
        t=3*m-1;s=t-m;T=walsh(f);W=walsh(F)
        assert all(abs(z)==1<<m for z in T)
        Z=[w*(1<<t)//N for w in W];assert all(z*N==w*(1<<t) for z,w in zip(Z,W))
        assert all(not (z>>s&1) for z in Z) and all(z%(1<<(s+1)) for z in Z)
        assert Q(1,N)==Q(sum(a!=b for a,b in zip(F,f)),N)
        cases+=1
    print('PASS bent one-point perturbations',cases,'bit density zero, residue density one')


def robust():
    assert Q(32,11)**2>8 and 64**4>27**5
    # E<=1/8 forces k>3b/16-1, hence k_min=floor(3b/16).
    count=0
    for b in range(27,1501):
        s=3*b//80-1;k=3*b//16
        assert s>=0 and k>Q(3*b,16)-1
        assert 4*2**(6*s)*Q(27,64)**k<1;count+=1
    print('PASS constant-error rational budget exclusions',count)

def gauge_pair_checks():
    rng=Random(202612062);pairs=0;cases=0;derivatives=0
    for m in (2,3,4,6):
        N=1<<(2*m);mask=(1<<m)-1
        base=[parity((x&mask)&(x>>m)) for x in range(N)]
        f=[v^parity(sum(int((x>>(m+i)&7)==7)<<i for i in range(0,m-2,3))) for x,v in enumerate(base)]
        T=walsh(f);W=walsh(base);A=1<<m
        assert all(abs(v)==A for v in T+W)
        gauge=[1 if v>0 else -1 for v in W];S=[a*b for a,b in zip(T,gauge)];U=[a*b for a,b in zip(W,gauge)]
        assert all(v==A for v in U);E=Q(sum(a!=b for a,b in zip(f,base)),N)
        for h in range(N) if m<=3 else [rng.randrange(N) for _ in range(96)]:
            if not h:continue
            crossing=0;loss=0
            for i in range(N):
                j=i^h
                if i>j:continue
                assert (U[i]-U[j])%(4*A)==0
                if S[i]!=S[j]:
                    assert (U[i]-S[i])**2+(U[j]-S[j])**2>=2*A*A;crossing+=2
                loss+=(U[i]-S[i])**2+(U[j]-S[j])**2;pairs+=1
            assert loss==4*E*N*N and Q(crossing,N)<=4*E
            active=any(h>>i&7 for i in range(0,m-2,3))
            if active:assert Q(crossing,N)>=Q(1,4);derivatives+=1
            cases+=1
    # Sharp pairwise inequality on synthetic integer lattice pairs, independent of circuits.
    sharp=0
    for a in (1,2,4,8,16):
        for u in range(-6*a,6*a+1):
            for k in range(-2,3):
                v=u+4*a*k;L=(u-a)**2+(v+a)**2
                assert L>=2*a*a;sharp+=L==2*a*a
    assert sharp and derivatives
    print('PASS gauge-period pair checks',pairs,'direction tests',cases,'nonaffine derivative witnesses',derivatives,'sharp lattice pair instances',sharp)

if __name__=='__main__':
    assert __debug__;histories();bent_fixtures();robust();gauge_pair_checks()
