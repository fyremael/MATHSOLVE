import PNPAbove.WP56Certificates

namespace PNPAbove.WP57
open MIPRE MIPRE.Cost MIPRE.Cost.Machine
open MIPRE.CL.Detyping.Program
open Classical

/-- The local clock does not reconstruct the configuration from the
initial point at each tick. Zero-cost machine steps still consume fuel. -/
inductive State
  | active (c : Cfg) (rem fuel theta : Nat)
  | done (result : Data)

noncomputable def tick : State → State
  | .done r => .done r
  | .active c rem fuel theta =>
    if IsFinal c then .done (.cons (.cons .nil .nil) c.val)
    else if fuel = 0 then .done .nil
    else if stepCost c ≤ rem ∧ (step c).toData.size ≤ theta then
      .active (step c) (rem-stepCost c) (fuel-1) theta
    else .done .nil

theorem tick_done (r : Data) : tick (.done r) = .done r := rfl

theorem tick_final (c : Cfg) (rem fuel theta : Nat) (h : IsFinal c) :
    tick (.active c rem fuel theta) = .done (.cons (.cons .nil .nil) c.val) := by
  simp [tick,h]

theorem tick_exhausted (c : Cfg) (rem theta : Nat) (h : ¬ IsFinal c) :
    tick (.active c rem 0 theta) = .done .nil := by simp [tick,h]

theorem tick_continue (c : Cfg) (rem fuel theta : Nat) (hn : ¬ IsFinal c)
    (hf : fuel ≠ 0) (hc : stepCost c ≤ rem)
    (hs : (step c).toData.size ≤ theta) :
    tick (.active c rem fuel theta) =
      .active (step c) (rem-stepCost c) (fuel-1) theta := by
  simp [tick,hn,hf,hc,hs]

theorem tick_reject (c : Cfg) (rem fuel theta : Nat) (hn : ¬ IsFinal c)
    (hf : fuel ≠ 0) (h : ¬ (stepCost c ≤ rem ∧ (step c).toData.size ≤ theta)) :
    tick (.active c rem fuel theta) = .done .nil := by simp [tick,hn,hf,h]

theorem done_absorbing (r : Data) (n : Nat) :
    (tick^[n]) (.done r) = .done r :=
  Function.iterate_fixed (tick_done r) n

/-- Exact local execution matches the upstream cumulative-cost clock,
including finality before the fuel and cost checks. -/
theorem tick_clockRun (c : Cfg) (k theta b n : Nat)
    (hcost : costSum c n ≤ k) :
    (tick^[b+1]) (.active (step^[n] c) (k-costSum c n) b theta) =
      .done (clockRun c k theta b n) := by
  induction b generalizing n with
  | zero =>
    by_cases hf : IsFinal (step^[n] c)
    · simp [tick,clockRun,hf]
    · simp [tick,clockRun,hf]
  | succ b ih =>
    rw [Function.iterate_succ_apply]
    by_cases hf : IsFinal (step^[n] c)
    · rw [tick_final _ _ _ _ hf,done_absorbing]
      simp [clockRun,hf]
    · have hstep : step^[n+1] c = step (step^[n] c) := Function.iterate_succ_apply' _ _ _
      have hsum := costSum_succ c n
      by_cases hg : costSum c (n+1) ≤ k ∧ (step^[n+1] c).toData.size ≤ theta
      · have hc : stepCost (step^[n] c) ≤ k-costSum c n := by omega
        have hs : (step (step^[n] c)).toData.size ≤ theta := hstep ▸ hg.2
        rw [tick_continue _ _ _ _ hf (by omega) hc hs]
        have hrem : k-costSum c n-stepCost (step^[n] c) = k-costSum c (n+1) := by omega
        rw [← hstep,hrem,show b+1-1=b by omega,ih (n+1) hg.1]
        simp only [clockRun,ite_eq_right hf,ite_eq_left hg]
      · have hreject : ¬ (stepCost (step^[n] c) ≤ k-costSum c n ∧
            (step (step^[n] c)).toData.size ≤ theta) := by
          intro ⟨hc,hs⟩
          apply hg
          exact ⟨by omega,by rwa [hstep]⟩
        rw [tick_reject _ _ _ _ hf (by omega) hreject,done_absorbing]
        simp only [clockRun,ite_eq_right hf,ite_eq_right hg]

def initial (p : Prog) (v : Data) (k : Nat) : State :=
  .active ⟨.ev p,[v],[]⟩ k (3*k+1) (thetaFun (k+esize p+v.size))

theorem guard_covers_runs (p : Prog) (v r : Data) (k t : Nat)
    (ht : t ≤ k) (hr : p.Runs v r t) :
    ∀ n, (step^[n] (⟨.ev p,[v],[]⟩ : Cfg)).toData.size ≤ thetaFun (k+esize p+v.size) := by
  let X := k+esize p+v.size
  have hb : CfgBound X X X X ⟨.ev p,[v],[]⟩ :=
    ⟨fun _ hv => by simp at hv,
     fun q hq => by simp only [Ctrl.ev.injEq] at hq; subst hq; dsimp [X]; omega,
     by simp; dsimp [X]; have := Data.size_pos v; omega,
     fun w hw => by simp at hw; subst w; dsimp [X]; omega,
     by simp,fun f hf => by simp at hf⟩
  obtain ⟨N,e,hs,hbound⟩ := eval_steps_bound_forever hr X X X X hb (by dsimp [X]; omega)
  intro n
  exact (size_toData_le ((hbound n).mono le_rfl (by dsimp [X]; omega) le_rfl
    (by dsimp [X]; omega))).trans (sigmaFun_le_thetaFun X)

theorem initial_clock_exact (p : Prog) (v : Data) (k : Nat) :
    (tick^[3*k+2]) (initial p v k) = .done (clockedResult p v k) := by
  have h := tick_clockRun ⟨.ev p,[v],[]⟩ k (thetaFun (k+esize p+v.size))
    (3*k+1) 0 (by simp [costSum])
  simp only [Function.iterate_zero_apply,costSum,Nat.sub_zero] at h
  rw [clockRun_eq p v k _ (fun r t ht hr => guard_covers_runs p v r k t ht hr)] at h
  exact h

/-- Use the OUTER clock of WP45, so arbitrary raw inner program
descriptions, including malformed trees, are covered exactly. -/
noncomputable def outerK (d : Data) : Nat :=
  selfClockedUniversal.bound.eval d.size

noncomputable def rawInitial (d : Data) : State :=
  initial selfClockedUniversal.univT d (outerK d)

theorem outer_exact (d : Data) :
    (tick^[3*outerK d+2]) (rawInitial d) =
      .done (WP45.safeClock selfClockedUniversal d) := by
  rw [WP45.safeClock_spec]
  exact initial_clock_exact _ _ _

noncomputable def decodeOutput (d : Data) : BitStr :=
  readBits (MIPRE.Cost.PolyTimeFun.treeTail (MIPRE.Cost.PolyTimeFun.treeTail d))

theorem raw_decode (B : Nat) (d : Data) :
    decodeOutput (WP45.safeClock selfClockedUniversal (WP45.innerInputP (d,unary B,B))) =
      WP45.rawAttempt selfClockedUniversal (d,unary B,B) := rfl

theorem raw_attempt_terminal (B : Nat) (d : Data) :
    ∃ r : Data,
      (tick^[3*outerK (WP45.innerInputP (d,unary B,B))+2])
        (rawInitial (WP45.innerInputP (d,unary B,B))) = .done r ∧
      decodeOutput r = WP45.rawAttempt selfClockedUniversal (d,unary B,B) := by
  exact ⟨_,outer_exact _,raw_decode B d⟩

theorem escape_iff_raw (B : Nat) (w : BitStr) :
    WP56.Escape B w ↔ ∀ d ∈ WP45.codeListP (unary B),
      WP45.rawAttempt selfClockedUniversal (d,unary B,B) ≠ w := by
  unfold WP56.Escape
  change w ∉ (WP45.codeListP (unary B)).map
    (fun d => WP45.rawAttempt selfClockedUniversal (d,unary B,B)) ↔ _
  simp only [List.mem_map]
  constructor
  · intro h d hd he
    exact h ⟨d,hd,he⟩
  · rintro h ⟨d,hd,he⟩
    exact h d hd he

noncomputable def startSet (B : Nat) : Set State :=
  {s | ∃ d ∈ WP45.codeListP (unary B),
    s = rawInitial (WP45.innerInputP (d,unary B,B))}

noncomputable def forbidden (w : BitStr) : State → ZMod 2
  | .active _ _ _ _ => 0
  | .done r => if decodeOutput r = w then 1 else 0

/-- The terminal detector must include every raw output, not just
successful runs of well-typed inner source programs. -/
theorem invariant_certifies_escape {ι : Type} [Fintype ι]
    (B : Nat) (w : BitStr) (g : ι → State → ZMod 2)
    (A : ι → ι → State → ZMod 2) (h : ι → State → ZMod 2)
    (start : ∀ s ∈ startSet B, ∀ i, g i s = 0)
    (preserve : ∀ s i, g i (tick s) = ∑ j, A i j s * g j s)
    (detect : ∀ s, forbidden w s = ∑ j, h j s * g j s) :
    WP56.Escape B w := by
  apply (escape_iff_raw B w).2
  intro d hd he
  have hs : rawInitial (WP45.innerInputP (d,unary B,B)) ∈ startSet B := ⟨d,hd,rfl⟩
  obtain ⟨r,hr,hdec⟩ := raw_attempt_terminal B d
  have hz := WP56.algebraic_exclusion tick g A (forbidden w) h (startSet B)
    start preserve detect _ hs (3*outerK (WP45.innerInputP (d,unary B,B))+2)
  rw [hr] at hz
  simp [forbidden,hdec,he] at hz

/-- The expensive operations in one live step are the already
verified native step and cost programs; no enumeration of executions
is needed to evaluate this pair of functions. -/
theorem native_step_bounds (c : Cfg) (theta : Nat)
    (h : c.toData.size ≤ theta) :
    (∃ t ≤ stepBound theta, stepProg.Runs c.toData (step c).toData t) ∧
      (∃ t ≤ stepCostBound theta, stepCostProg.Runs c.toData (.ofNat (stepCost c)) t) := by
  obtain ⟨t,ht,hr⟩ := stepProg_runs c
  obtain ⟨s,hs,hsr⟩ := stepCostProg_runs c
  exact ⟨⟨t,ht.trans (stepBound_mono h),hr⟩,
    ⟨s,hs.trans (stepCostBound_mono h),hsr⟩⟩

def activeBound (theta k b : Nat) : State → Prop
  | .done _ => True
  | .active c rem fuel guard =>
    c.toData.size ≤ theta ∧ rem ≤ k ∧ fuel ≤ b ∧ guard = theta

theorem tick_activeBound (theta k b : Nat) (s : State)
    (hs : activeBound theta k b s) : activeBound theta k b (tick s) := by
  cases s with
  | done r => trivial
  | active c rem fuel guard =>
    obtain ⟨hc,hr,hf,rfl⟩ := hs
    simp only [tick]
    split_ifs with h1 h2 h3
    · trivial
    · trivial
    · exact ⟨h3.2,(Nat.sub_le _ _).trans hr,(Nat.sub_le _ _).trans hf,rfl⟩
    · trivial

theorem activeBound_iterates (theta k b : Nat) (s : State)
    (hs : activeBound theta k b s) (n : Nat) :
    activeBound theta k b ((tick^[n]) s) := by
  induction n with
  | zero => exact hs
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    exact tick_activeBound theta k b _ ih

def bit (b : Bool) : ZMod 2 := if b then 1 else 0

/-- Field-valued one-bit mux for any fixed-width encoding of the four
candidate next states. The five input flags are Boolean. -/
def branchPolynomial (live final fuel affordable fits : Bool)
    (hold finish advance fail : ZMod 2) : ZMod 2 :=
  (1-bit live)*hold +
    bit live*bit final*finish +
    bit live*(1-bit final)*bit fuel*bit affordable*bit fits*advance +
    bit live*(1-bit final)*(1-bit fuel*bit affordable*bit fits)*fail

theorem branchPolynomial_correct (live final fuel affordable fits : Bool)
    (hold finish advance fail : ZMod 2) :
    branchPolynomial live final fuel affordable fits hold finish advance fail =
      (if !live then hold else if final then finish
        else if fuel && affordable && fits then advance else fail) := by
  cases live <;> cases final <;> cases fuel <;> cases affordable <;> cases fits <;>
    simp [branchPolynomial,bit]

/-- A bit projection of an exact native clock tick is a constant-size
algebraic branch expression in the guarded machine primitives.
This does not assume those primitive graphs have small circuits in
the binary clock length. -/
theorem tick_projection (project : State → Bool) (c : Cfg)
    (rem fuel theta : Nat) :
    bit (project (tick (.active c rem fuel theta))) =
      branchPolynomial true (decide (IsFinal c)) (decide (fuel ≠ 0))
        (decide (stepCost c ≤ rem)) (decide ((step c).toData.size ≤ theta))
        0 (bit (project (.done (.cons (.cons .nil .nil) c.val))))
        (bit (project (.active (step c) (rem-stepCost c) (fuel-1) theta)))
        (bit (project (.done .nil))) := by
  rw [branchPolynomial_correct]
  by_cases hf : IsFinal c
  · simp [tick,hf]
  · by_cases hz : fuel = 0
    · simp [tick,hf,hz]
    · by_cases hc : stepCost c ≤ rem
      · by_cases hs : (step c).toData.size ≤ theta
        · simp [tick,hf,hz,hc,hs]
        · simp [tick,hf,hz,hc,hs]
      · simp [tick,hf,hz,hc]

/-- A single binary index specifies an initial raw description.
There is no need to materialize the list of 2B attempts. -/
theorem raw_index_iff (B : Nat) (d : Data) :
    d ∈ WP45.codeListP (unary B) ↔
      ∃ j : Nat, 0 < j ∧ j ≤ 2*B ∧ d = Data.parse j.bits := by
  change d ∈ (WP45.countdownP (unary B)).map WP45.decodeUnaryP ↔ _
  constructor
  · intro h
    obtain ⟨v,hv,he⟩ := List.mem_map.mp h
    change v ∈ recordIterates List.tail (unary B++unary B) (unary B++unary B) at hv
    obtain ⟨i,hi⟩ := List.mem_ofFn.mp hv
    have hlen := WP45.tail_iter_length i.val (unary B++unary B)
    have hib := i.isLt
    simp only [List.length_append,length_unary] at hib hlen
    have hj : 0 < v.length ∧ v.length ≤ 2*B := by
      rw [← hi,hlen]
      omega
    exact ⟨v.length,hj.1,hj.2,he.symm.trans (WP45.decodeUnaryP_correct v)⟩
  · rintro ⟨j,hj,hb,rfl⟩
    obtain ⟨v,hv,he⟩ := WP45.countdown_length_mem (unary B) j hj (by simpa using hb)
    exact List.mem_map.mpr ⟨v,hv,by rw [WP45.decodeUnaryP_correct,he]⟩

theorem raw_description_size (B : Nat) (d : Data)
    (hd : d ∈ WP45.codeListP (unary B)) :
    d.size ≤ max 1 (Nat.size (2*B)) := by
  obtain ⟨j,_,hj,rfl⟩ := (raw_index_iff B d).1 hd
  have h := Data.size_parse_le j.bits
  rw [Nat.size_eq_bits_len] at h
  exact h.trans (max_le_max_left _ (Nat.size_le_size hj))

theorem raw_input_size (B : Nat) (d : Data) :
    (WP45.innerInputP (d,unary B,B)).size = 2*B+d.size+esize B+3 := by
  rw [WP45.innerInputP_correct,length_unary]
  simp only [Data.size_cons,Data.size_ofNat,esize]
  omega

theorem initial_activeBound (p : Prog) (v : Data) (k : Nat) :
    activeBound (thetaFun (k+esize p+v.size)) k (3*k+1) (initial p v k) := by
  refine ⟨?_,le_rfl,le_rfl,rfl⟩
  have h := guardFun_le_thetaFun (k+esize p+v.size)
  unfold guardFun at h
  simp only [Cfg.toData,Ctrl.toData,evD,Data.list_cons,Data.list_nil,List.map_nil,
    Data.size_cons,Data.size_nil,Prog.esize_eq_size_toData] at h ⊢
  have hp := Data.size_pos p.toData
  have hv := Data.size_pos v
  omega

theorem raw_active_width (d : Data) (n : Nat) :
    activeBound (thetaFun (outerK d+esize selfClockedUniversal.univT+d.size))
      (outerK d) (3*outerK d+1) ((tick^[n]) (rawInitial d)) :=
  activeBound_iterates _ _ _ _ (initial_activeBound _ _ _) n

/-- The terminal detector is exact at ALL times, not only the
scheduled final tick, since completed states are absorbing. -/
theorem escape_implies_safe (B : Nat) (w : BitStr) (he : WP56.Escape B w) :
    ∀ s ∈ startSet B, ∀ n : Nat, forbidden w ((tick^[n]) s) = 0 := by
  rintro s ⟨d,hd,rfl⟩ n
  let v := WP45.innerInputP (d,unary B,B)
  let N := 3*outerK v+2
  obtain ⟨r,hr,hdec⟩ := raw_attempt_terminal B d
  have hne := (escape_iff_raw B w).1 he d hd
  have hfin : forbidden w (.done r) = 0 := by simp [forbidden,hdec,hne]
  change (tick^[N]) (rawInitial v) = .done r at hr
  change forbidden w ((tick^[n]) (rawInitial v)) = 0
  by_cases hn : N ≤ n
  · have ht : n = (n-N)+N := by omega
    rw [ht,Function.iterate_add_apply,hr,done_absorbing]
    exact hfin
  · cases hc : (tick^[n]) (rawInitial v) with
    | active c rem fuel theta => simp [forbidden]
    | done r' =>
      have hN : N = (N-n)+n := by omega
      have heq : State.done r = State.done r' := by
        rw [← hr,hN,Function.iterate_add_apply,hc,done_absorbing]
      rw [← heq]
      exact hfin

theorem escape_semantic_certificate (B : Nat) (w : BitStr) :
    WP56.Escape B w ↔ ∃ g : State → ZMod 2,
      (∀ s ∈ startSet B, g s = 0) ∧
      (∀ s, g (tick s) = g (tick s)*g s) ∧
      (∀ s, forbidden w s = forbidden w s*g s) := by
  constructor
  · intro h
    exact WP56.semantic_algebraic_complete tick (forbidden w) (startSet B)
      (escape_implies_safe B w h)
  · rintro ⟨g,hs,hp,hd⟩
    apply (escape_iff_raw B w).2
    intro d hm he
    have hi : rawInitial (WP45.innerInputP (d,unary B,B)) ∈ startSet B := ⟨d,hm,rfl⟩
    obtain ⟨r,hr,hdec⟩ := raw_attempt_terminal B d
    have hz : ∀ n : Nat, g ((tick^[n]) (rawInitial (WP45.innerInputP (d,unary B,B)))) = 0 := by
      intro n
      induction n with
      | zero => exact hs _ hi
      | succ n ih => rw [Function.iterate_succ_apply',hp,ih,mul_zero]
    have h := hz (3*outerK (WP45.innerInputP (d,unary B,B))+2)
    rw [hr] at h
    have hh := hd (.done r)
    rw [h,mul_zero] at hh
    simp [forbidden,hdec,he] at hh

end PNPAbove.WP57
