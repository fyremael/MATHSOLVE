#!/usr/bin/env python3
"""Exact common-gauge residue replay, including signed carries and bent duals."""
from random import Random
from math import comb
import json

def parity(x): return x.bit_count()&1
def rank(xs):
    b={}
    for x in xs:
        while x:
            p=x.bit_length()-1
            if p in b:x^=b[p]
            else:b[p]=x;break
    return len(b)
def lin(cols,x):
    y=0
    while x:
        k=(x&-x).bit_length()-1;y^=cols[k];x&=x-1
    return y
def walsh(a):
    a=list(a);h=1
    while h<len(a):
        for i in range(0,len(a),2*h):
            for j in range(i,i+h):
                u,v=a[j],a[j+h];a[j]=u+v;a[j+h]=u-v
        h*=2
    return a
def affine(a):
    c=a[0];n=(len(a)-1).bit_length();mask=sum((a[1<<i]^c)<<i for i in range(n))
    return all(v==c^parity(mask&i) for i,v in enumerate(a))
def dual_demand(a):
    n=(len(a)-1).bit_length()
    good=[h for h in range(len(a)) if affine([v^a[i^h] for i,v in enumerate(a)])]
    assert len(good)==1<<rank(good)
    return n-rank(good)
def bound(s):
    if s==0:return 0
    k=0
    while (1<<(2*s))*sum(comb(k+1,i) for i in range(min(k+1,s)+1)) >= 1<<(k+1):k+=1
    assert k<=8*s
    return (2*s+3)*k+4*s+2

def sample(t,r,rng):
    alpha=[rng.randrange(1<<j) for j in range(t)]
    beta=[rng.randrange(1<<j) for j in range(t)]
    ca=[rng.randrange(2) for _ in range(t)]
    cb=[rng.randrange(2) for _ in range(t)]
    c=rng.randrange(1<<t)
    cols=[]
    while len(cols)<r:
        a=rng.randrange(1<<(2*t))
        if rank(cols+[a])>len(cols):cols.append(a)
    D=[v for pair in zip(alpha,beta) for v in pair]
    M=lambda w:sum(parity(w&b)<<i for i,b in enumerate(cols))
    Q=lambda w:parity(sum((((w>>(2*i)&1)&(w>>(2*i+1)&1))^((w>>(2*i)&1)&ca[i])^((w>>(2*i+1)&1)&cb[i]))<<i for i in range(t)))
    allw=list(range(1<<(2*t)));K=[w for w in allw if M(w)==0]
    kb=rank(K);kappa=rank(D);J={lin(D,z) for z in K};e=kappa-rank(J)
    # Find a common section, choosing a complement to J inside im D.
    jvec=[]
    for x in J:
        if rank(jvec+[x])>len(jvec):jvec.append(x)
    complement=[]
    for x in D:
        if rank(jvec+complement+[x])>len(jvec)+len(complement):complement.append(x)
    C={lin(complement,x) for x in range(1<<len(complement))}
    B=[next(w for w in allw if M(w)==1<<i and lin(D,w) in C) for i in range(r)]
    sections=[lin(B,a) for a in range(1<<r)]
    assert all(M(b)==a for a,b in enumerate(sections))
    assert rank([lin(D,b) for b in B])==e
    full=(1<<t)-1
    Z=[0]*(1<<r)
    for w in allw:
        A=c^lin(D,w);I=full^A
        if any((I>>i&1) and (w>>(2*i)&3) for i in range(t)):continue
        Z[M(w)]+=(-1 if Q(w) else 1)*(1<<I.bit_count())
    def H(w):
        z=0
        for i in range(t):
            a=(w>>(2*i)&1)^parity(alpha[i]&z)^ca[i]
            b=(w>>(2*i+1)&1)^parity(beta[i]&z)^cb[i]
            z|=(a&b)<<i
        return parity(c&z)
    W=walsh([(-1)**H(lin(cols,x)) for x in range(1<<r)])
    assert all((z<<r)==(w<<t) for z,w in zip(Z,W))
    G=[(-z if Q(b) else z) for b,z in zip(sections,Z)]
    count=0;nontrivial=0;largest=0;cutoffs=0
    flags={full^c^lin(D,w) for w in allw}
    for j in range(t+2):
        low=[I for I in flags if I.bit_count()<=j]
        union=0
        for I in low:union|=I
        assert union.bit_count()<=j*(kappa+1)
        mask=sum(3<<(2*i) for i in range(t) if union>>i&1)
        T=[h for h,b in enumerate(sections) if not lin(D,b) and not (b&mask) and all(Q(b^z)^Q(b)^Q(z)==0 for z in K)]
        d=rank(T);assert len(T)==1<<d
        assert r-d<=e+2*union.bit_count()+kb
        modulus=1<<(j+1)
        for h in T:
            for a in range(1<<r):
                assert (G[a^h]-G[a])%modulus==0
                count+=1
        cutoffs+=1;nontrivial+=bool(d);largest=max(largest,d)
    bent=0
    if r%2==0 and all(abs(w)==1<<(r//2) for w in W):
        s=t-r//2;assert s>=0
        assert (1<<(2*s))*sum(comb(kappa,i) for i in range(min(kappa,s)+1))>=1<<kappa
        assert dual_demand([int(z<0) for z in Z])<=bound(s)
        bent=1
    return count,nontrivial,largest,cutoffs,bent

def family(m):
    n=2*m;mask=(1<<m)-1
    def h(x):return parity(sum(int((x>>i&7)==7)<<i for i in range(0,m-2,3)))
    f=[parity((a&mask)&(a>>m))^h(a>>m) for a in range(1<<n)]
    W=walsh([(-1)**a for a in f])
    dual=[parity((a&mask)&(a>>m))^h(a&mask) for a in range(1<<n)]
    assert all(w==(-1 if d else 1)*(1<<m) for w,d in zip(W,dual))
    # For a cubic the degree-two derivative coefficients are linear in the direction.
    masks=[]
    for i in range(n):
        a=[v^dual[x^(1<<i)] for x,v in enumerate(dual)]
        for j in range(n):
            for x in range(1<<n):
                if x>>j&1:a[x]^=a[x^(1<<j)]
        masks.append(sum(v<<x for x,v in enumerate(a) if x.bit_count()>=2))
    assert rank(masks)==3*(m//3)
    if m<=4:assert dual_demand(dual)==rank(masks)
    return {"m":m,"dual_demand":rank(masks)}

def reuse_fixture(k):
    # Two nondegenerate quadratic forms on disjoint y blocks.
    m=4*k;mask=(1<<m)-1
    def u(y):return parity(sum(((y>>(2*i)&3)==3)<<i for i in range(k)))
    def v(y):return u(y>>(2*k))
    # Prefix contains the products forming x.y, u and v (all quadratic).
    # New gate uv changes the bent output from x.y to x.y+uv.
    # Test all directions on the y-only phase; quadratic x.y has affine derivatives.
    a=[u(y)&v(y) for y in range(1<<m)]
    assert dual_demand(a)==m
    if k==1:
        old=[parity((y&mask)&(y>>m)) for y in range(1<<(2*m))]
        new=[z^a[y>>m] for y,z in enumerate(old)]
        W0=walsh([(-1)**z for z in old]);W1=walsh([(-1)**z for z in new])
        assert all(abs(z)==1<<m for z in W0+W1)
        assert dual_demand([int(z<0) for z in W0])==0
        assert dual_demand([int(z<0) for z in W1])==m
    return {"m":m,"prefix_gates":m+2*k,"new_gates":1,"demand_jump":m}


def gate_lattice_replay():
    from itertools import product
    H=((1,1,1,-1),(1,1,-1,1),(1,-1,1,1),(-1,1,1,1))
    mul=lambda a:tuple(sum(x*y for x,y in zip(row,a)) for row in H)
    for i in range(4):assert mul(mul(tuple(int(j==i) for j in range(4))))==tuple(4*int(j==i) for j in range(4))
    cardinalities=[]
    for mod in (2,4,8,16):
        space=list(product(range(mod),repeat=4))
        image={tuple(x%mod for x in mul(a)) for a in space}
        assert len(image)==(2 if mod==2 else mod**4//16)
        if mod>=4:assert image=={a for a in space if all(x%4==0 for x in mul(a))}
        cardinalities.append((mod,len(image)))
    rng=Random(20261207);checks=0;histories=0
    for n in range(1,5):
        for trial in range(12):
            N=1<<n;one=(1<<N)-1
            V=[one]+[sum(1<<x for x in range(N) if x>>i&1) for i in range(n)]
            for t in range(4):
                u,v,f=[lin(V,rng.randrange(1<<len(V))) for _ in range(3)]
                g=u&v
                A=[walsh([(-1)**(a>>x&1) for x in range(N)]) for a in (f,f^u,f^v,f^u^v)]
                B=[walsh([(-1)**(a>>x&1) for x in range(N)]) for a in (f^g,f^u^g,f^v^g,f^u^v^g)]
                for i in range(N):
                    assert mul(tuple(a[i] for a in A))==tuple(2*b[i] for b in B)
                    checks+=4
                V.append(g);histories+=1
    return {"modular_image_cardinalities":cardinalities,"actual_gate_transitions":histories,"signed_four_tuple_checks":checks}

if __name__=="__main__":
    rng=Random(20261206);stats={"circuits":0,"residue_checks":0,"nontrivial_cutoffs":0,"max_invariant_dimension":0,"cutoffs":0,"bent":0}
    for t in range(1,5):
        for i in range(24):
            r=rng.randrange(1,2*t+1);a,b,c,d,e=sample(t,r,rng)
            stats["circuits"]+=1;stats["residue_checks"]+=a;stats["nontrivial_cutoffs"]+=b;stats["max_invariant_dimension"]=max(stats["max_invariant_dimension"],c);stats["cutoffs"]+=d;stats["bent"]+=e
    examples=[]
    for m in (3,6,12,30,90,300,3000,30000):
        d=3*(m//3);s=0
        while bound(s)<d:s+=1
        examples.append({"m":m,"demand":d,"minimum_slack_by_bound":s,"lower":m+s})
    print(json.dumps({"status":"PASS","gate_lattice":gate_lattice_replay(),"stats":stats,"fixtures":[family(m) for m in range(3,7)],"reuse":[reuse_fixture(k) for k in range(1,4)],"examples":examples},indent=2))
