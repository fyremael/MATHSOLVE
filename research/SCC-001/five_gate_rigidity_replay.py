"""Exact base correction certificate and integer singular-spectrum bounds."""
from collections import Counter
from itertools import product
from random import Random
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from direct_sum_acquisition_replay import sets, tr, parity, rank, real
from fourier_fibre_replay import require
from selector_acquisition_replay import lin
from translation_bank_replay import formal_gates
from fourier_fibre_replay import walsh
from target_ideal_replay import Space

def correction(rows,cols,positive=False):
    V=[tr(parity(a&c) for a in rows) for c in range(64)]
    inv={v:c for c,v in enumerate(V)}
    require(len(inv)==64 and V[0]==0,"faithful visible coefficient bank")
    triples=Counter();checks=0
    for q in range(1,64):
        U=[(u,inv[V[u]&V[q]]) for u in range(1,64) if V[u]&V[q] in inv]
        for u,uq in U:
            for v,vq in U:
                if u>=v:continue
                d=rank((u,v,q,uq,vq))
                if d<4:continue
                triples[d]+=1
                for t in range(64):
                    W={0}
                    for z in (u,v,q,t,uq,vq):W|={x^z for x in W}
                    if len(W)<32:continue
                    for ci in (0,1):
                        base=set()
                        for z in range(16):
                            U0,V0,Q,T=(z>>i&1 for i in range(4))
                            base.add((u*(V0&(Q^ci)))^(v*(U0&(Q^ci)))^(q*T)^(t*Q)^(uq*V0)^(vq*U0))
                        for a in range(64):
                            if len(W)==32 and a in W:continue
                            checks+=1
                            fits=all(b in base or b^a in base for b in cols)
                            if fits and positive:return True
                            require(not fits,"no rank-one correction realization")
    require(not positive,"positive calibration must fit")
    return dict(triples),checks

def matmul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]

def poly_mul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):C[i+j]+=a*b
    return C

def spectral_certificate(A,B):
    S=[[1-2*parity(a&b) for b in B] for a in A]
    G=matmul(S,list(zip(*S)));n=len(G)
    # Newton identities from exact traces, independent of eigensolver.
    P=[[int(i==j) for j in range(n)] for i in range(n)]
    traces=[0]
    for _ in range(n):
        P=matmul(P,G);traces.append(sum(P[i][i] for i in range(n)))
    c=[1]
    for k in range(1,n+1):
        x=-sum(c[k-j]*traces[j] for j in range(1,k+1))
        require(x%k==0,"integer Newton coefficients");c.append(x//k)
    p=[1]+[0]*6
    for a in (48,32,24,24,24,24,16):p=poly_mul(p,[1,-a])
    p=poly_mul(p,[1,-64,1024,-3072])
    require(c==p,"exact Gram characteristic polynomial")
    # Cubic roots bracketed by sign changes, no floating arithmetic.
    intervals=[(3881,3890),(19414,19430),(40667,40700)]
    def f(x):return x**3-64*x*x*1000+1024*x*1000**2-3072*1000**3
    for l,h in intervals:require(f(l)*f(h)<0,"disjoint root intervals")
    roots=[6928,6377,5656,4898,4898,4898,4898,4406,4000,1970]
    # Check strict lower bounds for the three cubic roots and rational roots.
    for r,l in [(1970,3881),(4406,19414),(6377,40667)]:
        require(r*r<l*1000,"rational singular lower bound")
    for r,lam in [(6928,48),(5656,32),(4898,24),(4000,16)]:require(r*r<=lam*10**6,"rational exact-root bound")
    lower=sorted((a*b for a in roots for b in roots),reverse=True)
    require(sum(lower)>299*8*10**6,"integer nuclear threshold 300")
    require(len(set(A))==len(set(B))==16 and A[0]==B[0]==0 and rank(A)==rank(B)==6,"distinct modulo sign")
    require(real([tr(parity(a&b) for b in B) for a in A],16)==10,"base real rank")
    return roots,lower

def normal_form():
    rng=Random(2026120702);cases=points=0;sectors=Counter()
    for n in (3,4,5):
        for _ in range(300):
            ops=[(rng.randrange(1<<i),rng.randrange(1<<i)) for i in range(n)]
            W=Space(v for ab in ops for v in ab)
            if len(W)!=2:continue
            h1,h2=sorted(W,key=int.bit_length)
            coords={lin(i,[h1,h2]):i for i in range(4)}
            ab=[(coords[a],coords[b]) for a,b in ops]
            # coefficient polynomials per output mask as truth values at raw x.
            inter=any((h2>>j)&1 and (a or b) for j,(a,b) in enumerate(ops))
            for c in range(1<<n):
                cross=parity(sum((int(a!=0 and b!=0 and a!=b))<<j for j,(a,b) in enumerate(ops))&c)
                sectors[inter,cross]+=1
                for x in range(1<<(2*n)) if n==3 else [rng.randrange(1<<(2*n)) for _ in range(16)]:
                    g=0
                    for j,(a,b) in enumerate(ops):
                        g|=((((x>>(2*j))&1)^parity(a&g))*(((x>>(2*j+1))&1)^parity(b&g)))<<j
                    def parts(mask):
                        q=L=A=eps=0
                        for j,(a,b) in enumerate(ab):
                            if not (mask>>j)&1:continue
                            u,v=(x>>(2*j))&1,(x>>(2*j+1))&1
                            q^=u*v;L^=(a&1)*v^(b&1)*u^((a&1)*(b&1))
                            A^=((a>>1)&1)*v^((b>>1)&1)*u^(((a>>1)&1)*((b>>1)&1))
                            eps^=int(a!=0 and b!=0 and a!=b)
                        return q,L,A,eps
                    q1,l1,a1,e1=parts(h1);require(l1==a1==e1==0,"seed has no feedback")
                    q2,l,a2,e2=parts(h2);require(a2==e2==0,"second feature depends only on first")
                    q0,a,b,e=parts(c);require(e==cross,"common cross coefficient")
                    H=q0^(q2*b)^(q1&(a^(l*b)^(e*q2)^(e*l)))
                    require(H==parity(g&c),"exact rank-two normal form")
                    points+=1
                cases+=1
    print("rank-two mask normal forms",cases,"point evaluations",points,"sectors",dict(sectors))

def histogram_tests():
    histories=masks=0
    rng=Random(2026120703)
    for s in range(1,6):
        choices=[list(product(range(1<<j),repeat=2)) for j in range(s)]
        opss=product(*choices) if s<=3 else (tuple(rng.choice(c) for c in choices) for _ in range(20))
        for ops in opss:
            old=[Counter({0:1})]
            for j,(a,b) in enumerate(ops):
                old=old+[Counter({k+1:v for k,v in (old[c]+old[c^a]+old[c^b]+old[c^a^b]).items()}) for c in range(1<<j)]
            gs,n=formal_gates(ops)
            for c,h in enumerate(old):
                f=lin(c,gs)
                coeff=walsh([(f>>z)&1 for z in range(1<<n)])
                actual=Counter(n-(abs(v).bit_length()-1) for v in coeff if v)
                require(all(abs(v)&(abs(v)-1)==0 for v in coeff),"dyadic coefficient magnitude")
                require(actual==h,"independent Walsh magnitude histogram")
                masks+=1
            histories+=1
    print("independent histogram histories",histories,"mask transforms",masks,flush=True)

def main():
    A,B,A0,B0=sets()
    require(correction(A0,B0,positive=True),"canonical positive calibration")
    a=correction(A,B);b=correction(B,A)
    require(a==({4:36},110592) and b==({4:216,5:72},1105920),"complete correction census")
    print("rank-one correction excluded",a,b,flush=True)
    roots,lower=spectral_certificate(A,B)
    print("exact Gram spectrum bounds",roots,"scaled nuclear threshold",(sum(lower)+7999999)//8000000,flush=True)
    normal_form();histogram_tests()
    with TemporaryDirectory(prefix="scc-five-census-") as d:
        exe=str(Path(d)/"census")
        subprocess.run(["g++","-std=c++17","-O3",str(Path(__file__).with_name("five_gate_spectral_census.cpp")),"-o",exe],check=True)
        out=subprocess.check_output([exe],text=True)
        expected=[(1,1,1,1,1,0,0,1024,1024),(465,1320,1302,1302,1278,1248,1224,640,768),(32550,187056,184176,171468,169272,171324,169164,448,640),(390600,3894912,3711744,3358080,3215376,3358080,3215376,328,544),(624960,9999360,9998064,7540128,6038208,7540128,6038208,220,432)]
        import re
        lines=out.splitlines();require(lines[0]=="nuclear threshold 300","threshold")
        for i,row in enumerate(expected):
            actual=tuple(map(int,re.findall(r"=(\d+)",lines[i+1])))
            require(actual==row,"exact five gate spectrum census")
        require(lines[6:]==["rank2 inter=0 cross=0 live=13752 surviving=13752","rank2 inter=0 cross=1 live=17352 surviving=16560","rank2 inter=1 cross=0 live=77976 surviving=69876","rank2 inter=1 cross=1 live=77976 surviving=68976"],"rank-two sector census")
        print(out,end="")
    print("PASS",flush=True)

if __name__=="__main__":main()
