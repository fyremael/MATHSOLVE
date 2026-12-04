#!/usr/bin/env python3
"""Exact finite arithmetic fixture for L018. No geometric proof by enumeration."""
from fractions import Fraction

def construct(T, q0):
    h = 12*T - 24
    c0 = (h + 6)//7
    c0 += (3*h-c0)%5
    # Three choices cover all even residues modulo six.
    # Select ell large enough for each resulting n6 to be positive.
    ell = 1
    while 2+2*q0*ell*ell < max(5*((7*(c0+5*i)-h)//5)+7*(c0+5*i) for i in range(3))+6:
        ell += 1
    s=2+2*q0*ell*ell
    for i in range(3):
        c=c0+5*i
        a=(7*c-h)//5
        if (s-5*a-7*c)%6==0:
            b=(s-5*a-7*c)//6
            break
    k=3*(s+2*T-2)
    q=36*q0*ell*ell
    counts={5:a,6:b,7:c}
    assert min(counts.values()) >= 0 and b >= 1
    assert k%6==0 and k>6*T and q==6*(k-6*T)
    assert sum(j*n for j,n in counts.items())==s
    assert sum(j*j*n for j,n in counts.items())==2*k-12
    assert sum(n*j*(k-j) for j,n in counts.items())==Fraction(k*k,3)-2*k*T+12
    assert 2*k-12*T==Fraction(q,3)
    return ell,k,q,counts

if __name__=="__main__":
    for t in range(3,101):
        T=t**4-4*t*t+2
        for q0 in (1,2,3,5,7,11,13):
            construct(T,q0)
    print("686 exact finite arithmetic cases passed")
    print("T=47, q0=1:",construct(47,1))
