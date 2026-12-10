"""Exact finite necessary-envelope exclusion, rank six and kernel dimension two."""
from two_slack_feedback_replay import quotients
from fourier_fibre_replay import require
from itertools import combinations,product
from collections import Counter,defaultdict
# subspaces of K0^* as bitmasks over nonzero vectors: 0,1,2,4,7
A=(0,1,2,4,7)
def rank(x):return 0 if x==0 else 1 if x in (1,2,4) else 2
def partitions(n):
    if not n:
        yield ()
        return
    for p in partitions(n-1):
        for j in range(max(p,default=-1)+2):
            yield (*p,j)
PART=list(partitions(6))
require(len(PART)==203,"all set partitions")
def refine(a,b,r,w,L,As,symp,pairs,cells):
    ct=Counter()
    for part in PART:
        # A distinguished group is the zero outside signature, or no group.
        fixed=Counter({0:2 if symp else 4})
        for i,j,l,v in pairs:
            if part[i]==part[j] and rank(As[i]|As[j])==2:fixed[l]+=v
        # reject even ignoring singleton parity and type if insufficient
        upper=fixed.copy()
        for i in range(6):
            upper[L[1<<i]]+=min(4,2*w[i])
        if any(upper[l]<4 for l in cells):continue
        for zero in range(-1,max(part)+1):
            options=defaultdict(list)
            for i in range(6):
                d=rank(As[i]);p=w[i]
                if part[i]!=zero:
                    m0=min(4,p*2**min(1,r-1));m1=None
                elif d==2:
                    m0=0;m1=2
                elif d==1:
                    m0=min(4,2*p);m1=None
                else:
                    m0=min(4,p) if symp else 0;m1=None
                options[L[1<<i]].append((m0,m1))
            ok=True
            for l in cells:
                even,odd=0,-1000
                for m0,m1 in options[l]:
                    even,odd=max(even+m0,odd+m1 if m1 is not None else -1000),max(odd+m0,even+m1 if m1 is not None else -1000)
                if fixed[l]+(odd if symp and l==0 else even)<4:ok=False;break
            if ok:ct[(len(set(part)),zero>=0)]+=1
    return ct
def forced_edges(r,w,L,As,ao,cells):
    # A common nonzero outside signature permits only two-inactive packets.
    # w times 4 is 2^p; index 6 is the common outside pair, or a dummy
    # optimistic pair if the signature has weight greater than one.
    v=w+[2**(r-1)];Aall=As+(ao,)
    E=[]
    for i,j in combinations(range(7),2):
        if rank(Aall[i]|Aall[j])!=2:continue
        x=(1<<i)^(0 if j==6 else 1<<j)
        E.append((i,j,L[x],v[i]*v[j]))
    require(all(m<=4 for i,j,l,m in E),"uncapped edge mass")
    totals=Counter({0:4})
    for i,j,l,m in E:totals[l]+=m
    require(all(totals[l]>=4 for l in cells),"eligible outside case")
    forced=[(i,j) for i,j,l,m in E if 2*totals[l]-m<8]
    critical=[i for i in range(7) if v[i]>1 and rank(Aall[i])==2]
    # Two full edges sharing a critical pair demand incompatible common rows.
    return not any(sum(i in edge for edge in forced)>1 for i in critical)

def enum():
 ct=Counter(); good=Counter();detail=defaultdict(Counter);outside=Counter()
 for a in range(7):
  for b in range(7-a):
   r=6-2*a-b
   if r<1:continue
   w=[4]*a+[2]*b+[1]*(6-a-b); q=max(2,2**min(2,r-1))
   terms=[(0,4)]+[(1<<i,min(4,q*w[i])) for i in range(6)]+[((1<<i)|(1<<j),min(4,w[i]*w[j])) for i,j in combinations(range(6),2)]
   if sum(v for x,v in terms)<64:continue
   for L in quotients(6,2):
    sums=Counter()
    for x,v in terms:sums[L[x]]+=v
    if len(sums)!=16 or min(sums.values())<4:continue
    ct['profiles']+=1
    require(r in (1,2),"outside information budget")
    cells={L[x] for x in range(64)}
    pairs=[(i,j,L[(1<<i)|(1<<j)],min(4,w[i]*w[j])) for i,j in combinations(range(6),2)]
    for symp in (0,1):
     for As in product(A,repeat=6):
      ct['tests']+=1
      # masses units 1/16. even/odd parity of coefficient /2.
      fixed=Counter({0:2 if symp else 4})
      for i,j,l,v in pairs:
       if rank(As[i]|As[j])==2:fixed[l]+=v
      options=defaultdict(list)
      for i in range(6):
       d=rank(As[i]);p=w[i]
       # weight2 outside singleton can have full mass only if enough information outside.
       m0=min(4,p*2**min(1,r-1)) # w_i * outside w in units of 1/16
       if d==1:m0=max(m0,min(4,2*p))
       if d==0 and symp:m0=max(m0,min(4,p))
       # full-rank weight1 singleton yields entire coset at residue 2 mod4.
       # optional, exact mass 2. Includes overestimate when impossible.
       options[L[1<<i]].append((m0,2 if d==2 else None))
      ok=True
      for l in cells:
       even,odd=0,-1000
       for m0,m1 in options[l]:
        even,odd=max(even+m0,odd+m1 if m1 is not None else -1000),max(odd+m0,even+m1 if m1 is not None else -1000)
       need=symp if l==0 else 0
       if fixed[l]+(odd if need else even)<4:ok=False;break
      if ok:
       ct['pass']+=1;good[(a,b,r,symp)]+=1
       R=refine(a,b,r,w,L,As,symp,pairs,cells)
       if R:
        ct['refined_pass']+=1;ct['partitions']+=sum(R.values());detail[(a,b,r,symp)].update(R)
        require(R==Counter({(1,False):1}) and not symp,"single nonzero signature and isotropic kernel")
        for ao in A:
         Z=fixed.copy() # previous fixed pair mass and iso all-active
         for i in range(6):
          if rank(As[i]|ao)==2:Z[L[1<<i]]+=min(4,w[i]*2**min(1,r-1))
         ct["outside_tests"]+=1
         if all(Z[l]>=4 for l in cells):
          ct["outside_pass"]+=1
          ct["forced_pass"]+=forced_edges(r,w,L,As,ao,cells)
          outside[(a,b,r,rank(ao),tuple(sorted(map(rank,As))))]+=1
 expected={"tests":562500,"outside_tests":2700,"pass":1437,"outside_pass":930,
           "refined_pass":540,"partitions":540,"profiles":18,"forced_pass":0}
 require(dict(ct)==expected,"exact exclusion census")
 require(dict(good)=={(0,5,1,0):985,(0,4,2,0):305,(0,5,1,1):141,(1,3,1,0):6},"stage one profiles")
 require(set(detail)=={(0,4,2,0),(0,5,1,0)},"stage two profiles")
 print("signed kernel exclusion",dict(ct),flush=True)
 print("surviving envelopes before forced-row test",dict(detail),flush=True)

if __name__=="__main__":
    enum();print("PASS",flush=True)
