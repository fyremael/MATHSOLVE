"""Exact small-cube author-side replay of common-history affine refinement."""
from itertools import combinations
from collections import Counter

N = 5
SIZE = 1 << N
ALL = (1 << SIZE) - 1

def parity(x):
    return x.bit_count() & 1

def mask(points):
    return sum(1 << x for x in points)

def table(terms):
    return mask(x for x in range(SIZE) if sum((x & m) == m for m in terms) % 2)

def points(m):
    return [x for x in range(SIZE) if m >> x & 1]

def affine_patterns(cell):
    # All restrictions of ambient affine functions, independently of direction basis.
    return {mask(x for x in points(cell) if parity(a & x) ^ b)
            for a in range(SIZE) for b in range(2)}

def geometry():
    dirs = {frozenset((0,a,b,a^b,c,a^c,b^c,a^b^c))
            for a,b,c in combinations(range(1,SIZE),3) if c != a^b}
    assert len(dirs) == 155
    flats = {mask(p ^ x for x in w) for w in dirs for p in range(SIZE)}
    assert len(flats) == 620
    hs = [mask(x for x in range(SIZE) if parity(a & x) == 0)
          for a in range(1,SIZE)]
    splits = {h: [(p,h^p) for p in flats if p & h == p and p < (h^p)
                  and (h^p) in flats] for h in hs + [ALL^h for h in hs]}
    assert len(splits) == 62 and all(len(s)==15 for s in splits.values())
    return flats,hs,splits

def check(terms, expected, witness):
    f = table(terms)
    flats,hs,splits = geometry()
    costs = {p:min(((f & p)^a).bit_count() for a in affine_patterns(p))
             for p in flats}
    good = sorted(p for p in flats if costs[p]==0)
    covered=0
    for p in good:
        covered |= p
        # Independent direct second-difference check within each flat.
        x0=points(p)[0]
        w=[x^x0 for x in points(p)]
        assert all(((f>>x0)^(f>>(x0^u))^(f>>(x0^v))^(f>>(x0^u^v)))&1==0
                   for u in w for v in w)
    covers=[ps for ps in combinations(good,4) if (ps[0]|ps[1]|ps[2]|ps[3])==ALL]
    # Equal cell sizes imply that every such cover is disjoint.
    costs_h={h:min(costs[p]+costs[q] for p,q in sp) for h,sp in splits.items()}
    root=min(costs_h[h]+costs_h[ALL^h] for h in hs)
    # Independent count of legal full-depth two-split refinement trees.
    good_h=sum(v==0 for v in costs_h.values())
    exact_trees=sum(sum(costs[p]+costs[q]==0 for p,q in splits[h])*
                    sum(costs[p]+costs[q]==0 for p,q in splits[ALL^h]) for h in hs)
    walsh=[sum((-1)**((f>>x&1)^parity(a&x)) for x in range(SIZE))
           for a in range(SIZE)]
    import math
    divisor=math.gcd(*walsh)
    got=(f,len(good),covered.bit_count(),len(covers),good_h,exact_trees,divisor,root)
    assert got==expected,(got,expected)
    assert all(witness(*[(x>>i)&1 for i in range(N)])==(f>>x&1)
               for x in range(SIZE))
    print("PASS",hex(f),"good_flats",len(good),"covered",covered.bit_count(),
          "disjoint_partitions",len(covers),"refinable_hyperplanes",good_h,
          "exact_trees",exact_trees,"Walsh_gcd",divisor,"tree_error_entries",root)
    if covers:
        print("example partition:", [hex(p) for p in covers[0]])
    print("hyperplane minimum error histogram:",dict(sorted(Counter(costs_h.values()).items())))
    return got

def first(a,b,c,d,e):
    g1=c*e; g2=c*d; g3=(a^g1)*(b^g2); g4=g1*d
    return g3^g4

def second(a,b,c,d,e):
    g1=(a^d)*(b^c); g2=a*b; g3=c*d; g4=e*(g2^g3)
    return g1^g3^g4

if __name__=="__main__":
    assert __debug__
    check((3,13,22),(0xe8482888,34,32,0,1,0,4,4),first)
    check((3,5,10,19,28),(0x9ca0e428,20,32,5,0,0,8,4),second)
