#!/usr/bin/env python3
"""Exact det3 calibration: 8-gate witness, cross-product optimality, unrestricted SAT."""
from itertools import combinations,permutations
from collections import Counter
from random import Random
import argparse,json

def xor(xs):
    v=0
    for x in xs:v^=x
    return v
def basis(xs):
    B=[]
    for x in xs:
        for b in B:x=min(x,x^b)
        if x:B.append(x);B.sort(reverse=True)
    return tuple(B)
def rem(B,x):
    for b in B:x=min(x,x^b)
    return x
def elements(B):
    E=[0]
    for b in B:E += [x^b for x in E]
    return E
def coords(n):
    return [(1<<(1<<n))-1]+[sum(1<<a for a in range(1<<n) if a>>i&1) for i in range(n)]
def canon(a,b):return tuple(sorted((a,b,a^b))[:2])
def apply_cols(C,a):return xor(c for i,c in enumerate(C) if a>>i&1)
def planes(n,gens):
    unseen={canon(a,b) for a,b in combinations(range(1,1<<n),2)}
    total=len(unseen);out=[]
    # Precompute each generator on every linear form.
    maps=[[apply_cols(C,a) for a in range(1<<n)] for C in gens]
    while unseen:
        p=min(unseen);unseen.remove(p);q=[p]
        for a,b in q:
            for M in maps:
                w=canon(M[a],M[b])
                if w in unseen:unseen.remove(w);q.append(w)
        out.append((p,len(q)))
    assert sum(s for _,s in out)==total
    return out
def gen_cross():
    n=6;I=[1<<i for i in range(n)];G=[]
    for i,j in permutations(range(3),2):
        C=I[:];C[i]^=1<<j;C[i+3]^=1<<(j+3);G.append(C)
    G.append(I[3:]+I[:])
    G.append([I[i]^I[i+3] for i in range(3)]+I[3:])
    return G
def gen_det():
    n=9;I=[1<<i for i in range(n)];G=[]
    for i,j in permutations(range(3),2):
        C=I[:];D=I[:]
        for k in range(3):
            C[3*i+k]^=1<<(3*j+k);D[3*k+i]^=1<<(3*k+j)
        G.extend((C,D))
    G.append([1<<(3*j+i) for i in range(3) for j in range(3)])
    return G
def cross(x,y):
    return [x[1]&y[2]^x[2]&y[1],x[0]&y[2]^x[2]&y[0],x[0]&y[1]^x[1]&y[0]]
def products(x,y):
    return [x[0]&y[1],x[1]&y[0],x[2]&(y[0]^y[1]^y[2]),(x[0]^x[1]^x[2])&y[2],(x[0]^x[2])&(y[1]^y[2])]
def cof(p):
    a,b,c,d,e=p
    return [a^d^e,a^c^e,a^b]
def witness():
    C=coords(9);x,y,z=C[1:4],C[4:7],C[7:10]
    p=products(x,y);assert cof(p)==cross(x,y)
    f=xor(a&b for a,b in zip(cof(p),z))
    g=xor(x[i]&y[j]&z[k] for i,j,k in permutations(range(3)))
    assert f==g and f.bit_count()==168
    # Independent elimination test at every matrix.
    for a in range(512):
        B=basis((a>>(3*i))&7 for i in range(3))
        assert (f>>a&1)==(len(B)==3)
    return f
def saturation(all_planes=False):
    C=coords(6);A=basis(C);T=cross(C[1:4],C[4:]);U=basis((*A,*T))
    assert len(U)-len(A)==3
    stats=Counter();details=[]
    cases=([(p,1) for p in sorted({canon(a,b) for a,b in combinations(range(1,64),2)})] if all_planes else planes(6,gen_cross()))
    for (a,b),size in cases:
        q=xor(C[i+1] for i in range(6) if a>>i&1)&xor(C[i+1] for i in range(6) if b>>i&1)
        assert rem(U,q) # no decomposable nonzero target direction
        W=basis((*U,q));assert len(W)==len(A)+4
        S=basis((*A,q))
        while True:
            E=elements(S);old=S
            for i,u in enumerate(E):
                for v in E[:i]:
                    g=u&v;stats["products"]+=1
                    if not rem(W,g) and rem(S,g):
                        S=basis((*S,g))
            if S==old:break
        details.append({"first_plane":[a,b],"orbit":size,"closure_dimension":len(S),"required_dimension":len(W)})
        assert S!=W
    assert sum(d["orbit"] for d in details)==651
    return {"orbits":details,"stats":dict(stats),"exact_cross_product_ANDs":5}
def sat(t,p,seed,limit,rounds,full=False,self_test=False):
    from pysat.solvers import Glucose4
    f=witness();rng=Random(seed)
    solver=Glucose4(with_proof=True);nv=0;clauses=[]
    def var():
        nonlocal nv
        nv+=1;return nv
    def add(c):
        clauses.append(c);solver.add_clause(c)
    def And(a,b):
        o=var();add([-a,-b,o]);add([a,-o]);add([b,-o]);return o
    def Xor(a,b):
        o=var();add([-a,-b,-o]);add([a,b,-o]);add([a,-b,o]);add([-a,b,o]);return o
    def parity(xs):
        if not xs:return zero
        a=xs[0]
        for b in xs[1:]:a=Xor(a,b)
        return a
    zero=var();add([-zero])
    A=[[[var() for _ in range(9+i)] for _ in range(2)] for i in range(t)]
    out=[var() for _ in range(9+t)]
    add([out[-1]])
    for k in range(2):
        for i,v in enumerate(A[0][k]):add([v if p[k]>>i&1 else -v])
    if self_test:
        assert t==8 and p==(1,16)
        known=[(1,16),(2,8),(4,56),(7,32),(5,48),(64,(1<<9)|(1<<12)|(1<<13)),(128,(1<<9)|(1<<11)|(1<<13)),(256,(1<<9)|(1<<10))]
        for pair,masks in zip(A,known):
            for row,mask in zip(pair,masks):
                for i,v in enumerate(row):add([v if mask>>i&1 else -v])
        for i,v in enumerate(out):add([v if i in (14,15,16) else -v])
    seen=set()
    def point(x):
        if x in seen:return
        seen.add(x);G=[]
        for i in range(t):
            u,v=[parity([v for j,v in enumerate(row[:9]) if x>>j&1]+[And(v,g) for v,g in zip(row[9:],G)]) for row in A[i]]
            G.append(And(u,v))
        y=parity([v for j,v in enumerate(out[:9]) if x>>j&1]+[And(v,g) for v,g in zip(out[9:],G)])
        add([y if f>>x&1 else -y])
    # All weight-one and weight-two inputs; random remaining assignments.
    for x in range(512):
        if full or x.bit_count()<=2:point(x)
    for x in rng.sample(range(512),24):point(x)
    C=coords(9)[1:]
    result="UNKNOWN"
    for r in range(rounds):
        solver.conf_budget(limit);ans=solver.solve_limited()
        if ans is False:
            result="UNSAT";break
        if ans is None:break
        model={v for v in solver.get_model() if v>0}
        masks=[[sum(1<<j for j,v in enumerate(row) if v in model) for row in pair] for pair in A]
        om=sum(1<<j for j,v in enumerate(out) if v in model)
        G=C[:]
        for a,b in masks:G.append(xor(g for j,g in enumerate(G) if a>>j&1)&xor(g for j,g in enumerate(G) if b>>j&1))
        y=xor(g for j,g in enumerate(G) if om>>j&1)
        err=y^f
        if not err:
            result="SAT";print(json.dumps({"witness":masks,"output":om}),flush=True);break
        bad=[x for x in range(512) if err>>x&1];assert not set(bad)&seen
        for x in rng.sample(bad,min(24,len(bad))):point(x)
    info={"budget":t,"first_plane":p,"status":result,"points":len(seen),"variables":nv,"clauses":len(clauses),"solver":solver.accum_stats()}
    if result=="UNSAT":
        # Preserve the exact formula and proof for a separate checker.
        from pathlib import Path
        stem=f"det3_t{t}_{p[0]}_{p[1]}"
        Path(stem+".cnf").write_text(f"p cnf {nv} {len(clauses)}\n"+"".join(" ".join(map(str,c))+" 0\n" for c in clauses))
        Path(stem+".drat").write_text("\n".join(solver.get_proof())+"\n")
    solver.delete();return info
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--sat",type=int);ap.add_argument("--limit",type=int,default=2000);ap.add_argument("--rounds",type=int,default=4);ap.add_argument("--max-orbits",type=int,default=99);ap.add_argument("--full",action="store_true");ap.add_argument("--self-test",action="store_true");ap.add_argument("--all-cross",action="store_true");a=ap.parse_args()
    if a.self_test:
        result=sat(8,(1,16),20261210,20000,1,True,True);assert result["status"]=="SAT";print(json.dumps(result))
    elif a.sat:
        for p,size in planes(9,gen_det())[:a.max_orbits]:
            print(json.dumps(sat(a.sat,p,20261210,a.limit,a.rounds,a.full)),flush=True)
    else:
        witness()
        print(json.dumps({"status":"PASS","determinant_points":512,"determinant_upper":8,"cross":saturation(a.all_cross),"determinant_first_planes":planes(9,gen_det())},indent=2))
