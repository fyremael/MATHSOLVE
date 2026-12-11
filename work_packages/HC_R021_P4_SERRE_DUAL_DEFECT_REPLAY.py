"""Finite exact replay of the exterior trace pairing in L089; not a geometry proof."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations

def wedge(A, B):
    out = defaultdict(F)
    for a, c in A.items():
        for b, d in B.items():
            if not a & b:
                parity = sum((b & ((1 << i)-1)).bit_count()
                             for i in range(8) if a >> i & 1)
                out[a | b] += c*d*(-1)**parity
    return {k:v for k,v in out.items() if v}

def op(i, A):
    if i < 4:
        return wedge({1 << (i+4):1}, A)
    j = i-4
    return {m ^ (1 << j):v*(-1)**((m & ((1 << j)-1)).bit_count())
            for m,v in A.items() if m >> j & 1}

def act(ij, A):
    for i in reversed(ij):
        A = op(i, A)
    return A

def rank(A):
    A = [list(map(F, r)) for r in A]
    p = 0
    for j in range(len(A[0])):
        k = next((i for i in range(p, len(A)) if A[i][j]), None)
        if k is None:
            continue
        A[p], A[k] = A[k], A[p]
        t = A[p][j]
        A[p] = [x/t for x in A[p]]
        for i in range(len(A)):
            if i != p and A[i][j]:
                t = A[i][j]
                A[i] = [x-t*y for x,y in zip(A[i], A[p])]
        p += 1
    return p

basis = list(combinations(range(8), 2))
D = {(1 << i) | (1 << (i+4)):1 for i in range(4)}
for a, q in [(F(1,2), F(3)), (F(2,3), F(5,7)), (F(1,7), F(11))]:
    b = 1/a
    H = {m:(a if i<2 else b) for i,m in enumerate(D)}
    beta = D | {m:-q*v/6 for m,v in wedge(wedge(H,H), H).items()}
    images = [act(x, beta) for x in basis]
    gram = [[act(y, z).get(240,0) for y in basis] for z in images]
    assert gram == [list(x) for x in zip(*gram)]
    assert rank(gram) == 20
    assert rank([[v.get(m,0) for m in range(256)] for v in images]) == 20
    relations = []
    for i in (0,2):
        relations += [{(i,i+4):1}, {(i+1,i+5):1},
                      {(i,i+5):1,(i+1,i+4):1},
                      {(i+4,i+5):1,(i,i+1):q*(a if i==0 else b)}]
    coords = [[r.get(x,0) for x in basis] for r in relations]
    assert rank(coords) == 8
    for r in coords:
        assert all(sum(x*y for x,y in zip(r,col)) == 0 for col in zip(*gram))
    print(f"a={a} b={b} q={q}: trace rank20; eight independent radical directions")
print("PASS: exact exterior trace pairing fixtures; no continuum certification")
