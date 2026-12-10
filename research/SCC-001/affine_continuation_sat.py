"""Exact #SAT for ordered AND/XOR histories by future affine cosets.

Circuit operands and output are bit masks: bit 0 constant, next n bits
inputs, then chronological AND outputs. No semantic SAT oracle.
"""

def basis(vectors):
    """Low-pivot echelon basis, ordered by increasing pivot."""
    b={}
    for v in vectors:
        while v:
            p=(v&-v).bit_length()-1
            if p in b: v^=b[p]
            else: b[p]=v; break
    return tuple(b[p] for p in sorted(b))

def reduce_coset(v,b):
    for x in b:
        if v&(x&-x): v^=x
    return v

def span(b):
    v=[0]
    for x in b: v += [u^x for u in v]
    return v

class Circuit:
    def __init__(self,n):
        self.n=n; self.gates=[]; self.out=0
    def AND(self,a,b):
        assert 0<=a<1<<(1+self.n+len(self.gates))
        assert 0<=b<1<<(1+self.n+len(self.gates))
        self.gates.append((a,b))
        return 1<<(self.n+len(self.gates))
    def evaluate(self,x):
        z=1|(x<<1)
        for j,(a,b) in enumerate(self.gates):
            z|=(((a&z).bit_count()&(b&z).bit_count())&1)<<(1+self.n+j)
        return (z&self.out).bit_count()&1

def compile_rows(c):
    n=c.n; t=len(c.gates); rows=[z for p in c.gates for z in p]+[c.out]
    assert 0<=c.out<1<<(n+t+1)
    cols=[sum(((z>>j)&1)<<i for i,z in enumerate(rows)) for j in range(n+t+1)]
    return cols[0],cols[1:n+1],cols[n+1:]

def solve_image(columns,target):
    """Recover a preimage of target under a binary linear column map."""
    piv={}
    for i,v in enumerate(columns):
        x=1<<i
        while v:
            k=(v&-v).bit_length()-1
            if k in piv:
                u,y=piv[k]; v^=u; x^=y
            else: piv[k]=(v,x); break
    x=0
    while target:
        k=(target&-target).bit_length()-1
        if k not in piv: raise AssertionError("unrealizable prefix witness")
        u,y=piv[k]; target^=u; x^=y
    return x

def solve(c,cap=None,observe=None,pins=None):
    """Returns exact count, cut stats, transitions and witness. Optional
    pins maps chronological gate indices to required output bits.
    Mismatches are discarded before merging; no effect on rank certificate.
    """
    n=c.n; t=len(c.gates)
    pins={} if pins is None else dict(pins)
    if any(not 0<=j<t or v not in (0,1) for j,v in pins.items()): raise ValueError('invalid gate pin')
    a,M,F=compile_rows(c); W=basis(M)
    states=[(reduce_coset(a,W),1,0,0)]
    r=0; work=0; stats=[]
    for i in range(t+1):
        suffix=[v>>(2*i) for v in M+F[:i]]
        q=len(basis(suffix))-len(W)
        w=min(r,q)
        mass_total=sum(row[1] for row in states)
        assert len(states)<=1<<w and mass_total<=1<<r
        if not pins: assert mass_total==1<<r
        stats.append((r,q,w,len(states)))
        if observe is not None: observe(i,W,{key:mass for key,mass,_,_ in states})
        if cap is not None and len(states)>cap: raise OverflowError("state cap")
        if i==t:
            # All possible final raw output extensions are equally frequent.
            if W:
                assert W==(1,)
                total=sum(row[1] for row in states)<<(n-r-1)
                selected=states[0] if states else None
            else:
                selected=next((row for row in states if row[0]==1),None)
                total=(selected[1]<<(n-r)) if selected else 0
            witness=None
            if total:
                _,_,prefix,offset=selected
                raw=prefix|((1^((offset>>(2*t))&1))<<(2*t))
                witness=solve_image(M,raw^a)
                assert c.evaluate(witness)==1
                if pins:
                    state=1|(witness<<1)
                    for j,(u,v) in enumerate(c.gates):
                        bit=((u&state).bit_count()&(v&state).bit_count())&1
                        assert j not in pins or bit==pins[j]
                        state|=bit<<(n+1+j)
            return total,stats,work,witness
        head=tuple(x for x in W if x&3 and (x&-x)<4)
        tail=tuple(x>>2 for x in W if (x&-x)>=4)
        assert tail==basis(tail)
        r+=len(head)
        choices=span(head); shift=F[i]>>(2*i+2)
        transitions=[]
        for v,mass,prefix,offset in states:
            for u in choices:
                z=v^u
                pair=z&3; g=int(pair==3)
                work+=1
                if i in pins and g!=pins[i]: continue
                key=reduce_coset((z>>2)^(shift if g else 0),tail)
                raw_pair=pair^((offset>>(2*i))&3)
                transitions.append((key,mass,prefix|(raw_pair<<(2*i)),offset^(F[i] if g else 0)))
        # Deterministic comparison sort: no assumed constant-time hashing
        # for an exponentially large state dictionary.
        transitions.sort(key=lambda row: row[0])
        states=[]
        for key,mass,prefix,offset in transitions:
            if states and states[-1][0]==key:
                _,old,p,o=states[-1]
                states[-1]=(key,old+mass,p,o)
            else:
                states.append((key,mass,prefix,offset))
                if cap is not None and len(states)>cap: raise OverflowError("state cap")
        W=tail
    raise AssertionError("unreachable")

def count(c,cap=None,observe=None):
    """Compatible count-only interface; solve also returns a SAT witness."""
    return solve(c,cap,observe)[:3]

def width(c):
    """Polynomial-time upper bound without enumerating states."""
    _,M,F=compile_rows(c); W=basis(M); r=0; ans=[]
    for i in range(len(c.gates)+1):
        q=len(basis(v>>(2*i) for v in M+F[:i]))-len(W)
        ans.append(min(r,q))
        r+=sum((v&-v)<4 for v in W)
        W=tuple(v>>2 for v in W if (v&-v)>=4)
    return ans
