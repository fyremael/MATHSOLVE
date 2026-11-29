import PNPAbove.WP49Average

namespace PNPAbove.WP50
open MIPRE MIPRE.Cost MIPRE.Cost.PolyTimeFun Polynomial
open WP46

variable {α β γ : Type} [SizedEncoding α] [SizedEncoding β] [SizedEncoding γ]

structure Reduction (V : PolyTimeFun (α × BitStr) Bool)
    (W : PolyTimeFun (β × BitStr) Bool) where
  input : PolyTimeFun α β
  recover : PolyTimeFun (α × BitStr) BitStr
  sound : ∀ x w, W (input x,w) = true → V (x,recover (x,w)) = true
  complete : ∀ x, WP45.HasWitness V x → WP45.HasWitness W (input x)

theorem reduction_hasWitness (V : PolyTimeFun (α × BitStr) Bool)
    (W : PolyTimeFun (β × BitStr) Bool) (R : Reduction V W) (x : α) :
    WP45.HasWitness V x ↔ WP45.HasWitness W (R.input x) := by
  refine ⟨R.complete x,?_⟩
  rintro ⟨w,hw⟩
  exact ⟨R.recover (x,w),R.sound x w hw⟩

noncomputable def transportCode (A : PolyTimeFun α β)
    (L : PolyTimeFun (α × BitStr) BitStr) (c : Prog) : Prog :=
  .let_ (.let_ A.code c) (.let_ (.cons (.var 1) (.var 0)) L.code)

theorem transportCode_scoped (A : PolyTimeFun α β)
    (L : PolyTimeFun (α × BitStr) BitStr) (c : Prog) (hc : c.WellScoped 1) :
    (transportCode A L c).WellScoped 1 := by
  exact ⟨⟨A.closed,hc.mono (by omega) c⟩,
    ⟨⟨by simp [Prog.WellScoped],by simp [Prog.WellScoped]⟩,
      L.closed.mono (by omega) L.code⟩⟩

theorem transportCode_size (A : PolyTimeFun α β)
    (L : PolyTimeFun (α × BitStr) BitStr) (c : Prog) :
    esize (transportCode A L c) = esize A.code+esize c+esize L.code+48 := by
  simp [transportCode,Prog.esize_eq_size_toData,Prog.toData] <;> omega

theorem transportCode_runs (A : PolyTimeFun α β)
    (L : PolyTimeFun (α × BitStr) BitStr) (c : Prog) (hc : c.WellScoped 1)
    (x : α) (w : BitStr) (r t s : Nat)
    (ha : A.code.Runs (encode x) (encode (A x)) r)
    (hr : c.Runs (encode (A x)) (encode w) t)
    (hl : L.code.Runs (encode (x,w)) (encode (L (x,w))) s) :
    (transportCode A L c).Runs (encode x) (encode (L (x,w)))
      (r+t+1+(esize x+1+(esize w+1)+1+s+1)+1) := by
  have hfirst : (Prog.let_ A.code c).Runs (encode x) (encode w) (r+t+1) :=
    Eval.let_ ha (Eval.append_of_wellScoped hr hc [encode x])
  have hx := Eval.var_of_get (env := [encode w,encode x]) (i := 1)
    (v := encode x) (by simp)
  have hw := Eval.var_of_get (env := [encode w,encode x]) (i := 0)
    (v := encode w) (by simp)
  have hp : Eval [encode w,encode x] (.cons (.var 1) (.var 0)) (encode (x,w))
      (esize x+1+(esize w+1)+1) := Eval.cons hx hw
  exact Eval.let_ hfirst (Eval.let_ hp
    (Eval.append_of_wellScoped hl L.closed [encode w,encode x]))

noncomputable def transportBound (A : PolyTimeFun α β)
    (L : PolyTimeFun (α × BitStr) BitStr) : Polynomial Nat :=
  C (2^(esize A.code+esize L.code+48))*X*
    (A.timeBound + X + L.timeBound.comp (X+1)+8)

theorem reduction_budget (V : PolyTimeFun (α × BitStr) Bool)
    (W : PolyTimeFun (β × BitStr) Bool) (R : Reduction V W)
    (B : Nat) (x : α) (h : LocalCheap W B (R.input x)) :
    LocalCheap V ((transportBound R.input R.recover).eval (B+esize x)) x := by
  obtain ⟨c,w,t,hc,hr,hv,hB⟩ := h
  obtain ⟨r,hra,ha⟩ := R.input.computes x
  obtain ⟨s,hsl,hl⟩ := R.recover.computes (x,w)
  have hp : 0 < 2^esize c := by positivity
  have ht : t+1 ≤ B := (Nat.le_mul_of_pos_left (t+1) hp).trans hB
  have hw : esize w ≤ t := hr.size_le
  let m := B+esize x
  have hrt := hra.trans (polynomial_eval_mono R.input.timeBound (show esize x ≤ m by dsimp [m]; omega))
  have hst := hsl.trans (polynomial_eval_mono R.recover.timeBound
    (show esize (x,w) ≤ m+1 by rw [esize_prod]; dsimp [m]; omega))
  refine ⟨transportCode R.input R.recover c,R.recover (x,w),_,
    transportCode_scoped _ _ _ hc,transportCode_runs _ _ _ hc _ _ _ _ _ ha hr hl,
    R.sound x w hv,?_⟩
  rw [transportCode_size,show esize R.input.code+esize c+esize R.recover.code+48 =
    (esize R.input.code+esize R.recover.code+48)+esize c by omega,pow_add]
  change _ ≤ (transportBound R.input R.recover).eval m
  simp only [transportBound,Polynomial.eval_mul,Polynomial.eval_C,Polynomial.eval_X,
    Polynomial.eval_add,Polynomial.eval_comp,Polynomial.eval_one,Polynomial.eval_ofNat]
  let a := R.input.timeBound.eval m + m + R.recover.timeBound.eval (m+1)+8
  have hcopy : esize x+esize w ≤ m := by dsimp [m]; omega
  have hs : r+t+1+(esize x+1+(esize w+1)+1+s+1)+1+1 ≤ (t+1)*a := by
    have ha1 : 1 ≤ a := by dsimp [a]; omega
    have hh : r+esize x+esize w+s+7 ≤ a := by dsimp [a]; omega
    nlinarith
  calc
    _ ≤ (2^(esize R.input.code+esize R.recover.code+48)*2^esize c)*((t+1)*a) :=
      Nat.mul_le_mul_left _ hs
    _ = 2^(esize R.input.code+esize R.recover.code+48)*(2^esize c*(t+1))*a := by ring
    _ ≤ 2^(esize R.input.code+esize R.recover.code+48)*m*a :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (hB.trans (by dsimp [m]; omega)))

theorem reduction_solver (V : PolyTimeFun (α × BitStr) Bool)
    (W : PolyTimeFun (β × BitStr) Bool) (R : Reduction V W)
    (S : PolyTimeFun β BitStr) (h : WP45.Solves W S) :
    WP45.Solves V (R.recover.comp ((PolyTimeFun.id α).pair (S.comp R.input))) := by
  intro x hx
  exact R.sound x _ (h _ (R.complete x hx))

noncomputable def composeReduction (V : PolyTimeFun (α × BitStr) Bool)
    (W : PolyTimeFun (β × BitStr) Bool) (Z : PolyTimeFun (γ × BitStr) Bool)
    (R : Reduction V W) (S : Reduction W Z) : Reduction V Z where
  input := S.input.comp R.input
  recover := R.recover.comp (fst.pair (S.recover.comp ((R.input.comp fst).pair snd)))
  sound x w hw := R.sound x _ (S.sound (R.input x) w hw)
  complete x hx := S.complete (R.input x) (R.complete x hx)

/-- A marked fibre equivalence has executable maps in both directions. -/
structure MarkedEquiv (V W : PolyTimeFun (α × BitStr) Bool) where
  forward : PolyTimeFun (α × BitStr) BitStr
  backward : PolyTimeFun (α × BitStr) BitStr
  forward_valid : ∀ x w, V (x,w) = true → W (x,forward (x,w)) = true
  backward_valid : ∀ x w, W (x,w) = true → V (x,backward (x,w)) = true
  left_inverse : ∀ x w, V (x,w) = true → backward (x,forward (x,w)) = w
  right_inverse : ∀ x w, W (x,w) = true → forward (x,backward (x,w)) = w

noncomputable def markedFibreEquiv (V W : PolyTimeFun (α × BitStr) Bool)
    (E : MarkedEquiv V W) (x : α) :
    {w : BitStr // V (x,w) = true} ≃ {w : BitStr // W (x,w) = true} where
  toFun w := ⟨E.forward (x,w.val),E.forward_valid x w.val w.property⟩
  invFun w := ⟨E.backward (x,w.val),E.backward_valid x w.val w.property⟩
  left_inv w := Subtype.ext (E.left_inverse x w.val w.property)
  right_inv w := Subtype.ext (E.right_inverse x w.val w.property)

noncomputable def markedRingEquiv (R : Type*) [CommRing R]
    (V W : PolyTimeFun (α × BitStr) Bool) (E : MarkedEquiv V W) (x : α) :
    ({w : BitStr // W (x,w) = true} → R) ≃+*
      ({w : BitStr // V (x,w) = true} → R) where
  toFun f := f ∘ markedFibreEquiv V W E x
  invFun f := f ∘ (markedFibreEquiv V W E x).symm
  left_inv f := by funext w; simp
  right_inv f := by funext w; simp
  map_mul' _ _ := rfl
  map_add' _ _ := rfl

theorem marked_budget_equivalence (V W : PolyTimeFun (α × BitStr) Bool)
    (E : MarkedEquiv V W) :
    ∃ p q : Polynomial Nat, ∀ B x,
      (LocalCheap V B x → LocalCheap W (p.eval (B+esize x)) x) ∧
      (LocalCheap W B x → LocalCheap V (q.eval (B+esize x)) x) := by
  let R : Reduction W V := ⟨PolyTimeFun.id α,E.forward,E.forward_valid,
    fun x ⟨w,hw⟩ => ⟨E.backward (x,w),E.backward_valid x w hw⟩⟩
  let S : Reduction V W := ⟨PolyTimeFun.id α,E.backward,E.backward_valid,
    fun x ⟨w,hw⟩ => ⟨E.forward (x,w),E.forward_valid x w hw⟩⟩
  exact ⟨transportBound R.input R.recover,transportBound S.input S.recover,
    fun B x => ⟨reduction_budget W V R B x,reduction_budget V W S B x⟩⟩

end PNPAbove.WP50
