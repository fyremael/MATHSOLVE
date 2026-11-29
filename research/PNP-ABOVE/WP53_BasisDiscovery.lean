import PNPAbove.WP52Acquisition
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Field.ZMod

namespace PNPAbove.WP53
open MIPRE MIPRE.Cost MIPRE.Cost.PolyTimeFun
open Module

set_option maxHeartbeats 2000000

abbrev Row (m : Nat) := Fin m → ZMod 2

section General
variable (K : Type) {M : Type} [Field K] [AddCommGroup M] [Module K M]
variable [FiniteDimensional K M]

def sampledSpan {α : Type} (f : α → M) (S : Set α) :
    Submodule K M :=
  Submodule.span K (f '' S)

def fullSpan {α : Type} (f : α → M) :
    Submodule K M := sampledSpan K f Set.univ

theorem sample_le_full {α : Type} (f : α → M) (S : Set α) :
    sampledSpan K f S ≤ fullSpan K f := by
  apply Submodule.span_mono
  rintro y ⟨x,_,rfl⟩
  exact ⟨x,Set.mem_univ _,rfl⟩

theorem missing_row_iff {α : Type} (f : α → M) (S : Set α) :
    sampledSpan K f S ≠ fullSpan K f ↔ ∃ x, f x ∉ sampledSpan K f S := by
  constructor
  · intro h
    by_contra hn
    push Not at hn
    apply h
    apply le_antisymm (sample_le_full K f S)
    apply Submodule.span_le.mpr
    rintro y ⟨x,_,rfl⟩
    exact hn x
  · rintro ⟨x,hx⟩ he
    apply hx
    rw [he]
    exact Submodule.subset_span ⟨x,Set.mem_univ _,rfl⟩

theorem pivot_strict {α : Type} (f : α → M) (S : Set α)
    (x : α) (h : f x ∉ sampledSpan K f S) :
    sampledSpan K f S < sampledSpan K f (insert x S) := by
  apply lt_of_le_of_ne
  · apply Submodule.span_mono
    rintro y ⟨a,ha,rfl⟩
    exact ⟨a,Set.mem_insert_of_mem _ ha,rfl⟩
  · intro he
    apply h
    rw [he]
    exact Submodule.subset_span ⟨x,Set.mem_insert _ _,rfl⟩

theorem pivot_rank_increases {α : Type} (f : α → M)
    (S : Set α) (x : α) (h : f x ∉ sampledSpan K f S) :
    finrank K (sampledSpan K f S) <
      finrank K (sampledSpan K f (insert x S)) :=
  Submodule.finrank_lt_finrank_of_lt (K := K) (V := M) (pivot_strict K f S x h)

inductive PivotTrace {α : Type} (f : α → M) : Nat → Set α → Prop
  | empty : PivotTrace f 0 ∅
  | extend {k S} : PivotTrace f k S → (x : α) →
      f x ∉ sampledSpan K f S → PivotTrace f (k+1) (insert x S)

theorem trace_rank_bound {α : Type} (f : α → M)
    (k : Nat) (S : Set α) (h : PivotTrace K f k S) :
    k ≤ finrank K (sampledSpan K f S) := by
  induction h with
  | empty => omega
  | extend ht x hx ih =>
    have hp := pivot_rank_increases K f _ x hx
    omega

theorem trace_length_bound {α : Type} (f : α → M)
    (k : Nat) (S : Set α) (h : PivotTrace K f k S) :
    k ≤ finrank K M := by
  have hk := trace_rank_bound K f k S h
  have hr : finrank K (sampledSpan K f S) ≤
      finrank K (⊤ : Submodule K M) :=
    (Submodule.finrank_strictMono (K := K) (V := M)).monotone le_top
  rw [finrank_top] at hr
  omega

theorem pivot_full_at_dimension {α : Type} (f : α → M)
    (S : Set α) (h : PivotTrace K f (finrank K M) S) :
    sampledSpan K f S = fullSpan K f := by
  by_contra hn
  obtain ⟨x,hx⟩ := (missing_row_iff K f S).1 hn
  have ht := trace_length_bound K f (finrank K M+1) _ (PivotTrace.extend h x hx)
  omega

end General

variable {α : Type} [SizedEncoding α]

/-- A single succinct verifier column. Rank is zero or one; in the
nonzero case a complete evaluated row family must contain a witness. -/
def verifierRow (V : PolyTimeFun (α × BitStr) Bool) (x : α) (w : BitStr) : Row 1 :=
  fun _ => if V (x,w) then 1 else 0

theorem verifierRow_zero (V : PolyTimeFun (α × BitStr) Bool) (x : α) (w : BitStr) :
    verifierRow V x w = 0 ↔ V (x,w) = false := by
  constructor
  · intro hz
    cases h : V (x,w)
    · rfl
    · have hh := congrFun hz (0 : Fin 1)
      change (if V (x,w) then (1 : ZMod 2) else 0) = 0 at hh
      rw [h] at hh
      simp at hh
  · intro h
    funext i
    change (if V (x,w) then (1 : ZMod 2) else 0) = 0
    rw [h]
    rfl

theorem zero_span_iff_no_witness (V : PolyTimeFun (α × BitStr) Bool) (x : α) :
    fullSpan (ZMod 2) (verifierRow V x) = ⊥ ↔ ¬ WP45.HasWitness V x := by
  rw [fullSpan,sampledSpan,Submodule.span_eq_bot]
  constructor
  · intro h hn
    obtain ⟨w,hw⟩ := hn
    have hz := h _ ⟨w,Set.mem_univ _,rfl⟩
    rw [verifierRow_zero,hw] at hz
    contradiction
  · intro h y hy
    obtain ⟨w,_,rfl⟩ := hy
    apply (verifierRow_zero V x w).2
    cases hw : V (x,w)
    · rfl
    · exact (h ⟨w,hw⟩).elim

def CompleteSamples (V : PolyTimeFun (α × BitStr) Bool) (x : α)
    (ws : List BitStr) : Prop :=
  sampledSpan (ZMod 2) (verifierRow V x) {w | w ∈ ws} = fullSpan (ZMod 2) (verifierRow V x)

theorem complete_samples_contains_witness (V : PolyTimeFun (α × BitStr) Bool)
    (x : α) (ws : List BitStr) (hc : CompleteSamples V x ws)
    (hv : WP45.HasWitness V x) :
    ∃ w ∈ ws, V (x,w) = true := by
  by_contra h
  push Not at h
  have hz : sampledSpan (ZMod 2) (verifierRow V x) {w | w ∈ ws} = ⊥ := by
    rw [sampledSpan,Submodule.span_eq_bot]
    rintro y ⟨w,hw,rfl⟩
    apply (verifierRow_zero V x w).2
    cases hh : V (x,w)
    · rfl
    · exact (h w hw hh).elim
  exact (zero_span_iff_no_witness V x).1 (hc.symm.trans hz) hv

noncomputable def extractSample (V : PolyTimeFun (α × BitStr) Bool) :
    PolyTimeFun (α × List BitStr) BitStr :=
  WP45.selectP.comp ((mapWith (WP45.checkAttempt V)).comp (snd.pair fst))

theorem extractSample_correct (V : PolyTimeFun (α × BitStr) Bool)
    (x : α) (ws : List BitStr) (h : ∃ w ∈ ws, V (x,w) = true) :
    V (x,extractSample V (x,ws)) = true := by
  change V (x,WP45.selectP (ws.map (fun b => (V (x,b),b)))) = true
  rw [WP45.selectP_correct]
  apply WP45.select_find (fun b => V (x,b) = true)
  · intro b hb
    obtain ⟨v,_,he⟩ := List.mem_map.mp hb
    have h1 : V (x,v) = true := congrArg Prod.fst he
    have h2 : v = b := congrArg Prod.snd he
    exact h2 ▸ h1
  · obtain ⟨w,hw,hv⟩ := h
    exact ⟨w,List.mem_map.mpr ⟨w,hw,by simp [hv]⟩⟩

theorem acquisition_solver (V : PolyTimeFun (α × BitStr) Bool)
    (A : PolyTimeFun α (List BitStr))
    (h : ∀ x, WP45.HasWitness V x → CompleteSamples V x (A x)) :
    WP45.Solves V ((extractSample V).comp ((PolyTimeFun.id α).pair A)) := by
  intro x hx
  exact extractSample_correct V x (A x)
    (complete_samples_contains_witness V x (A x) (h x hx) hx)

theorem witness_singleton_complete (V : PolyTimeFun (α × BitStr) Bool)
    (x : α) (w : BitStr)
    (h : WP45.HasWitness V x → V (x,w) = true) :
    CompleteSamples V x [w] := by
  unfold CompleteSamples
  apply le_antisymm (sample_le_full (ZMod 2) _ _)
  apply Submodule.span_le.mpr
  rintro y ⟨a,_,rfl⟩
  by_cases ha : V (x,a) = true
  · have hw := h ⟨a,ha⟩
    have he : verifierRow V x a = verifierRow V x w := by
      funext i
      change (if V (x,a) then (1 : ZMod 2) else 0) =
        (if V (x,w) then (1 : ZMod 2) else 0)
      rw [ha,hw]
    rw [he]
    exact Submodule.subset_span ⟨w,by simp,rfl⟩
  · have hz : V (x,a) = false := by cases hh : V (x,a) <;> simp_all
    rw [(verifierRow_zero V x a).2 hz]
    exact Submodule.zero_mem _

theorem acquisition_iff_solver (V : PolyTimeFun (α × BitStr) Bool) :
    (∃ A : PolyTimeFun α (List BitStr), ∀ x, WP45.HasWitness V x →
      CompleteSamples V x (A x)) ↔ ∃ S : PolyTimeFun α BitStr, WP45.Solves V S := by
  constructor
  · rintro ⟨A,h⟩
    exact ⟨_,acquisition_solver V A h⟩
  · rintro ⟨S,h⟩
    refine ⟨S.cons (PolyTimeFun.const ([] : List BitStr)),?_⟩
    intro x hx
    exact witness_singleton_complete V x (S x) (h x)

end PNPAbove.WP53
