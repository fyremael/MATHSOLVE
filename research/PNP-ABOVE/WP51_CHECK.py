"""Finite controls for adaptive sparse support, tight scans, dense shortcut."""
from random import Random
rng=Random(291126)
def answer(T,x):
    while isinstance(T,tuple):
        Q,y,n=T
        T=y if x in Q else n
    return T
def mass(T):
    return len(T[0])+mass(T[2]) if isinstance(T,tuple) else 0
def depth(T):
    return 1+max(depth(T[1]),depth(T[2])) if isinstance(T,tuple) else 0
def tree(N,k,d):
    if not d or rng.randrange(5)==0:
        return rng.randrange(N)
    Q=frozenset(rng.sample(range(N),rng.randrange(min(k,N)+1)))
    return Q,tree(N,k,d-1),tree(N,k,d-1)
def scan(N):
    T=N-1
    for x in reversed(range(N-1)):
        T=frozenset([x]),x,T
    return T
def coord(N,n,b=0,g=0):
    if b==n: return g
    return (frozenset(x for x in range(N) if x>>b&1),
            coord(N,n,b+1,g|(1<<b)),coord(N,n,b+1,g))
checks=0
for n in range(1,8):
    N=2**n
    for k in (0,1,2,4,8):
        for _ in range(64):
            T=tree(N,k,6)
            s=sum(answer(T,x)==x for x in range(N))
            assert s<=mass(T)+1<=k*depth(T)+1
            checks+=1
    T=scan(N)
    assert depth(T)==N-1 and all(answer(T,x)==x for x in range(N))
    T=coord(N,n)
    assert depth(T)==n and all(answer(T,x)==x for x in range(N))
print(f"PASS {checks} adaptive trees; 7 tight scans; 7 dense-coordinate controls")
