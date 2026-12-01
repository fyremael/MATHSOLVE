"""Exact invisible-ideal transfer, threshold masks and degree-band demands."""
from random import Random
from target_ideal_replay import Space, affine, coords, kernel
from horizon_safe_simulation_replay import span, draw, require
from collective_obstruction_replay import monomials, rm, dual, syndrome, independent_sample
from constraint_polar_rank_replay import coefficient_mask
from joint_compatibility_defect_replay import state_graph

def cost_table(G,L,f):
    dim={V:len(Space(syndrome(L,v) for v in Space(V))) for V in G}
    D={}
    for V in sorted(G,key=len,reverse=True):
        D[V]=0 if f in V else min(dim[W]-dim[V]+D[W] for W in G[V])
    return D

def graph(initial):
    G={};todo=[initial];seen={initial}
    while todo:
        V=todo.pop()
        S={V|frozenset(x^g for x in V) for g in ({u&v for u in V for v in V}-V)}
        G[V]=S
        for W in S-seen:seen.add(W);todo.append(W)
    return G

def check_quotient(rng):
    initial,G=state_graph();cases=states=equal=0;gaps=0
    for _ in range(101):
        observed=rng.randrange(1,256) if _<100 else 127
        e=255^observed
        f=rng.randrange(256) if _<100 else e
        A=kernel(dual(3,Space([*initial,f])),lambda l:l&e)
        L=list(independent_sample(A,rng.randrange(len(A)+1),rng)) if _<100 else list(A)
        require(all(not l&e for l in L),"invisible region")
        proj={V:frozenset(v&observed for v in V) for V in G}
        Q=graph(proj[initial])
        require(set(Q)==set(proj.values()),"quotient state surjectivity")
        E=cost_table(G,L,e);D=cost_table(G,L,f)
        P=cost_table(Q,L,f&observed)
        for V in G:
            q=P[proj[V]];v=D[V];a=E[V]
            require(q<=v<=q+a,"ideal transfer")
            if not a:require(q==v,"zero leakage mask equality");equal+=1
            gaps+=int(v>q);states+=1
        if _==100:
            require(P[proj[initial]]==0 and D[initial]==E[initial]==1,"strict ideal transfer gap")
        # All invisible targets, same measurement; verify max identity at all states.
        if _<12:
            I=span(Space(1<<i for i in range(8) if e>>i&1))
            T=[cost_table(G,L,h) for h in I]
            require(all(max(t[V] for t in T)==E[V] for V in G),"ideal maximum")
            cases+=len(I)
    print("quotient fixtures",101,"state comparisons",states,"zero-mask equalities",equal,"strict gaps",gaps,"ideal target tables",cases,flush=True)

def threshold(n,b,V):
    one=(1<<(1<<n))-1
    columns=[[x for x in coords(n)]];count=0
    def mul(a,c):
        nonlocal count
        require(a in V and c in V,"available mask operands")
        g=a&c;V.add(g);count+=1;return g
    def adder(a,c,h):
        return a^c^h,mul(a^c,a^h)^a
    L=n.bit_length()
    columns += [[] for _ in range(L)]
    for j in range(L):
        while len(columns[j])>=3:
            a,c,h=[columns[j].pop() for _ in range(3)]
            s,k=adder(a,c,h);columns[j].append(s);columns[j+1].append(k)
    require(not columns[L],"carry-save formal weights")
    carry=0;bits=[]
    for j in range(L):
        a,c=(columns[j]+[0,0])[:2];s,carry=adder(a,c,carry);bits.append(s)
    require(carry==0,"weight overflow")
    require(all(sum(((z>>x)&1)<<i for i,z in enumerate(bits))==x.bit_count() for x in range(1<<n)),"binary Hamming weight")
    ge=one
    for j,z in enumerate(bits):
        ge=mul(z,ge) if (b+1)>>j&1 else z^ge^mul(z,ge)
    require(ge==sum(1<<x for x in range(1<<n) if x.bit_count()>b),"threshold mask")
    require(count<=n+2*L,"linear mask gate count")
    return ge,count

def check_masks(rng):
    cases=gates=atoms=free=0
    for n in range(2,10):
        xs=coords(n);M=monomials(n);one=M[0]
        for b in range(1,n):
            V=Space(affine(n));e,c=threshold(n,b,V);cases+=1;gates+=c
            if n>7:continue
            L=[coefficient_mask(n,tuple(i for i in range(n) if J>>i&1)) for J in range(1<<n) if 1<J.bit_count()<=b]
            rank=len(Space(syndrome(L,v) for v in V));I=Space()
            for x in range(1<<n):
                if x.bit_count()<=b:continue
                h=e
                for i,z in enumerate(xs):
                    lit=z if x>>i&1 else z^one
                    require(h in V and lit in V,"available atom operands")
                    h=h&lit;require(not syndrome(L,h),"zero leakage ideal gate")
                    V.add(h);free+=1
                require(h==1<<x,"invisible point indicator");I.add(h);atoms+=1
            require(I.equal(Space(M[J] for J in range(1<<n) if J.bit_count()>b)),"ideal span")
            require(len(Space(syndrome(L,v) for v in V))==rank,"unchanged rank")
            f=draw(I,rng);require(f in V,"arbitrary invisible target")
    print("threshold masks",cases,"mask AND gates",gates,"invisible atoms",atoms,"zero-leakage gates",free,flush=True)

def check_bands():
    cases=gates=0
    for n in range(2,9):
        M=monomials(n)
        D=[coefficient_mask(n,tuple(i for i in range(n) if J>>i&1)) for J in range(1<<n)]
        for d in range(1,n):
            for b in range(d,n):
                L=[D[J] for J in range(1<<n) if d<J.bit_count()<=b]
                for m in range(b+1,n+1):
                    V=rm(M,d);S=Space();p=0
                    for j in range(0,m,d):
                        chunk=((1<<min(d,m-j))-1)<<j
                        require(M[chunk] in V and M[p] in V,"chunk available")
                        if p:
                            g=M[p]&M[chunk];V.add(g);S.add(syndrome(L,g));gates+=1
                            require(g==M[p|chunk],"legal monomial gate")
                        p|=chunk
                    require(M[(1<<m)-1] in V and len(S)==b//d-1,"exact band demand witness")
                    cases+=1
    initial,G=state_graph();exact=0
    M=monomials(3)
    for d,b in ((1,1),(1,2),(2,2)):
        U=frozenset(span(rm(M,d)));H=G if U==initial else graph(U)
        L=[coefficient_mask(3,tuple(i for i in range(3) if J>>i&1)) for J in range(8) if d<J.bit_count()<=b]
        for f in span(Space(M[J] for J in range(8) if J.bit_count()>b)):
            if not f:continue
            k=cost_table(H,L,f)[U]
            require(k>=b//d-1,"exact graph band lower bound")
            if f in M:require(k==b//d-1,"exact graph monomial demand")
            exact+=1
    print("band chain fixtures",cases,"chain gates",gates,"exact graph band targets",exact,flush=True)

if __name__=="__main__":
    rng=Random(120126)
    check_quotient(rng);check_masks(rng);check_bands();print("PASS")
