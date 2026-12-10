"""Ranked deferred commitments: exact non-topological circuit counting.
Uses the affine-coset solver with immediate gate-output predicates.
"""
from affine_continuation_sat import Circuit, basis, solve_image, solve, width

def plan(c,order):
    t=len(c.gates); n=c.n
    if sorted(order)!=list(range(t)): raise ValueError("not a permutation")
    pos=[0]*t
    for i,j in enumerate(order): pos[j]=i
    late=[]
    for j in order:
        mask=sum(1<<k for k in range(t) if pos[k]>pos[j])
        late.append(tuple((a>>(n+1))&mask for a in c.gates[j]))
    U=basis(a for p in late for a in p)
    # Record coefficients for each deferred part; each is an actual
    # linear functional on original gate values.
    co=[tuple(solve_image(U,a) for a in p) for p in late]
    checks=[[] for _ in order]
    for i,u in enumerate(U):
        checks[max(pos[k] for k in range(t) if u>>k&1)].append((i,u))
    return tuple(order),tuple(late),U,tuple(co),tuple(tuple(v) for v in checks)

def compile_branch(c,pl,z):
    order,late,U,co,checks=pl
    if not 0<=z<1<<len(U): raise ValueError("invalid commitment")
    n=c.n; low=(1<<(n+1))-1
    out=Circuit(n); gp={}; pins={}
    def read(a):
        v=a&low; bits=a>>(n+1)
        while bits:
            l=bits&-bits; k=l.bit_length()-1; bits^=l
            v^=gp[k]
        return v
    for i,j in enumerate(order):
        a,b=c.gates[j]
        l,r=late[i]; u,v=co[i]
        gp[j]=out.AND(read(a^(l<<(n+1)))^((u&z).bit_count()&1),
                      read(b^(r<<(n+1)))^((v&z).bit_count()&1))
        for k,form in checks[i]:
            # (affine readout)*1 is only a check slot, not an extra
            # nonlinear computation; immediately discard mismatches.
            pins[len(out.gates)]=(z>>k)&1
            out.AND(read(form<<(n+1)),1)
    out.out=read(c.out)
    return out,pins

def certificate(c,order):
    pl=plan(c,order)
    b=len(pl[2]); q,_=compile_branch(c,pl,0)
    w=max(width(q))
    return b,w

def solve_schedule(c,order,cap=None,max_rank=None,collect_counts=False):
    pl=plan(c,order); b=len(pl[2])
    if max_rank is not None and b>max_rank: raise OverflowError("commitment rank cap")
    total=work=peak=0; witness=None; counts=[] if collect_counts else None
    for z in range(1<<b):
        q,pins=compile_branch(c,pl,z)
        ct,st,wt,x=solve(q,cap=cap,pins=pins)
        if collect_counts: counts.append(ct)
        total+=ct; work+=wt
        peak=max(peak,max(v[3] for v in st))
        if ct:
            assert x is not None
            f,g=original_values(c,x)
            assert f==1 and sum(((u&g).bit_count()&1)<<i for i,u in enumerate(pl[2]))==z
            if witness is None: witness=x
    return total,witness,peak,work,counts

def original_values(c,x):
    state=1|(x<<1)
    for j,(a,b) in enumerate(c.gates):
        state|=(((a&state).bit_count()&(b&state).bit_count())&1)<<(c.n+1+j)
    return (state&c.out).bit_count()&1,state>>(c.n+1)

def forced_schedule(n):
    h=n//2
    return [j for i in range(h) for j in (i,h+1+i)]+[h]

def action_count(n):
    """Independent semantic monoid count of the forced two-pass fixture.
    A one-bit map is encoded by f(0)+2 f(1); track first a and last b.
    """
    def apply(f,x): return (f>>x)&1
    def compose(f,g): return apply(f,apply(g,0))|apply(f,apply(g,1))<<1
    D={(2,0,0):1}
    for i in range(n//2):
        E={}
        for (F,first,last),mass in D.items():
            for a in (0,1):
                for b in (0,1):
                    g=(a&b)|(((a^1)&b)<<1)
                    key=(compose(g,F),a if i==0 else first,b)
                    E[key]=E.get(key,0)+mass
        D=E
    return sum(mass for (F,a,b),mass in D.items() if apply(F,apply(F,0)&(a^b)))

def recognize_two_pass(c):
    """Recognize direct-sum raw blocks, one live bit per pass, one bridge.
    No truth-table evaluation or supplied input-coordinate basis.
    Return a provably bounded schedule, or None (not a hardness claim).
    """
    t=len(c.gates); n=c.n
    if t<3 or t%2==0 or c.out!=1<<(n+t): return None
    h=(t-1)//2; low=(1<<n)-1
    if any((a|b)>>(n+1)&~((1<<(j-1)) if j else 0)
           for j,(a,b) in enumerate(c.gates)): return None
    blocks=[]
    for i in range(h):
        u=basis((a>>1)&low for a in c.gates[i])
        v=basis((a>>1)&low for a in c.gates[h+1+i])
        if len(basis(u+v))!=len(u) or len(u)!=len(v): return None
        blocks.extend(u)
    if len(basis(blocks))!=len(blocks): return None
    order=[j for i in range(h) for j in (i,h+1+i)]+[h]
    b,w=certificate(c,order)
    assert b<=1 and w<=6
    return order
