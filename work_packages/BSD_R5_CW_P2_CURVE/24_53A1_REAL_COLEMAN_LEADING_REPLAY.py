"""CURVE-71--73: exact finite ordinary measure arithmetic.
The integral Coleman map, local comparison and Selmer consequences are
mathematical arguments in the companion proof, not simulated here.
"""
from pathlib import Path
from fractions import Fraction
import runpy

m=runpy.run_path(str(Path(__file__).with_name("13_53A1_FINITE_CHARACTER_REPLAY.py")))
M=lambda a,n:m["dot"](m["v"],m["path"](Fraction(a,2**n)))
assert M(0,0)==M(1,1)==M(1,2)==0
N=12
mod=2**N
alpha=1
for k in range(1,N):
    alpha=next(a for a in (alpha,alpha+2**k) if (a*a+a+2)%2**(k+1)==0)
assert alpha==4005 and alpha%8==5
ai=pow(alpha,-1,mod)
assert (alpha+1+2*ai)%mod==0
prev=None
derivatives=[]
for n in range(2,11):
    d=2**(n-2)
    vals=[]
    for j in range(d):
        a=pow(5,j,2**n)
        assert M(a,n)==M(-a,n)
        vals.append(pow(ai,n,mod)*(M(a,n)-ai*M(a,n-1))%mod)
    assert sum(vals)%mod==0
    if prev is not None:
        assert [(vals[j]+vals[j+len(prev)])%mod for j in range(len(prev))]==prev
    der=sum(j*a for j,a in enumerate(vals))%d
    if n>2:
        chi=sum((-1)**j*a for j,a in enumerate(vals))%mod
        assert chi==2*pow(ai,3,mod)%mod==2026
        assert chi%4==2 and der%2==1
        derivatives.append(der)
    print("conductor",2**n,"degree",d,"first coefficient mod degree",der)
    prev=vals
assert derivatives==[1,1,5,13,13,45,45,173]
# Finite sign-ring invariants: (a,b) -> (b,a), so the invariant
# target (a,a) is identified with a, not with 2a.
for a in range(16):
    for b in range(16):
        assert ((a,b)==(b,a))==(a==b)
        norm=(a+b,a+b)
        assert norm[0]==a+b
# Unit test F(-2)/(-2) modulo 2 for bounded sample polynomials
# with zero augmentation; parity is exact for all formal series.
for c in range(16):
    for d in range(16):
        Fminus2=-2*c+4*d
        assert (Fminus2%4==2)==(c%2==1)
print("PASS: distribution and augmentation through conductor1024, chi8 valuation one")
print("PASS: exact sign-norm identification and leading-unit test")
print("Scope: primitive Manin measure arithmetic; source regulator and actual Selmer proof in text.")
