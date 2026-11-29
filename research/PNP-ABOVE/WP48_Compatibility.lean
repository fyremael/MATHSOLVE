import PNPAbove.WP47Interface

namespace PNPAbove.WP48
open MIPRE MIPRE.Cost MIPRE.Cost.PolyTimeFun Polynomial
open WP46

variable {α : Type} [SizedEncoding α]

noncomputable def flag : PolyTimeFun (α × BitStr) Bool :=
  (headD false).comp snd

noncomputable def strip : PolyTimeFun BitStr BitStr := tail

noncomputable def mark : PolyTimeFun BitStr BitStr :=
  (PolyTimeFun.const true).cons (PolyTimeFun.id BitStr)

noncomputable def evaluateTail (V : PolyTimeFun (α × BitStr) Bool) :
    PolyTimeFun (α × BitStr) Bool :=
  V.comp (fst.pair (strip.comp snd))

/-- A graph region checks that the supplied flag agrees with the
original verifier on the payload. It is always locally satisfiable. -/
noncomputable def graphRegion (V : PolyTimeFun (α × BitStr) Bool) :
    PolyTimeFun (α × BitStr) Bool :=
  PolyTimeFun.ite flag (evaluateTail V)
    (PolyTimeFun.ite (evaluateTail V) (PolyTimeFun.const false) (PolyTimeFun.const true))

noncomputable def acceptingRegion : PolyTimeFun (α × BitStr) Bool := flag

noncomputable def compatible (V : PolyTimeFun (α × BitStr) Bool) :
    PolyTimeFun (α × BitStr) Bool :=
  PolyTimeFun.ite flag (evaluateTail V) (PolyTimeFun.const false)

theorem graph_mark (V : PolyTimeFun (α × BitStr) Bool) (x : α) (w : BitStr) :
    graphRegion V (x,mark w) = V (x,w) := rfl

theorem compatible_mark (V : PolyTimeFun (α × BitStr) Bool) (x : α) (w : BitStr) :
    compatible V (x,mark w) = V (x,w) := rfl

theorem compatible_iff (V : PolyTimeFun (α × BitStr) Bool) (x : α) (b : BitStr) :
    compatible V (x,b) = true ↔
      graphRegion V (x,b) = true ∧ acceptingRegion (x,b) = true := by
  cases b with
  | nil => simp [compatible,graphRegion,acceptingRegion,flag]
  | cons h w =>
    cases h <;> simp [compatible,graphRegion,acceptingRegion,flag]

theorem compatible_strip (V : PolyTimeFun (α × BitStr) Bool) (x : α) (b : BitStr)
    (h : compatible V (x,b) = true) :
    V (x,strip b) = true := by
  change (if b.headD false then V (x,b.tail) else false) = true at h
  split at h
  · exact h
  · contradiction

noncomputable def graphSolver (V : PolyTimeFun (α × BitStr) Bool) :
    PolyTimeFun α BitStr :=
  (V.comp ((PolyTimeFun.id α).pair (PolyTimeFun.const ([] : BitStr)))).cons
    (PolyTimeFun.const ([] : BitStr))

noncomputable def acceptingSolver : PolyTimeFun α BitStr :=
  PolyTimeFun.const [true]

theorem graphSolver_accepts (V : PolyTimeFun (α × BitStr) Bool) (x : α) :
    graphRegion V (x,graphSolver V x) = true := by
  change (if V (x,[]) then V (x,[]) else
    if V (x,[]) then false else true) = true
  cases V (x,[]) <;> rfl

theorem acceptingSolver_accepts (x : α) :
    acceptingRegion (x,acceptingSolver x) = true := rfl

theorem local_regions_polynomial (V : PolyTimeFun (α × BitStr) Bool) :
    (∃ p : Polynomial Nat, ∀ (x : α), LocalCheap (graphRegion V) (p.eval (esize x)) x) ∧
    (∃ p : Polynomial Nat, ∀ (x : α), LocalCheap acceptingRegion (p.eval (esize x)) x) := by
  constructor
  · refine ⟨C (2^(esize (graphSolver V).code)) * ((graphSolver V).timeBound+1),?_⟩
    intro x
    exact WP45.solver_weightedBound (graphRegion V) (graphSolver V)
      (fun a _ => graphSolver_accepts V a) x ⟨_,graphSolver_accepts V x⟩
  · refine ⟨C (2^(esize (acceptingSolver (α := α)).code)) * ((acceptingSolver (α := α)).timeBound+1),?_⟩
    intro x
    exact WP45.solver_weightedBound (acceptingRegion (α := α)) (acceptingSolver (α := α))
      (fun a _ => acceptingSolver_accepts a) x ⟨_,acceptingSolver_accepts x⟩

theorem common_witness_iff (V : PolyTimeFun (α × BitStr) Bool) (x : α) :
    WP45.HasWitness (compatible V) x ↔ WP45.HasWitness V x := by
  constructor
  · rintro ⟨b,hb⟩
    exact ⟨strip b,compatible_strip V x b hb⟩
  · rintro ⟨w,hw⟩
    exact ⟨mark w,(compatible_mark V x w).trans hw⟩

/-- Charge actual postprocessing of a witness by a fixed polynomial
program. The bound is pointwise in the old weighted score. -/
theorem postprocess_budget (V W : PolyTimeFun (α × BitStr) Bool)
    (A : PolyTimeFun BitStr BitStr)
    (lift : ∀ x w, V (x,w) = true → W (x,A w) = true) :
    ∃ q : Polynomial Nat, ∀ B x, LocalCheap V B x → LocalCheap W (q.eval B) x := by
  refine ⟨C (2^(esize A.code+11))*X*(A.timeBound+2),?_⟩
  intro B x h
  obtain ⟨c,w,t,hc,hr,hv,hB⟩ := h
  obtain ⟨s,hs,ha⟩ := A.computes w
  have hsize : esize w ≤ t := hr.size_le
  have hp : 0 < 2^(esize c) := by positivity
  have ht : t+1 ≤ B := (Nat.le_mul_of_pos_left (t+1) hp).trans hB
  have hsB := hs.trans (polynomial_eval_mono A.timeBound (show esize w ≤ B by omega))
  refine ⟨.let_ c A.code,A w,t+s+1,⟨hc,A.closed.mono (by omega) A.code⟩,
    Eval.let_ hr (Eval.append_of_wellScoped ha A.closed [encode x]),lift x w hv,?_⟩
  have hcode : esize (Prog.let_ c A.code) = esize c+esize A.code+11 := by
    simp [Prog.esize_eq_size_toData,Prog.toData] <;> omega
  rw [hcode,show esize c+esize A.code+11 = (esize A.code+11)+esize c by omega,pow_add]
  simp only [Polynomial.eval_mul,Polynomial.eval_C,Polynomial.eval_X,
    Polynomial.eval_add,Polynomial.eval_ofNat]
  calc
    2^(esize A.code+11)*2^(esize c)*(t+s+1+1)
        ≤ 2^(esize A.code+11)*2^(esize c)*((t+1)*(A.timeBound.eval B+2)) := by
          apply Nat.mul_le_mul_left
          nlinarith
    _ = 2^(esize A.code+11)*(2^(esize c)*(t+1))*(A.timeBound.eval B+2) := by ring
    _ ≤ 2^(esize A.code+11)*B*(A.timeBound.eval B+2) :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hB)

theorem compatibility_budget_equivalence (V : PolyTimeFun (α × BitStr) Bool) :
    ∃ p q : Polynomial Nat, ∀ B x,
      (LocalCheap V B x → LocalCheap (compatible V) (p.eval B) x) ∧
      (LocalCheap (compatible V) B x → LocalCheap V (q.eval B) x) := by
  obtain ⟨p,hp⟩ := postprocess_budget V (compatible V) mark
    (fun x w h => (compatible_mark V x w).trans h)
  obtain ⟨q,hq⟩ := postprocess_budget (compatible V) V strip (compatible_strip V)
  exact ⟨p,q,fun B x => ⟨hp B x,hq B x⟩⟩

theorem compatibility_solver_equivalence (V : PolyTimeFun (α × BitStr) Bool) :
    (∃ S : PolyTimeFun α BitStr, WP45.Solves (compatible V) S) ↔
      ∃ S : PolyTimeFun α BitStr, WP45.Solves V S := by
  constructor
  · rintro ⟨S,hS⟩
    refine ⟨strip.comp S,?_⟩
    intro x hx
    exact compatible_strip V x (S x) (hS x ((common_witness_iff V x).2 hx))
  · rintro ⟨S,hS⟩
    refine ⟨mark.comp S,?_⟩
    intro x hx
    exact (compatible_mark V x (S x)).trans (hS x ((common_witness_iff V x).1 hx))

end PNPAbove.WP48
