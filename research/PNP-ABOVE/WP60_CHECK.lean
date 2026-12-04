import PNPAbove.WP60Laws
open MIPRE MIPRE.Cost MIPRE.Cost.Machine
open PNPAbove.WP60

def trees : Nat → List Data
  | 0 => [.nil]
  | n+1 => let xs := trees n
           .nil :: xs.flatMap (fun a => xs.map (Data.cons a))

def templates : List Template :=
  let ds := trees 2
  ds.flatMap (fun a => ds.flatMap (fun b => ds.map (fun r => ⟨a,b,r⟩)))

def exec : Nat → Cfg → Nat → Option (Data × Nat)
  | 0,_,_ => none
  | n+1,c,k =>
    match c.ctrl,c.kont with
    | .ret v,[] => some (v,k)
    | _,_ => exec n (step c) (k+stepCost c)

def check (q : Plan) (v : Data) : Bool :=
  let p := q.code
  match acquire p with
  | none => false
  | some plan =>
    checkPlan p plan &&
    decide (plan.report = q.report) &&
    decide (exec 1000 ⟨.ev p,[v],[]⟩ 0 =
      some (plan.report.result,plan.report.cost v))

def chainChecks : Bool :=
  let ts := templates.take 24
  ts.all (fun a => ts.all (fun b =>
    (trees 2).all (check (.seq (.leaf a) (.leaf b)))))

def nestedChecks : Bool :=
  let ts := templates.take 8
  ts.all (fun a => ts.all (fun b => ts.all (fun c =>
    check (.seq (.seq (.leaf a) (.leaf b)) (.leaf c)) (Data.ofNat 5) &&
    check (.seq (.leaf a) (.seq (.leaf b) (.leaf c))) (Data.ofNat 5))))

def largeCheck (n : Nat) : Bool :=
  let a : Template := ⟨.nil,.nil,Data.ofNat 3⟩
  let b : Template := ⟨Data.ofNat 4,.nil,.cons .nil (Data.ofNat 2)⟩
  let q := Plan.seq (.leaf a) (.leaf b)
  match acquire q.code with
  | none => false
  | some p =>
    let v := 2^n
    checkPlan q.code p &&
      p.report.unaryCost v == a.report.unaryCost v+b.report.cost a.result+1 &&
      decide (p.report.result = b.result)

def rejectChecks : Bool :=
  let t : Template := ⟨.nil,.nil,.nil⟩
  let q := Plan.leaf t
  let bad : List Prog := [.nil,.var 0,.loop .nil,
    .loop (.elim 0 (.const (.cons .nil .nil))
      (.cons (.const .nil) (.var 1))),
    .loop (.elim 0 (.const (.cons .nil .nil))
      (.cons (.const (.cons .nil .nil)) (.var 0))),
    .let_ q.code .nil]
  bad.all (fun p => (acquire p).isNone && !checkPlan p q) &&
    !checkPlan (program ⟨.nil,.nil,Data.ofNat 1⟩) q

#eval (templates.length*5, templates.all (fun t => (trees 2).all (check (.leaf t))))
#eval (24*24*5,chainChecks)
#eval (2*8*8*8,nestedChecks)
#eval ([128,256,512,1024].map (fun n => (n,largeCheck n)))
#eval rejectChecks
