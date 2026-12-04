"""Exact sparse Boolean and finite minimum-support regression."""
from random import Random
from fractions import Fraction
from itertools import combinations


def deg(P):return max((m.bit_count() for m in P),default=-1)
def mul(P,Q,ext=False):
    R=set()
    for p in P:
        for q in Q:
            if not ext or not p&q:R.symmetric_difference_update([p|q])
    return R


def layer(P,j):return {p for p in P if p.bit_count()==j}
def vols(b,d):return tuple(((1<<d)-1)<<(i*d) for i in range(b))
def randpoly(rng,n,m,k):
    P=set()
    for _ in range(k):P.symmetric_difference_update([sum(1<<i for i in rng.sample(range(n),rng.randrange(m+1)))])
    return P


def divide(q,P,V):
    assert mul(q,P)==P
    d=deg(q);r=set();R=P.copy();count=0
    while R:
        j=deg(R);assert d<=j<len(V)
        T=set()
        for m in layer(R,j):
            z=next((v for v in V if (m&v) in (0,v)),None)
            if z is not None and m&z==z:T.symmetric_difference_update([m^z])
        assert T and deg(T)==j-d and mul(set(V),T,True)==layer(R,j)
        r^=T;R^=mul(q,T);assert deg(R)<j;count+=1
    assert mul(q,r)==P and deg(r)<=deg(P)-d
    return r,count


def anf(f,n):
    a=[(f>>i)&1 for i in range(1<<n)]
    for j in range(n):
        for i in range(1<<n):
            if i>>j&1:a[i]^=a[i^(1<<j)]
    return {i for i,b in enumerate(a) if b}


def shift(P,k):return {m<<k for m in P}


def support_descent():
    rng=Random(202612041);masks=checks=positive=reductions=nonminimal=0
    for d in range(4,13):
        V=vols(2*d,d);n=2*d*d;H=set(V);f=H^randpoly(rng,n,d-1,4);q=f^{0}
        for _ in range(14):
            # Enumerate every nonzero subfunction of a small spectator mask.
            pts=rng.sample(range(16),rng.randrange(1,8));r0=sum(1<<i for i in pts)
            sub=[]
            for k in range(1,1<<len(pts)):
                P=anf(sum(1<<pts[i] for i in range(len(pts)) if k>>i&1),4);sub.append(P)
            w=shift(min(sub,key=deg),n);r=shift(anf(r0,4),n);e=deg(w);assert w and mul(w,r)==w and e==min(map(deg,sub));masks+=1
            # Every lower-degree b fails support; complementary lifting cannot change this.
            for k in range(1,16):
                B=shift(anf(k,4),n)
                if deg(B)<e and deg(B)+e<d:
                    assert mul(w,B)!=B and mul(q,mul(w^{0},B));checks+=1
            # Positive lifting of exact support through a fibre quotient.
            if e<d:
                a=mul(q,w);B,N=divide(q,a,V);assert B==w;reductions+=N;positive+=1
        # Nonminimal support really admits a smaller complementary correction.
        z,x,y=1<<n,1<<(n+1),1<<(n+2);w={z,x|y,x|y|z};B={z}
        assert deg(B)<deg(w) and mul(w,B)==B
        a=mul(q,B);assert a and mul(a,w)==a;BB,N=divide(q,a,V);assert BB==B;reductions+=N;nonminimal+=1
    print('PASS minimum-support masks',masks,'lower-degree rejection checks',checks,'supported quotient recoveries',positive,'division steps',reductions,'nonminimal exceptions',nonminimal)


def gate_checks():
    rng=Random(202612042);cases=high=low=new=0
    for d in range(4,16):
        V=vols(2*d,d);n=2*d*d;f=set(V)^randpoly(rng,n,d-1,5)
        for c in range(1,(3*d-2+3)//4):
            assert 4*c+2<3*d and c+1<d
            for _ in range(70):
                u=randpoly(rng,n,c,3);v=randpoly(rng,n,c,3);g=mul(u,v);cases+=1
                assert mul(g,u)==g and mul(g,v)==g
                if deg(g)<d:low+=1;continue
                assert deg(mul(f,g))>d+c+1;high+=1;new+=3*c>=2*d
            if 2*c>=d:
                u={(1<<c)-1};v={((1<<d)-1)^((1<<c)-1)};g=mul(u,v);assert deg(g)==d and deg(mul(f,g))==2*d
                high+=1;cases+=1;new+=3*c>=2*d
    assert high and low and new
    print('PASS Boolean product checks',cases,'high-degree rejections',high,'low-degree cases',low,'new-range high-degree rejections',new)


def rank(rows):
    piv={}
    for row in rows:
        P=row.copy()
        while P:
            p=max(P)
            if p not in piv:piv[p]=P;break
            P^=piv[p]
    return len(piv)


def reuse():
    fixtures=directions=annihilations=0
    for d,b in [(3,3),(4,8),(6,12),(9,18)]:
      f=set(vols(b,d));q=f^{0};n=b*d;z=1<<n
      for N in [1,3,8,16,32]:
        y=[1<<(n+1+i) for i in range(N)];u=1<<(n+1+N)
        gates=[];terms=[]
        # The actual history never computes the unmasked f.
        for i in range(b):
            p={z}
            for j in range(d):
                p=mul(p,{1<<(i*d+j)});gates.append(p)
            terms.append(p)
        w={z}
        for p in terms:w^=p
        assert w==mul(q,{z})
        W=[mul(w,{v}) for v in y];gates.extend(W)
        assert rank(W)==N
        assert all(mul(q,p)==p and deg(p)==d+2 for p in W)
        for v,p in zip(y,W):
            r,k=divide(q,p,vols(b,d)) if d+2<b else ({z|v},0)
            assert r=={z|v} and mul(q,r)==p
        h={u}
        for p in W:h^=p
        g=mul(h,{0,z});assert g=={u,u|z}
        assert all(not mul(p,{0,z}) for p in W);annihilations+=N
        affine=[{0}]+[{1<<i} for i in range(n+N+2)]
        before=affine+gates
        assert rank(before+[g])==rank(before)+1
        assert rank(before+[f])==rank(before)+1
        assert rank(before+[g,f])==rank(before)+2
        # The continuation has rank zero on the correction subspace, even
        # though the stored state retains every correction direction.
        assert rank(W+[g])==N+1
        fixtures+=1;directions+=N
    print('PASS preterminal reuse fixtures',fixtures,'independent correction directions',directions,'common-mask annihilations',annihilations)


def spectral():
    def cap(k,s):
        p=[Fraction(1)]+[Fraction(0)]*s
        for w in [Fraction(1,4),Fraction(1)]*(k//2)+[Fraction(1,2)]*(k%2):
            for j in range(s,0,-1):p[j]+=w*p[j-1]
        return Fraction(4**s,2**k)*sum(p)
    pairs=[]
    for s,K in enumerate([3,8,12,17,21,26,30,35,40,45,49,54],1):
        assert cap(K,s)>=1>cap(K+1,s)
        for d in range(4,80):
            old=d-3+(2*d+2)//3;new=d-3+(3*d+1)//4
            assert new>=old
            if old<=K<new:pairs.append((s,K,d,old,new))
    assert (3,12,9,12,13) in pairs and (4,17,12,17,18) in pairs
    print('PASS ordered spectral separating pairs',pairs)

if __name__=='__main__':
    assert __debug__;support_descent();gate_checks();reuse();spectral()
