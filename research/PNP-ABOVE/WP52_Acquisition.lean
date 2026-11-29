import PNPAbove.WP51Demand

namespace PNPAbove.WP52
open MIPRE MIPRE.Cost MIPRE.Cost.PolyTimeFun Polynomial

/-- Length-aware sentinel packing into a fixed number of bits.
It is not an execution primitive: it is used only for counting. -/
def pack (L : Nat) (s : BitStr) : BitStr :=
  List.replicate (L-s.length) false ++ true :: s

def unpack (s : BitStr) : BitStr :=
  (s.dropWhile (fun b => !b)).tail

theorem pack_length (L : Nat) (s : BitStr) (h : s.length ≤ L) :
    (pack L s).length = L+1 := by
  simp [pack]
  omega

theorem unpack_pack (L : Nat) (s : BitStr) : unpack (pack L s) = s := by
  unfold unpack pack
  rw [List.dropWhile_append_of_pos (by simp)]
  simp

theorem pack_nonzero (L : Nat) (s : BitStr) :
    true ∈ pack L s := by simp [pack]

/-- Even variable-length acquired states of at most L bits have
strictly fewer than 2^(L+1) possible encodings. -/
theorem bounded_states_count {ι : Type} [Fintype ι]
    (S : ι → BitStr) (hS : Function.Injective S)
    (L : Nat) (h : ∀ a, (S a).length ≤ L) :
    Fintype.card ι ≤ 2^(L+1)-1 := by
  classical
  let f : ι → (Fin (L+1) → Bool) :=
    fun a i => (pack L (S a)).get ⟨i.val, by rw [pack_length L (S a) (h a)]; exact i.isLt⟩
  have hf : ∀ a, List.ofFn (f a) = pack L (S a) := by
    intro a
    apply List.ext_getElem
    · simp [pack_length L (S a) (h a)]
    · intro i hi hj
      rw [List.getElem_ofFn]
      rfl
  have hi : Function.Injective f := by
    intro a b hab
    apply hS
    have he : pack L (S a) = pack L (S b) := by rw [← hf a, ← hf b, hab]
    exact (unpack_pack L (S a)).symm.trans ((congrArg unpack he).trans (unpack_pack L (S b)))
  have hn : ∀ a, f a ≠ (fun _ => false) := by
    intro a ha
    have ht := pack_nonzero L (S a)
    rw [← hf a,ha] at ht
    simpa using ht
  let E : Finset (Fin (L+1) → Bool) := Finset.univ.erase (fun _ => false)
  have hs : Finset.univ.image f ⊆ E := by
    intro z hz
    obtain ⟨a,_,ha⟩ := Finset.mem_image.mp hz
    subst z
    simp [E,hn a]
  have hc := Finset.card_le_card hs
  rw [Finset.card_image_of_injective _ hi,Finset.card_univ] at hc
  simpa [E,Finset.card_erase_of_mem (Finset.mem_univ _),Fintype.card_fun] using hc

theorem binary_family_bound (r L : Nat) (S : (Fin r → Bool) → BitStr)
    (hS : Function.Injective S) (h : ∀ a, (S a).length ≤ L) :
    r ≤ L := by
  have hc := bounded_states_count S hS L h
  simp [Fintype.card_fun] at hc
  by_contra hn
  have hp : 2^(L+1) ≤ 2^r := Nat.pow_le_pow_right (by decide) (by omega)
  have hpos : 0 < 2^(L+1) := by positivity
  omega

/-- The acquired object may be nonlinear; the online decoder may be
arbitrarily expensive. Only exact marked responses and no source
lookback are assumed. -/
theorem response_state_injective {ι Q : Type}
    (observe : ι → Q → Bool) (S : ι → BitStr)
    (D : BitStr → Q → Bool)
    (separates : ∀ a b, (∀ q, observe a q = observe b q) → a = b)
    (correct : ∀ a q, D (S a) q = observe a q) :
    Function.Injective S := by
  intro a b h
  apply separates a b
  intro q
  rw [← correct a q,← correct b q,h]

theorem acquisition_bits {Q : Type} (r L : Nat)
    (observe : (Fin r → Bool) → Q → Bool)
    (S : (Fin r → Bool) → BitStr) (D : BitStr → Q → Bool)
    (separates : ∀ a b, (∀ q, observe a q = observe b q) → a = b)
    (correct : ∀ a q, D (S a) q = observe a q)
    (h : ∀ a, (S a).length ≤ L) :
    r ≤ L :=
  binary_family_bound r L S (response_state_injective observe S D separates correct) h

/-- A transcript of at most d additional bits can compensate for at
most d independent acquired coordinates. This applies to a fixed
whole online interaction whose responses are recovered from its
retained state and padded transcript, not to an individual query. -/
theorem acquisition_with_transcript {Q : Type} (r L d : Nat)
    (observe : (Fin r → Bool) → Q → Bool)
    (S : (Fin r → Bool) → BitStr) (T : (Fin r → Bool) → (Fin d → Bool))
    (D : BitStr → (Fin d → Bool) → Q → Bool)
    (separates : ∀ a b, (∀ q, observe a q = observe b q) → a = b)
    (correct : ∀ a q, D (S a) (T a) q = observe a q)
    (h : ∀ a, (S a).length ≤ L) :
    r ≤ L+d := by
  let combined := fun a => List.ofFn (T a) ++ S a
  apply binary_family_bound r (L+d) combined
  · intro a b hab
    have ht : List.ofFn (T a) = List.ofFn (T b) := by
      have he := congrArg (List.take d) hab
      simpa [combined,List.take_append] using he
    have hs : S a = S b := by
      change List.ofFn (T a) ++ S a = List.ofFn (T b) ++ S b at hab
      rw [ht] at hab
      exact List.append_cancel_left hab
    have hT := List.ofFn_injective ht
    apply separates a b
    intro q
    rw [← correct a q,← correct b q,hs,hT]
  · intro a
    simp only [combined,List.length_append,List.length_ofFn]
    have := h a
    omega

/-- Charge actual native production, not the subsequent number of uses.
The source encoding is arbitrary, provided the response contract holds. -/
theorem native_acquisition_time {Q : Type} (r B : Nat)
    (present : (Fin r → Bool) → BitStr)
    (A : PolyTimeFun BitStr BitStr)
    (observe : (Fin r → Bool) → Q → Bool)
    (D : BitStr → Q → Bool)
    (separates : ∀ a b, (∀ q, observe a q = observe b q) → a = b)
    (correct : ∀ a q, D (A (present a)) q = observe a q)
    (h : ∀ a, ∃ t ≤ B, A.code.Runs (encode (present a)) (encode (A (present a))) t) :
    r ≤ B := by
  apply acquisition_bits r B observe (fun a => A (present a)) D separates correct
  intro a
  obtain ⟨t,ht,hr⟩ := h a
  exact (length_le_esize_bitStr _).trans (hr.size_le.trans ht)

/-- Independently variable response bits cannot be exponentially many
relative to the maximum length of a deterministic source presentation. -/
theorem source_information_ceiling {Q : Type} (r n : Nat)
    (present : (Fin r → Bool) → BitStr)
    (observe : (Fin r → Bool) → Q → Bool)
    (D : BitStr → Q → Bool)
    (separates : ∀ a b, (∀ q, observe a q = observe b q) → a = b)
    (correct : ∀ a q, D (present a) q = observe a q)
    (h : ∀ a, (present a).length ≤ n) :
    r ≤ n :=
  acquisition_bits r n observe present D separates correct h

end PNPAbove.WP52
