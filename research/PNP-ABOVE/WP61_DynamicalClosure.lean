import PNPAbove.WP60Laws

namespace PNPAbove.WP61
open MIPRE MIPRE.Cost MIPRE.Cost.Machine

/-- A closed observable representation transports every iteration,
not merely the observed training trajectory. -/
theorem closure_iterate {S V : Type} (F : S → S) (phi : S → V)
    (K : V → V) (closed : ∀ x, phi (F x) = K (phi x))
    (x : S) (n : Nat) :
    phi ((F^[n]) x) = (K^[n]) (phi x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply',closed,ih,Function.iterate_succ_apply']

def charged {S : Type} (F : S → S) (c : S → Nat) : S × Nat → S × Nat :=
  fun (x,a) => (F x,a+c x)

def liftObs {S V : Type} (phi : S → V) : S × Nat → V × Nat :=
  fun (x,a) => (phi x,a)

theorem charged_closure {S V : Type} (F : S → S) (phi : S → V)
    (K : V → V) (c : S → Nat) (row : V → Nat)
    (closed : ∀ x, phi (F x) = K (phi x))
    (cost : ∀ x, c x = row (phi x)) (x : S) (a n : Nat) :
    liftObs phi ((charged F c)^[n] (x,a)) =
      (charged K row)^[n] (phi x,a) := by
  apply closure_iterate
  rintro ⟨s,k⟩
  simp [liftObs,charged,closed,cost]

/-- Every invariant submodule containing the seeds contains the
entire acquired orbit span. The proof is independent of basis choice. -/
theorem orbit_span_le {R V : Type} [Semiring R] [AddCommMonoid V] [Module R V]
    (K : V →ₗ[R] V) (seeds : Set V) (U : Submodule R V)
    (initial : seeds ⊆ U) (closed : ∀ v ∈ U, K v ∈ U) :
    Submodule.span R {v | ∃ x ∈ seeds, ∃ n : Nat, (K^[n]) x = v} ≤ U := by
  apply Submodule.span_le.mpr
  rintro v ⟨x,hx,n,rfl⟩
  induction n with
  | zero => exact initial hx
  | succ n ih => rw [Function.iterate_succ_apply']; exact closed _ ih

/-- Native state is a pair (remaining, accumulator). Each positive
iteration transfers one unary token; the terminal result depends on input. -/
def body : Prog :=
  .elim 0 .nil (.elim 0 (.cons .nil (.var 1))
    (.cons (.const (.cons .nil .nil))
      (.cons (.var 1) (.cons .nil (.var 3)))))

def program : Prog := .loop body

def data (r a : Nat) : Data := .cons (Data.ofNat r) (Data.ofNat a)

def stage (r a : Nat) : Cfg :=
  ⟨.ev body,[data r a],[.loop1 body [data r a]]⟩

theorem block_exact (r a : Nat) :
    Steps (stage (r+1) a) 16 (stage r (a+1)) (2*r+2*a+14) := by
  constructor
  · simp [stage,body,data,Function.iterate_succ_apply,step,Data.ofNat]
  · simp [stage,body,data,costSum,step,stepCost,Data.ofNat]
    omega

theorem range_exact (r a d : Nat) :
    Steps (stage (r+d) a) (16*d) (stage r (a+d))
      (d*(2*(r+d+a)+12)) := by
  induction d generalizing a with
  | zero => simp [Steps,costSum]
  | succ d ih =>
    have h := Steps.trans (block_exact (r+d) a) (ih (a+1))
    rw [show 16*(d+1)=16+16*d by omega]
    convert h using 1 <;> ring

theorem exit_exact (a : Nat) :
    Steps (stage 0 a) 8 ⟨.ret (Data.ofNat a),[data 0 a],[]⟩ (2*a+7) := by
  constructor
  · simp [stage,body,data,Function.iterate_succ_apply,step,Data.ofNat]
  · simp [stage,body,data,costSum,step,stepCost,Data.ofNat]
    omega

/-- The invariant r+a makes the per-block charge constant, despite
nonconstant state and a variable number of steps. -/
theorem whole_execution (r a : Nat) :
    Steps ⟨.ev program,[data r a],[]⟩ (16*r+9)
      ⟨.ret (Data.ofNat (a+r)),[data 0 (a+r)],[]⟩
      (r*(2*(r+a)+12)+2*(a+r)+7) := by
  have hi : Steps ⟨.ev program,[data r a],[]⟩ 1 (stage r a) 0 := Steps.one _
  have hb : Steps (stage r a) (16*r) (stage 0 (a+r)) (r*(2*(r+a)+12)) := by
    simpa using range_exact 0 a r
  have h := Steps.trans (Steps.trans hi hb) (exit_exact (a+r))
  rw [show 16*r+9=1+16*r+8 by omega]
  simpa [Nat.add_assoc] using h

/-- An exact finite-dimensional affine representation of positive
blocks, with signed coordinates to avoid truncated subtraction. -/
def obs (r a : Nat) : ℤ × ℤ × ℤ := (r,a,1)
def op (v : ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ :=
  (v.1-v.2.2,v.2.1+v.2.2,v.2.2)
def costRow (v : ℤ × ℤ × ℤ) : ℤ := 2*v.1+2*v.2.1+12*v.2.2

theorem native_operator (r a : Nat) :
    op (obs (r+1) a) = obs r (a+1) ∧
      costRow (obs (r+1) a) = ((2*r+2*a+14 : Nat) : ℤ) := by
  simp [op,obs,costRow]
  push_cast
  ring

theorem op_conserved (v : ℤ × ℤ × ℤ) :
    (op v).1+(op v).2.1 = v.1+v.2.1 ∧ costRow (op v) = costRow v := by
  constructor <;> simp [op,costRow] <;> ring

theorem operator_range (r a d : Nat) :
    (op^[d]) (obs (r+d) a) = obs r (a+d) := by
  induction d generalizing a with
  | zero => simp
  | succ d ih =>
    rw [Function.iterate_succ_apply]
    rw [show r+(d+1)=r+d+1 by omega,(native_operator (r+d) a).1,ih (a+1)]
    congr 1
    omega

end PNPAbove.WP61
