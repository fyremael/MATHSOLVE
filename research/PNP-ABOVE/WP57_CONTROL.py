"""Gate-level clock-control layer; machine step, sizes and payloads are ports.

All gate constraints are polynomial identities over F2:
 z+a*b=0 (and), z+a+b=0 (xor), z+1+a=0 (not).
No truth-table expansion. This is not a compiler for the tree machine.
"""
from itertools import product
from random import Random
import argparse
import json

class Circuit:
    def __init__(self):
        self.nodes=[("const",0),("const",1)]
        self.inputs={}
    def inp(self,name,width):
        ports=[]
        for i in range(width):
            ports.append(len(self.nodes))
            self.nodes.append(("input",name,i))
        self.inputs[name]=ports
        return ports
    def gate(self,op,*args):
        index=len(self.nodes)
        self.nodes.append((op,*args))
        return index
    def AND(self,a,b): return self.gate("and",a,b)
    def XOR(self,a,b): return self.gate("xor",a,b)
    def NOT(self,a): return self.gate("not",a)
    def OR(self,a,b): return self.XOR(self.XOR(a,b),self.AND(a,b))
    def all(self,*xs):
        r=1
        for x in xs: r=self.AND(r,x)
        return r
    def nonzero(self,xs):
        r=0
        for x in xs: r=self.OR(r,x)
        return r
    def sub(self,a,b):
        # a-b modulo 2^k, with final borrow iff a<b.
        borrow=0
        diff=[]
        for x,y in zip(a,b):
            xy=self.XOR(x,y)
            diff.append(self.XOR(xy,borrow))
            borrow=self.OR(self.AND(self.NOT(x),y),
                           self.AND(self.NOT(xy),borrow))
        return diff,borrow
    def evaluate(self,values,outputs):
        v=[]
        for node in self.nodes:
            op,*a=node
            if op=="const": z=a[0]
            elif op=="input": z=(values[a[0]]>>a[1])&1
            elif op=="and": z=v[a[0]]&v[a[1]]
            elif op=="xor": z=v[a[0]]^v[a[1]]
            elif op=="not": z=1^v[a[0]]
            else: raise ValueError(op)
            v.append(z)
        return {name:sum(v[i]<<j for j,i in enumerate(ports)) for name,ports in outputs.items()}

def compile_control(k,p):
    if k<1 or p<1: raise ValueError("positive widths required")
    c=Circuit()
    live=c.inp("live",1)[0]; final=c.inp("final",1)[0]
    rem=c.inp("rem",k); fuel=c.inp("fuel",k)
    cost=c.inp("cost",k); theta=c.inp("theta",k); size=c.inp("size",k)
    payloads=[c.inp(name,p) for name in ("hold","finish","advance","fail")]
    rnew,borrow=c.sub(rem,cost)
    fnew,_=c.sub(fuel,[1]+[0]*(k-1))
    _,over=c.sub(theta,size)
    # Finality takes precedence even when fuel or budget is exhausted.
    hold=c.NOT(live)
    finish=c.AND(live,final)
    pending=c.AND(live,c.NOT(final))
    advance=c.all(pending,c.nonzero(fuel),c.NOT(borrow),c.NOT(over))
    fail=c.AND(pending,c.NOT(advance))
    flags=[hold,finish,advance,fail]
    out=[]
    for column in zip(*payloads):
        z=0
        for flag,value in zip(flags,column):
            z=c.XOR(z,c.AND(flag,value))
        out.append(z)
    outputs={"flags":flags,"live":[advance],
             "rem":[c.AND(advance,x) for x in rnew],
             "fuel":[c.AND(advance,x) for x in fnew],
             "payload":out}
    return c,outputs

def reference(v):
    if not v["live"]: i=0
    elif v["final"]: i=1
    elif v["fuel"] and v["cost"]<=v["rem"] and v["size"]<=v["theta"]: i=2
    else: i=3
    return {"flags":1<<i,"live":int(i==2),
            "rem":v["rem"]-v["cost"] if i==2 else 0,
            "fuel":v["fuel"]-1 if i==2 else 0,
            "payload":v[("hold","finish","advance","fail")[i]]}

def check():
    rng=Random(5701)
    c,o=compile_control(2,8)
    small=0; covered=set()
    for live,final in product(range(2),repeat=2):
        for rem,fuel,cost,theta,size in product(range(4),repeat=5):
            v=dict(live=live,final=final,rem=rem,fuel=fuel,cost=cost,theta=theta,size=size,
                   hold=0x11,finish=0x22,advance=0x44,fail=0x88)
            result=c.evaluate(v,o)
            assert result==reference(v)
            covered.add(result["flags"])
            small+=1
    assert covered=={1,2,4,8}
    large=0; counts={}
    for k in (8,16,32,64,128):
        p=k*2
        c,o=compile_control(k,p)
        counts[k]=len(c.nodes)
        for _ in range(512):
            v={name:rng.getrandbits(len(ports)) for name,ports in c.inputs.items()}
            assert c.evaluate(v,o)==reference(v)
            large+=1
    assert all(counts[2*k] <= 2*counts[k] for k in (8,16,32,64))
    print(f"PASS {small} exhaustive clock cases; {large} wide-word cases; nodes {counts}")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--emit",nargs=2,type=int,metavar=("COUNTER_BITS","PAYLOAD_BITS"))
    a=p.parse_args()
    if a.emit:
        c,o=compile_control(*a.emit)
        print(json.dumps({"nodes":c.nodes,"inputs":c.inputs,"outputs":o}))
    else: check()
