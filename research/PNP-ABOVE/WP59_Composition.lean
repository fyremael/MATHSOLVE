import PNPAbove.WP58Compressed

namespace PNPAbove.WP59
open MIPRE MIPRE.Cost MIPRE.Cost.Machine

/-- An execution summary is a semantic statement, not a trace. -/
def Summary {S : Type} (T : S → S) (a b : S) (n : Nat) : Prop :=
  (T^[n]) a = b

theorem compose {S : Type} (T : S → S) (a b c : S) (m n : Nat)
    (h : Summary T a b m) (k : Summary T b c n) :
    Summary T a c (m+n) := by
  unfold Summary at *
  rw [Nat.add_comm,Function.iterate_add_apply,h,k]

/-- Universal block contract: one checked schema for every admissible
counter, not two copies of a concrete proof of half an execution. -/
theorem repeat_schema {S : Type} (T : S → S) (state : Nat → S) (q : Nat)
    (block : ∀ n, Summary T (state (n+1)) (state n) q) (a d : Nat) :
    Summary T (state (a+d)) (state a) (d*q) := by
  induction d with
  | zero => simp [Summary]
  | succ d ih =>
    have h := compose T (state (a+d+1)) (state (a+d)) (state a) q (d*q) (block (a+d)) ih
    simpa [Nat.succ_mul,Nat.add_comm,Nat.add_left_comm,Nat.add_assoc] using h

/-- A countdown using only the actual native Prog constructors. Its
positive branch returns a loop-continue tag and the tail of input. -/
def body : Prog :=
  .elim 0 (.const (.cons .nil .nil))
    (.cons (.const (.cons .nil .nil)) (.var 1))

def program : Prog := .loop body

def stage (n : Nat) : Cfg :=
  ⟨.ev body,[Data.ofNat n],[.loop1 body [Data.ofNat n]]⟩

def total (n : Nat) : Nat := n*(n+7)+5

theorem total_succ (n : Nat) :
    total (n+1) = (2*n+8)+total n := by
  unfold total
  ring

theorem block_exact (n : Nat) :
    Steps (stage (n+1)) 7 (stage n) (2*n+8) := by
  constructor
  · simp [stage,body,Function.iterate_succ_apply,step,Data.ofNat]
  · simp [stage,body,costSum,step,stepCost,Data.ofNat]
    omega

/-- The accumulated charge is not replaced by a physical simulator's
cheap counter arithmetic. The closed form is the original native cost. -/
theorem block_range (a d : Nat) :
    Steps (stage (a+d)) (7*d) (stage a) (d*(2*a+d+7)) := by
  induction d with
  | zero => simp [Steps,costSum]
  | succ d ih =>
    have h := Steps.trans (block_exact (a+d)) ih
    rw [show 7*(d+1)=7+7*d by omega]
    convert h using 1 <;> ring

theorem zero_stage :
    Steps (stage 0) 3 ⟨.ret .nil,[.nil],[]⟩ 5 := by
  constructor <;> simp [stage,body,Function.iterate_succ_apply,step,stepCost,costSum,Data.ofNat]

theorem initial_block (n : Nat) :
    Steps ⟨.ev program,[Data.ofNat n],[]⟩ 1 (stage n) 0 := by
  exact Steps.one _

theorem whole_execution (n : Nat) :
    Steps ⟨.ev program,[Data.ofNat n],[]⟩ (7*n+4)
      ⟨.ret .nil,[.nil],[]⟩ (total n) := by
  have hb : Steps (stage n) (7*n) (stage 0) (n*(n+7)) := by
    simpa using block_range 0 n
  have h := Steps.trans (Steps.trans (initial_block n) hb) zero_stage
  rw [show 7*n+4=1+7*n+3 by omega]
  simpa [total] using h

theorem body_positive (n : Nat) :
    Eval [Data.ofNat (n+1)] body (.cons (.cons .nil .nil) (Data.ofNat n)) (2*n+7) := by
  have h : Eval [.nil,Data.ofNat n,Data.ofNat (n+1)]
      (.cons (.const (.cons .nil .nil)) (.var 1))
      (.cons (.cons .nil .nil) (Data.ofNat n)) (3+(2*n+2)+1) := by
    simpa using Eval.cons (Eval.const [.nil,Data.ofNat n,Data.ofNat (n+1)] (.cons .nil .nil))
      (Eval.var [.nil,Data.ofNat n,Data.ofNat (n+1)] 1)
  have he := Eval.elim_cons (i := 0) (n := Prog.const (.cons .nil .nil))
      (env := [Data.ofNat (n+1)]) (a := .nil) (b := Data.ofNat n)
      (by rfl) h
  convert he using 1 <;> first | rfl | omega

theorem program_runs (n : Nat) : program.Runs (Data.ofNat n) .nil (total n) := by
  induction n with
  | zero =>
    change Eval [Data.ofNat 0] (.loop body) .nil (total 0)
    have h : Eval [.nil] body (.cons .nil .nil) 4 :=
      Eval.elim_nil (i := 0) (by rfl) (Eval.const _ _)
    exact Eval.loop_stop h
  | succ n ih =>
    change Eval [Data.ofNat (n+1)] (.loop body) .nil (total (n+1))
    have h := Eval.loop_step (body_positive n) ih
    rw [total_succ]
    convert h using 1 <;> omega

theorem clock_result (n k : Nat) :
    clockedResult program (Data.ofNat n) k =
      if total n ≤ k then .cons (.cons .nil .nil) .nil else .nil := by
  classical
  by_cases h : total n ≤ k
  · rw [ite_eq_left h,clockedResult,WP45.inBudget_eq_some _ _ _ _ ⟨total n,h,program_runs n⟩]
  · have hn : ¬ ∃ r t, t ≤ k ∧ program.Runs (Data.ofNat n) r t := by
      rintro ⟨r,t,ht,hr⟩
      have he := (program_runs n).deterministic hr
      omega
    rw [ite_eq_right h,clockedResult,evalWithin,dite_eq_right hn]

def packedStart (n k : Nat) : WP58.Clock :=
  let v := WP58.Packed.ofNat n
  .active (.cons (WP58.evD (WP58.pack program.toData)) (.cons (.cons v .nil) .nil))
    k (3*k+1) (thetaFun (k+esize program+v.size))

theorem packed_start_related (n k : Nat) :
    WP58.Related (packedStart n k) (WP57.initial program (Data.ofNat n) k) := by
  simp [packedStart,WP57.initial,WP58.Related,Cfg.toData,Ctrl.toData,
    Machine.evD,Data.list_cons,Data.list_nil]

/-- Exact terminal result for the compressed machine, for all budgets,
including the insufficient-budget case. -/
theorem packed_clock_summary (n k : Nat) :
    ∃ r : WP58.Packed,
      (WP58.tick^[3*k+2]) (packedStart n k) = .done r ∧
      WP58.decode r = if total n ≤ k then .cons (.cons .nil .nil) .nil else .nil := by
  have h := WP58.iterate_related _ _ (packed_start_related n k) (3*k+2)
  rw [WP57.initial_clock_exact,clock_result] at h
  cases hs : (WP58.tick^[3*k+2]) (packedStart n k) with
  | active q rem fuel th => rw [hs] at h; contradiction
  | done q => rw [hs] at h; exact ⟨q,rfl,h⟩

/-- Reuse of a concrete endpoint requires a genuine cycle; the
clock's absorbing done state is one such case. -/
theorem repeat_cycle {S : Type} (T : S → S) (s : S) (q d : Nat)
    (h : Summary T s s q) : Summary T s s (d*q) := by
  exact repeat_schema T (fun _ => s) q (fun _ => h) 0 d

/-- A certificate consists of a claimed start/end counter, repetition
count, number of steps and total charged cost. Checking it uses only
binary arithmetic, not evaluation of the decoded tree or trace. -/
def checkRange (start finish repetitions steps fee : Nat) : Bool :=
  decide (start = finish+repetitions ∧ steps = 7*repetitions ∧
    fee = repetitions*(2*finish+repetitions+7))

theorem checkRange_sound (start finish repetitions steps fee : Nat)
    (h : checkRange start finish repetitions steps fee = true) :
    Steps (stage start) steps (stage finish) fee := by
  have hh : start = finish+repetitions ∧ steps = 7*repetitions ∧
      fee = repetitions*(2*finish+repetitions+7) := of_decide_eq_true h
  obtain ⟨rfl,rfl,rfl⟩ := hh
  exact block_range finish repetitions

theorem checkRange_complete (a d : Nat) :
    checkRange (a+d) a d (7*d) (d*(2*a+d+7)) = true := by
  simp [checkRange]

def chain : Option Nat → Option Nat
  | none => none
  | some i => some (i+1)

def changed (j : Nat) (s : Option Nat) : Option Nat :=
  if s = some j then none else chain s

theorem chain_iterate (i n : Nat) :
    (chain^[n]) (some i) = some (i+n) := by
  induction n with
  | zero => simp
  | succ n ih => rw [Function.iterate_succ_apply',ih]; rfl

theorem changed_before (j n : Nat) (h : n ≤ j) :
    ((changed j)^[n]) (some 0) = some n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply',ih (by omega)]
    simp [changed,chain,show n ≠ j by omega]

theorem changed_after (j n : Nat) (h : j < n) :
    ((changed j)^[n]) (some 0) = none := by
  have hh : ((changed j)^[j+1]) (some 0) = none := by
    rw [Function.iterate_succ_apply',changed_before j j le_rfl]
    simp [changed]
  rw [show n = (n-(j+1))+(j+1) by omega,Function.iterate_add_apply,hh]
  exact Function.iterate_fixed (show changed j none = none by simp [changed,chain]) _

/-- If checking a trace uses only the recorded point evaluations of
an arbitrary transition, it must inspect every edge on this chain.
This is an oracle-model boundary, not a native computational lower bound. -/
theorem oracle_observations_necessary (Q : Finset Nat) (N : Nat)
    (sound : ∀ T : Option Nat → Option Nat,
      (∀ i ∈ Q, T (some i) = chain (some i)) →
      (T^[N]) (some 0) = some N) :
    Finset.range N ⊆ Q := by
  intro j hj
  have hlt := Finset.mem_range.mp hj
  by_contra hm
  have ha : ∀ i ∈ Q, changed j (some i) = chain (some i) := by
    intro i hi
    have hne : i ≠ j := fun he => hm (he ▸ hi)
    simp [changed,hne]
  have hs := sound (changed j) ha
  rw [changed_after j N hlt] at hs
  contradiction

theorem oracle_query_floor (Q : Finset Nat) (N : Nat)
    (sound : ∀ T : Option Nat → Option Nat,
      (∀ i ∈ Q, T (some i) = chain (some i)) →
      (T^[N]) (some 0) = some N) :
    N ≤ Q.card := by
  simpa using Finset.card_le_card (oracle_observations_necessary Q N sound)

end PNPAbove.WP59
