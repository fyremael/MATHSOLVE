"""Exact differential tests of semantic continuation and rank commitments."""
from random import Random
from affine_continuation_sat import Circuit,solve,width
from affine_continuation_sat_replay import forced_order,brute,dense_basis
from semantic_continuation_sat import (plan,compile_branch,certificate,solve_schedule,
                                     original_values,recognize_two_pass,action_count)

def exhaustive_branches(c,order):
    pl=plan(c,order); U=pl[2]; n=c.n
    expect=[0]*(1<<len(U)); groups=0
    for x in range(1<<n):
        f,g=original_values(c,x)
        z=sum(((u&g).bit_count()&1)<<i for i,u in enumerate(U))
        expect[z]+=f
    ans,wit,peak,work,counts=solve_schedule(c,order,collect_counts=True)
    assert counts==expect and ans==sum(expect)
    assert (wit is None)==(ans==0)
    if wit is not None:assert c.evaluate(wit)
    b,w=certificate(c,order)
    assert peak<=1<<w
    for z in range(1<<b):
        q,pins=compile_branch(c,pl,z)
        assert max(width(q))==w
        # Stronger than counts: consistency iff original boundary
        # commitment; every surviving assignment has original output.
        for x in range(1<<n):
            f,g=original_values(c,x);v,h=original_values(q,x)
            accepted=all((h>>j&1)==p for j,p in pins.items())
            actual=sum(((u&g).bit_count()&1)<<i for i,u in enumerate(U))
            assert accepted==(z==actual)
            if accepted:assert f==v
            groups+=1
    return len(expect),groups

def changed_basis(c,rng):
    q=Circuit(c.n); cols=dense_basis(c.n,rng)
    def map_(a):
        z=a&1; z^=(a>>(c.n+1))<<(c.n+1)
        for i,b in enumerate(cols):
            if a>>(i+1)&1:z^=b
        return z
    for a,b in c.gates:q.AND(map_(a),map_(b))
    q.out=map_(c.out)
    return q

def rank_fixture(h):
    c=Circuit(2*h); bank=0; leaves=[]
    for i in range(h):
        x=1<<(2*i+1); y=x<<1
        leaves.append((x,y));bank^=c.AND(x,y)
    out=0
    for x,y in leaves:out^=c.AND(bank^x,y)
    c.out=out
    return c,list(range(h,2*h))+list(range(h))

def independent_parity_fixture(h):
    # Many deferred gate outputs enter only through one parity.
    # Consumers use a disjoint input block: low rank AND low raw overlap.
    c=Circuit(3*h); bank=0
    for i in range(h):
        bank^=c.AND(1<<(2*i+1),1<<(2*i+2))
    out=0
    for i in range(h):out^=c.AND(bank,1<<(2*h+i+1))
    c.out=out
    return c,list(range(h,2*h))+list(range(h))

def rank_fixture_count(h):
    # f = XOR_i [(P+a_i)b_i] = P(1+XOR_i b_i).
    D={(0,0):1}
    for _ in range(h):
        E={}
        for (p,b),m in D.items():
            for a in (0,1):
                for v in (0,1):
                    key=(p^(a&v),b^v)
                    E[key]=E.get(key,0)+m
        D=E
    return D.get((1,0),0)

def two_pass(n,rng):
    h=n//2; c=Circuit(n); state=0
    X=[1<<(i+1) for i in range(n)]
    # Same two-dimensional raw block but different bases per pass,
    # arbitrary affine bridge mixing all blocks, arbitrary affine feedback.
    for p in range(2):
        for i in range(h):
            a,b=X[2*i:2*i+2]
            if p:a,b=a^b,a
            a^=rng.randrange(2)^ (state if rng.randrange(2) else 0)
            b^=rng.randrange(2)^ (state if rng.randrange(2) else 0)
            state=c.AND(a,b)
        if p==0:
            state=c.AND(rng.getrandbits(n+1)^state,
                        rng.getrandbits(n+1)^(state if rng.randrange(2) else 0))
    c.out=state
    return c

def guard_controls():
    c=Circuit(1); c.AND(0,1);c.out=2
    # Free final output slot, but an impossible guard leaves no prefixes.
    assert solve(c,pins={0:1})[0]==0
    z,_,_,x=solve(c,pins={0:0});assert z==1 and x==1
    try: solve(c,pins={1:0})
    except ValueError:pass
    else:raise AssertionError("invalid pin")
    try: plan(c,[0,0])
    except ValueError:pass
    else:raise AssertionError("invalid schedule")
    # Recognition is sound but deliberately incomplete.
    q=forced_order(8);q.gates[0]=(q.gates[0][0]^8,q.gates[0][1])
    assert recognize_two_pass(q) is None
    print("PASS impossible guard, invalid schedule/pin and recognizer rejection")

def main():
    guard_controls()
    rng=Random(20261210); cases=branches=checks=0
    for n in range(0,7):
        for t in (0,1,3,5,8):
            for _ in range(8):
                c=Circuit(n)
                for j in range(t):c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
                c.out=rng.getrandbits(n+t+1)
                order=list(range(t));rng.shuffle(order)
                a,b=exhaustive_branches(c,order)
                cases+=1;branches+=a;checks+=b
    print("PASS arbitrary schedules",cases,"branch counts",branches,"pointwise consistency tests",checks)
    for n in (4,8,12,16,32,64,128,256):
        c=changed_basis(forced_order(n),rng)
        order=recognize_two_pass(c);assert order is not None
        b,w=certificate(c,order);z,x,p,k,_=solve_schedule(c,order)
        assert z==action_count(n) and b==1 and w==4 and p<=12
        if n<=16:assert z==brute(c)
        print("PASS recognized dense two pass",n,"rank",b,"width",w,"peak",p,"transitions",k)
    cases=0
    for n in (4,8,12,16,24,32):
        for _ in range(10):
            c=changed_basis(two_pass(n,rng),rng)
            order=recognize_two_pass(c);assert order is not None
            b,w=certificate(c,order);z,x,p,k,_=solve_schedule(c,order)
            assert b<=1 and w<=6
            if n<=12:assert z==brute(c)
            cases+=1
    print("PASS generalized recognized two pass",cases)
    for h in (2,4,8):
        c,order=rank_fixture(h)
        b,w=certificate(c,order);z,x,p,k,_=solve_schedule(c,order)
        assert b==1 and w==2*h and z==rank_fixture_count(h)==brute(c)
        print("PASS rank-one high-overlap negative control",h,"rank",b,"width",w,"peak",p,"transitions",k)
    for h in (16,32,64):
        c,order=rank_fixture(h)
        assert certificate(c,order)==(1,2*h)
    for h in (2,4,8,16,32,64):
        c,order=independent_parity_fixture(h)
        b,w=certificate(c,order);z,x,p,k,_=solve_schedule(c,order)
        expected=((4**h-2**h)//2)*2**(h-1)
        assert b==1 and w<=2 and z==expected
        if h<=4:assert z==brute(c)
        print("PASS independent many deferred gate values",h,"rank",b,"width",w,"peak",p,"transitions",k)
    for h in (2,4,8,16):
        c=Circuit(2*h); g=[c.AND(1<<(2*i+1),1<<(2*i+2)) for i in range(h)]
        c.out=0
        for i,v in enumerate(g):c.out^=c.AND(v,1<<(2*i+1))
        order=list(range(h,2*h))+list(range(h))
        assert certificate(c,order)[0]==h
    try: solve_schedule(forced_order(8),recognize_two_pass(forced_order(8)),max_rank=0)
    except OverflowError:pass
    else:raise AssertionError("rank cap")
    print("PASS full independent commitment rank and fail-closed cap")
if __name__=="__main__":main()
