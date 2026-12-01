import PNPAbove.WP53Basis

namespace PNPAbove.WP54
open MIPRE MIPRE.Cost MIPRE.Cost.PolyTimeFun Polynomial Module
open WP46

variable {α : Type} [SizedEncoding α]

/-- A default branch is accepted regardless of the original verifier. -/
noncomputable def optional (V : PolyTimeFun (α × BitStr) Bool) :
    PolyTimeFun (α × BitStr) Bool :=
  PolyTimeFun.ite WP48.flag (WP48.evaluateTail V) (PolyTimeFun.const true)

noncomputable def defaultSolver : PolyTimeFun α BitStr :=
  PolyTimeFun.const ([] : BitStr)

theorem default_accepts (V : PolyTimeFun (α × BitStr) Bool) (x : α) :
    optional V (x,defaultSolver x) = true := rfl

theorem optional_solver (V : PolyTimeFun (α × BitStr) Bool) :
    WP45.Solves (optional V) defaultSolver :=
  fun x _ => default_accepts V x

theorem optional_polynomial (V : PolyTimeFun (α × BitStr) Bool) :
    ∃ p : Polynomial Nat, ∀ x : α, LocalCheap (optional V) (p.eval (esize x)) x := by
  let S := defaultSolver (α := α)
  refine ⟨C (2^(esize S.code))*(S.timeBound+1),?_⟩
  intro x
  exact WP49.success_cheap (optional V) S x (default_accepts V x)

/-- The marked observable is the acceptance-gated flag, so rejected
points contribute zero and cannot simulate an accepted realization. -/
theorem gated_flag (V : PolyTimeFun (α × BitStr) Bool) (x : α) (b : BitStr) :
    WP48.compatible V (x,b) = true ↔
      optional V (x,b) = true ∧ WP48.flag (x,b) = true := by
  change (if b.headD false then V (x,b.tail) else false) = true ↔
    (if b.headD false then V (x,b.tail) else true) = true ∧ b.headD false = true
  cases h : b.headD false <;> simp [h]

theorem default_misses_marked_span (V : PolyTimeFun (α × BitStr) Bool)
    (x : α) (h : WP45.HasWitness V x) :
    ¬ WP53.CompleteSamples (WP48.compatible V) x [defaultSolver x] := by
  intro hc
  obtain ⟨b,hb,hv⟩ := WP53.complete_samples_contains_witness
    (WP48.compatible V) x _ hc ((WP48.common_witness_iff V x).2 h)
  have he : b = defaultSolver x := by simpa using hb
  rw [he] at hv
  change false = true at hv
  contradiction

/-- Full acquisition for the marked optional verifier, even restricted
to original YES inputs, gives an original witness solver. -/
theorem optional_acquisition_recovers (V : PolyTimeFun (α × BitStr) Bool)
    (A : PolyTimeFun α (List BitStr))
    (h : ∀ x, WP45.HasWitness V x →
      WP53.CompleteSamples (WP48.compatible V) x (A x)) :
    WP45.Solves V (WP48.strip.comp
      ((WP53.extractSample (WP48.compatible V)).comp ((PolyTimeFun.id α).pair A))) := by
  intro x hx
  have hc := WP53.complete_samples_contains_witness
    (WP48.compatible V) x (A x) (h x hx) ((WP48.common_witness_iff V x).2 hx)
  exact WP48.compatible_strip V x _ (WP53.extractSample_correct _ _ _ hc)

/-- An acquisition rule accepting any supplied successful optional
solver would already apply to the fixed trivial default program. -/
theorem universal_extractor_boundary (V : PolyTimeFun (α × BitStr) Bool)
    (extract : ∀ S : PolyTimeFun α BitStr, WP45.Solves (optional V) S →
      ∃ A : PolyTimeFun α (List BitStr), ∀ x, WP45.HasWitness V x →
        WP53.CompleteSamples (WP48.compatible V) x (A x)) :
    ∃ S : PolyTimeFun α BitStr, WP45.Solves V S := by
  obtain ⟨A,hA⟩ := extract defaultSolver (optional_solver V)
  exact ⟨_,optional_acquisition_recovers V A hA⟩

section FiniteRank
variable (K : Type) {M : Type} [Field K] [AddCommGroup M] [Module K M]
variable [FiniteDimensional K M]
variable {ι : Type}

def sampleSet (xs : List ι) : Set ι := {x | x ∈ xs}

theorem sampleSet_cons (x : ι) (xs : List ι) :
    sampleSet (x::xs) = insert x (sampleSet xs) := by
  ext a
  simp [sampleSet]

/-- The oracle contract is exact: return an outside row, or report that
none exists. No assumption is made about which outside row is returned. -/
def ExactNext (f : ι → M) (next : List ι → Option ι) : Prop :=
  (∀ xs x, next xs = some x → f x ∉ WP53.sampledSpan K f (sampleSet xs)) ∧
  (∀ xs, next xs = none → ∀ x, f x ∈ WP53.sampledSpan K f (sampleSet xs))

def acquire (next : List ι → Option ι) : Nat → List ι → List ι
  | 0, xs => xs
  | k+1, xs => match next xs with
    | none => xs
    | some x => acquire next k (x::xs)

def calls (next : List ι → Option ι) : Nat → List ι → Nat
  | 0, _ => 0
  | k+1, xs => match next xs with
    | none => 1
    | some x => 1 + calls next k (x::xs)

theorem calls_le_fuel (next : List ι → Option ι) (k : Nat) (xs : List ι) :
    calls next k xs ≤ k := by
  induction k generalizing xs with
  | zero => simp [calls]
  | succ k ih =>
    cases h : next xs with
    | none => simp [calls,h]
    | some x =>
      simp only [calls,h]
      have := ih (x::xs)
      omega

theorem full_of_rank_ge (f : ι → M) (xs : List ι)
    (h : finrank K (WP53.fullSpan K f) ≤
      finrank K (WP53.sampledSpan K f (sampleSet xs))) :
    WP53.sampledSpan K f (sampleSet xs) = WP53.fullSpan K f := by
  by_contra hn
  have hlt := lt_of_le_of_ne (WP53.sample_le_full K f _) hn
  have hs := Submodule.finrank_lt_finrank_of_lt (K := K) (V := M) hlt
  omega

theorem next_none_complete (f : ι → M) (next : List ι → Option ι)
    (h : ExactNext K f next) (xs : List ι) (hn : next xs = none) :
    WP53.sampledSpan K f (sampleSet xs) = WP53.fullSpan K f := by
  apply le_antisymm (WP53.sample_le_full K f _)
  apply Submodule.span_le.mpr
  rintro y ⟨x,_,rfl⟩
  exact h.2 xs hn x

theorem acquire_complete (f : ι → M) (next : List ι → Option ι)
    (h : ExactNext K f next) (k : Nat) (xs : List ι)
    (budget : finrank K (WP53.fullSpan K f) ≤
      finrank K (WP53.sampledSpan K f (sampleSet xs)) + k) :
    WP53.sampledSpan K f (sampleSet (acquire next k xs)) = WP53.fullSpan K f := by
  induction k generalizing xs with
  | zero =>
    apply full_of_rank_ge K f xs
    simpa using budget
  | succ k ih =>
    cases hn : next xs with
    | none =>
      simpa [acquire,hn] using next_none_complete K f next h xs hn
    | some x =>
      have hi := WP53.pivot_rank_increases K f _ x (h.1 xs x hn)
      rw [← sampleSet_cons] at hi
      simp only [acquire,hn]
      exact ih (x::xs) (by omega)

theorem acquire_ambient_complete (f : ι → M) (next : List ι → Option ι)
    (h : ExactNext K f next) :
    WP53.sampledSpan K f (sampleSet (acquire next (finrank K M) [])) =
      WP53.fullSpan K f := by
  apply acquire_complete K f next h
  have hr : finrank K (WP53.fullSpan K f) ≤ finrank K (⊤ : Submodule K M) :=
    (Submodule.finrank_strictMono (K := K) (V := M)).monotone le_top
  rw [finrank_top] at hr
  omega

variable {β : Type} [SizedEncoding β]

/-- A solver need not expose its internal state. Recheck its returned
point on the restriction instance; on NO the recheck must fail. -/
def solverNext (R : PolyTimeFun (β × BitStr) Bool)
    (S : PolyTimeFun β BitStr) (param : List BitStr → β)
    (xs : List BitStr) : Option BitStr :=
  if R (param xs,S (param xs)) then some (S (param xs)) else none

theorem solverNext_exact (f : BitStr → M)
    (R : PolyTimeFun (β × BitStr) Bool)
    (S : PolyTimeFun β BitStr) (param : List BitStr → β)
    (hs : WP45.Solves R S)
    (hr : ∀ xs w, R (param xs,w) = true ↔
      f w ∉ WP53.sampledSpan K f (sampleSet xs)) :
    ExactNext K f (solverNext R S param) := by
  constructor
  · intro xs w hw
    unfold solverNext at hw
    split at hw
    · rename_i h
      have he : S (param xs) = w := Option.some.inj hw
      subst w
      exact (hr _ _).1 h
    · contradiction
  · intro xs hn w
    by_contra h
    have ha := hs (param xs) ⟨w,(hr xs w).2 h⟩
    simp [solverNext,ha] at hn

theorem restriction_solver_acquires (f : BitStr → M)
    (R : PolyTimeFun (β × BitStr) Bool)
    (S : PolyTimeFun β BitStr) (param : List BitStr → β)
    (hs : WP45.Solves R S)
    (hr : ∀ xs w, R (param xs,w) = true ↔
      f w ∉ WP53.sampledSpan K f (sampleSet xs)) :
    WP53.sampledSpan K f (sampleSet
      (acquire (solverNext R S param) (finrank K M) [])) =
        WP53.fullSpan K f ∧
      calls (solverNext R S param) (finrank K M) [] ≤ finrank K M := by
  exact ⟨acquire_ambient_complete K f _ (solverNext_exact K f R S param hs hr),
    calls_le_fuel _ _ _⟩

end FiniteRank
end PNPAbove.WP54
