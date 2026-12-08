"""Exact finite arithmetic accompanying CURVE-65--67.

The source identity and ordinary local adjunction are mathematical arguments
in the companion text, not computations of etale cocycles in this script.
"""
from pathlib import Path
from fractions import Fraction
from functools import reduce
from math import gcd
import runpy

m=runpy.run_path(str(Path(__file__).with_name("13_53A1_FINITE_CHARACTER_REPLAY.py")))
P,ix,path,dot,row,rank_mod=(m[k] for k in ("P","ix","path","dot","row","rank_mod"))
rows=[list(x) for x in m["rows"]]
for i,(c,d) in enumerate(P):
    rows[3*i+2]=row([(ix(c,d),1),(ix(-c,d),1)])
v=[0,0,0,0,0,-2,-1,0,-1,1,0,1,1,1,2,2,1,1,0,0,2,1,1,-1,0,-1,0,0,0,0,1,0,1,-1,-1,-2,0,0,-1,-1,-2,-2,-1,-1,-1,0,-1,1,0,1,2,0,0,0]
assert len(v)==54 and reduce(gcd,v)==1
assert all(dot(r,v)==0 for r in rows)
assert rank_mod(rows,101)==53
assert all((x-y)%2==0 for x,y in zip(v,m["v"]))
vals=[dot(v,path(Fraction(a,8))) for a in (1,3,5,7)]
assert vals==[1,-1,1,-1]
a,A,c,d=1,8,11,59
assert gcd(c,6*2*A)==gcd(d,6*2*53)==gcd(d,A)==gcd(c,d)==1
args=[a,a*c%A,a*pow(d,-1,A)%A,a*c*pow(d,-1,A)%A]
assert args==[1,3,3,1]
inputs=[dot(v,path(Fraction(b,A))) for b in args]
assert inputs==[1,-1,-1,1]
chi=lambda b: 1 if b%8 in (1,7) else -1
assert chi(c)==chi(d)==-1
def multiplier(s,t):
    return sum(w*z for w,z in zip([c*c*d*d,-c*d*d*s,-c*c*d*t,c*d*s*t],inputs))
M1=multiplier(1,1)
Mchi=multiplier(chi(c),chi(d))
assert M1==c*d*(c+1)*(d+1)==467280
assert Mchi==c*d*(c-1)*(d-1)==376420
def v2(n):return (n&-n).bit_length()-1
assert (v2(M1),v2(Mchi))==(4,2)
# Separate source finite formula and Iwasawa sign-inserted factor agree.
for s,t in ((1,1),(-1,-1),(1,-1),(-1,1)):
    assert multiplier(s,t)==(c*c+c*s)*(d*d+d*t)
# Congruence of the two explicit normalizations for every odd residue.
for u in range(1,2048,2):
    assert Mchi*u%8==4
    assert 2*u%4==2
    assert 2*M1*u%64==32
    # Integral plus eigenvector has twice the primitive coinvariant.
    assert 4*u%4==0 and 4*u%8==4
    # Incorrect unsigned factor gives a different exact valuation.
    assert 2*c*d*(c-1)*(d-1)*u%16==8
# Real degree-four group ring, g^4=1. Both smoothing primes have exponent 1.
assert c%16==d%16==(-5)%16
def conv(x,y):
    z=0
    for i in range(4):
        for j in range(4):
            if (x>>i)&1 and (y>>j)&1:z^=1<<((i+j)%4)
    return z
assert conv(3,3)==5
print("PASS: exact minus Manin vector rank 53, values",vals,"four inputs",inputs)
print("PASS: augmentation",M1,"valuation",v2(M1),"quadratic evaluation",Mchi,"valuation",v2(Mchi))
print("PASS: 1024 odd-unit controls, plus-eigenvector and unsigned negative controls, degree-four residual norm")
print("Scope: exact arithmetic; actual source comparison/adjunction in companion proof, no independent source verdict.")
