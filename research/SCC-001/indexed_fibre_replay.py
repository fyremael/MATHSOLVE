"""Exact regression of visible-bank quotient fibres and shared periods."""
from collections import Counter,defaultdict
from itertools import product
from random import Random


def rank(xs):
    B={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in B:x^=B[j]
            else:B[j]=x;break
    return len(B)

def parity(x):return x.bit_count()&1
def mask(xs):return sum(1<<i for i,x in enumerate(xs) if x)
def span(xs):
    S={0}
    for x in xs:S|={s^x for s in S}
    return S

def sets():
    A=[i|(g<<2)|(d<<3)|((i^j)<<4) for d,g,ii,jj in [(0,0,range(3),range(3)),(1,0,range(2),range(3)),(1,1,[0],[0])] for i in ii for j in jj]
    B=[(x&3)|(x&12)|((x&3)<<4 if x&4 else 0) for x in range(16)]
    def K(x):
        u,v,p,q=(x>>i&1 for i in range(4));return u|(v<<1)|(q<<2)|(((u&v)^p)<<3)|((u&q)<<4)|((v&q)<<5)
    def dual(x):return sum(((x>>j)&1)<<i for i,j in enumerate((5,4,3,2,1,0)))
    A0=[K(x) for x in range(16)];B0=[dual(x) for x in A0]
    assert all(rank(T)==6 and len(set(T))==16 and T[0]==0 for T in (A,B,A0,B0))
    return A,B,A0,B0

def profiles(P,Q):
    vals=[mask(parity(x&a) for x in P) for a in range(64)];inv={v:a for a,v in enumerate(vals)}
    profiles=Counter();fibre_profiles=Counter();cases=checks=0
    for q in range(1,64):
        U=[u for u in range(64) if vals[q]&vals[u] in inv]
        ker=[u for u in U if not vals[q]&vals[u]];im=[inv[vals[q]&vals[u]] for u in U]
        K,I=rank(ker),rank(im);assert K+I==rank(U);profiles[K,I]+=1
        for u in U:
            if not u:continue
            for v in U:
                if v<=u:continue
                uq,vq=inv[vals[q]&vals[u]],inv[vals[q]&vals[v]]
                W=span((q,u,v,uq,vq))
                if len(W)!=16:continue
                D=[span((q,uq^(u if a else 0),vq^(v if a else 0))) for a in (0,1)]
                cells=defaultdict(list)
                for b in Q:cells[min(b^x for x in W)].append(b)
                tests=[]
                for C in cells.values():
                    # All pairwise differences, independently of representative.
                    dif={a^b for a in C for b in C};test=sum(int(dif<=d)<<i for i,d in enumerate(D));tests.append(test)
                    assert all((dif<=d)==all((a^C[0]) in d for a in C) for d in D)
                    checks+=1
                fibre_profiles[len(cells),tuple(sorted(tests))]+=1;cases+=1
    return profiles,fibre_profiles,cases,checks

def certificate():
    A,B,A0,B0=sets();P,F,c,n=profiles(A,B)
    assert P==Counter({(0,2):21,(0,3):4,(1,1):21,(1,2):9,(2,1):5,(2,2):1,(3,1):1,(5,1):1})
    assert F==Counter({(4,(0,0,0,0)):36}) and c==36 and n==144
    for r in range(1,32):
        assert max(min(k,2*r)+min(i,2*r+1) for k,i in P)<=max(4,2*r+1)
    P1,F1,c1,n1=profiles(B,A)
    assert F1==Counter({(4,(0,0,2,2)):108,(4,(0,1,1,1)):72,(3,(0,0,1)):36})
    _,F0,c0,n0=profiles(A0,B0)
    assert F0==Counter({(3,(1,2,2)):108,(3,(1,1,2)):108})
    print('PASS selector profiles',len(P),'nonzero selectors',sum(P.values()),'row triples',c,'row fibre exclusions',n,'reverse triples',c1,'reverse fibres',n1,'canonical positive triples',c0,'positive fibres',n0)
    print('ROW_PROFILE',sorted(P.items()),'FIBRES',dict(F),'REVERSE',dict(F1),'POSITIVE',dict(F0))


def identities():
    rng=Random(2026120716);checks=cosets=0
    for _ in range(600):
        r=rng.randrange(1,5);h=rng.randrange(1,4);rs=[rng.randrange(1,r+1) for _ in range(h)];a=rng.randrange(3)
        s=sum(rs)+h+a;L=2*s
        x=rng.randrange(1<<L);y=rng.randrange(1<<L);y2=rng.randrange(1<<L);offset=[rng.randrange(1<<rj) for rj in rs]
        def features(z):
            j=0;out=[];raw=[]
            for rj in rs:
                uv=[(z>>(j+2*i)&1,z>>(j+2*i+1)&1) for i in range(rj)];j+=2*rj;p,q=z>>j&1,z>>(j+1)&1;j+=2
                t=p^parity(sum((u&v)<<i for i,(u,v) in enumerate(uv)))
                out.append((uv,q,t));raw.append(q)
            pairs=[(z>>(j+2*i)&1,z>>(j+2*i+1)&1) for i in range(a)];return out,pairs
        def H(z):
            fs,ps=features(z);return parity(sum(((t&q)^parity(sum(((u&v)&(c>>i&1))<<i for i,(u,v) in enumerate(uv))))<<j for j,((uv,q,t),c) in enumerate(zip(fs,offset))))^parity(sum((u&v)<<i for i,(u,v) in enumerate(ps)))
        def lists(z,side):
            fs,ps=features(z);out=[]
            for (uv,q,t),c in zip(fs,offset):
                for i,(u,v) in enumerate(uv):
                    out.extend((u,v,u&q,v&q) if not side else (v&(q^(c>>i&1)),u&(q^(c>>i&1)),v,u))
                out.extend((q,t) if not side else (t,q))
            for u,v in ps:out.extend((u,v) if not side else (v,u))
            return mask(out)
        assert parity(lists(x,0)&lists(y,1))==H(x^y)^H(x)^H(y)^H(0);checks+=1
        # Fix opposite Q and extra pair coordinates, vary only U,V,T in one group.
        j=rng.randrange(h);start=sum(2*rj+2 for rj in rs[:j]);rj=rs[j];bits=((1<<(2*rj+1))-1)<<start
        y2=(y&~bits)|(y2&bits);d=lists(y,1)^lists(y2,1)
        k=sum(4*t+2 for t in rs[:j]);q=features(y)[0][j][1]
        D=[1<<(k+4*rj)]
        for i in range(rj):
            z=q^(offset[j]>>i&1);D.extend(((1<<(k+4*i+2))^(z<<(k+4*i)),(1<<(k+4*i+3))^(z<<(k+4*i+1))))
        assert d in span(D);cosets+=1
    print('PASS exact selector expansion',checks,'fixed quotient fibre identities',cosets)


def graph_components(rows,N):
    unseen=set(range(len(rows)));out=[]
    while unseen:
        v=unseen.pop();C={v};todo=[v]
        while todo:
            i=todo.pop();neigh={j for j in unseen if 2*(rows[i]^rows[j]).bit_count()!=N};unseen-=neigh;C|=neigh;todo.extend(neigh)
        out.append(C)
    return out

def periods(S,G):return {h for h in range(G) if {h^x for x in S}==set(S)}

def period_tests():
    A,B,_,_=sets();T=[mask(parity(a&b) for b in B) for a in A];comp=graph_components(T,16);assert sorted(map(len,comp))==[7,9]
    # Full two-block target. Three blocks via symbolic component product.
    rows=[mask(((T[x%16]>>(y%16))^(T[x//16]>>(y//16)))&1 for y in range(256)) for x in range(256)]
    assert sorted(map(len,graph_components(rows,256)))==[49,63,63,81]
    rng=Random(2026120717);count=positive=rectangles=0
    for _ in range(180):
        d=rng.randrange(3,7);G=1<<d;sub=span(rng.sample(range(1,G),rng.randrange(1,d)));cosets=sorted({min(x^u for u in sub) for x in range(G)})
        X={a^u for a in rng.sample(cosets,rng.randrange(1,len(cosets)+1)) for u in sub};Y={a^u for a in rng.sample(cosets,rng.randrange(1,len(cosets)+1)) for u in sub}
        X,Y=sorted(X),sorted(Y);P=periods(X,G)&periods(Y,G);assert sub<=P
        H=[rng.randrange(2) for _ in range(G)];a=[rng.randrange(2) for _ in X];b=[rng.randrange(2) for _ in Y]
        F=[mask(H[x^y]^a[i]^b[j] for j,y in enumerate(Y)) for i,x in enumerate(X)];C=graph_components(F,len(Y));largest=max(map(len,C));n=sum(len(c)==largest for c in C)
        assert not (largest%2 and n%2);positive+=len(P)>1
        for h in P:
            perm=[X.index(x^h) for x in X];permY=[Y.index(y^h) for y in Y]
            assert all(abs(len(Y)-2*(F[i]^F[j]).bit_count())==abs(len(Y)-2*(F[perm[i]]^F[perm[j]]).bit_count()) for i in range(len(X)) for j in range(i))
            for _ in range(4):
                i,j=rng.randrange(len(X)),rng.randrange(len(Y));assert ((F[i]>>j)^(F[perm[i]]>>j)^(F[i]>>permY[j])^(F[perm[i]]>>permY[j]))&1==0;rectangles+=1
            count+=1
    print('PASS target Gram components 2 base, 4 tensor; common-period histories',180,'positive',positive,'period actions',count,'shared-displacement rectangles',rectangles)

if __name__=='__main__':
    assert __debug__;certificate();identities();period_tests()
