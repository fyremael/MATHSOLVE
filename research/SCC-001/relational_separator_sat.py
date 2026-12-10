"""Exact linear-subspace separator contraction of AND/XOR gate equations."""
from affine_continuation_sat import basis,solve_image
from heapq import heappush,heappop

def parity(x): return x.bit_count()&1

def coordinates(B,rows):
    return tuple(solve_image(B,v) for v in rows)

def intersection(A,B):
    # Track A's component during elimination of A+B.
    piv={}; out=[]
    for group,rows in enumerate((A,B)):
        for v in rows:
            a=v if group==0 else 0
            while v:
                k=(v&-v).bit_length()-1
                if k in piv:
                    w,x=piv[k];v^=w;a^=x
                else:
                    piv[k]=(v,a);break
            if not v:out.append(a)
    return basis(out)

def factors(c):
    # Each record is (linear forms, affine constants, predicate type).
    F=[((a>>1,b>>1,1<<(c.n+j)),(a&1,b&1,0),0)
       for j,(a,b) in enumerate(c.gates)]
    F.append(((c.out>>1,),(c.out&1,),1))
    return F

def leaf_ok(f,val):
    rows,cs,typ=f
    if typ==1:return (val&1)^cs[0]
    a,b,g=[((val>>i)&1)^cs[i] for i in range(3)]
    return (a&b)==g

def restrict(key,coords):
    return sum(parity(key&v)<<i for i,v in enumerate(coords))

def tree_leaves(tree):
    if isinstance(tree,int):return [tree]
    return tree_leaves(tree[0])+tree_leaves(tree[1])

def balanced(ids):
    if len(ids)==1:return ids[0]
    k=len(ids)//2
    return balanced(ids[:k]),balanced(ids[k:])

def greedy_tree(F):
    """Polynomial heuristic, exact cut rank; no optimality guarantee."""
    m=len(F); spans=[basis(f[0]) for f in F]; total=len(basis(v for B in spans for v in B))
    active={i:(i,spans[i],1) for i in range(m)}
    heap=[];rankwork=0
    def add(i,j):
        nonlocal rankwork
        _,A,size=active[i];_,B,s2=active[j]
        C=basis(A+B)
        O=basis(v for z,(_,R,_) in active.items() if z not in (i,j) for v in R)
        rankwork+=1
        w=len(C)+len(O)-total
        score=(w,-(len(A)+len(B)-len(C)),size+s2,i,j)
        heappush(heap,(score,C))
    for i in range(m):
        for j in range(i+1,m):add(i,j)
    k=m
    while len(active)>1:
        while True:
            (_,_,_,i,j),C=heappop(heap)
            if i in active and j in active:break
        T,_,s=active.pop(i);U,_,r=active.pop(j)
        active[k]=((T,U),C,s+r)
        # Unchanged clusters have unchanged pair cut ranks; no rescan.
        for i in active:
            if i!=k:add(i,k)
        k+=1
    return next(iter(active.values()))[0],rankwork

def contract(c,tree,cap=None):
    F=factors(c); m=len(F); D=c.n+len(c.gates)
    if sorted(tree_leaves(tree))!=list(range(m)):raise ValueError("invalid factor tree")
    spans=[basis(f[0]) for f in F]
    stats={"width":0,"join_width":0,"rows":0,"transitions":0}
    def go(T,ids):
        V=basis(v for i in ids for v in spans[i])
        B=intersection(V,basis(v for j in range(m) if j not in ids for v in spans[j]))
        stats["width"]=max(stats["width"],len(B))
        if cap is not None and len(B)>cap:raise OverflowError("separator cap")
        bc=coordinates(V,B)
        table=[None]*(1<<len(B))
        if isinstance(T,int):
            fc=coordinates(V,F[T][0])
            for z in range(1<<len(V)):
                if leaf_ok(F[T],restrict(z,fc)):
                    k=restrict(z,bc)
                    if table[k] is not None: table[k]=(table[k][0]+1,table[k][1])
                    else:table[k]=(1,z)
            stats["transitions"]+=1<<len(V)
        else:
            L,R=T; li=set(tree_leaves(L));ri=ids-li
            A,C,lt=go(L,li); E,H,rt=go(R,ri)
            S=basis(C+H)
            stats["join_width"]=max(stats["join_width"],len(S))
            if cap is not None and len(S)>2*cap:raise OverflowError("join cap")
            sc,hc,pc=coordinates(S,C),coordinates(S,H),coordinates(S,B)
            # Merge compatible full child witnesses only for new parent keys.
            ac,ec=coordinates(V,A),coordinates(V,E)
            cols=tuple(sum(((row>>i)&1)<<j for j,row in enumerate(ac+ec)) for i in range(len(V)))
            for z in range(1<<len(S)):
                stats["transitions"]+=1
                l=lt[restrict(z,sc)];r=rt[restrict(z,hc)]
                if not l or not r:continue
                key=restrict(z,pc); mass=l[0]*r[0]
                if table[key] is not None:table[key]=(table[key][0]+mass,table[key][1])
                else:
                    wit=solve_image(cols,l[1]|(r[1]<<len(A)))
                    table[key]=(mass,wit)
        stats["rows"]+=sum(v is not None for v in table)
        return V,B,table
    V,B,tab=go(tree,set(range(m)))
    assert not B
    if tab[0] is None:return 0,None,stats
    ct,z=tab[0]
    cols=tuple(sum(((row>>i)&1)<<j for j,row in enumerate(V)) for i in range(D))
    witness=solve_image(cols,z)&((1<<c.n)-1)
    assert c.evaluate(witness)==1
    return ct<<(D-len(V)),witness,stats
