import PNPAbove.WP54Necessity

namespace PNPAbove.WP55
open MIPRE MIPRE.Cost MIPRE.Cost.PolyTimeFun Polynomial
open WP46

noncomputable def attempted : PolyTimeFun Unary (List BitStr) :=
  (WP45.attemptsP selfClockedUniversal).comp ((PolyTimeFun.id Unary).pair (PolyTimeFun.id Unary))

theorem attempted_count (u : Unary) :
    (attempted u).length = 2*u.length := by
  change ((WP45.codeListP u).map (fun d => WP45.rawAttempt selfClockedUniversal (d,u,u))).length = _
  rw [List.length_map,WP45.codeList_count]

noncomputable def boolOr : PolyTimeFun (Bool × Bool) Bool :=
  PolyTimeFun.ite fst (PolyTimeFun.const true) snd

theorem boolOr_growth (a b : Bool) :
    esize (boolOr (a,b)) ≤ esize a + (C 3 : Polynomial Nat).eval (esize b) := by
  rw [Polynomial.eval_C]
  have hb : esize (boolOr (a,b)) ≤ 3 := Data.size_ofBool _
  omega

noncomputable def anyTrue : PolyTimeFun (List Bool) Bool :=
  (foldlAdd boolOr (C 3) boolOr_growth).comp
    ((PolyTimeFun.id _).pair (PolyTimeFun.const false))

theorem fold_or (xs : List Bool) (b : Bool) :
    xs.foldl (fun a v => boolOr (a,v)) b = true ↔ b = true ∨ true ∈ xs := by
  induction xs generalizing b with
  | nil => simp
  | cons x xs ih =>
    rw [List.foldl_cons,ih]
    cases b <;> cases x <;> simp [boolOr]

theorem anyTrue_iff (xs : List Bool) :
    anyTrue xs = true ↔ true ∈ xs := by
  change foldlAdd boolOr (C 3) boolOr_growth (xs,false) = true ↔ _
  rw [foldlAdd_apply,fold_or]
  simp

noncomputable def memberP : PolyTimeFun (List BitStr × BitStr) Bool :=
  anyTrue.comp (mapWith MIPRE.SAT.ArrayProg.eqBits)

theorem memberP_iff (xs : List BitStr) (w : BitStr) :
    memberP (xs,w) = true ↔ w ∈ xs := by
  change anyTrue (xs.map (fun a => MIPRE.SAT.ArrayProg.eqBits (a,w))) = true ↔ _
  rw [anyTrue_iff]
  simp

noncomputable def avoidVerifier : PolyTimeFun (Unary × BitStr) Bool :=
  PolyTimeFun.ite (memberP.comp ((attempted.comp fst).pair snd))
    (PolyTimeFun.const false) (PolyTimeFun.const true)

theorem avoid_iff (u : Unary) (w : BitStr) :
    avoidVerifier (u,w) = true ↔ w ∉ attempted u := by
  change (if memberP (attempted u,w) then false else true) = true ↔ _
  cases h : memberP (attempted u,w)
  · have hn : w ∉ attempted u := fun hm => Bool.noConfusion (h.symm.trans ((memberP_iff _ _).2 hm))
    simp [h,hn]
  · have hm := (memberP_iff _ _).1 h
    simp [h,hm]

/-- Uniform counting, with no assumption about the behavior of the
enumerated programs. Malformed and timed-out outputs may also be excluded. -/
theorem short_avoidance (u : Unary) (n : Nat) (h : 2*u.length < 2^n) :
    ∃ w : BitStr, w.length = n ∧ avoidVerifier (u,w) = true := by
  classical
  let E := WP49.challenges (PolyTimeFun.id BitStr) n
  have hc : E.card = 2^n := WP49.challenge_count _ (fun a b he => he) n
  have hl : (attempted u).toFinset.card ≤ 2*u.length := by
    rw [← attempted_count u]
    exact List.toFinset_card_le _
  have he : ¬ E ⊆ (attempted u).toFinset := by
    intro hs
    have hh := Finset.card_le_card hs
    omega
  obtain ⟨w,hw,hm⟩ := Finset.not_subset.mp he
  refine ⟨w,WP49.challenge_length _ (fun _ => rfl) n w hw,(avoid_iff u w).2 ?_⟩
  simpa using hm

theorem logarithmic_avoidance (u : Unary) :
    ∃ w : BitStr, w.length = Nat.size (2*u.length) ∧ avoidVerifier (u,w) = true :=
  short_avoidance u _ (Nat.lt_size_self _)

theorem avoid_excludes_rectangle (u : Unary) (c : Prog) (w : BitStr) (t : Nat)
    (hr : c.Runs (encode u) (encode w) t) (hv : avoidVerifier (u,w) = true) :
    ¬ (2^(esize c) ≤ u.length ∧ t ≤ u.length) := by
  intro ⟨hc,ht⟩
  exact (avoid_iff u w).1 hv (WP45.attempts_contains selfClockedUniversal c u u w t hr hc ht)

theorem avoid_excludes_weighted (u : Unary) :
    ¬ LocalCheap avoidVerifier u.length u := by
  rintro ⟨c,w,t,_,hr,hv,hB⟩
  have hp : 0 < 2^(esize c) := by positivity
  have hc := (Nat.le_mul_of_pos_right (2^(esize c)) (by omega : 0 < t+1)).trans hB
  have ht := (Nat.le_mul_of_pos_left (t+1) hp).trans hB
  exact avoid_excludes_rectangle u c w t hr hv ⟨hc,by omega⟩

theorem acquisition_calibration (B : Nat) :
    (∃ w : BitStr, w.length = Nat.size (2*B) ∧ avoidVerifier (unary B,w) = true) ∧
      ¬ LocalCheap avoidVerifier B (unary B) := by
  simpa using And.intro (logarithmic_avoidance (unary B)) (avoid_excludes_weighted (unary B))

/-- An exact obstruction to succinct escape certificates: if a fixed
native polynomial verifier has witnesses beyond every polynomial
weighted budget on some input, no native polynomial solver exists. -/
theorem succinct_escape_boundary {α : Type} [SizedEncoding α]
    (V : PolyTimeFun (α × BitStr) Bool)
    (h : ∀ p : Polynomial Nat, ∃ x, WP45.HasWitness V x ∧
      ¬ LocalCheap V (p.eval (esize x)) x) :
    ¬ ∃ S : PolyTimeFun α BitStr, WP45.Solves V S := by
  rintro ⟨S,hS⟩
  obtain ⟨x,hx,hn⟩ := h (C (2^(esize S.code))*(S.timeBound+1))
  exact hn (WP45.solver_weightedBound V S hS x hx)

theorem padded_polynomial_bound :
    ∃ p : Polynomial Nat, WP45.WeightedBound avoidVerifier p := by
  refine ⟨C (2^19)*(2*X+1)^4*(8*X+2),?_⟩
  intro u _
  obtain ⟨w,hw,hv⟩ := logarithmic_avoidance u
  have hsize := esize_bitStr_le w
  rw [hw] at hsize
  have hpow : 2^(esize w) ≤ 32*(2*u.length+1)^4 := by
    calc
      _ ≤ 2^(4*Nat.size (2*u.length)+1) :=
        Nat.pow_le_pow_right (by decide) hsize
      _ = 2*(2^Nat.size (2*u.length))^4 := by
        rw [pow_succ,Nat.mul_comm 4 (Nat.size (2*u.length)),pow_mul]
        ring
      _ ≤ 2*(2*(2*u.length+1))^4 :=
        Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (binary_power_le _) 4)
      _ = _ := by ring
  have hsmall : Nat.size (2*u.length) ≤ 2*u.length :=
    Nat.size_le.mpr Nat.lt_two_pow_self
  have hu : u.length ≤ esize u := length_le_esize_list u
  have hcode : esize (Prog.const (encode w)) = esize w+14 := by
    change (Prog.const (encode w)).toData.size = esize w+14
    simp [Prog.toData,esize] <;> omega
  refine ⟨.const (encode w),w,esize w,trivial,Eval.const _ _,hv,?_⟩
  rw [hcode,pow_add]
  simp only [Polynomial.eval_mul,Polynomial.eval_add,Polynomial.eval_C,
    Polynomial.eval_X,Polynomial.eval_pow,Polynomial.eval_one,Polynomial.eval_ofNat]
  calc
    _ ≤ (32*(2*u.length+1)^4)*2^14*(8*u.length+2) :=
      Nat.mul_le_mul (Nat.mul_le_mul_right _ hpow) (by omega)
    _ = 2^19*(2*u.length+1)^4*(8*u.length+2) := by ring
    _ ≤ _ := Nat.mul_le_mul (Nat.mul_le_mul_left _
      (Nat.pow_le_pow_left (by omega) 4)) (by omega)

theorem padded_has_solver :
    ∃ S : PolyTimeFun Unary BitStr, WP45.Solves avoidVerifier S :=
  (WP45.weightedBound_iff_solver_native avoidVerifier).1 padded_polynomial_bound

noncomputable def shortAccepted (u : Unary) (n : Nat) : Finset BitStr :=
  WP49.challenges (PolyTimeFun.id BitStr) n \ (attempted u).toFinset

theorem shortAccepted_iff (u : Unary) (n : Nat) (w : BitStr) :
    w ∈ shortAccepted u n ↔
      w ∈ WP49.challenges (PolyTimeFun.id BitStr) n ∧ avoidVerifier (u,w) = true := by
  classical
  simp [shortAccepted,avoid_iff]

theorem shortAccepted_count (u : Unary) (n : Nat) :
    2^n ≤ (shortAccepted u n).card+2*u.length := by
  classical
  have he := WP51.elimination_ceiling
    (WP49.challenges (PolyTimeFun.id BitStr) n) (attempted u).toFinset
  rw [WP49.challenge_count _ (fun a b h => h)] at he
  have hl := List.toFinset_card_le (attempted u)
  rw [attempted_count] at hl
  change 2^n ≤ (shortAccepted u n).card+(attempted u).toFinset.card at he
  omega

theorem dense_escape (u : Unary) :
    2^(Nat.size (4*u.length)) ≤ 2*(shortAccepted u (Nat.size (4*u.length))).card := by
  have hc := shortAccepted_count u (Nat.size (4*u.length))
  have hp := Nat.lt_size_self (4*u.length)
  omega

/-- The clock runs on the compact input itself, not a padded encoding
of it. A short escape always exists, independent of verifier efficiency. -/
theorem compact_escape_exists (B : Nat) :
    ∃ w : BitStr, w.length = Nat.size (2*B) ∧
      w ∉ WP45.attemptsP selfClockedUniversal (unary B,B) := by
  classical
  let xs := WP45.attemptsP selfClockedUniversal (unary B,B)
  have hlen : xs.length = 2*B := by
    change ((WP45.codeListP (unary B)).map
      (fun d => WP45.rawAttempt selfClockedUniversal (d,unary B,B))).length = _
    rw [List.length_map,WP45.codeList_count,length_unary]
  let E := WP49.challenges (PolyTimeFun.id BitStr) (Nat.size (2*B))
  have hc : E.card = 2^(Nat.size (2*B)) := WP49.challenge_count _ (fun a b h => h) _
  have hl := List.toFinset_card_le xs
  have hp := Nat.lt_size_self (2*B)
  have he : ¬ E ⊆ xs.toFinset := by
    intro hs
    have hh := Finset.card_le_card hs
    omega
  obtain ⟨w,hw,hm⟩ := Finset.not_subset.mp he
  exact ⟨w,WP49.challenge_length _ (fun _ => rfl) _ w hw,by simpa using hm⟩

/-- The cofinal premise isolates the elementary growth comparison:
binary input size grows logarithmically in the numerical budget.
Efficient exact compact verification is the unproved premise. -/
theorem compact_verifier_boundary (V : PolyTimeFun (Nat × BitStr) Bool)
    (correct : ∀ B w, V (B,w) = true ↔
      w ∉ WP45.attemptsP selfClockedUniversal (unary B,B))
    (cofinal : ∀ p : Polynomial Nat, ∃ B, p.eval (esize B) ≤ B) :
    ¬ ∃ S : PolyTimeFun Nat BitStr, WP45.Solves V S := by
  apply succinct_escape_boundary V
  intro p
  obtain ⟨B,hB⟩ := cofinal p
  obtain ⟨w,_,hw⟩ := compact_escape_exists B
  refine ⟨B,⟨w,(correct B w).2 hw⟩,?_⟩
  rintro ⟨c,v,t,_,hr,hv,hcost⟩
  have hb := hcost.trans hB
  have hp : 0 < 2^(esize c) := by positivity
  have hc := (Nat.le_mul_of_pos_right (2^(esize c)) (by omega : 0 < t+1)).trans hb
  have ht := (Nat.le_mul_of_pos_left (t+1) hp).trans hb
  exact (correct B v).1 hv
    (WP45.attempts_contains selfClockedUniversal c (unary B) B v t hr
      (by simpa using hc) (by simp; omega))

end PNPAbove.WP55
