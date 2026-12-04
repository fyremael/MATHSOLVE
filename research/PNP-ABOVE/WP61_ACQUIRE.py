"""Exact polynomial observable closure over QQ; no sampled regression.

Input: explicit polynomial transition, requested output polynomials.
Output: a basis, Koopman row matrix and output readout matrix, or
an unresolved resource-limit result. Verify independently by identities.
SymPy 1.14.0 was used for the retained controls.
"""
from dataclasses import dataclass
import sympy as s

class Limit(Exception):
    pass

@dataclass
class Certificate:
    basis: list
    K: s.Matrix
    readout: s.Matrix

def poly(e, variables):
    return s.Poly(e, *variables, domain=s.QQ)

def pullback(p, F, cap):
    # Conservative degree precheck; a cap hit is NOT nonexistence.
    ds = [max(0, f.total_degree()) for f in F]
    if any(sum(i*d for i,d in zip(m,ds)) > cap for m,c in p.terms() if c):
        raise Limit("degree")
    out = poly(0, p.gens)
    for m,c in p.terms():
        if not c:
            continue
        t = poly(c, p.gens)
        for f,i in zip(F,m):
            if i:
                t *= f**i
        out += t
    return out

def reduce(p, basis):
    coords = []
    for b in basis:
        k = p.coeff_monomial(b.monoms()[0])
        coords.append(k)
        p -= k*b
    return p, coords

def acquire(F, requested, rank_cap=32, degree_cap=32):
    basis = []
    def insert(p):
        if p.total_degree() > degree_cap:
            raise Limit("degree")
        rem,_ = reduce(p,basis)
        if not rem.is_zero:
            if len(basis) >= rank_cap:
                raise Limit("rank")
            basis.append(rem.mul_ground(1/rem.LC()))
    for p in requested:
        insert(p)
    i=0
    while i < len(basis):
        insert(pullback(basis[i], F, degree_cap))
        i += 1
    def row(p):
        rem,coords = reduce(p,basis)
        assert rem.is_zero
        return coords
    return Certificate(basis, s.Matrix([row(pullback(b,F,degree_cap)) for b in basis]),
                       s.Matrix([row(p) for p in requested]))

def verify(F, requested, cert, degree_cap=32):
    """Separate exact coefficient checker; does not invoke acquire/reduce."""
    d = len(cert.basis)
    if not d or cert.K.shape != (d,d) or cert.readout.shape != (len(requested),d):
        return False
    if any(b.gens != F[0].gens or b.domain != s.QQ for b in cert.basis):
        return False
    if any(not isinstance(q,s.Rational) for q in list(cert.K)+list(cert.readout)):
        return False
    try:
        targets = [pullback(b,F,degree_cap) for b in cert.basis] + requested
        rows = cert.K.col_join(cert.readout)
        for i,p in enumerate(targets):
            rhs = poly(0,p.gens)
            for j,b in enumerate(cert.basis):
                rhs += b.mul_ground(rows[i,j])
            if p.as_dict() != rhs.as_dict():
                return False
    except Limit:
        return False
    return True

def fast_apply(K,v,n):
    """Binary powering; counts exact matrix products, not bit operations."""
    count=0
    while n:
        if n & 1:
            v=K*v
            count+=1
        n//=2
        if n:
            K=K*K
            count+=1
    return v,count

def run(cert, values, n):
    v=s.Matrix([p.eval(dict(zip(p.gens,values))) for p in cert.basis])
    z,count=fast_apply(cert.K,v,n)
    return tuple(cert.readout*z),count

def tests():
    r,a,z=s.symbols('r a z')
    v=(r,a,z)
    F=[poly(p,v) for p in (r-1,a+1,z+2*r+2*a+12)]
    req=[poly(p,v) for p in v]
    c=acquire(F,req)
    assert verify(F,req,c)
    assert len(c.basis)==4
    cases=0
    for R in range(16):
        for A in range(16):
            for d in range(R+1):
                out,_=run(c,(R,A,0),d)
                assert out==(R-d,A+d,d*(2*(R+A)+12))
                cases+=1
    print("native closure basis", [str(p.as_expr()) for p in c.basis])
    print("native augmented operator", c.K.tolist())
    print("native arithmetic cases",cases)
    for e in (128,256,512,1024):
        R=2**e
        out,k=run(c,(R,3,0),R)
        assert out==(0,R+3,R*(2*(R+3)+12))
        print("native huge",e,"rank",len(c.basis),"products",k)
    # Exact nonlinear triangular maps, not native source semantics.
    x,y,z=s.symbols('x y z')
    v=(x,y,z)
    req=[poly(p,v) for p in v]
    total=0
    for p in range(2,7):
        for b in (1,2):
            F=[poly(q,v) for q in (x+y**p,y+b,z+x)]
            c=acquire(F,req)
            assert verify(F,req,c)
            assert len(c.basis)==p+3
            for X in (0,2,5):
                for Y in (0,1,3):
                    old=(X,Y,0)
                    for n in range(12):
                        assert run(c,(X,Y,0),n)[0]==old
                        u,w,t=old
                        old=(u+w**p,w+b,t+u)
                        total+=1
            bad=Certificate(c.basis,c.K.copy(),c.readout.copy())
            bad.K[0,0]+=1
            assert not verify(F,req,bad)
            bad=Certificate(c.basis,c.K.copy(),c.readout.copy())
            bad.readout[0,0]+=1
            assert not verify(F,req,bad)
            print("nonlinear",p,b,"rank",len(c.basis))
    print("nonlinear arithmetic cases",total,"tampered certificates rejected",20)
    F=[poly(q,v) for q in (x+y**2,y+1,z+x)]
    c=acquire(F,req)
    for e in (128,256,512,1024):
        n=2**e
        out,k=run(c,(0,0,0),n)
        assert out==(n*(n-1)*(2*n-1)//6,n,n*(n-1)**2*(n-2)//12)
        print("nonlinear huge",e,"rank",len(c.basis),"products",k)
    try:
        acquire([poly(x*x,v),poly(y,v),poly(z,v)],req,degree_cap=32)
        raise AssertionError("uncapped squaring")
    except Limit as e:
        print("unresolved squaring:",e)
    print("PASS")

if __name__=="__main__":
    tests()
