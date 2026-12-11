"""Replay actual triangular histories and the shared primal normal form."""
from collections import Counter
from random import Random
from target_ideal_replay import Space
from spectral_strata_replay import anf, values
from primal_hyperplane_feedback_replay import wedge, exterior
from fourier_fibre_replay import require

ONE={0}
def mul(a,b):
    s=set()
    for x in a:
        for y in b:s^={x|y}
    return s

def degree(a):return max((x.bit_count() for x in a),default=-1)
def top(a,d):return {x for x in a if x.bit_count()==d}
def xor(xs):
    r=set()
    for x in xs:r^=x
    return r

def bits(a):
    while a:
        v=a&-a;yield v.bit_length()-1;a^=v

def lin(m,g):return xor(g[i] for i in bits(m))
def split(p,v):return {x for x in p if not x&v},{x^v for x in p if x&v}
def subst(p,v,r):
    a,b=split(p,v)
    return a^mul(b,r)

def restrict(p,l,b):
    """l is affine, fix its value b, or retain entire space if constant."""
    v=max(l-{0},default=0)
    return subst(p,v,l^{v}^({0} if b else set())) if v else p

def ev(p,x):return sum((x&m)==m for m in p)&1

def regression():
    rng=Random(20261211);ct=Counter()
    for trial in range(360):
        n=5+trial%4;j=4+trial%3;t=j+4
        L0=((3,6) if trial%2 else (3,12))
        V0=values(L0)
        l=rng.choice(V0[1:]);hmask=(1<<j)^rng.choice(V0)
        loss=2 if trial%5==0 else 1
        if loss==2:l=0
        W=values([l,hmask]) if l else [0,hmask]
        V=Space([*V0,1<<j])
        require(len(V)==3 and sum((1<<i) in V for i in range(t))==1,"unit flag")
        masks=[]
        for i in range(t):
            available=[v for v in W if v<1<<i]
            if i==j:p,r=rng.sample(V0[1:],2)
            elif i==j+1:p,r=l,hmask
            else:p,r=rng.choices(available,k=2)
            masks.append((p,r))
        D=[v for pair in masks for v in pair]
        require(len(Space(D))==3 and 3-len(Space(D[:2*j]+D[2*j+2:]))==loss,
                "actual feedback and deletion rank")
        forms=[tuple({0 if k==n else 1<<k for k in range(n+1) if rng.randrange(2)}
                     for _ in range(2)) for _ in range(t)]
        # Original actual gate polynomials, independently of the normal form.
        g=[]
        for (p,r),(a,b) in zip(masks,forms):
            g.append(mul(a^lin(p,g),b^lin(r,g)))
        q=lin(l,g);h=lin(hmask,g)
        require(degree(q)<=2,"quadratic shared seed")
        Q=1<<n;H=1<<(n+1)
        qv={Q};hv={H};pre=[]
        # Evaluate pre-j gate expressions in a formal independent q variable.
        for (p,r),(a,b) in zip(masks[:j],forms[:j]):
            require(p in (0,l) and r in (0,l),"chronological pre-pair line")
            pre.append(mul(a^(qv if p else set()),b^(qv if r else set())))
        require(all(subst(p,Q,q)==g[i] for i,p in enumerate(pre)),"actual pre-pair expansion")
        p,r=masks[j];a,b=forms[j]
        corr=set()
        if loss==1:
            if r==l:p,r=r,p;a,b=b,a
            elif p!=l:
                p^=r;a=a^b;corr=b^lin(r,pre)
            require(p==l and r in V0 and r not in (0,l),"operand basis transport")
            rr,LL=split(lin(r,pre),Q)
            R,C=split(lin(hmask^(1<<j),pre)^corr,Q)
            require(degree(rr)<=2 and degree(LL)<=1 and degree(R)<=2 and degree(C)<=1,
                    "pre-pair coefficient degrees")
            hn=mul(qv^a,rr^b^mul(LL,qv))^R^mul(C,qv)
            require(subst(hn,Q,q)==h,"exact actual distinguished feature")
        else:
            require(not q and all(degree(v)<=2 for v in pre),"two-loss source gates")
            hn=mul(a^lin(p,pre),b^lin(r,pre))^lin(hmask^(1<<j),pre)
            require(hn==h,"two-loss distinguished feature")
        formal=[]
        combos={0:set(),hmask:hv}
        if l:combos.update({l:qv,l^hmask:qv^hv})
        for i,((p,r),(u,v)) in enumerate(zip(masks,forms)):
            formal.append(hv^lin(hmask^(1<<j),pre) if i==j
                          else mul(u^combos[p],v^combos[r]))
        for out in [1<<j,1<<(j+1),rng.randrange(1<<t),rng.randrange(1<<t)]:
            f=lin(out,g);f_form=lin(out,formal)
            Pq,Bq=split(f_form,H);P,A=split(Pq,Q);B,ep=split(Bq,Q)
            require(degree(P)<=2 and degree(A)<=1 and degree(B)<=1 and ep in (set(),ONE),
                    "actual output normal form")
            require(subst(subst(f_form,H,h),Q,q)==f,"actual readout identity")
            # Check the literal gate-by-gate truth table as an independent path.
            tab=[]
            for x in range(1<<n):
                gv=0
                for i,((p,r),(u,v)) in enumerate(zip(masks,forms)):
                    y=(ev(u,x)^((p&gv).bit_count()&1))&(ev(v,x)^((r&gv).bit_count()&1))
                    gv|=y<<i
                tab.append((out&gv).bit_count()&1)
            require({i for i,v in enumerate(anf(tab)) if v}==f,"literal truth-table ANF")
            if loss==2:
                require(not A and not ep,"two-loss readout")
                control=B
            elif not ep:control=B
            else:control=B^a
            is_nonconstant=bool(control-{0})
            cases=(0,1) if is_nonconstant else (int(0 in control),)
            for c in cases:
                fs=restrict(f,control,c)
                ct["restriction_checks"]+=1
                if loss==2:
                    if not c:require(degree(fs)<=2,"two-loss zero control")
                    else:
                        p0,r0=masks[j];u0,v0=forms[j]
                        u=restrict(u0^lin(p0,pre),control,c)
                        v=restrict(v0^lin(r0,pre),control,c)
                        require(degree(fs)<=4 and top(fs,4)==wedge(top(u,2),top(v,2)),
                                "two-loss quadratic factor")
                else:
                    if not ep:
                        if c:
                            E0=P^R^mul(a,rr^b)
                            T=A^C^rr^b^mul(ONE^a,LL)
                        else:E0=P;T=A
                    else:
                        E0=P^mul(B,R)^(mul(a,rr^b) if not c else set())
                        T=A^R^mul(B^ONE,C)^(rr^b^mul(ONE^a,LL) if not c else set())
                    E0=restrict(E0,control,c);T=restrict(T,control,c)
                    qq=restrict(q,control,c)
                    require(degree(E0)<=3 and degree(T)<=2,"restricted coefficient degrees")
                    require(fs==E0^mul(qq,T),"exact restricted identity")
                    require(degree(fs)<=4 and top(fs,4)==wedge(top(qq,2),top(T,2)),
                            "literal quartic factor")
                ct["nonzero_quartic"]+=bool(top(fs,4))
                ct["proper_hyperplanes"]+=is_nonconstant
            ct["outputs"]+=1;ct[f"loss{loss}_epsilon{int(bool(ep))}"]+=1
        ct["histories"]+=1
    require(ct["histories"]==360 and ct["outputs"]==1440 and ct["nonzero_quartic"]>0,
            "nonvacuous replay")
    require(all(ct[k]>0 for k in ("loss1_epsilon0","loss1_epsilon1","loss2_epsilon0")),
            "all readout branches")
    print("normal form regression",dict(ct),flush=True)

if __name__=="__main__":
    regression()
    exterior()
    print("PASS",flush=True)
