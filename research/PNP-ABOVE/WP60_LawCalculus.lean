import PNPAbove.WP59Composition

namespace PNPAbove.WP60
open MIPRE MIPRE.Cost MIPRE.Cost.Machine

/-- An indexed family of native machine configurations. A law is a
parameterized transport of both endpoints and exact native resources. -/
structure Law {A B : Type} (src : A → Cfg) (dst : B → Cfg) where
  map : A → B
  steps : A → Nat
  fee : A → Nat
  sound : ∀ a, Steps (src a) (steps a) (dst (map a)) (fee a)

def Law.id {A : Type} (src : A → Cfg) : Law src src where
  map := fun a => a
  steps := fun _ => 0
  fee := fun _ => 0
  sound := by intro a; simp [Steps,costSum]

def Law.thenLaw {A B C : Type} {s : A → Cfg} {t : B → Cfg} {u : C → Cfg}
    (L : Law s t) (R : Law t u) : Law s u where
  map := R.map ∘ L.map
  steps := fun a => L.steps a + R.steps (L.map a)
  fee := fun a => L.fee a + R.fee (L.map a)
  sound := fun a => Steps.trans (L.sound a) (R.sound (L.map a))

theorem law_assoc {A B C D : Type} {s : A → Cfg} {t : B → Cfg}
    {u : C → Cfg} {v : D → Cfg} (L : Law s t) (R : Law t u) (P : Law u v) :
    (L.thenLaw R).thenLaw P = L.thenLaw (R.thenLaw P) := by
  cases L; cases R; cases P
  simp [Law.thenLaw,Function.comp_def,Nat.add_assoc]

theorem law_left_id {A B : Type} {s : A → Cfg} {t : B → Cfg} (L : Law s t) :
    (Law.id s).thenLaw L = L := by
  cases L
  simp [Law.id,Law.thenLaw,Function.comp_def]

theorem law_right_id {A B : Type} {s : A → Cfg} {t : B → Cfg} (L : Law s t) :
    L.thenLaw (Law.id t) = L := by
  cases L
  simp [Law.id,Law.thenLaw,Function.comp_def]

/-- Finite differences suffice to integrate a checked affine fee law.
The doubled form avoids division and works for arbitrary natural fees. -/
theorem affine_repeat (s : Nat → Cfg) (q m b : Nat)
    (h : ∀ n, Steps (s (n+1)) q (s n) (m*n+b)) (a d : Nat) :
    ∃ c, Steps (s (a+d)) (q*d) (s a) c ∧
      2*c = d*(2*m*a+m*(d-1)+2*b) := by
  induction d with
  | zero => exact ⟨0,by simp [Steps,costSum],by simp⟩
  | succ d ih =>
    obtain ⟨c,hc,he⟩ := ih
    refine ⟨m*(a+d)+b+c,?_,?_⟩
    · have ht := Steps.trans (h (a+d)) hc
      convert ht using 1 <;> ring
    · cases d with
      | zero => simp at he ⊢; rw [show c = 0 by omega]; ring
      | succ d =>
        simp only [Nat.succ_sub_one] at he ⊢
        have hh : 2*(m*(a+(d+1))+b+c) =
            2*(m*(a+(d+1))+b)+2*c := by ring
        rw [hh,he]
        ring

structure Template where
  x : Data
  y : Data
  result : Data
  deriving DecidableEq

def body (t : Template) : Prog :=
  .elim 0 (.const (.cons .nil t.result))
    (.cons (.const (.cons t.x t.y)) (.var 1))

def program (t : Template) : Prog := .loop (body t)

def stage (t : Template) (n : Nat) : Cfg :=
  ⟨.ev (body t),[Data.ofNat n],[.loop1 (body t) [Data.ofNat n]]⟩

def offset (t : Template) : Nat := (Data.cons t.x t.y).size+5
def exitFee (t : Template) : Nat := t.result.size+4
def rangeFee (t : Template) (a d : Nat) : Nat :=
  d*(2*a+d+offset t-1)
def total (t : Template) (n : Nat) : Nat := rangeFee t 0 n+exitFee t

theorem offset_pos (t : Template) : 1 ≤ offset t := by
  unfold offset
  omega

theorem block_exact (t : Template) (n : Nat) :
    Steps (stage t (n+1)) 7 (stage t n) (2*n+offset t) := by
  constructor
  · simp [stage,body,Function.iterate_succ_apply,step,Data.ofNat]
  · simp [stage,body,costSum,step,stepCost,Data.ofNat,offset]
    omega

theorem range_exact (t : Template) (a d : Nat) :
    Steps (stage t (a+d)) (7*d) (stage t a) (rangeFee t a d) := by
  obtain ⟨c,hc,he⟩ := affine_repeat (stage t) 7 2 (offset t) (block_exact t) a d
  have hp := offset_pos t
  have hEq : 2*rangeFee t a d = d*(2*2*a+2*(d-1)+2*offset t) := by
    cases d with
    | zero => simp [rangeFee]
    | succ d =>
      have h : 2*a+(d+1)+offset t-1 = 2*a+d+offset t := by omega
      simp only [rangeFee,h,Nat.succ_sub_one]
      ring
  rw [← hEq] at he
  have h : c = rangeFee t a d := by omega
  exact h ▸ hc

theorem exit_exact (t : Template) :
    Steps (stage t 0) 3 ⟨.ret t.result,[.nil],[]⟩ (exitFee t) := by
  constructor <;> simp [stage,body,Function.iterate_succ_apply,step,stepCost,costSum,Data.ofNat,exitFee] <;> omega

theorem initial_exact (t : Template) (n : Nat) :
    Steps ⟨.ev (program t),[Data.ofNat n],[]⟩ 1 (stage t n) 0 :=
  Steps.one _

/-- Distinct endpoint families are connected by explicit typed laws. -/
def entry (t : Template) : Law
    (fun n => ⟨.ev (program t),[Data.ofNat n],[]⟩) (stage t) where
  map := id
  steps := fun _ => 1
  fee := fun _ => 0
  sound := initial_exact t

def sweep (t : Template) : Law (stage t) (fun _ : Unit => stage t 0) where
  map := fun _ => ()
  steps := fun n => 7*n
  fee := fun n => rangeFee t 0 n
  sound := fun n => by simpa using range_exact t 0 n

def exit (t : Template) : Law (fun _ : Unit => stage t 0)
    (fun _ : Unit => ⟨.ret t.result,[.nil],[]⟩) where
  map := id
  steps := fun _ => 3
  fee := fun _ => exitFee t
  sound := fun _ => exit_exact t

def fullLaw (t : Template) := ((entry t).thenLaw (sweep t)).thenLaw (exit t)

theorem whole_execution (t : Template) (n : Nat) :
    Steps ⟨.ev (program t),[Data.ofNat n],[]⟩ (7*n+4)
      ⟨.ret t.result,[.nil],[]⟩ (total t n) := by
  have h := (fullLaw t).sound n
  change Steps _ (1+7*n+3) _ (0+rangeFee t 0 n+exitFee t) at h
  rw [show 7*n+4=1+7*n+3 by omega]
  simpa [total] using h

/-- Exact syntactic discovery: reject unrecognized shapes, rather
than extrapolating from finitely many observed executions. -/
def discover : Prog → Option Template
  | .loop (.elim 0 (.const (.cons .nil r)) (.cons (.const (.cons x y)) (.var 1))) =>
    some ⟨x,y,r⟩
  | _ => none

theorem discover_complete (t : Template) :
    discover (program t) = some t := by cases t; rfl

theorem discover_sound (p : Prog) (t : Template) (h : discover p = some t) :
    p = program t := by
  unfold discover at h
  split at h
  · rename_i x y r
    cases h
    rfl
  · contradiction

theorem discovered_execution (p : Prog) (t : Template)
    (h : discover p = some t) (n : Nat) :
    Steps ⟨.ev p,[Data.ofNat n],[]⟩ (7*n+4)
      ⟨.ret t.result,[.nil],[]⟩ (total t n) := by
  rw [discover_sound p t h]
  exact whole_execution t n


/-- This second layer summarizes arbitrary right-spine inputs, not
just unary counters. The initial data need not have identical heads. -/
def tailSum : Data → Nat
  | .nil => 0
  | .cons _ b => b.size + tailSum b

def spine : Data → Nat
  | .nil => 0
  | .cons _ b => spine b + 1

structure Report where
  result : Data
  slope : Nat
  fixed : Nat
  deriving DecidableEq

def Report.cost (r : Report) (v : Data) : Nat :=
  tailSum v + r.slope * spine v + r.fixed

def Template.report (t : Template) : Report :=
  ⟨t.result,(Data.cons t.x t.y).size+4,exitFee t⟩

theorem template_eval (t : Template) (v : Data) (env : Env) :
    Eval (v::env) (program t) t.result (t.report.cost v) := by
  induction v with
  | nil =>
    have h : Eval (.nil::env) (body t) (.cons .nil t.result)
        ((Data.cons .nil t.result).size+1) :=
      Eval.elim_nil (i := 0) (by rfl) (Eval.const _ _)
    have he := Eval.loop_stop h
    simp only [program,Template.report,Report.cost,tailSum,spine,exitFee,Nat.mul_zero,Nat.zero_add]
    convert he using 1 <;> simp [Data.size_cons] <;> omega
  | cons a b ha hb =>
    have h : Eval (a::b::Data.cons a b::env)
        (.cons (.const (.cons t.x t.y)) (.var 1))
        (.cons (.cons t.x t.y) b) ((Data.cons t.x t.y).size+(b.size+1)+1) := by
      exact Eval.cons (Eval.const _ _) (Eval.var _ 1)
    have he : Eval (Data.cons a b::env) (body t) (.cons (.cons t.x t.y) b)
        ((Data.cons t.x t.y).size+(b.size+1)+1+1) :=
      Eval.elim_cons (i := 0) (by rfl) h
    have hrun := Eval.loop_step he hb
    change Eval (Data.cons a b::env) (.loop (body t)) t.result _ at hrun
    unfold program
    convert hrun using 1
    simp only [Template.report,Report.cost,tailSum,spine,Data.size_cons]
    ring

/-- Sequential composition of resource reports includes the let
dispatch cost. The second law is applied to the first law's output. -/
def Report.thenReport (r s : Report) : Report :=
  ⟨s.result,r.slope,r.fixed+s.cost r.result+1⟩

theorem report_cost_comp (r s : Report) (v : Data) :
    (r.thenReport s).cost v = r.cost v+s.cost r.result+1 := by
  unfold Report.thenReport Report.cost
  ring

inductive Plan
  | leaf (t : Template)
  | seq (a b : Plan)

def Plan.code : Plan → Prog
  | .leaf t => program t
  | .seq a b => .let_ a.code b.code

def Plan.report : Plan → Report
  | .leaf t => t.report
  | .seq a b => a.report.thenReport b.report

theorem plan_eval (p : Plan) (v : Data) (env : Env) :
    Eval (v::env) p.code p.report.result (p.report.cost v) := by
  induction p generalizing v env with
  | leaf t => exact template_eval t v env
  | seq a b ha hb =>
    change Eval (v::env) (.let_ a.code b.code) b.report.result
      ((a.report.thenReport b.report).cost v)
    rw [report_cost_comp]
    exact Eval.let_ (ha v env) (hb a.report.result (v::env))

def acquire : Prog → Option Plan
  | .let_ a b => do
    let A ← acquire a
    let B ← acquire b
    pure (.seq A B)
  | p => (discover p).map Plan.leaf

theorem acquire_complete (p : Plan) : acquire p.code = some p := by
  induction p with
  | leaf t =>
    change (discover (program t)).map Plan.leaf = _
    rw [discover_complete]
    rfl
  | seq a b ha hb => simp [Plan.code,acquire,ha,hb]

/-- Discovery and checking are separate. A malicious or incorrect
proposed plan cannot certify a different program. -/
def checkPlan (p : Prog) (q : Plan) : Bool := decide (p = q.code)

theorem checkPlan_sound (p : Prog) (q : Plan)
    (h : checkPlan p q = true) (v : Data) (env : Env) :
    Eval (v::env) p q.report.result (q.report.cost v) := by
  have he : p = q.code := of_decide_eq_true h
  rw [he]
  exact plan_eval q v env

theorem checkPlan_complete (q : Plan) : checkPlan q.code q = true := by
  simp [checkPlan]

theorem spine_unary (n : Nat) : spine (Data.ofNat n) = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [Data.ofNat,spine,ih]

theorem tailSum_unary (n : Nat) : tailSum (Data.ofNat n) = n*n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp [Data.ofNat,tailSum,ih]
    ring

def Report.unaryCost (r : Report) (n : Nat) : Nat :=
  n*n+r.slope*n+r.fixed

theorem unary_report_exact (r : Report) (n : Nat) :
    r.cost (Data.ofNat n) = r.unaryCost n := by
  simp [Report.cost,Report.unaryCost,spine_unary,tailSum_unary]

theorem checked_unary_execution (p : Prog) (q : Plan)
    (h : checkPlan p q = true) (n : Nat) :
    p.Runs (Data.ofNat n) q.report.result (q.report.unaryCost n) := by
  rw [← unary_report_exact]
  exact checkPlan_sound p q h (Data.ofNat n) []

theorem checked_clock (p : Prog) (q : Plan) (h : checkPlan p q = true) (n k : Nat) :
    clockedResult p (Data.ofNat n) k =
      if q.report.unaryCost n ≤ k then .cons (.cons .nil .nil) q.report.result else .nil := by
  classical
  have hr := checked_unary_execution p q h n
  by_cases hk : q.report.unaryCost n ≤ k
  · rw [ite_eq_left hk,clockedResult,WP45.inBudget_eq_some _ _ _ _ ⟨_,hk,hr⟩]
  · have hn : ¬ ∃ r t, t ≤ k ∧ p.Runs (Data.ofNat n) r t := by
      rintro ⟨r,t,ht,h⟩
      have he := hr.deterministic h
      omega
    rw [ite_eq_right hk,clockedResult,evalWithin,dite_eq_right hn]

end PNPAbove.WP60
