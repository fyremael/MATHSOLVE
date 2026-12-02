import PNPAbove.WP55Diagonal
import Mathlib.Analysis.SpecificLimits.Normed

namespace PNPAbove.WP56
open MIPRE MIPRE.Cost MIPRE.Cost.PolyTimeFun Polynomial
open WP46

def Escape (B : Nat) (w : BitStr) : Prop :=
  w ∉ WP45.attemptsP selfClockedUniversal (unary B,B)

theorem escape_no_run (B : Nat) (c : Prog) (w : BitStr) (t : Nat)
    (he : Escape B w) (hr : c.Runs (encode B) (encode w) t) :
    ¬ (2^(esize c) ≤ B ∧ t ≤ B) := by
  intro ⟨hc,ht⟩
  exact he (WP45.attempts_contains selfClockedUniversal c (unary B) B w t hr
    (by simpa using hc) (by simpa using ht))

/-- A proof may use any representation. Its fixed decoder must output
the actual excluded string, with the budget input retained. -/
theorem literal_certificate_cost (D : PolyTimeFun (BitStr × Nat) BitStr)
    (B : Nat) (z : BitStr) (he : Escape B (D (z,B))) :
    B < 2^(esize D.code+esize z+35) ∨
      B < D.timeBound.eval (esize z+esize B+1)+esize z+esize B+3 := by
  obtain ⟨t,ht,hr⟩ := D.computes (z,B)
  rw [encode_prod] at hr
  have hrun : (hardcode D.code (encode z)).Runs (encode B) (encode (D (z,B)))
      (t+esize z+esize B+3) := hardcode_time D.closed hr
  have hn := escape_no_run B (hardcode D.code (encode z)) _ _ he hrun
  rw [hardcode_size,show (encode z : Data).size = esize z from rfl] at hn
  by_cases hc : 2^(esize D.code+esize z+35) ≤ B
  · right
    have hh : B < t+esize z+esize B+3 := by
      by_contra h
      exact hn ⟨hc,by omega⟩
    have ht' : t ≤ D.timeBound.eval (esize z+esize B+1) := by
      simpa only [esize_prod] using ht
    omega
  · exact Or.inl (by omega)

theorem producer_certificate_cost (D : PolyTimeFun (BitStr × Nat) BitStr)
    (B : Nat) (z : BitStr) (c : Prog) (t : Nat)
    (_hc : c.WellScoped 1) (hr : c.Runs (encode B) (encode z) t)
    (he : Escape B (D (z,B))) :
    B < 2^(esize c+esize D.code+21) ∨
      B < t+D.timeBound.eval (esize z+esize B+1)+esize B+3 := by
  obtain ⟨s,hs,hd⟩ := D.computes (z,B)
  rw [encode_prod] at hd
  have hx := Eval.var_of_get (env := [encode B]) (i := 0)
    (v := encode B) (by simp)
  have hpair : (Prog.cons c (.var 0)).Runs (encode B)
      (.cons (encode z) (encode B)) (t+(esize B+1)+1) := Eval.cons hr hx
  have hrun : (Prog.let_ (.cons c (.var 0)) D.code).Runs (encode B)
      (encode (D (z,B))) (t+(esize B+1)+1+s+1) :=
    Eval.let_ hpair (Eval.append_of_wellScoped hd D.closed [encode B])
  have hsize : esize (Prog.let_ (.cons c (.var 0)) D.code) =
      esize c+esize D.code+21 := by
    simp [Prog.esize_eq_size_toData,Prog.toData] <;> omega
  have hn := escape_no_run B _ _ _ he hrun
  rw [hsize] at hn
  rw [esize_prod] at hs
  by_cases hb : 2^(esize c+esize D.code+21) ≤ B
  · right
    by_contra h
    exact hn ⟨hb,by omega⟩
  · exact Or.inl (by omega)

open Filter Asymptotics in
theorem polynomial_below_exponential (p : Polynomial Nat) :
    ∃ N : Nat, ∀ n ≥ N, p.eval n ≤ 2^n := by
  have h : (fun n : Nat => ((p.eval n : Nat) : ℝ)) =o[atTop] (fun n : Nat => (2 : ℝ)^n) := by
    induction p using Polynomial.induction_on' with
    | add a b ha hb =>
      simpa only [Polynomial.eval_add,Nat.cast_add] using ha.add hb
    | monomial d a =>
      have h := (isLittleO_pow_const_const_pow_of_one_lt (R := ℝ) d
        (r := 2) (by norm_num)).const_mul_left (a : ℝ)
      simpa only [Polynomial.eval_monomial,Nat.cast_mul,Nat.cast_pow] using h
  obtain ⟨N,hN⟩ := Filter.eventually_atTop.mp h.eventuallyLE
  refine ⟨N,fun n hn => ?_⟩
  have ht := hN n hn
  change ‖((p.eval n : Nat) : ℝ)‖ ≤ ‖(2 : ℝ)^n‖ at ht
  rw [Real.norm_of_nonneg (by positivity),Real.norm_of_nonneg (by positivity)] at ht
  exact_mod_cast ht

theorem binary_power_cofinal (p : Polynomial Nat) :
    ∃ N : Nat, ∀ n ≥ N, p.eval (esize (2^n : Nat)) ≤ 2^n := by
  obtain ⟨N,hN⟩ := polynomial_below_exponential (p.comp (4*X+5))
  refine ⟨N,fun n hn => ?_⟩
  have hs := esize_nat_le (2^n)
  rw [Nat.size_pow] at hs
  have hm := polynomial_eval_mono p (show esize (2^n : Nat) ≤ 4*n+5 by omega)
  have ht := hN n hn
  simp only [Polynomial.eval_comp,Polynomial.eval_add,Polynomial.eval_mul,
    Polynomial.eval_ofNat,Polynomial.eval_X] at ht
  exact hm.trans ht

theorem compact_exact_verifier_no_solver (V : PolyTimeFun (Nat × BitStr) Bool)
    (correct : ∀ B w, V (B,w) = true ↔ Escape B w) :
    ¬ ∃ S : PolyTimeFun Nat BitStr, WP45.Solves V S := by
  apply WP55.compact_verifier_boundary V correct
  intro p
  obtain ⟨N,hN⟩ := binary_power_cofinal p
  exact ⟨2^N,hN N le_rfl⟩

/-- On large binary powers, an efficient decoder cannot turn a certificate
of encoded size less than the exponent minus its fixed overhead into
an escaping witness. This is a length floor, not a superpolynomial
proof-size lower bound. -/
theorem certificate_size_floor (D : PolyTimeFun (BitStr × Nat) BitStr) :
    ∃ N : Nat, ∀ n ≥ N, ∀ z : BitStr,
      Escape (2^n) (D (z,2^n)) → n < esize D.code+esize z+35 := by
  obtain ⟨N,hN⟩ := polynomial_below_exponential
    (D.timeBound.comp (5*X+6)+5*X+8)
  refine ⟨N,fun n hn z he => ?_⟩
  by_contra h
  have hd : esize D.code+esize z+35 ≤ n := by omega
  have hz : esize z ≤ n := by omega
  have hb := esize_nat_le (2^n)
  rw [Nat.size_pow] at hb
  have hsum : esize z+esize (2^n : Nat)+1 ≤ 5*n+6 := by omega
  have ht := polynomial_eval_mono D.timeBound hsum
  have hp := hN n hn
  simp only [Polynomial.eval_add,Polynomial.eval_mul,Polynomial.eval_comp,
    Polynomial.eval_X,Polynomial.eval_ofNat] at hp
  rcases literal_certificate_cost D (2^n) z he with hc | hc
  · exact (Nat.not_lt_of_ge (Nat.pow_le_pow_right (by decide) hd)) hc
  · omega

theorem certificate_bit_floor (D : PolyTimeFun (BitStr × Nat) BitStr) :
    ∃ N : Nat, ∀ n ≥ N, ∀ z : BitStr,
      Escape (2^n) (D (z,2^n)) → n < esize D.code+4*z.length+36 := by
  obtain ⟨N,hN⟩ := certificate_size_floor D
  refine ⟨N,fun n hn z he => ?_⟩
  have h := hN n hn z he
  have hz := esize_bitStr_le z
  omega

/-- A sound proof checker need not recognize every escape, but must
have an accepted certificate on arbitrarily large power-of-two inputs. -/
theorem sound_certificate_no_solver
    (C : PolyTimeFun (Nat × BitStr) Bool)
    (D : PolyTimeFun (BitStr × Nat) BitStr)
    (sound : ∀ B z, C (B,z) = true → Escape B (D (z,B)))
    (complete : ∀ N : Nat, ∃ n ≥ N, WP45.HasWitness C (2^n)) :
    ¬ ∃ S : PolyTimeFun Nat BitStr, WP45.Solves C S := by
  rintro ⟨S,hS⟩
  let A := D.comp (S.pair (PolyTimeFun.id Nat))
  obtain ⟨N,hN⟩ := binary_power_cofinal
    (Polynomial.C (2^(esize A.code))+A.timeBound)
  obtain ⟨n,hn,hyes⟩ := complete N
  have hb := hN n hn
  simp only [Polynomial.eval_add,Polynomial.eval_C] at hb
  obtain ⟨t,ht,hr⟩ := A.computes (2^n)
  exact escape_no_run (2^n) A.code _ t (sound _ _ (hS _ hyes)) hr
    ⟨(Nat.le_add_right _ _).trans hb,ht.trans ((Nat.le_add_left _ _).trans hb)⟩

/-- The aggregate symbolic invariant is independent of the number of
programs represented by a state. Closure and safety are the obligations. -/
theorem invariant_exclusion {S : Type} (step : S → S)
    (I : S → Prop) (initial : Set S) (bad : S → Prop)
    (start : ∀ s ∈ initial, I s)
    (closed : ∀ s, I s → I (step s))
    (safe : ∀ s, I s → ¬ bad s) :
    ∀ s ∈ initial, ∀ n : Nat, ¬ bad ((step^[n]) s) := by
  intro s hs n
  apply safe
  induction n with
  | zero => exact start s hs
  | succ n ih => rw [Function.iterate_succ_apply']; exact closed _ ih

theorem reachable_invariant_complete {S : Type} (step : S → S)
    (initial : Set S) (bad : S → Prop)
    (h : ∀ s ∈ initial, ∀ n : Nat, ¬ bad ((step^[n]) s)) :
    ∃ I : S → Prop, (∀ s ∈ initial, I s) ∧
      (∀ s, I s → I (step s)) ∧ (∀ s, I s → ¬ bad s) := by
  refine ⟨fun z => ∃ s ∈ initial, ∃ n : Nat, (step^[n]) s = z,?_,?_,?_⟩
  · intro s hs
    exact ⟨s,hs,0,rfl⟩
  · rintro z ⟨s,hs,n,rfl⟩
    exact ⟨s,hs,n+1,by rw [Function.iterate_succ_apply']⟩
  · rintro z ⟨s,hs,n,rfl⟩
    exact h s hs n

/-- Ideal preservation and bad-observable membership are sufficient
to certify exclusion across every represented initial state and time. -/
theorem algebraic_exclusion {S R ι : Type} [CommRing R] [Fintype ι]
    (step : S → S) (g : ι → S → R) (coef : ι → ι → S → R)
    (obs : S → R) (recover : ι → S → R) (initial : Set S)
    (start : ∀ s ∈ initial, ∀ i, g i s = 0)
    (preserve : ∀ s i, g i (step s) = ∑ j, coef i j s * g j s)
    (detect : ∀ s, obs s = ∑ j, recover j s * g j s) :
    ∀ s ∈ initial, ∀ n : Nat, obs ((step^[n]) s) = 0 := by
  intro s hs n
  have hi : ∀ i, g i ((step^[n]) s) = 0 := by
    induction n with
    | zero => exact start s hs
    | succ n ih =>
      intro i
      rw [Function.iterate_succ_apply',preserve]
      simp [ih]
  rw [detect]
  simp [hi]

/-- Every safe transition system has a one-generator invariant in
the full function ring. Its representation and acquisition may be
expensive. No efficient construction follows from this statement. -/
theorem semantic_algebraic_complete {S R : Type} [CommRing R]
    (step : S → S) (obs : S → R) (initial : Set S)
    (safe : ∀ s ∈ initial, ∀ n : Nat, obs ((step^[n]) s) = 0) :
    ∃ g : S → R, (∀ s ∈ initial, g s = 0) ∧
      (∀ s, g (step s) = g (step s)*g s) ∧
      (∀ s, obs s = obs s*g s) := by
  classical
  let Reach : S → Prop := fun z => ∃ s ∈ initial, ∃ n : Nat, (step^[n]) s = z
  let g : S → R := fun z => if Reach z then 0 else 1
  refine ⟨g,?_,?_,?_⟩
  · intro s hs
    have hr : Reach s := ⟨s,hs,0,rfl⟩
    simp [g,hr]
  · intro s
    by_cases hr : Reach s
    · obtain ⟨a,ha,n,hn⟩ := hr
      have hr' : Reach (step s) := ⟨a,ha,n+1,by rw [Function.iterate_succ_apply',hn]⟩
      simp [g,show Reach s from ⟨a,ha,n,hn⟩,hr']
    · simp [g,hr]
  · intro s
    by_cases hr : Reach s
    · obtain ⟨a,ha,n,hn⟩ := hr
      have hz : obs s = 0 := hn ▸ safe a ha n
      simp [g,show Reach s from ⟨a,ha,n,hn⟩,hz]
    · simp [g,hr]

end PNPAbove.WP56
