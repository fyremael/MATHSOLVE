"""SAT-guided row acquisition, using a real CNF solver and exact controls."""
from random import Random
from itertools import product
from sympy import __version__
from sympy.assumptions.cnf import EncodedCNF
from sympy.logic.algorithms.dpll2 import dpll_satisfiable

class Circuit:
    def __init__(self,n):
        self.n=n
        self.count=n+1
        self.false=n+1
        self.clauses=[{-self.false}]
        self.gates=[]
    def copy(self):
        c=Circuit(self.n)
        c.count=self.count
        c.clauses=list(self.clauses)
        c.gates=list(self.gates)
        return c
    def gate(self,op,a,b):
        self.count+=1
        z=self.count
        self.gates.append((z,op,a,b))
        for x,y in product((False,True),repeat=2):
            v=self.op(op,x,y)
            # Implication from each input valuation to the output.
            self.clauses.append({-a if x else a,-b if y else b,z if v else -z})
        return z
    @staticmethod
    def op(op,x,y):
        return (x and y) if op=='and' else (x or y) if op=='or' else x!=y
    def value(self,bits,outs):
        a={i+1:bool(bits>>i&1) for i in range(self.n)}
        a[self.false]=False
        def get(l): return a[abs(l)]==(l>0)
        for z,op,x,y in self.gates:
            a[z]=self.op(op,get(x),get(y))
        return sum(get(l)<<i for i,l in enumerate(outs))
    def find(self,required):
        clauses=self.clauses+[set(required)]
        if not required: return None
        # Explicit Tseitin CNF; integer labels are the solver symbols.
        enc=EncodedCNF(clauses,{i:i for i in range(1,self.count+1)})
        model=dpll_satisfiable(enc)
        if model is False: return None
        assert all(any(bool(model.get(abs(l),False))==(l>0) for l in c) for c in clauses)
        return sum(bool(model.get(i+1,False))<<i for i in range(self.n))

def reduce(row,basis):
    for p,b in sorted(basis.items(),reverse=True):
        if row>>p&1: row^=b
    return row

def add(row,basis):
    row=reduce(row,basis)
    if row: basis[row.bit_length()-1]=row
    return bool(row)

def acquire(c,outs):
    basis={}
    samples=[]
    calls=0
    largest=0
    while True:
        query=c.copy()
        residual=list(outs)
        for p,b in sorted(basis.items(),reverse=True):
            flag=residual[p]
            for j in range(p):
                if b>>j&1:
                    residual[j]=query.gate('xor',residual[j],flag)
            residual[p]=query.false
        calls+=1
        largest=max(largest,len(query.clauses)+1)
        witness=query.find(residual)
        if witness is None: break
        row=c.value(witness,outs)
        assert add(row,basis)
        samples.append(witness)
        assert len(samples)<=len(outs)
    assert calls==len(samples)+1
    return basis,samples,calls,largest

def check():
    rng=Random(291126)
    total_calls=max_clauses=0
    random_cases=64
    for _ in range(random_cases):
        n=rng.randrange(2,7)
        c=Circuit(n)
        for _ in range(12):
            lits=[j for j in range(1,c.count+1)]+[-j for j in range(1,c.count+1)]
            c.gate(rng.choice(('and','or','xor')),rng.choice(lits),rng.choice(lits))
        outs=[rng.choice(tuple(range(1,c.count+1))) for _ in range(rng.randrange(1,9))]
        b,ws,calls,clauses=acquire(c,outs)
        expected={}
        for a in range(1<<n): add(c.value(a,outs),expected)
        assert len(b)==len(expected)
        assert all(reduce(c.value(a,outs),b)==0 for a in range(1<<n))
        total_calls+=calls
        max_clauses=max(max_clauses,clauses)
    # Succinct guard families: rank known without expanding 2^n rows.
    # A planted guard fixes n-r bits; r free bits generate all responses.
    for n in (16,24,32,40):
        for r in (1,3,5):
            c=Circuit(n)
            guard=-c.false
            planted=0
            for j in range(r,n):
                v=rng.randrange(2)
                planted|=v<<j
                guard=c.gate('and',guard,j+1 if v else -(j+1))
            outs=[c.gate('and',i+1,guard) for i in range(r)]
            outs += [outs[0],c.false]
            if r>1: outs.append(c.gate('xor',outs[0],outs[1]))
            b,ws,calls,clauses=acquire(c,outs)
            assert len(b)==r
            assert all(reduce(c.value(planted|i,outs),b)==0 for i in range(1<<r))
            assert all((w>>r)==(planted>>r) for w in ws)
            total_calls+=calls
            max_clauses=max(max_clauses,clauses)
    c=Circuit(8)
    impossible=c.gate('and',1,-1)
    b,ws,calls,clauses=acquire(c,[impossible])
    assert not b and not ws and calls==1
    total_calls+=calls
    print(f"PASS sympy={__version__}; {random_cases} exhaustive circuit controls, 12 guarded succinct systems (up to 40 inputs), 1 zero-rank control; {total_calls} actual SAT calls; max CNF clauses {max_clauses}")
if __name__=='__main__': check()
