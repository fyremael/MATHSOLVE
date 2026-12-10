"""Exact sampled-CNF AND/XOR synthesis; full truth-table verification of candidates.

Requires python-sat==1.8.dev24 for search only. Structural replay is stdlib.
Masks for operands use input bits followed by earlier gate bits, no constant.
The output mask includes an additional constant at bit n+t.
"""
from itertools import combinations, product
from random import Random
import argparse, json
from hashlib import sha256
from pathlib import Path
from time import monotonic

def dot(a,b):return (a&b).bit_count()&1

def lin(mask,vs):
    z=0
    while mask:
        j=(mask&-mask).bit_length()-1
        z^=vs[j];mask^=1<<j
    return z

def plane(a,b):return tuple(sorted((a,b,a^b)))

def forms(a):return 2*(a&7)+16*((a>>3)&1)+32*(a>>4)

def symmetry_group():
    group=[]
    for cols in product(range(1,8),repeat=3):
        if len({lin(a,cols) for a in range(8)})!=8:continue
        dual=[next(v for v in range(8) if all(dot(v,c)==(b>>i&1) for i,c in enumerate(cols))) for b in range(8)]
        M={x:(lin(x>>1&7,cols)<<1)|(x&16)|(dual[x>>5&7]<<5)
           for x in [forms(a) for a in range(128)]}
        group += [M,{x:((y&14)<<4)|(y&16)|((y&224)>>4) for x,y in M.items()}]
    return group

def first_planes():
    P={plane(a,b) for a,b in combinations([forms(a) for a in range(1,128)],2)}
    group=symmetry_group();reps=[]
    while P:
        a=min(P);O={tuple(sorted(M[x] for x in a)) for M in group}
        assert O<=P
        P-=O;reps.append((a,len(O)))
    assert len(reps)==34 and sum(n for _,n in reps)==2667
    return reps

def block(x):
    a=x&15;b=x>>4&15
    return dot(a,b)^int(b==0)^int(bool(b&1) and a>>1==0)

def target(x):return block(x&255)^block(x>>8)

def truth(n,fn):
    data=bytearray(((1<<n)+7)//8)
    for x in range(1<<n):
        data[x>>3]|=fn(x)<<(x&7)
    return int.from_bytes(data,'little')

def evaluate(n,gates,out,x):
    v=x
    for j,(p,q) in enumerate(gates):v|=(dot(p,v)&dot(q,v))<<(n+j)
    return dot(out,v|1<<(n+len(gates)))

def full_eval(n,gates,out):
    N=1<<n;ones=(1<<N)-1
    X=[truth(n,lambda x,j=j:x>>j&1) for j in range(n)]
    for p,q in gates:X.append(lin(p,X)&lin(q,X))
    return lin(out,X+[ones])

class CNF:
    def __init__(self,n,t,restrict=False):
        self.n=n;self.t=t;self.clauses=[];self.nv=0;self.points={}
        self.ops=[(self.vars(n+j),self.vars(n+j)) for j in range(t)]
        self.out=self.vars(n+t+1)
        self.clauses.append([self.out[n+t-1]]) # minimum budget, last gate used
        # Nonzero independent coefficient pairs in canonical binary row basis.
        # p has lower highest pivot, q has higher highest pivot and q[pivot(p)]=0.
        for p,q in self.ops:
            w=len(p);choices=[]
            for i in range(w):
                for j in range(i+1,w):
                    k=self.new();choices.append(k)
                    for v in [p[i],q[j],-q[i],*[-v for v in p[i+1:]],*[-v for v in q[j+1:]]]:
                        self.add(-k,v)
            self.add(*choices)
        # No dead earlier gate in a minimal circuit.
        for j in range(t-1):
            self.add(self.out[n+j],*[v[n+j] for pair in self.ops[j+1:] for v in pair])
        if restrict:
            assert (n,t)==(16,9)
            p,q=self.ops[0];choices=[]
            for (a,b,_),_ in first_planes():
                k=self.new();choices.append(k)
                for bits,coeff in [(a,p),(b,q)]:
                    for i,v in enumerate(coeff):self.add(-k,v if bits>>i&1 else -v)
            self.add(*choices)
    def new(self):
        self.nv+=1;return self.nv
    def vars(self,n):return [self.new() for _ in range(n)]
    def add(self,*c):self.clauses.append(list(c))
    def AND(self,a,b):
        y=self.new();self.add(-y,a);self.add(-y,b);self.add(y,-a,-b);return y
    def XOR(self,vs):
        if not vs:
            y=self.new();self.add(-y);return y
        y=vs[0]
        for b in vs[1:]:
            a=y;y=self.new()
            self.add(-a,-b,-y);self.add(a,b,-y);self.add(a,-b,y);self.add(-a,b,y)
        return y
    def form(self,coeff,x,gs):
        return self.XOR([v for i,v in enumerate(coeff[:self.n]) if x>>i&1]+
                        [self.AND(v,g) for v,g in zip(coeff[self.n:],gs)])
    def point(self,x,expected):
        if x in self.points:
            assert self.points[x]==expected;return
        self.points[x]=expected;gs=[]
        for p,q in self.ops:gs.append(self.AND(self.form(p,x,gs),self.form(q,x,gs)))
        y=self.XOR([self.form(self.out[:-1],x,gs),self.out[-1]])
        self.add(y if expected else -y)
    def decode(self,model):
        S={v for v in model if v>0}
        mask=lambda vs:sum((v in S)<<i for i,v in enumerate(vs))
        return [(mask(p),mask(q)) for p,q in self.ops],mask(self.out)
    def write(self,path):
        with open(path,'w') as f:
            f.write(f'p cnf {self.nv} {len(self.clauses)}\n')
            for c in self.clauses:f.write(' '.join(map(str,c))+' 0\n')

def initial_points(seed):
    rng=Random(seed);S={0,*[1<<i for i in range(16)]}
    for x in [0,*(1<<i for i in range(16)),*[rng.randrange(65536) for _ in range(8)]]:
        S|={x^a^b for a in (0,16) for b in (0,4096)}
    return sorted(S)

def search(budget,rounds,seed,path):
    from pysat.solvers import Cadical195
    f=CNF(16,9,True);wanted=truth(16,target)
    for x in initial_points(seed):f.point(x,target(x))
    rng=Random(seed+1);records=[]
    with Cadical195(bootstrap_with=f.clauses,with_proof=True) as solver:
        fed=len(f.clauses)
        for i in range(rounds):
            solver.conf_budget(budget);start=monotonic()
            ans=solver.solve_limited();rec={'round':i,'points':len(f.points),'vars':f.nv,
                'clauses':len(f.clauses),'result':ans,'stats':solver.accum_stats()}
            if ans is True:
                gates,out=f.decode(solver.get_model())
                assert all(evaluate(16,gates,out,x)==v for x,v in f.points.items())
                err=full_eval(16,gates,out)^wanted
                rec['errors']=err.bit_count()
                rec['sample_points']=list(f.points)
                rec['candidate']={'gates':gates,'out':out}
                if not err:rec['witness']={'gates':gates,'out':out}
                else:
                    E=[]
                    while err and len(E)<8:
                        x=next((r for r in (rng.randrange(65536) for _ in range(64)) if err>>r&1),(err&-err).bit_length()-1)
                        E.append(x)
                        for a in (0,16):
                            for b in (0,4096):
                                y=x^a^b;f.point(y,target(y));err&=~(1<<y)
                    for c in f.clauses[fed:]:solver.add_clause(c)
                    fed=len(f.clauses)
            rec['seconds']=round(monotonic()-start,3);records.append(rec)
            print(json.dumps(rec,sort_keys=True),flush=True)
            if ans is False:
                f.write(str(path)+'.cnf')
                proof=solver.get_proof()
                if proof is not None:Path(str(path)+'.drat').write_text('\n'.join(proof)+'\n')
                break
            if rec.get('witness'):break
        f.write(str(path)+'.cnf')
    result={'seed':seed,'budget_per_round':budget,'records':records,'final_points':list(f.points),
            'cnf_sha256':sha256(Path(str(path)+'.cnf').read_bytes()).hexdigest(),
            'verdict':'WITNESS' if any(r.get('witness') for r in records) else 'UNSAT_UNCHECKED' if records[-1]['result'] is False else 'OPEN'}
    Path(str(path)+'.json').write_text(json.dumps(result,indent=2)+'\n')
    print('FINAL',result['verdict'],result['cnf_sha256'],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--budget',type=int,default=10000)
    p.add_argument('--rounds',type=int,default=4);p.add_argument('--seed',type=int,default=20261210)
    p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    search(a.budget,a.rounds,a.seed,a.output)
