"""Exact finite residual Tate pairing certificate; standard Python only."""
from itertools import product
from pathlib import Path
import runpy

old=runpy.run_path(str(Path(__file__).with_name("11_53A1_RESIDUAL_LOCALIZATION_REPLAY.py")))
r=old["r"]
assert r==7
# Only degrees <=6 and <=5 are needed for the even and odd sums.
w=[0]*12
for n in range(3,len(w)):
    w[n]=(n==3)+w[n-1]-w[n-2]+sum(w[i]*w[n-i] for i in range(1,n))
A=sum(w[2*i]*2**i for i in range(4))
B=sum(w[2*i+1]*2**i for i in range(3))
assert A%16==4 and B%8==2
a,d=A//4,B//2
X=(d*pow(a,-1,8))**2+2*d*pow(a,-1,8)+4+4*d*pow(2*a*a-d*d,-1,8)
assert X%8==3
assert (X+2-6)%8==7
# Projection to Q2: norm(b/r)=2/r^3, square class -2.
assert pow(r,-3,8)==7
# Formula for (2^e u,2^f v)_2 for odd u,v.
def hilbert(e,u,f,v):
    return (-1)**(((u-1)*(v-1)//4+e*(v*v-1)//8+f*(u*u-1)//8)%2)
assert hilbert(1,7,0,7)==-1
# Direct finite norm exclusion, independent of the projection formula.
def mul(x,y):
    a,b=x;c,d=y
    return ((a*c-6*b*d)%8,(a*d+b*c+2*b*d)%8)
R=list(product(range(8),repeat=2))
alpha=(0,pow(r,-1,8))
norms=set()
for x in R:
    for y in R:
        v=mul(x,x);z=mul(alpha,mul(y,y))
        norms.add(tuple((i-j)%8 for i,j in zip(v,z)))
assert len(norms)==40 and (7,0) not in norms and (1,0) in norms
print("PASS: A mod16=4, B mod8=2, Xnorm mod8=3, quadratic unit=7, Hilbert sign=-1")
print("PASS: 4096 norm pairs, 40 distinct residues; 7 excluded, 1 included")
print("Scope: explicit residual direction, not actual Kato class identification.")
