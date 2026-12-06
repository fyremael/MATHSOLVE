"""Exact author-side regression: determinant, actual feedback, correlation."""
from fractions import Fraction
from itertools import product
from random import Random
from joint_support_replay import (
    basis, choose_mask, deg, ibxor, mul, randpoly, subst,
    truth, variables, vols, xor
)

def beta(d):
    p=Fraction(1)
    for i in range(1,d+1):
        p*=1-Fraction(1,2**i)
    return 1-2*p

def ev(P,x):
    return sum((x&m)==m for m in P)&1

def determinant():
    count=0
    for d in (2,3,4):
        total=2**(d*d)
        full=sum(len(basis(v))==d for v in product(range(2**d),repeat=d))
        assert 1-2*Fraction(full,total)==beta(d)
        count+=total
    rng=Random(202612051)
    ncheck=0
    for d in range(3,7):
        for b in (1,2,5,8):
            n=d*b+2
            for _ in range(30):
                f=set(vols(b,d))^randpoly(rng,n,d-1,8)
                x=rng.getrandbits(n)
                hs=[rng.getrandbits(n) for _ in range(d)]
                df=ibxor(ev(f,x^ibxor(h for i,h in enumerate(hs) if j>>i&1))
                          for j in range(2**d))
                expected=sum(len(basis([(h>>(i*d))&((1<<d)-1) for h in hs]))==d
                             for i in range(b))&1
                assert df==expected
                ncheck+=1
    assert beta(3)==Fraction(11,32)
    print('PASS determinant matrices',count,'block derivative identities',ncheck)

def correlation_bound():
    rng=Random(202612052)
    checks=0
    for d,b in [(3,1),(3,2),(3,4),(3,6),(4,1),(4,3),(5,2)]:
        n=d*b
        unit,X=variables(n)
        f=set(vols(b,d))^randpoly(rng,n,d-1,5)
        ft=truth(f,unit,X)
        ps=[randpoly(rng,n,d-1,15) for _ in range(100)]
        if d==3 and b==1:
            ms=[i for i in range(8) if i.bit_count()<=2]
            ps += [{m for i,m in enumerate(ms) if j>>i&1}
                   for j in range(2**len(ms))]
        for Q in ps:
            assert deg(Q)<d
            corr=Fraction((1<<n)-2*(ft^truth(Q,unit,X)).bit_count(),1<<n)
            assert abs(corr)**(2**d)<=beta(d)**b
            checks+=1
    print('PASS lower-degree correction correlations',checks)

def actual_histories():
    rng=Random(202612053)
    histories=cells=nonvacuous=expansion=tight=0
    for d,b in [(3,6),(4,3),(5,2)]:
        n=d*b
        unit,X=variables(n)
        f=set(vols(b,d))^randpoly(rng,n,d-1,6)
        ft=truth(f,unit,X)
        N=1<<n
        inputs=[{0}]+[{1<<i} for i in range(n)]
        for t in range(1,6):
          for trial in range(24):
            G=[];D=[];ops=[]
            for j in range(t):
                if j and trial%3==0:
                    ab=[(1<<(n+j)) ^ (1<<rng.randrange(n+1)),
                        1<<rng.randrange(1,n+1)]
                else:
                    ab=[choose_mask(rng,n,j) for _ in range(2)]
                ops.append(ab);D.extend(a>>(n+1) for a in ab)
                vals=[xor(v for i,v in enumerate(inputs+G) if a>>i&1) for a in ab]
                G.append(mul(*vals))
            B=basis(D);k=len(B);l=max(0,k+3-d)
            q=k-l+2
            assert 0<=l<=k and q<d
            coeff={ibxor(b0 for i,b0 in enumerate(B) if a>>i&1):a for a in range(1<<k)}
            def lin(a):
                m=((a>>1)&((1<<n)-1))|(coeff[a>>(n+1)]<<n)
                return ({0} if a&1 else set())|{1<<i for i in range(n+k) if m>>i&1}
            Ps=[mul(lin(a),lin(b0)) for a,b0 in ops]
            H=[xor(Ps[j] for j in range(t) if b0>>j&1) for b0 in B]
            for i,h in enumerate(H):
                assert all(m>>(n+i)==0 for m in h)
            F=G[-1]
            R=Ps[-1].copy()
            for i in reversed(range(l,k)):
                R=subst(R,1<<(n+i),H[i])
            assert deg(R)<=q
            Ft=truth(F,unit,X);err=ft^Ft
            def at(P,label):
                for i,a in enumerate(label):
                    P=subst(P,1<<(n+i),{0} if a else set())
                return P
            partition=0;global_corr=0;nonempty=0
            for label in product((0,1),repeat=l):
                factors=[at(H[i],label[:i])^({0} if a==0 else set())
                         for i,a in enumerate(label)]
                P=at(R,label)
                assert deg(P)<=q and all(deg(h)<=2 for h in factors)
                I=unit
                for h in factors:
                    I &= truth(h,unit,X)
                assert not (partition&I)
                partition|=I
                p=truth(P,unit,X)
                assert not (I&(Ft^p))
                if not I:continue
                local=I.bit_count()-2*(I&err).bit_count()
                assert abs(Fraction(local,N))**(2**d)<=beta(d)**b
                if trial==0:
                    signed=0
                    for mask in range(1<<l):
                        Q=P.copy()
                        for i,h in enumerate(factors):
                            if mask>>i&1:Q^=h^{0}
                        assert deg(Q)<d
                        signed+=N-2*(ft^truth(Q,unit,X)).bit_count()
                    assert signed==local*(1<<l)
                    expansion+=1
                global_corr+=local;nonempty+=1;cells+=1
            assert partition==unit
            assert global_corr==N-2*err.bit_count()
            bound=nonempty**(2**d)*beta(d)**b
            assert abs(Fraction(global_corr,N))**(2**d)<=bound
            if bound<1:nonvacuous+=1
            histories+=1
            # Complementary tight-cut result for cubic targets.
            if d==3 and k==3:
                parent_union=0
                for label in product((0,1),repeat=2):
                    I={0}
                    for i,a in enumerate(label):
                        I=mul(I,at(H[i],label[:i])^({0} if a==0 else set()))
                    if not I:continue
                    h=at(H[2],label);P=at(R,label)
                    z=1<<(n+2)
                    P0={m for m in P if not m&z}
                    D0={m^z for m in P if m&z}
                    assert deg(P0)<=2 and deg(D0)<=1 and deg(h)<=2
                    e=deg(I);localmass=Fraction(0)
                    for bit in (0,1):
                        J=mul(I,D0^({0} if bit==0 else set()))
                        if not J:continue
                        Q=P0^(h if bit else set())
                        assert deg(J)<6 and deg(Q)<=2
                        JT=truth(J,unit,X)
                        assert not parent_union&JT
                        parent_union|=JT
                        assert not JT&(Ft^truth(Q,unit,X))
                        a=mul(J,f^Q);bb=J^a
                        assert a and bb
                        mass=Fraction(1,2**(3+deg(J)))
                        assert Fraction((JT&err).bit_count(),N)>=mass
                        assert Fraction((JT&(unit^err)).bit_count(),N)>=mass
                        localmass+=mass
                    assert localmass>=Fraction(1,2**(3+e))
                assert parent_union==unit
                E=Fraction(err.bit_count(),N)
                assert min(E,1-E)>=Fraction(1,128)
                tight+=1
    assert nonvacuous and tight
    print('PASS actual histories',histories,'nonempty cells',cells,
          'nonvacuous bounds',nonvacuous,'character expansions',expansion,
          'cubic tight-cut histories',tight)

def spectral():
    assert (Fraction(32,11)**2)>8
    assert 64**4>27**5
    for b in range(1,1001):
        k=3*b//16+1;s=3*b//80
        assert Fraction(64)**s*Fraction(27,64)**k<1
        if b>=86:
            k=3*b//16;s=b//32
            assert Fraction(64)**s*Fraction(27,64)**k<Fraction(1,4)
    for b in (10,100,1000,10000):
        for k in (0,1,b//2,b):
            corr=Fraction(3,4)**(b-k)
            assert corr**8<=2**(8*k)*beta(3)**b
    print('PASS exact spectral inequalities 1000 exact 915 robust; 16 block-product controls')
if __name__=='__main__':
    assert __debug__
    determinant();correlation_bound();actual_histories();spectral()
