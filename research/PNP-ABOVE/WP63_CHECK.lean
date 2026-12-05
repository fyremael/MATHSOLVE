import PNPAbove.WP63DAG
open MIPRE MIPRE.Cost MIPRE.Cost.Machine
open PNPAbove.WP62 PNPAbove.WP63

def initial : Graph := [⟨.nil,unitFee⟩,⟨.r,⟨2,0,1⟩⟩,⟨.a,⟨0,2,1⟩⟩]

def duplication : Nat → Prog
  | 0 => .nil
  | n+1 => .let_ (duplication n) (.cons (.var 0) (.var 0))

def dupCase (n : Nat) : IO Unit := do
  let p := duplication n
  match build p [] [] with
  | none => throw (IO.userError "duplication build failed")
  | some (i,f,g) =>
    let expectSize := 2^(n+1)-1
    let expectFee := 2^(n+2)+2*n-3
    unless checkReport g p [] i f && decide (g.length=n+1) &&
      decide (i=n) && decide ((read g i).size=⟨0,0,expectSize⟩) &&
      decide (f=⟨0,0,expectFee⟩) do
      throw (IO.userError "duplication check failed")
    if n ≤ 8 then
      unless extract p [] = some (meaning g i,f) &&
        decide ((subtrees (meaning g i)).card = n+1) do
        throw (IO.userError "expanded comparison failed")
    IO.println s!"DUP {n} {sourceUnits p} {g.length} {Nat.log2 expectSize+1} {Nat.log2 expectFee+1}"

def bump : Nat → Prog → Prog
  | 0,p => p
  | k+1,p => .cons .nil (bump k p)

def variant (kind k : Nat) (wrap : Bool) : Prog :=
  let base := if kind = 0 then Prog.var 3
    else if kind = 1 then Prog.var 1 else Prog.nil
  let b := Prog.elim 0 .nil (.elim 0 (.cons .nil (.var 1))
    (.cons (.const (.cons .nil .nil)) (.cons (.var 1) (bump k base))))
  if wrap then .let_ b (.var 0) else b

def posGraph : Nat × Graph :=
  let (x,g) := intern initial (.cons 0 1)
  intern g (.cons x 2)

def zeroGraph : Nat × Graph := intern initial (.cons 0 2)

def variantCase (p : Prog) (start : Nat × Graph) : IO Unit := do
  let (root,g) := start
  match build p [root] g with
  | none => throw (IO.userError "variant build failed")
  | some (i,f,H) =>
    unless checkReport H p [root] i f &&
      decide (H.length ≤ g.length+sourceUnits p) &&
      extract p (envMeaning H [root]) = some (meaning H i,f) do
      throw (IO.userError "variant mismatch")
    if checkReport H p [root] i (f.add unitFee) then
      throw (IO.userError "altered fee accepted")
    if checkReport H p [root] (H.length+1) f then
      throw (IO.userError "altered root accepted")

def checks : IO Unit := do
  for n in [0,1,2,4,8,16,32,64,128,256,512,1024] do dupCase n
  for kind in List.range 3 do
    for k in List.range 5 do
      for wrap in [false,true] do
        variantCase (variant kind k wrap) posGraph
        variantCase (variant kind k wrap) zeroGraph
  unless !checkGraph [⟨.nil,⟨0,0,2⟩⟩] &&
    !checkGraph [⟨.cons 0 0,⟨0,0,3⟩⟩] &&
    !checkGraph [⟨.cons 1 1,⟨0,0,3⟩⟩,⟨.nil,unitFee⟩] &&
    !checkGraph [⟨.nil,unitFee⟩,⟨.cons 0 0,⟨0,0,2⟩⟩] &&
    (build (.elim 0 .nil (.var 1)) [2] initial).isNone &&
    (build (.loop .nil) [] initial).isNone &&
    (build (.var 0) [] initial).isNone do
    throw (IO.userError "invalid graph/source accepted")
  IO.println "PASS 12 duplication depths; 5 expanded comparisons; 60 source/guard comparisons; 120 altered report rejections; 4 invalid graphs; 3 unsupported sources"

-- Explicitly raise only the test evaluator limit; the proof module remains unchanged.
set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
#eval checks
