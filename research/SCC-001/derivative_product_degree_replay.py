from itertools import combinations
from collections import Counter
from random import Random
from hidden_product_incidence_replay import sets, rank, parity
from translation_bank_replay import formal_gates, diffs
from target_ideal_replay import Space
N=10;L=1<<N
coords=[sum(1<<i for i in range(L) if i>>j&1) for j in range(N)]
dm=[sum(1<<i for i in range(L) if i.bit_count()==d) for d in range(N+1)]
high=[sum(dm[k:]) for k in range(N+1)]
def mob(f,n=N):
 for j in range(n):f^=(f<<(1<<j))&coords[j]
 return f
def degree(f):
 for i in range(N,-1,-1):
  if f&dm[i]:return i
 return -1
def mul(a,b):return mob(mob(a)&mob(b))
def lin(mask,gs):
 z=0
 for j,g in enumerate(gs):
  if mask>>j&1:z^=g
 return z
def representatives(j):
 yield 0,0
 for a in range(1,1<<j):yield a,0
 for a,b in combinations(range(1,1<<j),2):
  if b<a^b:yield a,b
def bank(gs):
 B={};todo=[]
 def add(f):
  while f:
   d=degree(f);p=(f&dm[d]).bit_length()-1
   if p in B:f^=B[p]
   else:B[p]=f;todo.append(f);return
 add(1)
 for f in gs:
  for j in range(N):add((f&coords[j])>>(1<<j))
 for f in todo:
  for j in range(N):add((f&coords[j])>>(1<<j))
 return [(p.bit_count(),mob(f)) for p,f in B.items()]
def anf_gates(ops):
 gs=[]
 for j,(a,b) in enumerate(ops):
  A=(1<<(1<<(2*j)))^lin(a,gs)
  B=(1<<(1<<(2*j+1)))^lin(b,gs)
  gs.append(mul(A,B))
 return gs

def normalize(ops,c):
 # Raw forms represented as masks in ORIGINAL raw coordinates.
 a=[x for x,y in ops];b=[y for x,y in ops]
 ra=[1<<(2*j) for j in range(len(ops))]
 rb=[1<<(2*j+1) for j in range(len(ops))]
 ell=0
 for j in range(len(ops)):
  choices=set(representatives(j))
  p,q=a[j],b[j];r,s=ra[j],rb[j]
  T=next((A,B,C,D) for A,B,C,D in __import__('itertools').product(range(2),repeat=4)
         if A*D^B*C and (A*p^B*q,C*p^D*q) in choices)
  A,B,C,D=T
  v=A*C*p^B*D*q;w=A*C*r^B*D*s
  a[j],b[j]=A*p^B*q,C*p^D*q
  ra[j],rb[j]=A*r^B*s,C*r^D*s
  for k in range(j+1,len(ops)):
   if a[k]>>j&1:a[k]^=v;ra[k]^=w
   if b[k]>>j&1:b[k]^=v;rb[k]^=w
  if c>>j&1:c^=v;ell^=w
 return list(zip(a,b)),list(zip(ra,rb)),c,ell

def controls():
 rng=Random(2026120804);points=0
 for _ in range(120):
  ops=[(rng.randrange(1<<i),rng.randrange(1<<i)) for i in range(5)]
  c=rng.randrange(32);new,raw,d,ell=normalize(ops,c)
  assert all(pair in set(representatives(j)) for j,pair in enumerate(new))
  assert rank(x for ab in raw for x in ab)==10
  g,n=formal_gates(ops);h,_=formal_gates(new)
  a,b=lin(c,g),lin(d,h)
  for x in range(1024):
   y=sum(parity(x&r)<<(2*i+j) for i,ab in enumerate(raw) for j,r in enumerate(ab))
   assert (a>>x&1)==(b>>y&1)^parity(x&ell)
   points+=1
 # Independently span all finite differences in truth space on small histories.
 for j in range(1,5):
  for i in range(12):
   ops=[(rng.randrange(1<<k),rng.randrange(1<<k)) for k in range(j)]
   g,n=formal_gates(ops)
   # Independently extend truth tables from n to ten variables.
   g=[sum(f<<(z*(1<<n)) for z in range(1<<(N-n))) for f in g]
   U=Space([(1<<L)-1,*[d for f in g for d in diffs(f,N)]])
   B=Space(f for d,f in bank(anf_gates(ops)))
   assert U.equal(B)
 print('normalization point identities',points,'independent translation bank spans',48,flush=True)

def census():
 hist=Counter();pairs=0;maxprod=0
 def dfs(gs):
  nonlocal pairs,maxprod
  j=len(gs)
  if j==5:
   U=bank(gs);dmax=max((d for d,f in U),default=0)
   for k,(d,a) in enumerate(U):
    for e,b in U[k:]:
     if d+e<=6:continue
     pairs+=1
     p=mob(a&b)
     assert not p&high[7],"degree-six product capacity"
     maxprod=max(maxprod,degree(p))
   hist[dmax]+=1
   return
  for a,b in representatives(j):
   A=(1<<(1<<(2*j)))^lin(a,gs)
   B=(1<<(1<<(2*j+1)))^lin(b,gs)
   dfs(gs+[mul(A,B)])
 assert [sum(1 for _ in representatives(j)) for j in range(5)]==[1,2,5,15,51]
 dfs([])
 assert hist=={1:1,2:157,3:1176,4:3004,5:3312}
 assert pairs==2768950 and maxprod==6
 print('complete canonical histories',sum(hist.values()),'bank degree histogram',dict(sorted(hist.items())),
       'nontrivial basis products',pairs,'maximum degree',maxprod,flush=True)

def target():
 A,B=sets()
 assert rank(A)==rank(B)==6 and len(A)==len(B)==16
 assert [a for a in A if a&4]==[12]
 S=[a|(b<<6) for a in A for b in A]
 u=[x for x in S if x&4];v=[x for x in S if x&(4<<6)]
 assert len(u)==len(v)==16 and set(u)&set(v)=={780}
 # Sharp degree-six capacity via a six-variable monomial computed by five ANDs.
 f=1<<63
 # In ANF indexing 63 encodes x0*x1*...*x5.
 d1=(f&coords[0])>>1;d2=(f&coords[1])>>2
 assert degree(mul(d1,d2))==6
 print('target rare supports 16,16, intersection 1; degree-six sharp witness PASS',flush=True)

if __name__=='__main__':
 controls();census();target();print('PASS',flush=True)
