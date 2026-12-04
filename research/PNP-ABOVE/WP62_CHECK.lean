import PNPAbove.WP62Symbolic
open MIPRE MIPRE.Cost MIPRE.Cost.Machine
open PNPAbove.WP62

def bump : Nat → Prog → Prog
  | 0,p => p
  | k+1,p => .cons .nil (bump k p)

-- The source variants are constructed in native syntax, not as equations.
-- kind 0 accumulates, kind 1 copies remaining tail, kind 2 resets.
def variant (kind k : Nat) (wrap : Bool) : Prog :=
  let base := if kind = 0 then Prog.var 3
    else if kind = 1 then Prog.var 1 else Prog.nil
  let b := Prog.elim 0 .nil (.elim 0 (.cons .nil (.var 1))
    (.cons (.const (.cons .nil .nil)) (.cons (.var 1) (bump k base))))
  if wrap then .let_ b (.var 0) else b

def exec : Nat → Cfg → Nat → Option (Data × Nat)
  | 0,_,_ => none
  | n+1,c,k =>
    match c.ctrl,c.kont with
    | .ret v,[] => some (v,k)
    | _,_ => exec n (step c) (k+stepCost c)

def code (u : UnaryExpr) : Nat × Nat :=
  match u with
  | .constant k => (0,k)
  | .remaining k => (1,k)
  | .accumulator k => (2,k)

def row (f : Fee) : List Nat := [f.r,f.a,f.k]

def checkOne (kind k : Nat) (wrap : Bool) : IO Unit := do
  let p := variant kind k wrap
  match acquire p with
  | none => throw (IO.userError "acquisition failed")
  | some R =>
    unless checkPositive p R && checkExit p R && decide (R.nextR = .remaining 0) do
      throw (IO.userError "certificate failed")
    let wrong : Report := { R with positiveFee := R.positiveFee.add unitFee }
    if checkPositive p wrong then throw (IO.userError "bad fee accepted")
    let wrongExit : Report := { R with exitFee := R.exitFee.add unitFee }
    if checkExit p wrongExit then throw (IO.userError "bad exit fee accepted")
    for r in List.range 8 do
      for a in List.range 8 do
        let (v,c) := recur R r a
        unless exec 4000 ⟨.ev (.loop p),[PNPAbove.WP61.data r a],[]⟩ 0 =
          some (Data.ofNat v,c) do
          throw (IO.userError "native mismatch")
    let (u,v) := code R.nextA
    let (e,j) := code R.exit
    IO.println s!"REPORT {kind} {k} {if wrap then 1 else 0} {u} {v} {e} {j} {R.positiveFee.r} {R.positiveFee.a} {R.positiveFee.k} {R.exitFee.r} {R.exitFee.a} {R.exitFee.k}"

def checks : IO Unit := do
  for kind in List.range 3 do
    for k in List.range 5 do
      for wrap in [false,true] do
        checkOne kind k wrap
  -- Unknown test of the symbolic accumulator must not be resolved by guessing.
  unless (extract (.elim 0 .nil (.var 1)) [.a]).isNone do
    throw (IO.userError "unknown branch accepted")
  unless (extract (.loop .nil) positiveEnv).isNone do
    throw (IO.userError "nested loop accepted")
  IO.println "PASS 30 sources 1920 native comparisons 60 altered-fee rejections 2 unsupported cases"

#eval checks
