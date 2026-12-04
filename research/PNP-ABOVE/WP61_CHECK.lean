import PNPAbove.WP61Closure
open MIPRE MIPRE.Cost MIPRE.Cost.Machine
open PNPAbove.WP61

def nativeRange (r a d : Nat) : Bool :=
  let s := stage (r+d) a
  decide ((step^[16*d]) s = stage r (a+d)) &&
  decide (costSum s (16*d) = d*(2*(r+d+a)+12)) &&
  decide ((op^[d]) (obs (r+d) a) = obs r (a+d))

def runTicks : Nat → PNPAbove.WP58.Clock → PNPAbove.WP58.Clock
  | 0,s => s
  | n+1,s => runTicks n (PNPAbove.WP58.tick s)

def packedStart (r a k : Nat) : PNPAbove.WP58.Clock :=
  let v := PNPAbove.WP58.Packed.cons (PNPAbove.WP58.Packed.ofNat r)
    (PNPAbove.WP58.Packed.ofNat a)
  .active (.cons (PNPAbove.WP58.evD (PNPAbove.WP58.pack program.toData))
    (.cons (.cons v .nil) .nil)) k (3*k+1) (thetaFun (k+esize program+v.size))

def output (s : PNPAbove.WP58.Clock) : Option Data :=
  match s with
  | .active _ _ _ _ => none
  | .done r => some (PNPAbove.WP58.decode r)

def clockCase (r a : Nat) : Bool :=
  let k := r*(2*(r+a)+12)+2*(a+r)+7
  let ticks := 16*r+10
  decide (output (runTicks ticks (packedStart r a k)) =
    some (.cons (.cons .nil .nil) (Data.ofNat (r+a)))) &&
  decide (output (runTicks ticks (packedStart r a (k-1))) = some .nil)

#eval (16*16*8, (List.range 16).all fun r =>
  (List.range 16).all fun a => (List.range 8).all (nativeRange r a))
#eval (256,(List.range 16).all fun r => (List.range 16).all (clockCase r))
