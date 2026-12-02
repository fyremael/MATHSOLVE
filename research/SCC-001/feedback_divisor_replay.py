from itertools import combinations
from random import Random
from math import comb

def rank_basis(vs):
    p={}
    for v in vs:
        while v:
            k=v.bit_length()-1
            if k not in p:p[k]=v;break
            v^=p[k]
    return [p[k] for k in sorted(p)]

def xor(vs):
    z=0
    for v in vs:z^=v
    return z

def anf(f,n):
    a=[(f>>i)&1 for i in range(1<<n)]
    for j in range(n):
        for i in range(1<<n):
            if i>>j&1:a[i]^=a[i^(1<<j)]
    return {i for i,b in enumerate(a) if b}

def wedge(A,B):
    R=set()
    for a in A:
        for b in B:
            if not a&b:R.symmetric_difference_update([a|b])
    return R

def mask(A):return xor(1<<i for i in A)
def in_span(v,bs):return len(rank_basis([*bs,v]))==len(rank_basis(bs))
def coords(n):return [sum(((i>>j)&1)<<i for i in range(1<<n)) for j in range(n)]
def trials():
    rng=Random(20261202); cases=saturated=shadows=rank_checks=0
    for n in range(3,7):
      x=coords(n);one=(1<<(1<<n))-1
      for t in range(1,7):
       for _ in range(80):
        G=[];D=[]; operands=[]
        for j in range(t):
            ab=[rng.randrange(1<<(n+1+j)) for _ in range(2)]
            D.extend(a>>(n+1) for a in ab)
            operands.append(ab)
            A=[xor(v for k,v in enumerate([one,*x,*G]) if a>>k&1) for a in ab]
            G.append(A[0]&A[1])
        B=rank_basis(D);k=len(B);cases+=1
        if not k or k+2>n:continue
        h1=xor(g for j,g in enumerate(G) if B[0]>>j&1)
        Q={a for a in anf(h1,n) if a.bit_count()==2}
        assert all(a.bit_count()<=2 for a in anf(h1,n))
        p1=B[0].bit_length()
        rows=[xor(1<<j for j in range(n) if i!=j and (1<<i|1<<j) in Q) for i in range(n)]
        assert len(rank_basis(rows))<=2*p1<=2*(t-k)
        rank_checks+=1
        combs={xor(b for i,b in enumerate(B) if a>>i&1):a for a in range(1<<k)}
        def linear(a):
            return {1<<j for j in range(n+k) if (((a>>1)&((1<<n)-1)) | (combs[a>>(n+1)]<<n))>>j&1}
        gate2=[wedge(linear(a),linear(b)) for a,b in operands]
        h2=[]
        for b in B:
            H=set()
            for j in range(t):
                if b>>j&1:H^=gate2[j]
            h2.append(H)
        assert h2[0]==Q
        W=[mask(wedge(Q,{sum(1<<j for j in I)})) for I in combinations(range(n),k)]
        for g,P2 in zip(G,gate2):
            P=anf(g,n);assert all(a.bit_count()<=k+2 for a in P)
            H={a for a in P if a.bit_count()==k+2}
            assert in_span(mask(H),W);shadows+=1
            T=P2.copy()
            for i in reversed(range(k)):
                v=1<<(n+i);T=wedge({a^v for a in T if a&v},h2[i])
            assert T==H
            if H:saturated+=1
    assert saturated
    print('PASS circuits',cases,'degree-shadow checks',shadows,'nonzero saturated shadows',saturated,'seed rank checks',rank_checks)

def fixtures():
    checks=0
    for d in range(3,9):
        n=2*d; A=(1<<d)-1;B=A<<d;H={A,B}
        # No quadratic divisor: every within-block quadratic must vanish by Q wedge H=0.
        for pair in combinations(range(n),2):
            q=sum(1<<j for j in pair);w=wedge({q},H)
            assert bool(w)==(pair[1]<d or pair[0]>=d)
            if w:assert len(w)==1
            checks+=1
        vals=[mask(wedge({sum(1<<j for j in pair)},H)) for pair in combinations(range(n),2) if pair[1]<d or pair[0]>=d]
        assert len(rank_basis(vals))==2*comb(d,2)
    for s in range(1,13):
        def ok(k):return (1<<(2*s))*sum(comb(k,j) for j in range(min(s,k)+1)) >=1<<k
        k=0
        while ok(k+1):k+=1
        assert ok(k) and not ok(k+1)
        print('slack',s,'max feedback rank',k,'degree',k+2)
    assert 4*sum(comb(4,j) for j in range(2))>=16 and 4*sum(comb(5,j) for j in range(2))<32
    # Bent construction: summing over x kills all y except the selected one.
    # Check direct Walsh signs on 2m-bit inputs for the small d=3, m=6 instance.
    m=6;n=2*m;M=(1<<m)-1
    a=[(-1)**(((i&M)&(i>>m)).bit_count()%2 ^ int((i>>m)&7==7) ^ int((i>>m)&56==56)) for i in range(1<<n)]
    for j in range(n):
        for i in range(1<<n):
            if not i>>j&1:
                b=i^(1<<j);u,v=a[i],a[b];a[i],a[b]=u+v,u-v
    assert all(abs(v)==1<<m for v in a)
    print('PASS exterior nondivisibility checks',checks,'bent coefficients',len(a))
if __name__=='__main__':
    assert __debug__
    trials();fixtures()
