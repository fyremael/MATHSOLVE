import PNPAbove.WP50Marked

namespace PNPAbove.WP51
open MIPRE MIPRE.Cost MIPRE.Cost.PolyTimeFun Polynomial
open WP46

variable {α : Type} [DecidableEq α]

/-- Observations ask if the unknown point lies in a specified finite
exceptional set. The tree has no other access to that point. -/
inductive ProbeTree (α : Type) where
  | stop (guess : α)
  | probe (support : Finset α) (yes no : ProbeTree α)

def ProbeTree.answer : ProbeTree α → α → α
  | .stop g, _ => g
  | .probe Q yes no, x => if x ∈ Q then yes.answer x else no.answer x

def ProbeTree.depth : ProbeTree α → Nat
  | .stop _ => 0
  | .probe _ yes no => 1 + max yes.depth no.depth

def ProbeTree.sparse (k : Nat) : ProbeTree α → Prop
  | .stop _ => True
  | .probe Q yes no => Q.card ≤ k ∧ yes.sparse k ∧ no.sparse k

def ProbeTree.noMass : ProbeTree α → Nat
  | .stop _ => 0
  | .probe Q _ no => Q.card + no.noMass

def successes (E : Finset α) (T : ProbeTree α) : Finset α :=
  E.filter (fun x => T.answer x = x)

/-- A single negative observation can remove at most its support size. -/
theorem elimination_ceiling (E Q : Finset α) :
    E.card ≤ (E \ Q).card + Q.card := by
  have hsub : E ⊆ (E \ Q) ∪ Q := by
    intro x hx
    by_cases h : x ∈ Q
    · exact Finset.mem_union_right _ h
    · exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨hx,h⟩)
  exact (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)

def residual (E : Finset α) : List (Finset α) → Finset α
  | [] => E
  | Q :: qs => residual (E \ Q) qs

def mass : List (Finset α) → Nat
  | [] => 0
  | Q :: qs => Q.card + mass qs

/-- Exact telescoping ceiling on arbitrary negative histories. -/
theorem residual_conservation (E : Finset α) (qs : List (Finset α)) :
    E.card ≤ (residual E qs).card + mass qs := by
  induction qs generalizing E with
  | nil => simp [residual,mass]
  | cons Q qs ih =>
    have h := elimination_ceiling E Q
    have h' := ih (E \ Q)
    simp only [residual,mass]
    omega

theorem unique_residual_demand (E : Finset α) (qs : List (Finset α))
    (h : (residual E qs).card ≤ 1) :
    E.card ≤ mass qs + 1 := by
  have hc := residual_conservation E qs
  omega

/-- Stronger than a single-path lower bound: even unlimited computation
on positive branches cannot recover more points than the total support
mass on the negative spine, plus its final guess. -/
theorem success_mass (E : Finset α) (T : ProbeTree α) :
    (successes E T).card ≤ T.noMass + 1 := by
  induction T generalizing E with
  | stop g =>
    have h : successes E (.stop g) ⊆ ({g} : Finset α) := by
      intro x hx
      have he := (Finset.mem_filter.mp hx).2
      simpa [ProbeTree.answer,eq_comm] using he
    exact (Finset.card_le_card h).trans (by simp [ProbeTree.noMass])
  | probe Q yes no ihYes ihNo =>
    have h : successes E (.probe Q yes no) ⊆ Q ∪ successes E no := by
      intro x hx
      obtain ⟨he,hs⟩ := Finset.mem_filter.mp hx
      by_cases hq : x ∈ Q
      · exact Finset.mem_union_left _ hq
      · apply Finset.mem_union_right
        exact Finset.mem_filter.mpr ⟨he,by simpa [ProbeTree.answer,hq] using hs⟩
    have h' := (Finset.card_le_card h).trans (Finset.card_union_le Q (successes E no))
    have hn := ihNo E
    simp only [ProbeTree.noMass]
    omega

theorem sparse_mass (T : ProbeTree α) (k : Nat) (h : T.sparse k) :
    T.noMass ≤ k*T.depth := by
  induction T with
  | stop g => simp [ProbeTree.noMass,ProbeTree.depth]
  | probe Q yes no ihYes ihNo =>
    obtain ⟨hQ,hy,hn⟩ := h
    have hi := ihNo hn
    have hm := Nat.mul_le_mul_left k (le_max_right yes.depth no.depth)
    simp only [ProbeTree.noMass,ProbeTree.depth,Nat.mul_add,Nat.mul_one]
    omega

theorem sparse_success (E : Finset α) (T : ProbeTree α) (k : Nat)
    (h : T.sparse k) : (successes E T).card ≤ k*T.depth+1 := by
  have h1 := success_mass E T
  have h2 := sparse_mass T k h
  omega

theorem sparse_exact_demand (E : Finset α) (T : ProbeTree α) (k : Nat)
    (h : T.sparse k) (hall : ∀ x ∈ E, T.answer x = x) :
    E.card ≤ k*T.depth+1 := by
  have he : successes E T = E := by
    ext x
    simp only [successes,Finset.mem_filter]
    exact ⟨And.left,fun hx => ⟨hx,hall x hx⟩⟩
  rw [← he]
  exact sparse_success E T k h

/-- Uniform finite random coins: sum of successes over all deterministic
coin outcomes, even if the observations are chosen adaptively. -/
theorem random_sparse_success {ι : Type} (coins : Finset ι)
    (E : Finset α) (T : ι → ProbeTree α) (k d : Nat)
    (h : ∀ i ∈ coins, (T i).sparse k ∧ (T i).depth ≤ d) :
    ∑ i ∈ coins, (successes E (T i)).card ≤ coins.card*(k*d+1) := by
  calc
    _ ≤ ∑ i ∈ coins, (k*d+1) := by
      apply Finset.sum_le_sum
      intro i hi
      have h1 := sparse_success E (T i) k (h i hi).1
      have h2 := Nat.mul_le_mul_left k (h i hi).2
      omega
    _ = _ := by simp

/-- The same singleton acceptance relations, exposed by an encoded
input rather than a hidden point, are uniformly polynomially solvable. -/
noncomputable def exposedVerifier : PolyTimeFun (BitStr × BitStr) Bool :=
  WP49.inverseVerifier (PolyTimeFun.id BitStr)

theorem exposed_unique (x w : BitStr) :
    exposedVerifier (x,w) = true ↔ w = x :=
  WP49.inverseVerifier_iff _ _ _

theorem exposed_polynomial :
    ∃ p : Polynomial Nat, ∀ x : BitStr, LocalCheap exposedVerifier (p.eval (esize x)) x := by
  let S := PolyTimeFun.id BitStr
  refine ⟨C (2^(esize S.code))*(S.timeBound+1),?_⟩
  intro x
  exact WP49.success_cheap exposedVerifier S x ((exposed_unique x x).2 rfl)

theorem bit_challenge_demand (n : Nat) (T : ProbeTree BitStr)
    (h : T.sparse 1)
    (hall : ∀ x ∈ WP49.challenges (PolyTimeFun.id BitStr) n, T.answer x = x) :
    2^n ≤ T.depth+1 := by
  have hc := sparse_exact_demand _ T 1 h hall
  rw [WP49.challenge_count _ (fun a b h => h),Nat.one_mul] at hc
  exact hc

/-- The singleton-probe lower bound is attained by a chain of guesses
with the final remaining point as the default. -/
def scan (g : α) : List α → ProbeTree α
  | [] => .stop g
  | x :: xs => .probe {x} (.stop x) (scan g xs)

theorem scan_depth (g : α) (xs : List α) : (scan g xs).depth = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [scan,ProbeTree.depth,ih,Nat.add_comm]

theorem scan_sparse (g : α) (xs : List α) : (scan g xs).sparse 1 := by
  induction xs with
  | nil => trivial
  | cons x xs ih => simp [scan,ProbeTree.sparse,ih]

theorem scan_correct (g x : α) (xs : List α) (h : x = g ∨ x ∈ xs) :
    (scan g xs).answer x = x := by
  induction xs with
  | nil =>
    have hx : x = g := by simpa using h
    exact hx.symm
  | cons a xs ih =>
    by_cases he : x = a
    · simp [scan,ProbeTree.answer,he]
    · have hh : x = g ∨ x ∈ xs := by simpa [he] using h
      simpa [scan,ProbeTree.answer,he] using ih hh

theorem exact_singleton_depth (E : Finset α) (g : α) (hg : g ∈ E) :
    ∃ T : ProbeTree α, T.sparse 1 ∧ T.depth+1 = E.card ∧
      ∀ x ∈ E, T.answer x = x := by
  let xs := (E.erase g).toList
  refine ⟨scan g xs,scan_sparse _ _,?_,?_⟩
  · rw [scan_depth]
    simp [xs,Finset.card_erase_of_mem hg]
    have h := Finset.card_pos.mpr ⟨g,hg⟩
    omega
  · intro x hx
    apply scan_correct
    by_cases he : x = g
    · exact Or.inl he
    · exact Or.inr (by simp [xs,he,hx])

end PNPAbove.WP51
