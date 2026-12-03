import PNPAbove.WP58Compressed
open MIPRE MIPRE.Cost
open PNPAbove.WP58

def trees : Nat → List Data
  | 0 => [.nil]
  | n+1 => let xs := trees n
           .nil :: xs.flatMap (fun a => xs.map (fun b => Data.cons a b))

def rawCases : List Packed :=
  let xs := trees 3
  xs.flatMap (fun a => xs.flatMap (fun b =>
    xs.map (fun c => pack (.cons a (.cons b c)))))

def runCases : List Packed :=
  let xs := trees 2
  (List.range 3).flatMap (fun n => xs.flatMap (fun a =>
    xs.map (fun b => Packed.run n (pack a) (pack b))))

def checkRaw (d : Packed) : Bool :=
  decide (decode (PNPAbove.WP58.stepData d) = Machine.stepData (decode d)) &&
  decide (d.size = (decode d).size) &&
  decide (d.unaryToNat = (decode d).unaryToNat) &&
  (List.range 12).all (fun i => decide (decode (d.getList i) = (decode d).getList i))

def checkTyped (c : Machine.Cfg) : Bool :=
  let d := pack c.toData
  decide (charge d = Machine.stepCost c) &&
  decide (decode (PNPAbove.WP58.stepData d) = (Machine.step c).toData)

def typedCases : List Machine.Cfg :=
  let ds := trees 2
  let ps : List Prog := [.var 0,.var 1,.var 9,.nil,.const .nil,
    .const (.ofNat 3),.cons .nil .nil,.elim 0 .nil (.var 1),
    .let_ .nil (.var 0),.loop (.var 0)]
  ds.flatMap (fun d => ds.flatMap (fun e =>
    (ps.map (fun p => (⟨.ev p,[d,e],[]⟩ : Machine.Cfg))) ++
    ([[],[.cons1 .nil [e]],[.cons2 e],[.let1 .nil [e]],
      [.loop1 (.var 0) [e]]].map (fun k => (⟨.ret d,[e],k⟩ : Machine.Cfg)))))

def hugeCheck : Bool :=
  let B : Nat := 2^128
  let u := Packed.ofNat B
  let p := pack (Prog.toData (.var 0))
  let d := Packed.cons (evD p) (Packed.cons (Packed.cons u .nil) .nil)
  let q := PNPAbove.WP58.stepData d
  let fee := 2*B+2
  let theta := max d.size q.size
  let ok := match tick (Clock.active d fee 1 theta) with
    | .active next r f _ =>
      r == 0 && f == 0 && next.left.right.size == 2*B+1 &&
      match tick (.active next r f theta) with
      | .done result => result.right.size == 2*B+1
      | _ => false
    | _ => false
  let fail := match tick (Clock.active d (fee-1) 1 theta) with
    | .done result => decide (result = Packed.nil)
    | _ => false
  u.size == 2*B+1 && units u ≤ 132 &&
  decide (u.getList (B-1) = Packed.nil) &&
  charge d == fee && ok && fail

#eval (rawCases.length, rawCases.all checkRaw)
#eval (runCases.length, runCases.all checkRaw)
#eval (typedCases.length, typedCases.all checkTyped)
#eval (units (Packed.ofNat (2^128)), (Packed.ofNat (2^128)).size, hugeCheck)
