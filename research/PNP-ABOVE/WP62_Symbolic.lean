import PNPAbove.WP61Closure

namespace PNPAbove.WP62
open MIPRE MIPRE.Cost

/-- Two opaque unary tails. A symbolic constructor is an exact shape,
not a sample; unknown zero tests are rejected. -/
inductive Shape
  | nil
  | r
  | a
  | cons (x y : Shape)
  deriving DecidableEq

def Shape.value (r a : Nat) : Shape → Data
  | .nil => .nil
  | .r => Data.ofNat r
  | .a => Data.ofNat a
  | .cons x y => .cons (x.value r a) (y.value r a)

def literal : Data → Shape
  | .nil => .nil
  | .cons x y => .cons (literal x) (literal y)

@[simp] theorem literal_exact (d : Data) (r a : Nat) :
    (literal d).value r a = d := by
  induction d <;> simp [literal,Shape.value, *]

structure Fee where
  r : Nat
  a : Nat
  k : Nat
  deriving DecidableEq

def Fee.value (f : Fee) (r a : Nat) : Nat := f.r*r+f.a*a+f.k
def Fee.add (f g : Fee) : Fee := ⟨f.r+g.r,f.a+g.a,f.k+g.k⟩
def unitFee : Fee := ⟨0,0,1⟩

@[simp] theorem fee_add (f g : Fee) (r a : Nat) :
    (f.add g).value r a = f.value r a+g.value r a := by
  simp [Fee.add,Fee.value]
  ring

@[simp] theorem fee_unit (r a : Nat) : unitFee.value r a = 1 := by simp [unitFee,Fee.value]

def Shape.fee : Shape → Fee
  | .nil => unitFee
  | .r => ⟨2,0,1⟩
  | .a => ⟨0,2,1⟩
  | .cons x y => (x.fee.add y.fee).add unitFee

theorem unary_size (n : Nat) : (Data.ofNat n).size = 2*n+1 := by
  induction n <;> simp [Data.ofNat, *] <;> omega

@[simp] theorem shape_size (s : Shape) (r a : Nat) :
    s.fee.value r a = (s.value r a).size := by
  induction s with
  | nil => simp [Shape.fee,Shape.value]
  | r => simp [Shape.fee,Shape.value,Fee.value,unary_size]
  | a => simp [Shape.fee,Shape.value,Fee.value,unary_size]
  | cons x y hx hy => simp [Shape.fee,Shape.value,hx,hy]

def envValue (r a : Nat) (e : List Shape) : Env := e.map (Shape.value r a)

theorem lookup_exact (e : List Shape) (i r a : Nat) :
    (e.getD i .nil).value r a = (envValue r a e).get i := by
  induction e generalizing i with
  | nil => simp [envValue,Shape.value]
  | cons x e ih =>
    cases i with
    | zero => simp [envValue]
    | succ i => simpa [envValue] using ih i

/-- Structural evaluator for all loop-free native instructions.
The fee is independently accumulated by the native Eval rules. -/
def extract : Prog → List Shape → Option (Shape × Fee)
  | .var i,e =>
    let v := e.getD i .nil
    some (v,v.fee.add unitFee)
  | .nil,_ => some (.nil,unitFee)
  | .const d,_ => some (literal d,⟨0,0,d.size⟩)
  | .cons p q,e => do
    let (x,f) ← extract p e
    let (y,g) ← extract q e
    pure (.cons x y,(f.add g).add unitFee)
  | .let_ p q,e => do
    let (x,f) ← extract p e
    let (y,g) ← extract q (x::e)
    pure (y,(f.add g).add unitFee)
  | .elim i p q,e =>
    match e.getD i .nil with
    | .nil => (extract p e).map (fun (x,f) => (x,f.add unitFee))
    | .cons x y => (extract q (x::y::e)).map (fun (v,f) => (v,f.add unitFee))
    | _ => none
  | .loop _,_ => none

theorem extract_sound (p : Prog) (e : List Shape) (s : Shape) (f : Fee)
    (h : extract p e = some (s,f)) (r a : Nat) :
    Eval (envValue r a e) p (s.value r a) (f.value r a) := by
  induction p generalizing e s f with
  | var i =>
    simp [extract] at h
    obtain ⟨rfl,rfl⟩ := h
    rw [fee_add,fee_unit,shape_size]
    change Eval _ _ ((e.getD i .nil).value r a) (((e.getD i .nil).value r a).size+1)
    rw [lookup_exact]
    exact Eval.var _ _
  | nil =>
    simp [extract] at h
    obtain ⟨rfl,rfl⟩ := h
    simpa only [Shape.value,fee_unit] using Eval.nil (envValue r a e)
  | const d =>
    simp [extract] at h
    obtain ⟨rfl,rfl⟩ := h
    simpa [Fee.value] using Eval.const (envValue r a e) d
  | cons p q hp hq =>
    simp only [extract] at h
    cases hx : extract p e with
    | none => simp [hx] at h
    | some xf =>
      obtain ⟨x,b⟩ := xf
      cases hy : extract q e with
      | none => simp [hx,hy] at h
      | some yg =>
        obtain ⟨y,c⟩ := yg
        simp [hx,hy] at h
        obtain ⟨rfl,rfl⟩ := h
        simpa only [Shape.value,fee_add,fee_unit] using Eval.cons (hp _ _ _ hx) (hq _ _ _ hy)
  | let_ p q hp hq =>
    simp only [extract] at h
    cases hx : extract p e with
    | none => simp [hx] at h
    | some xf =>
      obtain ⟨x,b⟩ := xf
      cases hy : extract q (x::e) with
      | none => simp [hx,hy] at h
      | some yg =>
        obtain ⟨y,c⟩ := yg
        simp [hx,hy] at h
        obtain ⟨rfl,rfl⟩ := h
        simpa only [fee_add,fee_unit] using Eval.let_ (hp _ _ _ hx) (hq _ _ _ hy)
  | elim i p q hp hq =>
    have hl := lookup_exact e i r a
    change (match e.getD i .nil with
      | .nil => (extract p e).map (fun (x,f) => (x,f.add unitFee))
      | .cons x y => (extract q (x::y::e)).map (fun (v,f) => (v,f.add unitFee))
      | _ => none) = some (s,f) at h
    cases hv : e.getD i .nil with
    | nil =>
      rw [hv] at h
      cases hx : extract p e with
      | none => simp only [hx,Option.map_none,Option.map_some,Option.some.injEq,Prod.mk.injEq,reduceCtorEq] at h
      | some xf =>
        obtain ⟨x,b⟩ := xf
        simp only [hx,Option.map_none,Option.map_some,Option.some.injEq,Prod.mk.injEq,reduceCtorEq] at h
        obtain ⟨rfl,rfl⟩ := h
        have hh : (envValue r a e).get i = .nil := by rw [hv] at hl; exact hl.symm
        simpa only [fee_add,fee_unit] using Eval.elim_nil hh (hp _ _ _ hx)
    | r => rw [hv] at h; contradiction
    | a => rw [hv] at h; contradiction
    | cons x y =>
      rw [hv] at h
      cases hx : extract q (x::y::e) with
      | none => simp only [hx,Option.map_none,Option.map_some,Option.some.injEq,Prod.mk.injEq,reduceCtorEq] at h
      | some zf =>
        obtain ⟨z,b⟩ := zf
        simp only [hx,Option.map_none,Option.map_some,Option.some.injEq,Prod.mk.injEq,reduceCtorEq] at h
        obtain ⟨rfl,rfl⟩ := h
        have hh : (envValue r a e).get i = .cons (x.value r a) (y.value r a) := by
          rw [hv] at hl
          exact hl.symm
        simpa only [fee_add,fee_unit] using Eval.elim_cons hh (hq _ _ _ hx)
  | loop p hp => simp [extract] at h

def positiveEnv : List Shape := [.cons (.cons .nil .r) .a]
def zeroEnv : List Shape := [.cons .nil .a]

theorem positive_sound (p : Prog) (s : Shape) (f : Fee)
    (h : extract p positiveEnv = some (s,f)) (r a : Nat) :
    Eval [WP61.data (r+1) a] p (s.value r a) (f.value r a) := by
  simpa [positiveEnv,envValue,Shape.value,WP61.data,Data.ofNat] using extract_sound p _ _ _ h r a

theorem zero_sound (p : Prog) (s : Shape) (f : Fee)
    (h : extract p zeroEnv = some (s,f)) (a : Nat) :
    Eval [WP61.data 0 a] p (s.value 0 a) (f.value 0 a) := by
  simpa [zeroEnv,envValue,Shape.value,WP61.data,Data.ofNat] using extract_sound p _ _ _ h 0 a

/-- Read an exact unary affine shape: constant, remaining tail plus
constant, or accumulator plus constant. This does not unfold a tail. -/
inductive UnaryExpr
  | constant (n : Nat)
  | remaining (n : Nat)
  | accumulator (n : Nat)
  deriving DecidableEq

def UnaryExpr.value (r a : Nat) : UnaryExpr → Nat
  | .constant n => n
  | .remaining n => r+n
  | .accumulator n => a+n

def UnaryExpr.inc : UnaryExpr → UnaryExpr
  | .constant n => .constant (n+1)
  | .remaining n => .remaining (n+1)
  | .accumulator n => .accumulator (n+1)

def unary : Shape → Option UnaryExpr
  | .nil => some (.constant 0)
  | .r => some (.remaining 0)
  | .a => some (.accumulator 0)
  | .cons .nil x => (unary x).map UnaryExpr.inc
  | _ => none

theorem unary_sound (s : Shape) (u : UnaryExpr)
    (h : unary s = some u) (r a : Nat) :
    s.value r a = Data.ofNat (u.value r a) := by
  induction s generalizing u with
  | nil => simp [unary] at h; subst u; rfl
  | r => simp [unary] at h; subst u; simp [Shape.value,UnaryExpr.value]
  | a => simp [unary] at h; subst u; simp [Shape.value,UnaryExpr.value]
  | cons x y hx hy =>
    cases x <;> simp only [unary] at h <;> try contradiction
    cases he : unary y with
    | none => simp [he] at h
    | some v =>
      simp [he] at h
      subst u
      rw [Shape.value,hy _ he]
      cases v <;> simp [UnaryExpr.inc,UnaryExpr.value,Data.ofNat,Shape.value,Nat.add_assoc]

structure Report where
  nextR : UnaryExpr
  nextA : UnaryExpr
  positiveFee : Fee
  exit : UnaryExpr
  exitFee : Fee
  deriving DecidableEq

/-- Compile the two guarded symbolic evaluations into a recurrence.
The output tag must be syntactically known; no branch is guessed. -/
def acquire (p : Prog) : Option Report := do
  let (s,f) ← extract p positiveEnv
  let (t,g) ← extract p zeroEnv
  match s,t with
  | .cons (.cons _ _) (.cons x y), .cons .nil v =>
    let R ← unary x
    let A ← unary y
    let E ← unary v
    pure ⟨R,A,f.add unitFee,E,g.add unitFee⟩
  | _,_ => none

/-- A report is checked against the actual extracted shape and charge,
with arbitrary known nonzero continuation tag. -/
def checkPositive (p : Prog) (R : Report) : Bool :=
  match extract p positiveEnv with
  | some (.cons (.cons _ _) (.cons x y),f) =>
    decide (unary x = some R.nextR ∧ unary y = some R.nextA ∧
      f.add unitFee = R.positiveFee)
  | _ => false

def checkExit (p : Prog) (R : Report) : Bool :=
  match extract p zeroEnv with
  | some (.cons .nil v,f) =>
    decide (unary v = some R.exit ∧ f.add unitFee = R.exitFee)
  | _ => false

theorem checked_positive (p : Prog) (R : Report)
    (h : checkPositive p R = true) (r a : Nat) :
    ∃ x y : Data, ∃ c : Nat,
      Eval [WP61.data (r+1) a] p
        (.cons (.cons x y) (WP61.data (R.nextR.value r a) (R.nextA.value r a))) c ∧
      c+1 = R.positiveFee.value r a := by
  unfold checkPositive at h
  split at h
  · rename_i x y u v f he
    obtain ⟨hu,hv,hf⟩ := of_decide_eq_true h
    have hh := positive_sound p _ _ he r a
    refine ⟨x.value r a,y.value r a,f.value r a,?_,?_⟩
    · simpa only [Shape.value,unary_sound u _ hu,unary_sound v _ hv,WP61.data] using hh
    · rw [← hf,fee_add,fee_unit]
  · contradiction

theorem checked_exit (p : Prog) (R : Report)
    (h : checkExit p R = true) (a : Nat) :
    ∃ c : Nat, Eval [WP61.data 0 a] p (.cons .nil (Data.ofNat (R.exit.value 0 a))) c ∧
      c+1 = R.exitFee.value 0 a := by
  unfold checkExit at h
  split at h
  · rename_i v f he
    obtain ⟨hv,hf⟩ := of_decide_eq_true h
    refine ⟨f.value 0 a,?_,?_⟩
    · simpa only [Shape.value,unary_sound v _ hv] using zero_sound p _ _ he a
    · rw [← hf,fee_add,fee_unit]
  · contradiction

/-- General charged iteration across an explicitly justified guard.
The output result at the end is independent of any orbit extrapolation. -/
theorem guarded_loop (p : Prog) (A : Nat → Nat → Nat)
    (c : Nat → Nat → Nat) (E : Nat → Nat) (e : Nat → Nat)
    (positive : ∀ r a, ∃ x y : Data,
      Eval [WP61.data (r+1) a] p
        (.cons (.cons x y) (WP61.data r (A r a))) (c r a))
    (zero : ∀ a, Eval [WP61.data 0 a] p (.cons .nil (Data.ofNat (E a))) (e a)) :
    ∀ r a, ∃ v t, Eval [WP61.data r a] (.loop p) (Data.ofNat v) t := by
  intro r
  induction r with
  | zero =>
    intro a
    exact ⟨E a,e a+1,Eval.loop_stop (zero a)⟩
  | succ r ih =>
    intro a
    obtain ⟨x,y,h⟩ := positive r a
    obtain ⟨v,t,hr⟩ := ih (A r a)
    exact ⟨v,c r a+t+1,Eval.loop_step h hr⟩

/-- A checked report with a decreasing remaining counter has a
total native execution with the exact extracted recurrence. -/
def recur (R : Report) : Nat → Nat → Nat × Nat
  | 0,a => (R.exit.value 0 a,R.exitFee.value 0 a)
  | r+1,a =>
    let out := recur R r (R.nextA.value r a)
    (out.1,R.positiveFee.value r a+out.2)

theorem checked_recur (p : Prog) (R : Report)
    (hp : checkPositive p R = true) (he : checkExit p R = true)
    (hg : R.nextR = .remaining 0) (r a : Nat) :
    Eval [WP61.data r a] (.loop p) (Data.ofNat (recur R r a).1) (recur R r a).2 := by
  induction r generalizing a with
  | zero =>
    obtain ⟨c,h,hc⟩ := checked_exit p R he a
    simpa only [recur,← hc] using Eval.loop_stop h
  | succ r ih =>
    obtain ⟨x,y,c,h,hc⟩ := checked_positive p R hp r a
    rw [hg] at h
    simp only [UnaryExpr.value,Nat.add_zero] at h
    have ht := Eval.loop_step h (ih (R.nextA.value r a))
    simpa only [recur,← hc,Nat.add_assoc,Nat.add_left_comm,Nat.add_comm] using ht

end PNPAbove.WP62
