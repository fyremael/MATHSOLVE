import PNPAbove.WP48Compatibility
import MIPRE.Foundations.SAT.ArrayProg
import Mathlib.Data.List.OfFn
import Mathlib.Data.ZMod.Basic

namespace PNPAbove.WP49
open MIPRE MIPRE.Cost MIPRE.Cost.PolyTimeFun Polynomial
open WP46

variable {α : Type} [SizedEncoding α]

noncomputable def countWhere (E : Finset α) (P : α → Prop) : Nat := by
  classical
  exact (E.filter P).card

theorem countWhere_mono (E : Finset α) (P Q : α → Prop)
    (h : ∀ x ∈ E, P x → Q x) : countWhere E P ≤ countWhere E Q := by
  classical
  unfold countWhere
  apply Finset.card_le_card
  intro x hx
  obtain ⟨he,hp⟩ := Finset.mem_filter.mp hx
  exact Finset.mem_filter.mpr ⟨he,h x he hp⟩

def Small (E : Nat → Finset α) (P : Nat → α → Prop) : Prop :=
  ∀ k : Nat, ∃ N : Nat, ∀ n ≥ N,
    countWhere (E n) (P n) * (n+1)^k ≤ (E n).card

theorem small_mono (E : Nat → Finset α) (P Q : Nat → α → Prop)
    (h : ∀ n x, x ∈ E n → P n x → Q n x)
    (hq : Small E Q) : Small E P := by
  intro k
  obtain ⟨N,hN⟩ := hq k
  refine ⟨N,fun n hn => ?_⟩
  exact (Nat.mul_le_mul_right _ (countWhere_mono (E n) (P n) (Q n)
    (h n))).trans (hN n hn)

theorem cheap_selector_success (V : PolyTimeFun (α × BitStr) Bool)
    (p : Polynomial Nat) (x : α) (h : LocalCheap V (p.eval (esize x)) x) :
    V (x,WP45.polynomialSelector selfClockedUniversal V p x) = true := by
  obtain ⟨c,w,t,_,hr,hv,hb⟩ := h
  have hp : 0 < 2^(esize c) := by positivity
  have hc := (Nat.le_mul_of_pos_right (2^(esize c)) (by omega : 0 < t+1)).trans hb
  have ht := (Nat.le_mul_of_pos_left (t+1) hp).trans hb
  exact WP45.polynomialSelector_complete selfClockedUniversal V p x c w t hc
    (by omega) hr hv

theorem success_cheap (V : PolyTimeFun (α × BitStr) Bool)
    (S : PolyTimeFun α BitStr) (x : α) (h : V (x,S x) = true) :
    LocalCheap V ((C (2^(esize S.code)) * (S.timeBound+1)).eval (esize x)) x := by
  obtain ⟨t,ht,hr⟩ := S.computes x
  refine ⟨S.code,S x,t,S.closed,hr,h,?_⟩
  simpa using Nat.mul_le_mul_left (2^(esize S.code)) (Nat.add_le_add_right ht 1)

def AllSolversSmall (E : Nat → Finset α) (V : PolyTimeFun (α × BitStr) Bool) : Prop :=
  ∀ S : PolyTimeFun α BitStr, Small E (fun _ x => V (x,S x) = true)

def AllBudgetsSmall (E : Nat → Finset α) (V : PolyTimeFun (α × BitStr) Bool) : Prop :=
  ∀ p : Polynomial Nat, Small E (fun _ x => LocalCheap V (p.eval (esize x)) x)

theorem average_capacity_iff (E : Nat → Finset α) (V : PolyTimeFun (α × BitStr) Bool) :
    AllSolversSmall E V ↔ AllBudgetsSmall E V := by
  constructor
  · intro h p
    exact small_mono E _ _ (fun _ x _ hx => cheap_selector_success V p x hx)
      (h (WP45.polynomialSelector selfClockedUniversal V p))
  · intro h S
    exact small_mono E _ _ (fun _ x _ hx => success_cheap V S x hx)
      (h (C (2^(esize S.code)) * (S.timeBound+1)))

theorem compatibility_average_iff (E : Nat → Finset α)
    (V : PolyTimeFun (α × BitStr) Bool) :
    AllBudgetsSmall E (WP48.compatible V) ↔ AllBudgetsSmall E V := by
  obtain ⟨p,q,h⟩ := WP48.compatibility_budget_equivalence V
  constructor
  · intro hc r
    apply small_mono E _ _ _ (hc (p.comp r))
    intro n x _ hx
    rw [Polynomial.eval_comp]
    exact (h (r.eval (esize x)) x).1 hx
  · intro hv r
    apply small_mono E _ _ _ (hv (q.comp r))
    intro n x _ hx
    rw [Polynomial.eval_comp]
    exact (h (r.eval (esize x)) x).2 hx

noncomputable def inverseVerifier (F : PolyTimeFun BitStr BitStr) :
    PolyTimeFun (BitStr × BitStr) Bool :=
  MIPRE.SAT.ArrayProg.eqBits.comp ((F.comp snd).pair fst)

theorem inverseVerifier_iff (F : PolyTimeFun BitStr BitStr) (y w : BitStr) :
    inverseVerifier F (y,w) = true ↔ F w = y := by
  simp [inverseVerifier]

theorem compatible_inverse_unique (F : PolyTimeFun BitStr BitStr)
    (hF : Function.Injective F) (w : BitStr) :
    ∀ b, WP48.compatible (inverseVerifier F) (F w,b) = true ↔ b = true :: w := by
  intro b
  constructor
  · intro hb
    have he := (inverseVerifier_iff F _ _).1
      (WP48.compatible_strip (inverseVerifier F) _ _ hb)
    have hw := hF he
    cases b with
    | nil => change false = true at hb; contradiction
    | cons bit bs =>
      cases bit
      · change false = true at hb; contradiction
      · change bs = w at hw
        simp [hw]
  · rintro rfl
    change WP48.compatible (inverseVerifier F) (F w,WP48.mark w) = true
    rw [WP48.compatible_mark,inverseVerifier_iff]

/-- A uniform challenge ensemble consisting of distinct outputs on n bits.
Injectivity makes this exactly the uniform image of n-bit inputs. -/
noncomputable def challenges (F : PolyTimeFun BitStr BitStr) (n : Nat) : Finset BitStr :=
  ((Finset.univ : Finset (Fin n → Bool)).image (fun a => F (List.ofFn a)))

theorem challenge_has_unique (F : PolyTimeFun BitStr BitStr)
    (hF : Function.Injective F) (n : Nat) (y : BitStr)
    (hy : y ∈ challenges F n) :
    ∃ b : BitStr, ∀ a, WP48.compatible (inverseVerifier F) (y,a) = true ↔ a = b := by
  classical
  obtain ⟨a,_,ha⟩ := Finset.mem_image.mp hy
  rw [← ha]
  exact ⟨true :: List.ofFn a, compatible_inverse_unique F hF _⟩

theorem conditional_coordination (F : PolyTimeFun BitStr BitStr)
    (hF : Function.Injective F)
    (oneway : AllSolversSmall (challenges F) (inverseVerifier F)) :
    AllBudgetsSmall (challenges F) (WP48.compatible (inverseVerifier F)) ∧
      (∀ n y, y ∈ challenges F n →
        ∃ b : BitStr, ∀ a, WP48.compatible (inverseVerifier F) (y,a) = true ↔ a = b) := by
  exact ⟨(compatibility_average_iff _ _).2 ((average_capacity_iff _ _).1 oneway),
    challenge_has_unique F hF⟩

theorem challenge_count (F : PolyTimeFun BitStr BitStr)
    (hF : Function.Injective F) (n : Nat) :
    (challenges F n).card = 2^n := by
  classical
  unfold challenges
  have hi : Function.Injective (fun a : Fin n → Bool => F (List.ofFn a)) :=
    fun a b hab => List.ofFn_injective (hF hab)
  rw [Finset.card_image_of_injective _ hi]
  simp [Fintype.card_fun]

/-- The coordinate ring of a singleton solution set is a copy of
the coefficient ring. This is an abstract algebra isomorphism;
it does not compute the unknown witness from its succinct presentation. -/
noncomputable def singletonCoordinateRing (R : Type*) [CommRing R]
    (V : PolyTimeFun (α × BitStr) Bool) (x : α) (b : BitStr)
    (h : ∀ a, V (x,a) = true ↔ a = b) :
    ({a : BitStr // V (x,a) = true} → R) ≃+* R where
  toFun f := f ⟨b,(h b).2 rfl⟩
  invFun r := fun _ => r
  left_inv f := by
    funext a
    have he : (⟨b,(h b).2 rfl⟩ : {a : BitStr // V (x,a) = true}) = a :=
      Subtype.ext ((h a.val).1 a.property).symm
    exact congrArg f he
  right_inv _ := rfl
  map_mul' _ _ := rfl
  map_add' _ _ := rfl

theorem challenge_coordinate_ring (R : Type*) [CommRing R]
    (F : PolyTimeFun BitStr BitStr) (hF : Function.Injective F)
    (n : Nat) (y : BitStr) (hy : y ∈ challenges F n) :
    Nonempty (({b : BitStr // WP48.compatible (inverseVerifier F) (y,b) = true} → R) ≃+* R) := by
  obtain ⟨b,hb⟩ := challenge_has_unique F hF n y hy
  exact ⟨singletonCoordinateRing R _ _ b hb⟩

theorem conditional_two_region_family (F : PolyTimeFun BitStr BitStr)
    (hF : Function.Injective F)
    (oneway : AllSolversSmall (challenges F) (inverseVerifier F)) :
    (∃ p : Polynomial Nat, ∀ x, LocalCheap (WP48.graphRegion (inverseVerifier F))
      (p.eval (esize x)) x) ∧
    (∃ p : Polynomial Nat, ∀ (x : BitStr), LocalCheap WP48.acceptingRegion
      (p.eval (esize x)) x) ∧
    AllBudgetsSmall (challenges F) (WP48.compatible (inverseVerifier F)) ∧
    (∀ n y, y ∈ challenges F n →
      Nonempty (({b : BitStr // WP48.compatible (inverseVerifier F) (y,b) = true} → ZMod 2) ≃+* ZMod 2)) := by
  obtain ⟨hg,ha⟩ := WP48.local_regions_polynomial (inverseVerifier F)
  exact ⟨hg,ha,(conditional_coordination F hF oneway).1,
    fun n y hy => challenge_coordinate_ring (ZMod 2) F hF n y hy⟩

theorem challenge_length (F : PolyTimeFun BitStr BitStr)
    (hF : ∀ w, (F w).length = w.length) (n : Nat) (y : BitStr)
    (hy : y ∈ challenges F n) : y.length = n := by
  classical
  obtain ⟨a,_,ha⟩ := Finset.mem_image.mp hy
  rw [← ha,hF,List.length_ofFn]

theorem not_small_full (E : Nat → Finset α) (P : Nat → α → Prop)
    (hpos : ∀ n, 0 < (E n).card) (h : ∀ n x, x ∈ E n → P n x) :
    ¬ Small E P := by
  classical
  intro hs
  obtain ⟨N,hN⟩ := hs 1
  let n := N+1
  have he : countWhere (E n) (P n) = (E n).card := by
    unfold countWhere
    congr 1
    ext x
    simp only [Finset.mem_filter]
    exact ⟨And.left,fun hx => ⟨hx,h n x hx⟩⟩
  have hh := hN n (by dsimp [n]; omega)
  rw [he,pow_one] at hh
  have hn : 1 < n+1 := by dsimp [n]; omega
  have hc := Nat.mul_lt_mul_of_pos_left hn (hpos n)
  rw [Nat.mul_one] at hc
  exact (Nat.not_lt_of_ge hh) hc

theorem identity_not_oneway :
    ¬ AllBudgetsSmall (challenges (PolyTimeFun.id BitStr))
      (WP48.compatible (inverseVerifier (PolyTimeFun.id BitStr))) := by
  intro h
  have hs := (average_capacity_iff _ _).2 ((compatibility_average_iff _ _).1 h)
  have hsmall := hs (PolyTimeFun.id BitStr)
  apply not_small_full _ _ _ _ hsmall
  · intro n
    rw [challenge_count _ (fun a b h => h)]
    positivity
  · intro n x _
    exact (inverseVerifier_iff _ _ _).2 rfl

end PNPAbove.WP49
