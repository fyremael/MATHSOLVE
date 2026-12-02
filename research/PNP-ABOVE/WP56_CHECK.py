"""Exact finite and symbolic controls for invariant certificates."""
from itertools import product

def reachable(T, initial):
    R=set(initial)
    while True:
        new=R | {T[s] for s in R}
        if new==R:
            return R
        R=new

def finite_control():
    states=range(4)
    subsets=[{s for s in states if mask>>s&1} for mask in range(16)]
    safe_cases=unsafe_cases=0
    for T in product(states,repeat=4):
        for initial in subsets:
            R=reachable(T,initial)
            g=[int(s not in R) for s in states]
            assert all(g[s]==0 for s in initial)
            assert all(g[T[s]]==g[T[s]]*g[s] for s in states)
            for bad in subsets:
                obs=[int(s in bad) for s in states]
                membership=all(obs[s]==obs[s]*g[s] for s in states)
                assert membership==(not bool(R & bad))
                if membership:
                    safe_cases+=1
                else:
                    unsafe_cases+=1
    print(f"PASS 256 transitions; 65536 initial/bad-set pairs; {safe_cases} safe, {unsafe_cases} unsafe")

# Sparse multilinear polynomials in the Boolean ring over F2.
# A monomial is its support bitmask; a polynomial is the set of monomials
# having coefficient 1. Products use x_i^2=x_i; sums use XOR.
def add(a,b): return a ^ b
def mul(a,b):
    out=set()
    for x in a:
        for y in b:
            z=x|y
            if z in out: out.remove(z)
            else: out.add(z)
    return out

def sum_poly(ps):
    ans=set()
    for p in ps: ans=add(ans,p)
    return ans

def symbolic_control():
    n=65
    X=[{1<<i} for i in range(n)]
    g=sum_poly(X)
    obs={(1<<n)-1}
    # Arbitrary state-dependent pair flips preserve parity.
    # Initial states satisfy g=0, and the all-ones state has odd parity.
    # Check identities symbolically over all 2^65 states.
    checked=0
    for i in range(n):
        j=(i+1)%n
        control=mul(X[(i+2)%n],X[(i+3)%n])
        T=X.copy()
        T[i]=add(T[i],control)
        T[j]=add(T[j],control)
        assert sum_poly(T)==g
        checked+=1
    assert mul(g,obs)==obs
    # Negative control: one unpaired toggle changes parity.
    T=X.copy()
    T[0]=add(T[0],{0})
    assert sum_poly(T)!=g
    # An affine invariant cannot separate the origin and both unit
    # vectors from (1,1); the degree-two generator does.
    pts=(0,1,2)
    assert not any(
        all((1-((a & s).bit_count()%2))==b for s in pts)
        and ((1-((a & 3).bit_count()%2))!=b)
        for a in range(4) for b in (0,1)
    )
    print(f"PASS {checked} nonlinear parity-preservation identities; all-ones exclusion; broken-update and affine-span controls; 2^{n} states represented symbolically")

if __name__=="__main__":
    finite_control()
    symbolic_control()
