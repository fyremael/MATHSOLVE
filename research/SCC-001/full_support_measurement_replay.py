"""Exact split transfer, refinement and Moore affine-flat measurements."""
from itertools import combinations
from random import Random
from target_ideal_replay import Space, affine, coords, kernel
from horizon_safe_simulation_replay import span, draw, require
from collective_obstruction_replay import monomials, dual, syndrome, independent_sample
from constraint_polar_rank_replay import coefficient_mask
from ideal_measurement_transfer_replay import cost_table, graph, threshold
from joint_compatibility_defect_replay import state_graph
from fourier_fibre_replay import parity

def lift(v,k,n):
    return sum(v<<(j*(1<<k)) for j in range(1<<(n-k)))

def check_small(rng):
    initial,G=state_graph()
    N=8;A0=Space(initial);Adual=dual(3,A0)
    dist={};checks=0;strict=0
    for _ in range(36):
        f=rng.randrange(256)
        F=kernel(Adual,lambda l:parity(l&f))
        A=independent_sample(F,rng.randrange(len(F)+1),rng)
        C=independent_sample(A,rng.randrange(len(A)+1),rng)
        L=list(A);M=list(C);K=kernel(Space(1<<i for i in range(N)),lambda v:syndrome(L,v))
        P=cost_table(G,L,f);Q=cost_table(G,M,f)
        for V in sorted(G,key=len,reverse=True):
            dist[V]=0 if f in V else 1+min(dist[U] for U in G[V])
            require(Q[V]<=P[V]<=Q[V]+len(A)-len(C),"refinement")
            strict+=int(P[V]>Q[V])
            if f not in V:
                inter=kernel(Space(V),K.reduce)
                require(max(0,dist[V]-len(K)+len(inter))<=P[V]<=dist[V]-1,"faithfulness bound")
            checks+=1
    # Exhaustive split histories for 2-bit base in the 3-bit ambient graph.
    p=lambda v:v&15;sig=lambda v:lift(v,2,3)
    base=frozenset(span(affine(2)));H=graph(base)
    split=0
    for f in range(16):
        K=Space([*affine(3),sig(f)]);L=list(dual(3,K))
        K0=Space([*affine(2),f]);M=list(dual(2,K0))
        P=cost_table(G,L,sig(f));Q=cost_table(H,M,f)
        for V in G:
            Z=frozenset(p(v) for v in V)
            if all(sig(z) in V for z in Z):
                require(P[V]==Q[Z],"split leakage equality")
                split+=1
    print("refinement and faithfulness comparisons",checks,"strict refinement",strict,"split state comparisons",split,flush=True)

def check_ambient(rng):
    cases=histories=points=gates=0
    for k,m in ((3,2),(4,2),(5,2),(5,3)):
        n=k+m;B=monomials(k);X=coords(n);one=(1<<(1<<n))-1
        for b in range(1,k):
            I=Space(lift(v,k,n) for j,v in enumerate(B) if j.bit_count()>b)
            K=Space([*affine(n),*I])
            require(len(K)==n+1+len(I),"kernel dimension")
            for x in range(1<<n):
                s=(1<<x)^(1<<(x^(1<<k)))^(1<<(x^(1<<(k+1))))^(1<<(x^(3<<k)))
                require(all(not parity(s&v) for v in K) and s>>x&1,"full support witness")
                require(1<<x not in K,"no invisible atom");points+=1
            for j in range(b+1,k+1):
                V=Space(affine(n));L=Space();h=one
                for x in X[:j]:
                    require(h in V and x in V,"actual chain operands")
                    h&=x;V.add(h);L.add(K.reduce(h));gates+=1
                require(h in I and len(L)==b-1,"exact monomial band rank")
            for _ in range(6):
                V=Space(affine(n));W=Space(affine(k));R=Space();S=Space()
                K0=Space([*affine(k),*(v for j,v in enumerate(B) if j.bit_count()>b)])
                for _ in range(8):
                    u,v=draw(V,rng),draw(V,rng);g=u&v;V.add(g)
                    p=g&((1<<(1<<k))-1);W.add(p)
                    R.add(K.reduce(g));S.add(K0.reduce(p))
                    require(len(S)<=len(R),"projected rank capacity")
                histories+=1
            cases+=1
    print("ambient fixtures",cases,"full support points",points,"monomial chain gates",gates,"projected histories",histories,flush=True)

# Fixed polynomial basis of F_(2^n). Verify field property independently
# by Fermat inversion for every nonzero element of each used field.
MOD={2:0x7,3:0xb,4:0x13,5:0x25,6:0x43,7:0x83,8:0x11b,10:0x409}
class Field:
    def __init__(self,n):self.n=n;self.mod=MOD[n];self.size=1<<n
    def mul(self,a,b):
        z=0
        while b:
            if b&1:z^=a
            b>>=1;a<<=1
            if a&self.size:a^=self.mod
        return z
    def pow(self,a,k):
        z=1
        while k:
            if k&1:z=self.mul(z,a)
            a=self.mul(a,a);k>>=1
        return z
    def det(self,cols):
        r=len(cols);M=[list(cols)]
        for _ in range(1,r):M.append([self.mul(x,x) for x in M[-1]])
        z=1
        for j in range(r):
            p=next((i for i in range(j,r) if M[i][j]),None)
            if p is None:return 0
            M[j],M[p]=M[p],M[j]
            a=M[j][j];z=self.mul(z,a);inv=self.pow(a,self.size-2)
            for i in range(j+1,r):
                c=self.mul(M[i][j],inv)
                if c:
                    for k in range(j,r):M[i][k]^=self.mul(c,M[j][k])
        return z

def moore_measurements(n):
    F=Field(n)
    require(all(F.pow(x,F.size-1)==1 for x in range(1,F.size)),"field inverse")
    # Each mask is the truth-table dual vector of an output bit.
    C=[0]*(n*(n-1))
    for r in range(2,n+1):
        for J in combinations(range(n),r):
            det=F.det([1<<i for i in J]);require(det!=0,"basis Moore determinant")
            mask=coefficient_mask(n,J)
            for h in range(n):
                if det>>h&1:C[(r-2)*n+h]^=mask
    return F,C

def flats(n,rng):
    # Enumerate every linear normal subspace on up to 5 bits; sample
    # larger systems. Enumerate all affine offsets for each selected basis.
    from collective_obstruction_replay import all_subspaces
    X=coords(n);one=(1<<(1<<n))-1
    F,C=moore_measurements(n)
    require(all(not syndrome(C,v) for v in affine(n)),"affine annihilation")
    systems=[]
    if n<=5:
        for r,Ss in enumerate(all_subspaces(n)):
            if r>=2:systems.extend(list(Space(S)) for S in Ss)
    else:
        for r in range(2,n+1):
            for _ in range(12):systems.append(list(independent_sample(Space(1<<j for j in range(n)),r,rng)))
    count=0
    for L in systems:
        r=len(L);D=F.det(L);require(D!=0,"independent normal vectors")
        bits=[]
        for a in L:
            x=0
            for j in range(n):
                if a>>j&1:x^=X[j]
            bits.append(x)
        for v in range(1<<r):
            e=one
            for j,x in enumerate(bits):e&=x if v>>j&1 else x^one
            require(e.bit_count()==1<<(n-r),"flat cardinality")
            z=syndrome(C,e);block=(z>>((r-2)*n))&((1<<n)-1)
            require(block==D and z!=0,"all affine flats detected")
            count+=1
    return len(systems),count,len(Space(C))

def refined_history(rng):
    # n=10, k=8: nonzero surviving hidden family after the deterministic
    # full-affine-quotient repair. Avoid a full 1024-dimensional dual basis:
    # represent the unrefined quotient by canonical reduction modulo K.
    k,m,b=8,2,4;n=k+m
    _,C=moore_measurements(n)
    B=monomials(k)
    I=Space(lift(v,k,n) for j,v in enumerate(B) if j.bit_count()>b)
    T=kernel(I,lambda v:syndrome(C,v))
    K=Space([*affine(n),*I]);K1=Space([*affine(n),*T])
    require(len(T)>=len(I)-len(Space(C)) and len(T)>0,"refined invisible target family")
    # Target the entire family simultaneously, using the real threshold
    # computation followed by multiplication with point literals.
    V=Space(affine(n));e,count=threshold(k,b,Space(affine(k)))
    # Replay threshold at ambient level, with only z columns.
    X=coords(n);one=(1<<(1<<n))-1
    R=Space();S=Space();gates=0
    def mul(u,v):
        nonlocal gates
        require(u in V and v in V,"available actual operands")
        g=u&v;V.add(g);R.add(K.reduce(g));S.add(K.reduce(g)^(syndrome(C,g)<<(1<<n)))
        gates+=1
        return g
    def adder(a,c,h):return a^c^h,mul(a^c,a^h)^a
    L=k.bit_length();cols=[list(X[:k])]+[[] for _ in range(L)]
    for j in range(L):
        while len(cols[j])>=3:
            a,c,h=[cols[j].pop() for _ in range(3)]
            s,t=adder(a,c,h);cols[j].append(s);cols[j+1].append(t)
    carry=0;bits=[]
    for j in range(L):
        a,c=(cols[j]+[0,0])[:2];s,carry=adder(a,c,carry);bits.append(s)
    require(carry==0,"no overflow")
    ge=one
    for j,z in enumerate(bits):
        ge=mul(z,ge) if (b+1)>>j&1 else z^ge^mul(z,ge)
    require(ge==lift(e,k,n) and gates<=k+2*L,"ambient threshold")
    r0=len(R);s0=len(S);atoms=Space()
    for x in range(1<<k):
        if x.bit_count()<=b:continue
        h=ge
        for j,z in enumerate(X[:k]):h=mul(h,z if x>>j&1 else z^one)
        require(h==lift(1<<x,k,n) and h in I,"embedded point indicator")
        atoms.add(h)
    require(atoms.equal(I) and all(v in V and not syndrome(C,v) for v in T),"all refined targets available")
    require(len(R)==r0 and len(S)<=r0+len(Space(C)),"polynomial-rank refinement ceiling")
    require(len(S)==len(Space(K1.reduce(v) for v in V)),"refined measurement rank exact")
    print("refined ambient n",n,"base",k,"hidden dimension",len(I),"remaining target dimension",len(T),
          "unrefined rank",(1<<n)-len(K),"refined rank",(1<<n)-len(K1),
          "mask rank",r0,"final refined leakage",len(S),"actual gates",gates,flush=True)

if __name__=="__main__":
    rng=Random(120126)
    check_small(rng);check_ambient(rng)
    for n in (2,3,4,5,6,7,8):
        a,b,c=flats(n,rng);print("Moore flats n",n,"normal spaces",a,"flats",b,"rank",c,flush=True)
    refined_history(rng);print("PASS")
