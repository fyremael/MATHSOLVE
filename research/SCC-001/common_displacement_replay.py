"""Exact common-displacement consistency and near-full matching certificates."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random
from hidden_product_incidence_replay import sets, rank, parity

def solve(eq,n):
    B={}
    for x,b in eq:
        while x:
            p=x.bit_length()-1
            if p in B:
                y,c=B[p];x^=y;b^=c
            else:
                B[p]=(x,b);break
        else:
            if b:return None
    z=0
    for p,(x,b) in sorted(B.items()):
        if parity(x&z)^b:z|=1<<p
    return z

def pairs(X):
    R=defaultdict(list)
    for i,j in combinations(range(len(X)),2):R[X[i]^X[j]].append((i,j))
    return R

def direct(X,Y,F):
    n,m=len(X),len(Y);S={};eq=[]
    for i,j in product(range(n),range(m)):
        h=X[i]^Y[j];v=(1<<i)|(1<<(n+j));z=F[i][j]
        if h in S:
            w,b=S[h];eq.append((v^w,z^b))
        else:S[h]=(v,z)
    return solve(eq,n+m),n*m-len(S)-rank(x for x,b in eq)

def cycles(n,edges):
    adj=[[] for _ in range(n)]
    for i,j,h,z in edges:
        adj[i].append((j,h,z));adj[j].append((i,h,z))
    p={}
    for i in range(n):
        if i in p:continue
        p[i]=(0,0);stack=[i]
        while stack:
            j=stack.pop();v,b=p[j]
            for k,h,z in adj[j]:
                if k not in p:p[k]=(v^h,b^z);stack.append(k)
    eq=[(p[i][0]^p[j][0]^h,p[i][1]^p[j][1]^z) for i,j,h,z in edges]
    return eq,p

def structured(X,Y,F):
    R,C=pairs(X),pairs(Y);hs=sorted(R.keys()&C.keys());E=[];L=[]
    for k,h in enumerate(hs):
        D=[]
        for i,j in R[h]:
            row=[]
            for a,b in C[h]:
                if F[i][a]^F[i][b]^F[j][a]^F[j][b]:return 1,None
                row.append(F[i][a]^F[j][b])
            D.append(row)
        if any(D[i][j]^D[i][0]^D[0][j]^D[0][0] for i in range(len(D)) for j in range(len(D[0]))):return 2,None
        E.extend((i,j,1<<k,D[l][0]) for l,(i,j) in enumerate(R[h]))
        L.extend((i,j,1<<k,D[0][l]^D[0][0]) for l,(i,j) in enumerate(C[h]))
    e,p=cycles(len(X),E);f,q=cycles(len(Y),L)
    t=solve(e+f,len(hs))
    if t is None:return 3,None
    P=[parity(v&t)^b for v,b in (p[i] for i in range(len(X)))]
    Q=[parity(v&t)^b for v,b in (q[i] for i in range(len(Y)))]
    H={}
    for i,j in product(range(len(X)),range(len(Y))):
        h=X[i]^Y[j];v=F[i][j]^P[i]^Q[j]
        assert H.setdefault(h,v)==v
    return 4,(P,Q,H)

def table(A,B):return [[parity(a&b) for b in B] for a in A]

def verify():
    A,B=sets()
    fixtures=[([4,6,7,9,11],[14,4,5,8,3],[57,24,32,16,40],[9,2,3,1,11],2),
              ([13,8,2,14,4],[12,8,15,5,14],[8,25,2,49,12],[63,11,2,55,29],3)]
    for X,Y,a,b,k in fixtures:
        assert set(a)<=set(A) and set(b)<=set(B)
        F=table(a,b);assert structured(X,Y,F)[0]==k and direct(X,Y,F)[0] is None
    rng=Random(2026120802);hist=Counter();total=0
    # Exhaustive 3x3 tables on every 3-element set pair in F2^2.
    for X,Y in product(combinations(range(4),3),repeat=2):
        for z in range(512):
            F=[[z>>(3*i+j)&1 for j in range(3)] for i in range(3)]
            k,_=structured(X,Y,F);v,d=direct(X,Y,F)
            assert (k==4)==(v is not None)
            assert d>=max(0,9-4-3-3+2)
            hist[k]+=1;total+=1
    print('exhaustive tables',total,'levels',dict(sorted(hist.items())),flush=True)
    for _ in range(1200):
        n,m=rng.randrange(2,10),rng.randrange(2,10)
        X=rng.sample(range(16),n);Y=rng.sample(range(16),m)
        H=[rng.randrange(2) for _ in range(16)]
        P=[rng.randrange(2) for _ in X];Q=[rng.randrange(2) for _ in Y]
        F=[[P[i]^Q[j]^H[x^y] for j,y in enumerate(Y)] for i,x in enumerate(X)]
        if _%2:F[rng.randrange(n)][rng.randrange(m)]^=1
        k,_r=structured(X,Y,F);v,d=direct(X,Y,F)
        assert (k==4)==(v is not None)
        assert d>=max(0,n*m-16-n-m+2)
        if _%2==0:assert k==4
    print('seeded direct/structured comparisons 1200; two strict T1 witnesses PASS',flush=True)

def affine_rank(T):
    a=next(iter(T));return rank(x^a for x in T)

def free_involution(T,d):
    T={x|(1<<d) for x in T}
    assert rank(T)==d+1
    D=Counter(a^b for a in T for b in T)
    keys={a:tuple(sorted(Counter(D[a^b] for b in T).items())) for a in T}
    C=defaultdict(list)
    for a in sorted(T):C[keys[a]].append(a)
    nodes=0
    def dfs(P):
        nonlocal nodes
        nodes+=1
        if len(P)==1<<(d+1):return P
        R={v:k for k,v in P.items()}
        known=sorted(T.intersection(P))
        a=min(T.difference(P),key=lambda a:(a not in R,len(C[keys[a]]),a))
        opts=[R[a]] if a in R else C[keys[a]]
        for b in opts:
            if b==a or b in R or b not in T or keys[b]!=keys[a]:continue
            if any(D[a^k]!=D[b^P[k]] for k in known):continue
            Q=dict(P)
            for x,y in P.items():
                u=a^x;v=b^y
                if (u in T)!=(v in T) or (u in T and (u==v or keys[u]!=keys[v])):break
                Q[u]=v
            else:
                if any(v in Q and Q[v]!=u for u,v in Q.items()):continue
                M=dfs(Q)
                if M is not None:return M
        return None
    M=dfs({0:0})
    if M:
        assert len(M)==1<<(d+1) and len(set(M.values()))==len(M)
        assert all(M[M[a]]==a for a in M)
        assert all(M[a] in T and M[a]!=a for a in T)
    return M,nodes

def geometry():
    A,B=sets()
    assert len(A)==len(set(A))==len(B)==len(set(B))==16
    assert affine_rank(A)==affine_rank(B)==6
    D=Counter(a^b for a in A for b in A)
    score={a:sum(D[a^b] for b in A) for a in A}
    assert Counter(score.values())=={136:12,94:3,46:1} and score[12]==46
    for Z,maximum in [(A,14),(B,8)]:
        vals=Counter(abs(sum(1-2*parity(a&x) for a in Z)) for x in range(1,64))
        assert max(vals)==maximum
        if Z==B:assert vals=={0:51,8:12}
    # Exhaustively compare involution search with direct enumeration in F2^3.
    d=3;G=range(8);maps=[]
    for cols in product(G,repeat=d):
        if rank(cols)!=d:continue
        L=[0]*8
        for x in G:
            for k,c in enumerate(cols):
                if x>>k&1:L[x]^=c
        for t in G:
            P=[z^t for z in L]
            if all(P[P[x]]==x for x in G):maps.append(P)
    cases=pos=0
    for n in range(4,9,2):
        for T0 in combinations(G,n):
            T=set(T0)
            if affine_rank(T)!=3:continue
            truth=any(all(P[x] in T and P[x]!=x for x in T) for P in maps)
            M,_=free_involution(T,3);assert bool(M)==truth
            cases+=1;pos+=truth
    print('small affine-involution exhaustive controls',cases,'positive',pos,flush=True)
    S=[a|(b<<6) for a in A for b in A];SS=set(S)
    D=Counter(a^b for a in S for b in S);s={a:sum(D[a^b] for b in S) for a in S}
    assert all(s[a|(b<<6)]==score[a]*score[b] for a,b in product(A,repeat=2))
    # Independently verify inclusion-exclusion on seeded omitted pairs.
    rng=Random(2026120803)
    for _ in range(20):
        p,q=rng.sample(S,2);T=SS-{p,q};D0=Counter(a^b for a in T for b in T)
        assert all(sum(D0[a^b] for b in T)==s[a]-3*(D[a^p]+D[a^q])+6+6*(a^p^q in SS) for a in T)
    bad=[]
    for p,q in combinations(S,2):
        H=Counter(s[a]-3*(D[a^p]+D[a^q])+6+6*(a^p^q in SS) for a in S if a!=p and a!=q)
        if all(v%2==0 for v in H.values()):bad.append(tuple(sorted((p,q))))
    assert set(bad)=={(q,780) if q<780 else (780,q) for q in [130,162,178,2178,2210,2226,3202,3234,3250]}
    print('omitted pair score census',32640-len(bad),len(bad),flush=True)
    for p,q in sorted(bad):
        T=SS-{p,q};assert affine_rank(T)==12
        M,n=free_involution(T,12);assert M is None
        print('affine exception',p,q,'nodes',n,flush=True)
    print('PASS near-full matching certificates',flush=True)

if __name__=='__main__':
    verify();geometry();print('PASS')
