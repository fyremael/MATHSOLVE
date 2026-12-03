import PNPAbove.WP59Composition
open MIPRE MIPRE.Cost MIPRE.Cost.Machine
open PNPAbove.WP59

def runTicks : Nat → PNPAbove.WP58.Clock → PNPAbove.WP58.Clock
  | 0,s => s
  | n+1,s => runTicks n (PNPAbove.WP58.tick s)

def resultTag (s : PNPAbove.WP58.Clock) : Option Bool :=
  match s with
  | .active _ _ _ _ => none
  | .done r => some (r ≠ PNPAbove.WP58.Packed.nil)

def smallClock (n : Nat) : Bool :=
  let k := total n
  let ok := resultTag (runTicks (7*n+5) (packedStart n k))
  let fail := resultTag (runTicks (7*n+5) (packedStart n (k-1)))
  ok == some true && fail == some false

def smallRange (a d : Nat) : Bool :=
  let s := stage (a+d)
  let k := d*(2*a+d+7)
  let m := 7*d
  checkRange (a+d) a d m k &&
    decide ((step^[m]) s = stage a) &&
    decide (costSum s m = k) &&
    !checkRange (a+d) a d m (k+1) &&
    !checkRange (a+d) a d (m+1) k &&
    !checkRange (a+d+1) a d m k &&
    !checkRange (a+d) (a+1) d m k

def hugeRange (n : Nat) : Bool :=
  let a := 2^n
  let d := 2^n
  let k := d*(2*a+d+7)
  checkRange (a+d) a d (7*d) k &&
  !checkRange (a+d) a d (7*d) (k-1) &&
  !checkRange (a+d) a d (7*d-1) k &&
  decide (total (a+d) = k + total a)

def oracleControl (n : Nat) : Bool :=
  (List.range n).all fun j =>
    ((changed j)^[n]) (some 0) == none &&
      (List.range n).all (fun i =>
        if i = j then true else changed j (some i) == chain (some i))

#eval ((List.range 32).length,(List.range 32).all smallClock)
#eval (256, (List.range 16).all (fun a => (List.range 16).all (smallRange a)))
#eval ([128,256,512,1024].map (fun n => (n,hugeRange n)))
#eval (Nat.size (2^128), 7*(2^128 : Nat)+4, total (2^128))
#eval (64,(List.range 64).all oracleControl)
