"""Exact regression of row/column symmetry saturation barrier, no circuit search."""
from itertools import combinations
from random import Random

def edge(i,j,m): return i*m+j
def term(a,b): return (min(a,b),max(a,b))
def toggle(q,z):
    if z[0]==z[1]: return
    if z in q: q.remove(z)
    else: q.add(z)
def xor(a,b): return a^b
def transform(q,m,axis,pair,power):
    # order-three linear map: e_a -> e_b, e_b -> e_a+e_b
    a,b=pair
    def image(x):
        i,j=divmod(x,m); k=(i,j)[axis]
        if k not in pair: return (x,)
        dest=(((b,) if k==a else (a,b)) if power==1
              else ((a,b) if k==a else (a,)))
        return tuple(edge(z,j,m) if axis==0 else edge(i,z,m) for z in dest)
    r=set()
    for x,y in q:
        for u in image(x):
            for v in image(y): toggle(r,term(u,v))
    return r
def projector(q,m,axis,pair):
    return xor(transform(q,m,axis,pair,1),transform(q,m,axis,pair,2))
def double(q,m,axis,pairs):
    return projector(projector(q,m,axis,pairs[0]),m,axis,pairs[1])
def coordinates(t,m,axis):
    return tuple(divmod(x,m)[axis] for x in t)
def cross(t,m,axis,pairs):
    x,y=coordinates(t,m,axis)
    a,b=map(set,pairs)
    return (x in a and y in b) or (x in b and y in a)
def remap(q,m,axis,order):
    def f(x):
        i,j=divmod(x,m)
        return edge(order[i],j,m) if axis==0 else edge(i,order[j],m)
    return {term(f(x),f(y)) for x,y in q}
def canonical(q,m,axis,a,b):
    rest=[x for x in range(m) if x not in (a,b)]
    order=[a,rest[0],b,rest[1]]+rest[2:]
    inv=[order.index(x) for x in range(m)]
    return remap(q,m,axis,inv)
def place(q,m,axis,src,dest):
    a=[z for p in src for z in p]
    b=[z for p in dest for z in p]
    other=[z for z in range(m) if z not in a]
    remaining=[z for z in range(m) if z not in b]
    perm=dict(zip(a+other,b+remaining))
    return remap(q,m,axis,perm)
def transpose(q,m):
    def f(x):
        i,j=divmod(x,m); return edge(j,i,m)
    return {term(f(x),f(y)) for x,y in q}
def certificate(q,m,check_all=True):
    assert q and m>=4
    # transpose the argument if all terms occupy a single column each.
    if not any(len(set(coordinates(t,m,1)))==2 for t in q):
        q=transpose(q,m)
    a,b=next(coordinates(t,m,1) for t in q if len(set(coordinates(t,m,1)))==2)
    q=canonical(q,m,1,a,b)
    cp=((0,1),(2,3))
    r=double(q,m,1,cp)
    assert r=={t for t in q if cross(t,m,1,cp)} and r
    if not any(len(set(coordinates(t,m,0)))==2 for t in r):
        # A transvection from row a to row b creates a cross-row term.
        a=next(iter(r))[0]//m
        b=(a+1)%m
        rr=set()
        def image(x):
            i,j=divmod(x,m)
            return (x,edge(b,j,m)) if i==a else (x,)
        for x,y in r:
            for u in image(x):
                for v in image(y): toggle(rr,term(u,v))
        assert any(len(set(coordinates(t,m,0)))==2 for t in rr)
        r=rr
    a,b=next(coordinates(t,m,0) for t in r if len(set(coordinates(t,m,0)))==2)
    r=canonical(r,m,0,a,b)
    rp=((0,1),(2,3)); w=double(r,m,0,rp)
    assert w=={t for t in r if cross(t,m,0,rp)} and w
    pairs=[(2*i,2*i+1) for i in range(m//2)]
    n=0; used=set()
    for rows in combinations(pairs,len(rp)):
        for cols in combinations(pairs,2):
            z=place(place(w,m,0,rp,rows),m,1,cp,cols)
            assert z and not (used&z)
            used|=z; n+=1
    b=m//2; C=b*(b-1)//2
    assert n==C*C
    return n
def wedge(a,b):
    q=set()
    for x in a:
        for y in b: toggle(q,term(x,y))
    return q
def run():
    rng=Random(20261207)
    for m in (4,5,6,8,12,20):
        N=m*m; cases=0; supports=0
        terms=list(combinations(range(N),2))
        sample=terms if m<=6 else rng.sample(terms,150)
        for z in sample:
            q={z}
            for axis in (0,1):
                assert double(q,m,axis,((0,1),(2,3)))==({z} if cross(z,m,axis,((0,1),(2,3))) else set())
            supports+=certificate(q,m); cases+=1
        for _ in range(30):
            a=[i for i in range(N) if rng.randrange(2)]
            b=[i for i in range(N) if rng.randrange(2)]
            q=wedge(a,b)
            if not q: continue
            supports+=certificate(q,m); cases+=1
        # nondecomposable minor and row-local quadratic families
        for q in ({term(edge(0,0,m),edge(1,1,m)),term(edge(0,1,m),edge(1,0,m))},
                  {term(edge(i,0,m),edge(i,1,m)) for i in range(m)},
                  {term(edge(0,i,m),edge(1,i,m)) for i in range(m)}):
            supports+=certificate(q,m); cases+=1
        b=m//2; bound=(b*(b-1)//2)**2
        print(f"PASS m={m} quadratic_cases={cases} independent_support_certificates={supports} uniform_orbit_floor={bound}")
    for m in (2,3,4):
        N=m*m
        for x in range(1<<N):
            y=1^(x&1); gates=0
            for j in range(1,N):
                y&=1^((x>>j)&1); gates+=1
            assert y==int(x==0) and gates==N-1
        print(f"PASS m={m} zero_matrix_circuit_all_inputs={1<<N} gates={N-1}")
if __name__=="__main__":
    assert __debug__
    run()
