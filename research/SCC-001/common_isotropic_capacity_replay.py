"""Exact finite fixture for common isotropic capacity. No circuit search."""
from itertools import combinations

N = 6
PAIRS = list(combinations(range(N), 2))
FORMS = (16516, 1344, 2305)

def q(mask, x):
    return sum((x>>i&1)*(x>>j&1) for bit,(i,j) in enumerate(PAIRS)
               if mask>>bit&1) & 1

def polar(mask, x, y):
    return q(mask,x^y)^q(mask,x)^q(mask,y)

def span3(a,b,c):
    return tuple(sorted((a,b,c,a^b,a^c,b^c,a^b^c)))

spaces={span3(a,b,c) for a,b,c in combinations(range(1,64),3) if a^b!=c}
assert len(spaces)==63*62*60//(7*6*4)==1395
assert all(polar(f,1,4)==0 for f in FORMS)
ranks=[]
for s in range(1,8):
    f=0
    for j in range(3):
        if s>>j&1:
            f^=FORMS[j]
    assert f
    rad=sum(all(polar(f,u,1<<j)==0 for j in range(6)) for u in range(64))
    assert rad>0 and rad&(rad-1)==0
    ranks.append(6-(rad.bit_length()-1))
assert ranks==[4,4,6,4,6,4,6],ranks

tests=0
for space in sorted(spaces):
    a,b=space[:2]
    c=next(x for x in space if x not in (a,b,a^b))
    assert any(polar(f,u,v) for f in FORMS for u,v in [(a,b),(a,c),(b,c)])
    basis=(a,b,c)
    uvals=[]
    for x in range(8):
        v=0
        for j in range(3):
            if x>>j&1:v^=basis[j]
        uvals.append(v)
    remaining=set(range(64))
    while remaining:
        x=min(remaining)
        cell=[x^u for u in uvals]
        remaining.difference_update(cell)
        for f in FORMS:
            rad=sum(all(polar(f,u,v)==0 for v in basis) for u in uvals)
            rank=3-(rad.bit_length()-1)
            assert rank%2==0
            for l in range(8):
                corr=sum((-1)**(q(f,y)^((l&i).bit_count()&1)) for i,y in enumerate(cell))
                assert corr*corr*2**rank<=64
                tests+=1

for x in range(64):
    z=[x>>j&1 for j in range(6)]
    a=z[0]*z[3];b=z[4]*(z[1]^z[5])
    c=z[1]*(z[3]^z[5]);d=z[2]*z[4]
    e=z[0]*z[1];f=(z[1]^z[2])*z[5]
    assert (a^b,c^d,e^f)==tuple(q(m,x) for m in FORMS)
print(f"PASS spaces={len(spaces)} common3=0; ranks={ranks}; correlation_checks={tests}; upper_bound_inputs=64")
