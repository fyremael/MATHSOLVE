"""Exact safe-circuit simulation with local truth-table algebras."""
from random import Random
from target_ideal_replay import Space, kernel, affine, coords
from fourier_fibre_replay import parity

def require(ok,msg):
    if not ok: raise AssertionError(msg)

def span(B):
    out=[0]
    for b in B: out += [x^b for x in out]
    return out

def draw(B,rng):
    z=0
    for b in B:
        if rng.getrandbits(1):z^=b
    return z

def xor_selected(xs,mask):
    z=0
    for i,x in enumerate(xs):
        if mask>>i&1:z^=x
    return z

def safe_component(v,reps,synd):
    m=next((i for i in range(1<<len(reps)) if synd(xor_selected(reps,i))==synd(v)),None)
    if m is None:return None,None
    return v^xor_selected(reps,m),m

def saturate(gens,h,W,one,synd,rng,stats,output,first):
    C=[one]
    for u in gens:
        C=[q for p in C for q in (p&u,p&(one^u)) if q]
    local=Space([one,*gens]);alg=Space(C)
    require(h in alg and not synd(h),"safe local target")
    require(len(alg)<=1<<len(gens),"local dimension")
    require(all(u in W and not synd(u) for u in local),"available local inputs")
    start=len(local);count=0
    while h not in local:
        g=None;basis=list(local)
        for _ in range(2048):
            u,v=draw(basis,rng),draw(basis,rng)
            q=u&v
            if q not in local and not synd(q):g=q;break
        if g is None:
            # Exact fallback for this finite replay: for a fixed u, the
            # safe v form a linear kernel; one basis vector must suffice.
            # Enumerate u in the local space, not circuit histories.
            for u in span(local):
                K=kernel(local,lambda v:synd(u&v))
                for v in K:
                    q=u&v
                    if q not in local:g=q;break
                if g is not None:break
        require(g is not None,"local safe extension")
        require(u in W and v in W and g==u&v and g in alg and not synd(g),"actual legal safe gate")
        if g not in W:
            previous=list(W) if not first and output not in W else None
            W.add(g);count+=1
            if previous is not None and output in W:first.append((previous,g))
        local.add(g)
        stats["local_extensions"]+=1
    require(h in W,"safe output available")
    require(len(local)-start<=len(alg)-start,"local saturation cost")
    stats["max_local_dim"]=max(stats["max_local_dim"],len(alg))
    return count

def simulate(n,A,records,output,checks,rng,stats):
    one=(1<<(1<<n))-1
    synd=lambda v:sum(parity(v&u)<<j for j,u in enumerate(checks))
    require(all(not synd(v) for v in A) and not synd(output),"constraints")
    W=Space(A);reps=[];stored=[];gates=0;maxr=0;first=[]
    for u,v,g in records:
        hu,mu=safe_component(u,reps,synd);hv,mv=safe_component(v,reps,synd)
        require(hu is not None and hv is not None and hu in W and hv in W,"operand representation")
        require(g==u&v,"original gate")
        gens=[*stored,hu,hv]
        h,m=safe_component(g,reps,synd)
        if h is None:
            reps.append(g);stored=gens;maxr=max(maxr,len(reps))
            require(len(reps)<=len(checks) and len(stored)<=2*len(reps),"representative budget")
            stats["new_representatives"]+=1
        else:
            gates+=saturate(gens,h,W,one,synd,rng,stats,output,first)
            require(h in W and g==h^xor_selected(reps,m),"output representation")
        require(all(not synd(z) for z in W),"all physically available safe")
        require(len(Space(synd(p) for p in reps))==len(reps),"independent syndromes")
        stats["original_gates"]+=1
    require(output in W,"final safe target")
    require(gates<=2**(2*len(checks)+2)*len(records),"constant overhead")
    stats["circuits"]+=1;stats["safe_gates"]+=gates
    stats["two_rep_cases"]+=int(maxr==2)
    stats["max_ratio_num"]=max(stats["max_ratio_num"],gates/len(records))
    if output not in Space(A):
        require(len(first)==1,"actual first completion")
        P,g=first[0]
        require(output not in Space(P) and output in Space([*P,g]),"terminal transition")
        require(all(not synd(v) for v in [*P,g]),"terminal constraint preservation")
        return P,g
    return None


def short_collapse(rng):
    totals={k:0 for k in ("circuits","original_gates","safe_gates","local_extensions","max_local_dim","new_representatives","two_rep_cases","max_ratio_num")}
    terminals=forms=0
    for n in (3,4):
        A=list(affine(n));xs=coords(n);a,b,c=xs[:3]
        f=a&b&c;records=[(a,b,a&b),(a&b,c,f)]
        W0=kernel(Space(1<<i for i in range(1<<n)),lambda v:sum(parity(v&z)<<j for j,z in enumerate(A)))
        U=kernel(W0,lambda v:parity(v&f))
        pre=[]
        for mu in span(U):
            P,g=simulate(n,A,records,f,[mu] if mu else [],rng,totals)
            W=kernel(W0,lambda v:sum(parity(v&z)<<j for j,z in enumerate(P)))
            require(mu in W and any(parity(v&f) for v in W),"preterminal dual")
            require(len(P)-len(A)+1<=16*len(records),"short terminal history")
            pre.append(list(W));terminals+=1
        # All forms in a seeded family are globally terminal by construction.
        # Evaluate ranks on the actual preterminal duals, not only the sampled plane.
        def rank(B,L,R,c0):
            return len(Space(sum((parity(x&f)*parity(y&L)^parity(x&R)*parity(y&f)^c0*parity(x&f)*parity(y&f))<<j
                                 for j,y in enumerate(B)) for x in B))
        for _ in range(12):
            L,R=rng.getrandbits(1<<n),rng.getrandbits(1<<n);c0=rng.randrange(2)
            r=rank(list(W0),L,R,c0)
            rr=[rank(B,L,R,c0) for B in pre]
            require(2*sum(rr)>=len(pre)*r,"short weighted retention")
            for j in range(1,r+1):require(4*sum(k>=j for k in rr)>=len(pre),"short token retention")
            forms+=1
    print("short terminal histories",terminals,"actual restriction rank families",forms,flush=True)

def main():
    rng=Random(291126)
    stats={k:0 for k in ("circuits","original_gates","safe_gates","local_extensions","max_local_dim","new_representatives","two_rep_cases","max_ratio_num")}
    # Random circuits, affine reuse of prior outputs, independent
    # constraints annihilating the actual final output.
    for n in range(3,7):
        for _ in range(28):
            A=list(affine(n));basis=A[:];records=[]
            for j in range(rng.randrange(3,11)):
                u,v=draw(basis,rng),draw(basis,rng);g=u&v
                records.append((u,v,g));basis.append(g)
            f=draw(basis,rng)
            D=kernel(Space(1<<i for i in range(1<<n)),
                     lambda v:sum(parity(v&a)<<j for j,a in enumerate([*A,f])))
            for k in (1,2):
                if len(D)<k:continue
                L=Space()
                while len(L)<k:L.add(draw(D,rng))
                simulate(n,A,records,f,list(L),rng,stats)
    # Explicit unsafe representatives from two independent syndrome
    # classes; output ab*cd + ab + cd chosen to vanish on constraints.
    # Use actual truth tables and find constraints on the quotient.
    for n in (4,5,6):
        a,b,c,d,*_=coords(n);p=a&b;q=c&d;r=p&q
        A=list(affine(n));f=p^q^r
        D=kernel(Space(1<<i for i in range(1<<n)),
                 lambda v:sum(parity(v&z)<<j for j,z in enumerate([*A,f])))
        pairs={}
        for _ in range(4096):
            u=draw(D,rng);s=parity(u&p)+2*parity(u&q)
            if s:pairs.setdefault(s,u)
            if 1 in pairs and 2 in pairs:break
        require(1 in pairs and 2 in pairs,"explicit independent representative constraints")
        simulate(n,A,[(a,b,p),(c,d,q),(p,q,r)],f,[pairs[1],pairs[2]],rng,stats)
    a,b,c=coords(3);A=Space(affine(3));H=Space([*A,a&b&c])
    require(all((u&v) in A for u in span(A) for v in span(A) if (u&v) in H),"three-constraint impossibility")
    require(a&b&c not in A,"target genuinely unavailable")
    require(stats["two_rep_cases"]>0,"both representative classes exercised")
    print(stats,flush=True)
    short_collapse(rng)
    print("PASS: short safe simulation and sharp three-constraint boundary")

if __name__=="__main__":main()
