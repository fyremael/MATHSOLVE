"""Exact necessary envelope for rank-three zero-present no-unit flags."""
from itertools import combinations, permutations, product
from collections import Counter

def require(x,msg):
    if not x:raise AssertionError(msg)

S=[frozenset(i for i in range(8) if m>>i&1)
   for m in range(1,256,2)
   if all(m>>(a^b)&1 for a in range(8) if m>>a&1
                      for b in range(8) if m>>b&1)]
ZERO=frozenset({0})
def join(*ss):
    a={0}
    for s in ss:a={x^y for x in a for y in s}
    return frozenset(a)
def rank(s):return len(s).bit_length()-1
def annih(s):
    return frozenset(x for x in range(8)
                     if all((x&y).bit_count()%2==0 for y in s))
def rep(x,L):return min(x^y for y in L)
def cross(a,b):
    return sum((((a>>i&1)*(b>>j&1))^((a>>j&1)*(b>>i&1)))<<k
               for k,(i,j) in enumerate(((1,2),(2,0),(0,1))))

def census():
    require(len(S)==16,"all subspaces of binary three-space")
    cases=[(2,),(3,),(2,2),(4,),(3,2),(2,2,2)]
    totals=[139,92,2232,38,822,14088]
    before=[{(2,2):16},{},{(2,2):32},
            {(2,0):52,(2,1):70,(3,0):18,(3,1):28},
            {(2,0):13,(2,2):16},{(2,2):288}]
    # For the K4 row the pre-primal counts are the same as post-primal.
    for sizes,total,pre_expected in zip(cases,totals,before):
        n=sum(sizes);r=n-len(sizes)
        cnt=0;pre=Counter();post=Counter()
        for lab in sorted(set(permutations(sum(([i]*s for i,s in enumerate(sizes)),[])))):
            labels=[0]*n;d=0;first={}
            for i,g in enumerate(lab):
                if g not in first:first[g]=i
                else:labels[i]=1<<d;d+=1
            edges=[(i,j,labels[i]^labels[j]) for i,j in combinations(range(n),2)
                   if lab[i]==lab[j]]
            allowed=[]
            for i in range(n):
                a=join(*[[0,labels[j]^labels[k]] for j,k in combinations(range(i),2)
                         if lab[j]==lab[k]],*[[0,1<<k] for k in range(r,3)])
                allowed.append([s for s in S if s<=a and rank(s)<=2])
            for p in product(*allowed,S):
                if rank(join(*p))!=3:continue
                # The last space is the aggregate of all non-endpoint pairs.
                # A rank-one individual pair cannot be indispensable.
                if any(rank(p[i])<2 and rank(join(*(p[:i]+p[i+1:])))<3
                       for i in range(n)):continue
                cnt+=1
                comp=[join(*(s for z,s in enumerate(p) if z not in (i,j)))
                      for i,j,e in edges]
                ds=[3-rank(w) for w in comp]
                anns=[annih(join(p[i],p[j])) for i,j,e in edges]
                # Primal paired-plane obstruction. In the second case the
                # complete edge space ensures both operands avoid both endpoints.
                forbidden=any(w==frozenset((0,e)) and
                              ((rank(p[i])==2 and p[i]==p[j]) or
                               (r==3 and lab.count(lab[i])==2))
                              for (i,j,e),w in zip(edges,comp))
                G=0
                for s in p[:-1]:
                    if rank(s)==2:
                        u,v=sorted(s)[1:3];G^=cross(u,v)
                W=p[-1]
                gs=join(*[[0,cross(u,v)] for u,v in combinations(W,2)])
                for k in (1,2,3):
                    for A in S:
                        a=rank(A)
                        if k==1 and a!=1:continue
                        if k==2 and a>2:continue
                        if k==3 and a>1:continue
                        if not any(all(not cross(G^g,f) for f in A) for g in gs):continue
                        m0=0 if k==1 else 1<<a
                        cap=16>>k
                        weights=[min(cap,1<<d) if d<=4-k and len(A&ann)==1 and e in w else 0
                                 for (i,j,e),d,ann,w in zip(edges,ds,anns,comp)]
                        if m0+sum(weights)<8:continue
                        for L in S:
                            if rank(L)!=4-k:continue
                            cells=Counter({0:m0})
                            for (_,_,e),v in zip(edges,weights):cells[rep(e,L)]+=v
                            if len([v for v in cells.values() if v>=cap])!=8//cap:continue
                            pre[k,a]+=1
                            if forbidden:continue
                            post[k,a]+=1
        require(cnt==total,"span profile count")
        require(pre==Counter(pre_expected),"pre-primal survivor count")
        require(post==Counter(pre_expected if sizes==(4,) else {}),"post-primal survivors")
        print(sizes,"span profiles",cnt,"pre",sorted(pre.items()),"post",sorted(post.items()),flush=True)
    print("PASS",flush=True)

if __name__=="__main__":census()
