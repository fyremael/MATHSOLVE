#!/usr/bin/env python3
"""Exhaustive necessary-envelope check for det3 seven-AND rank-six d=3."""
from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from random import Random
import json, subprocess, sys

JS=((0,1,62,63),(0,3,61,62),(0,7,56,63),(0,7,57,62))
SOURCES=((0,1),(0,2),(0,),(0,1,3))

def parity(x): return x.bit_count()&1

def rref(vs):
    B={}
    for v in vs:
        for k in sorted(B,reverse=True):
            if v>>k&1:v^=B[k]
        if v:
            k=v.bit_length()-1
            for j in B:
                if B[j]>>k&1:B[j]^=v
            B[k]=v
    return tuple(B[k] for k in sorted(B,reverse=True))

def rank(vs): return len(rref(vs))

def rem(B,v):
    for b in B:v=min(v,v^b)
    return v

def span(B):
    S=[0]
    for b in B:S += [x^b for x in S]
    return S

def apply(v,cols):
    out=0
    while v:
        z=v&-v;v^=z;out^=cols[z.bit_length()-1]
    return out

def kernel(cols):
    B={};K=[]
    for i,v in enumerate(cols):
        a=1<<i
        for k in sorted(B,reverse=True):
            if v>>k&1:
                w,b=B[k];v^=w;a^=b
        if v:B[v.bit_length()-1]=(v,a)
        else:K.append(a)
    return tuple(K)

def annihilator(R,n):
    return kernel([sum((v>>i&1)<<j for j,v in enumerate(R)) for i in range(n)])

def swap(x): return ((x&0x1555)<<1)|((x&0x2aaa)>>1)

def phase0(x): return parity(x&(x>>1)&0x1555)

def cosets(J):
    return sorted({tuple(sorted(x^j for j in J)) for x in range(64)})

def move(x,p):
    return sum(1<<p[i] for i in range(6) if x>>i&1)

def jtype(J):
    a,b=J[1:3]
    return (6-(a|b).bit_count(),*sorted(((a&~b).bit_count(),(b&~a).bit_count(),(a&b).bit_count())))

def geometry():
    allJ={tuple(sorted((0,a,b,a^b))) for a,b in combinations(range(1,64),2)}
    assert len(allJ)==651
    ok=[J for J in allJ if all(min(x.bit_count() for x in C)<=2 for C in cosets(J))]
    assert len(ok)==91 and set(map(jtype,ok))==set(map(jtype,JS))
    perm={}
    for t,J in enumerate(JS):
        G=[p for p in permutations(range(6)) if {move(x,p) for x in J}==set(J)]
        orb=[{p[s] for p in G} for s in SOURCES[t]]
        assert set.union(*orb)==set(range(6)) and sum(map(len,orb))==6
        for s in SOURCES[t]:perm[t,s]=[p+(6,) for p in G if p[s]==s]
    return perm

def pairmask(p): return sum(1<<x for x in span([v for v in p if v]))

def canon_pair(m):
    a=[i for i in range(1,8) if m>>i&1]
    return tuple((a+[0,0])[:2])

GL3=[tuple(apply(x,B) for x in range(8)) for B in product(range(1,8),repeat=3) if rank(B)==3]
assert len(GL3)==168

def canonical(t,s,P,perm):
    p=tuple(map(pairmask,P));best=p
    for A in GL3:
        v=tuple(sum(1<<A[x] for x in range(8) if m>>x&1) for m in p)
        for q in perm[t,s]:
            w=tuple(v[i] for i in q)
            if w<best:best=w
    return best

def data(P):
    cols=tuple(x for pair in P for x in pair)
    K0=tuple(sum(parity(x&(1<<i))<<j for j,x in enumerate(cols)) for i in range(3))
    assert rank(K0)==3
    V=rref(kernel(cols));assert len(V)==11
    K=span(K0);amp={};norms={};radicals={}
    for I in range(64):
        if I.bit_count()>3:continue
        bits=tuple(2*i+j for i in range(6) if I>>i&1 for j in range(2))
        cs=[cols[i] for i in bits]
        L0=[k for k in K if not any(k>>i&1 for i in bits)]
        Lb=rref(L0)
        rb=rref(k for k in L0 if all(not parity(swap(k)&l) for l in Lb))
        a=I.bit_count()+(len(Lb)+len(rb))//2
        amp[I]=1<<a;radicals[I]=rb
        N=[sum((z>>j&1)<<i for j,i in enumerate(bits)) for z in kernel(cs)]
        for k in rb:
            w=swap(k);q=apply(w,cols)
            eta=next(z for z in range(1<<len(bits)) if apply(z,cs)==q)
            N.append(w^sum((eta>>j&1)<<i for j,i in enumerate(bits)))
        N=rref(N);assert all(not apply(z,cols) for z in N)
        assert len(N)<=2*a-3
        norms[I]=N
    return cols,K0,V,amp,norms,radicals

def required_rows(C,amp,N):
    R=[]
    for cell in C:
        low=[I for I in cell if amp.get(I)==4]
        if not low:return None
        v=0
        for I in low:
            assert len(N[I])<=1
            if N[I]:v^=N[I][0]
        R.append(v)
    return rref(R)

def extensions(R,V,d):
    R=rref(R);Q=rref(rem(R,v) for v in V);q=d-len(R)
    if q<0 or q>len(Q):return
    if q==0:yield R;return
    if q==1:
        for x in span(Q)[1:]:yield rref((*R,x))
    elif q==2:
        seen=set()
        for x,y in combinations(span(Q)[1:],2):
            B=rref((x,y))
            if B not in seen:
                seen.add(B);yield rref((*R,*B))
    else:raise AssertionError("unexpected remaining row dimension")

def chronology(R,s):
    seen={1<<s}
    for l in range(1,6):
        new=set()
        for C in seen:
            for i in range(6):
                if C>>i&1:continue
                c=C|1<<i;m=sum(3<<(2*j) for j in range(6) if c>>j&1)
                if rank(r&m for r in R)<=l:new.add(c)
        if not new:return False
        seen=new
    return True

def primal_section(R,K0):
    S=rref(K0);B=[]
    for v in annihilator(R,14):
        if rem(S,v):B.append(v);S=rref((*S,v))
    assert len(S)==8 and len(B)==5
    return B

def affine_system(rows,n):
    B={}
    for u,r in rows:
        for p,(v,s) in sorted(B.items(),reverse=True):
            if u>>p&1:u^=v;r^=s
        if not u:
            if r:return None
            continue
        B[u.bit_length()-1]=(u,r)
    def solve(x,affine):
        for p,(u,r) in sorted(B.items()):
            if parity(u&x)^(r if affine else 0):x^=1<<p
        return x
    part=solve(0,True);K=[solve(1<<i,False) for i in range(n) if i not in B]
    return part,K

def anf(tt,n):
    A=list(tt)
    for i in range(n):
        for x in range(1<<n):
            if x>>i&1:A[x]^=A[x^(1<<i)]
    return A

def wedge2(a,b,n):
    return sum((((a>>i&1)*(b>>j&1))^((a>>j&1)*(b>>i&1)))<<k for k,(i,j) in enumerate(combinations(range(n),2)))

def qsymbol(A,n):
    return sum(A[(1<<i)|(1<<j)]<<k for k,(i,j) in enumerate(combinations(range(n),2)))

def contraction(q,a,n):
    v=0
    for k,(i,j) in enumerate(combinations(range(n),2)):
        if q>>k&1:v^=((a>>i&1)<<j)^((a>>j&1)<<i)
    return v

def quad_envelopes(R,C,amp,N,radicals,K0,stats):
    B=primal_section(R,K0);n=len(B);X=span(B);K=span(K0)
    L={I:rref(sum(parity(v&b)<<i for i,b in enumerate(B)) for v in N[I]) for I in amp if amp[I]<=8}
    # Reuse one common homogeneous section and the same quadratic phase.
    Z=[]
    for x in X:
        row=[]
        for k in K:
            z=x^k;zero=sum(1<<i for i in range(6) if not(z>>(2*i)&3))
            row.append((z,zero,phase0(z)))
        Z.append(row)
    Q={}
    for I,a in amp.items():
        if a>8:continue
        stats["normal_rank_"+str(a)+"_"+str(len(L[I]))]+=1
        if a==8:
            assert len(L[I])<=2
            continue
        assert a==4 and len(L[I])<=1
        # Choose a reference linear phase so that the homogeneous fibre at zero is supported.
        sol=affine_system([(k,phase0(k)) for k in radicals[I]],14);assert sol is not None
        phase=sol[0]
        values=[(1<<I.bit_count())*sum(1-2*(q^parity(z&phase)) for z,m,q in row if I&m==I) for row in Z]
        assert all(abs(v) in (0,4) for v in values)
        assert all(bool(v)==all(not parity(l&x) for l in L[I]) for x,v in enumerate(values))
        A=anf([(v>>3)&1 for v in values],n)
        assert all(not v or x.bit_count()<=2 for x,v in enumerate(A))
        if L[I]:
            stats["halfspace_affine_sign_checks"]+=1
            assert not rem(rref(wedge2(L[I][0],1<<j,n) for j in range(n)),qsymbol(A,n))
        else:Q[I]=qsymbol(A,n)
    env=[]
    for cell in C:
        low=[I for I in cell if amp.get(I)==4];high=[I for I in cell if amp.get(I)==8]
        assert 1<=len(low)<=2
        if len(low)==1:
            assert not L[low[0]]
            base=Q[low[0]];dirs=[]
        elif not L[low[0]] and not L[low[1]]:
            base=Q[low[0]];dirs=[base^Q[low[1]]]
        else:
            assert len(L[low[0]])==1 and L[low[0]]==L[low[1]]
            base=0;dirs=[wedge2(L[low[0]][0],1<<j,n) for j in range(n)]
        for I in high:
            if len(L[I])==2:dirs.append(wedge2(*L[I],n))
        env.append((base,rref(dirs)))
    return env

def mixed_test(C,J,env,n=5):
    J=rref(J[1:]);S=rref(rem(J,1<<i) for i in range(6));co={v:i for i,v in enumerate(span(S))}
    e=len(S);q=n*(n-1)//2;assert e==4 and q==10
    rows=[]
    for cell,(base,L) in zip(C,env):
        c=co[rem(J,cell[0])]
        for a in annihilator(L,q):
            u=a
            for i in range(e):
                if c>>i&1:u|=a<<(q*(i+1))
            rows.append((u,parity(a&base)))
    sol=affine_system(rows,q*(e+1))
    if sol is None:return -1
    p,K=sol
    # Particular solution and all homogeneous directions of the SAME affine system.
    D=rref(x>>q for x in K);p>>=q
    forms=[(x>>(q*i))&((1<<q)-1) for x in (p,*D) for i in range(e)]
    return rank(a for a in range(1,1<<n) if all(not contraction(v,a,n) for v in forms))

def check_target():
    terms=[tuple(3*i+j for i,j in enumerate(p)) for p in permutations(range(3))]
    def contract(a,b):
        c=0
        for T in terms:
            for i,j,k in permutations(T):
                if (a>>i&1) and (b>>j&1):c^=1<<k
        return c
    kernels=set();hist=Counter()
    for a in range(1,512):
        r=rank((a>>(3*i))&7 for i in range(3))
        B=rref(kernel([contract(a,1<<j) for j in range(9)]))
        assert len(B)=={1:5,2:3,3:1}[r]
        if r==1:kernels.add(B)
        hist[r]+=1
    assert len(kernels)==49 and hist=={1:49,2:294,3:168}

def main(exe):
    perm=geometry();check_target();stats=Counter()
    raw=subprocess.check_output([exe],text=True)
    U=defaultdict(set);counts=Counter();summary={}
    for line in raw.splitlines():
        tag,*v=line.split();t,s,*x=map(int,v)
        if tag=="S":summary[t,s]=tuple(x);continue
        assert tag=="P" and len(x)==14
        p=tuple(zip(x[::2],x[1::2]));counts[t,s]+=1
        U[t,s].add(canonical(t,s,p,perm))
    assert sum(counts.values())==3488
    assert counts=={(2,0):896,(3,0):1184,(3,1):896,(3,3):512}
    assert {k:len(v) for k,v in U.items()}=={(2,0):26,(3,0):32,(3,1):26,(3,3):22}
    assert len(summary)==8 and sum(x[-1] for x in summary.values())==3488
    # Independent general Gauss formula vs special C++ low-normal code.
    rng=Random(2026121107)
    ps=[(0,0)]+[(i,0) for i in range(1,8)]+[(i,j) for i in range(1,8) for j in range(i+1,8) if j<(i^j)]
    samples=[]
    while len(samples)<256:
        p=tuple(rng.choice(ps) for _ in range(7))
        if rank(x for pair in p for x in pair)==3:samples.append(p)
    inp=str(len(samples))+"\n"+"\n".join(" ".join(str(x) for pair in p for x in pair) for p in samples)+"\n"
    out=subprocess.check_output([exe,"--normals"],input=inp,text=True)
    for p,line in zip(samples,out.splitlines()):
        _,_,_,amp,N,_=data(p)
        want=[(N[I][0] if N[I] else 0) if amp.get(I)==4 else -1 for I in range(64)]
        assert list(map(int,line.split()))==want
        stats["low_formula_regressions"]+=1
    assert stats["low_formula_regressions"]==256
    for (t,s),P in sorted(U.items()):
        C=cosets(JS[t])
        for p in sorted(P):
            P0=tuple(canon_pair(m) for m in p)
            cols,K0,V,amp,N,radicals=data(P0)
            R=required_rows(C,amp,N);assert R is not None and all(not(r&(3<<(2*s))) for r in R)
            W=rref(apply(z,V) for z in kernel([v>>(2*s)&3 for v in V]))
            assert all(not(v&(3<<(2*s))) for v in W)
            Rs=set()
            for z in (1,2,3):
                if apply(z<<12,cols):continue
                for T in extensions((*R,z<<12),W,6):Rs.add(T)
            stats["rowspaces"]+=len(Rs)
            for T in sorted(Rs):
                if not chronology(T,s):continue
                stats["chronological_banks"]+=1
                env=quad_envelopes(T,C,amp,N,radicals,K0,stats)
                d=mixed_test(C,JS[t],env)
                assert d>=2
                stats["mixed_radical_"+str(d)]+=1
        print("PASS type",t,"source",s,"canonical profiles",len(P),"cumulative banks",stats["chronological_banks"],flush=True)
    assert stats["rowspaces"]==14386 and stats["chronological_banks"]==10840
    assert sum(v for k,v in stats.items() if k.startswith("mixed_radical_"))==10840
    assert stats["halfspace_affine_sign_checks"]==1536
    print(json.dumps({"status":"PASS","scope":"rank six d=3 exclusion only","label_spaces":651,"covering_label_spaces":91,"raw_profiles":3488,"canonical_profiles":106,"stats":dict(stats)},indent=2))

if __name__=="__main__":
    assert __debug__
    main(sys.argv[1])
