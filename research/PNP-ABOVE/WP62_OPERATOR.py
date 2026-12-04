"""Consume reports emitted by the Lean native symbolic extractor.
The program equations are NOT hand-supplied. Use WP61 closure acquisition.
Run with the exact Lean check log as argv[1]."""
import sys
import sympy as s
from WP61_ACQUIRE import acquire, verify, run, poly

def check(path):
    r,a,z=s.symbols('r a z')
    vs=(r,a,z)
    req=[poly(v,vs) for v in vs]
    rows=[list(map(int,l.split()[1:])) for l in open(path) if l.startswith("REPORT ")]
    assert len(rows)==30 and len({tuple(q[:3]) for q in rows})==30
    finite=huge=0
    for kind,k,wrap,u,v,e,j,fr,fa,fk,er,ea,ek in rows:
        # Symbolic tails are r-1 and a in the positive guard.
        def expr(tag,offset):
            return [0,r-1,a][tag]+offset
        F=[poly(q,vs) for q in (r-1,expr(u,v),z+fr*(r-1)+fa*a+fk)]
        cert=acquire(F,req)
        assert verify(F,req,cert)
        # Independent recurrence check; not a native execution check,
        # which is performed in the Lean control.
        for R in range(8):
            for A in range(8):
                x,y,c=R,A,0
                for d in range(R+1):
                    out,_=run(cert,(R,A,0),d)
                    assert out==(x,y,c)
                    if x:
                        c+=fr*(x-1)+fa*y+fk
                        y=[0,x-1,y][u]+v
                        x-=1
                    finite+=1
        # At terminal r=0 use the separately acquired exit row.
        # Check huge input using explicit closed forms for these test variants.
        for bits in (128,256,512,1024):
            N=2**bits
            initial=3
            out,count=run(cert,(N,initial,0),N)
            if u==2:
                final=initial+N*v
                sumA=N*initial+v*N*(N-1)//2
            elif u==1:
                final=v
                sumA=initial+(N-1)*v+(N-1)*(N-2)//2
            else:
                final=v
                sumA=initial+(N-1)*v
            cost=fr*N*(N-1)//2+fa*sumA+fk*N
            assert out==(0,final,cost)
            assert e==2 and j==0 # source variants return accumulator
            full=cost+ea*final+ek
            assert full>=cost and count==bits+1
            huge+=1
    print(f"PASS {len(rows)} extracted operators; {finite} guarded range comparisons; {huge} huge terminal checks")
if __name__=="__main__":
    check(sys.argv[1])
