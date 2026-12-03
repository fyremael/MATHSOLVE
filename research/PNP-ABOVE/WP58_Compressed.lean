import PNPAbove.WP57Clock
namespace PNPAbove.WP58
open MIPRE MIPRE.Cost MIPRE.Cost.Machine

/-- A positive run of n+1 copies of a head with residual tail. -/
inductive Packed
  | nil
  | run (n : Nat) (a b : Packed)
  deriving DecidableEq

def repeatCons (a b : Data) : Nat → Data
  | 0 => b
  | n+1 => .cons a (repeatCons a b n)

def decode : Packed → Data
  | .nil => .nil
  | .run n a b => repeatCons (decode a) (decode b) (n+1)

def Packed.cons (a b : Packed) : Packed := .run 0 a b

def pack : Data → Packed
  | .nil => .nil
  | .cons a b => .cons (pack a) (pack b)

@[simp] theorem decode_cons (a b : Packed) :
    decode (.cons a b) = .cons (decode a) (decode b) := rfl

@[simp] theorem decode_nil : decode .nil = .nil := rfl

@[simp] theorem decode_pack (a : Data) : decode (pack a) = a := by
  induction a with
  | nil => rfl
  | cons a b ha hb => simp [pack,ha,hb]

def Packed.ofNat : Nat → Packed
  | 0 => .nil
  | n+1 => .run n .nil .nil

@[simp] theorem repeat_unary (n : Nat) :
    repeatCons .nil .nil n = Data.ofNat n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [repeatCons,Data.ofNat,ih]

@[simp] theorem decode_ofNat (n : Nat) :
    decode (Packed.ofNat n) = Data.ofNat n := by
  cases n <;> simp [Packed.ofNat,decode,Data.ofNat]

def Packed.size : Packed → Nat
  | .nil => 1
  | .run n a b => (n+1)*(a.size+1)+b.size

theorem repeat_size (a b : Data) (n : Nat) :
    (repeatCons a b n).size = n*(a.size+1)+b.size := by
  induction n with
  | zero => simp [repeatCons]
  | succ n ih => simp [repeatCons,ih,Nat.add_mul]; omega

@[simp] theorem size_exact (a : Packed) : a.size = (decode a).size := by
  induction a with
  | nil => rfl
  | run n a b ha hb => simp [Packed.size,decode,repeat_size,ha,hb]

def Packed.left : Packed → Packed
  | .nil => .nil
  | .run _ a _ => a

def Packed.right : Packed → Packed
  | .nil => .nil
  | .run 0 _ b => b
  | .run (n+1) a b => .run n a b

@[simp] theorem decode_left (a : Packed) :
    decode a.left = (decode a).left := by cases a <;> rfl

@[simp] theorem decode_right (a : Packed) :
    decode a.right = (decode a).right := by
  cases a with
  | nil => rfl
  | run n a b => cases n <;> rfl

@[simp] theorem nil_iff (a : Packed) : a = .nil ↔ decode a = .nil := by
  cases a <;> simp [decode,repeatCons]

def Packed.unaryToNat : Packed → Nat
  | .nil => 0
  | .run n _ b => n+1+b.unaryToNat

theorem repeat_spine (a b : Data) (n : Nat) :
    (repeatCons a b n).unaryToNat = n+b.unaryToNat := by
  induction n with
  | zero => simp [repeatCons]
  | succ n ih => simp [repeatCons,ih]; omega

@[simp] theorem spine_exact (a : Packed) :
    a.unaryToNat = (decode a).unaryToNat := by
  induction a with
  | nil => rfl
  | run n a b ha hb => simp [Packed.unaryToNat,decode,repeat_spine,hb]

/-- Indexing skips a whole run with one comparison and subtraction. -/
def Packed.getList : Packed → Nat → Packed
  | .nil, _ => .nil
  | .run n a b, i => if i ≤ n then a else b.getList (i-(n+1))

theorem repeat_get (a b : Data) (n i : Nat) :
    (repeatCons a b n).getList i =
      if i < n then a else b.getList (i-n) := by
  induction n generalizing i with
  | zero => simp [repeatCons]
  | succ n ih =>
    cases i with
    | zero => simp [repeatCons,Data.getList]
    | succ i =>
      have h : (repeatCons a b (n+1)).getList (i+1) =
          (repeatCons a b n).getList i := by
        simp [Data.getList,Function.iterate_succ_apply,repeatCons]
      rw [h,ih]
      simp only [Nat.succ_lt_succ_iff,Nat.succ_sub_succ_eq_sub]

@[simp] theorem get_exact (a : Packed) (i : Nat) :
    decode (a.getList i) = (decode a).getList i := by
  induction a generalizing i with
  | nil =>
    have h : (Data.right^[i]) Data.nil = Data.nil := Function.iterate_fixed rfl i
    simp [Packed.getList,Data.getList,h]
  | run n a b ha hb =>
    simp only [Packed.getList,decode,repeat_get]
    by_cases h : i ≤ n
    · simp [h,show i < n+1 by omega]
    · simp [h,show ¬ i < n+1 by omega,hb]

def evD (p : Packed) : Packed := .cons .nil p
def retD (v : Packed) : Packed := .cons (.cons .nil .nil) v

@[simp] theorem ev_exact (p : Packed) : decode (evD p) = Machine.evD (decode p) := rfl
@[simp] theorem ret_exact (v : Packed) : decode (retD v) = Machine.retD (decode v) := rfl
def stepEv (p env kont : Packed) : Packed :=
  if Packed.unaryToNat p.left = 0 then
    .cons (retD (Packed.getList env (Packed.unaryToNat p.right))) (.cons env kont)
  else if Packed.unaryToNat p.left = 1 then .cons (retD .nil) (.cons env kont)
  else if Packed.unaryToNat p.left = 2 then
    .cons (evD p.right.left) (.cons env (.cons (.cons (.ofNat 0) (.cons p.right.right env)) kont))
  else if Packed.unaryToNat p.left = 3 then
    if Packed.getList env (Packed.unaryToNat p.right.left) = .nil then
      .cons (evD p.right.right.left) (.cons env kont)
    else
      .cons (evD p.right.right.right)
        (.cons (.cons (Packed.getList env (Packed.unaryToNat p.right.left)).left
          (.cons (Packed.getList env (Packed.unaryToNat p.right.left)).right env)) kont)
  else if Packed.unaryToNat p.left = 4 then
    .cons (evD p.right.left) (.cons env (.cons (.cons (.ofNat 2) (.cons p.right.right env)) kont))
  else if Packed.unaryToNat p.left = 5 then
    .cons (evD p.right) (.cons env (.cons (.cons (.ofNat 3) (.cons p.right env)) kont))
  else .cons (retD p.right) (.cons env kont)

/-- The step on "return `v`" with environment `env` and stack `kont`. -/
def stepRet (v env kont : Packed) : Packed :=
  if kont = .nil then .cons (retD v) (.cons env kont)
  else if Packed.unaryToNat kont.left.left = 0 then
    .cons (evD kont.left.right.left)
      (.cons kont.left.right.right (.cons (.cons (.ofNat 1) v) kont.right))
  else if Packed.unaryToNat kont.left.left = 1 then
    .cons (retD (.cons kont.left.right v)) (.cons env kont.right)
  else if Packed.unaryToNat kont.left.left = 2 then
    .cons (evD kont.left.right.left) (.cons (.cons v kont.left.right.right) kont.right)
  else if v = .nil then .cons (retD .nil) (.cons kont.left.right.right kont.right)
  else if v.left = .nil then .cons (retD v.right) (.cons kont.left.right.right kont.right)
  else
    .cons (evD kont.left.right.left)
      (.cons (.cons v.right kont.left.right.right.right)
        (.cons (.cons (.ofNat 3)
          (.cons kont.left.right.left (.cons v.right kont.left.right.right.right)))
          kont.right))

/-- The step function on data. -/
def stepData (d : Packed) : Packed :=
  if d.left.left = .nil then stepEv d.left.right d.right.left d.right.right
  else stepRet d.left.right d.right.left d.right.right

theorem stepEv_exact (p e k : Packed) :
    decode (stepEv p e k) = Machine.stepEv (decode p) (decode e) (decode k) := by
  unfold stepEv Machine.stepEv
  simp only [← decode_left,← decode_right,← spine_exact,← get_exact,← nil_iff]
  split_ifs <;> simp only [decode_cons,decode_nil,decode_left,decode_right,decode_ofNat,ev_exact,ret_exact,get_exact]

theorem stepRet_exact (v e k : Packed) :
    decode (stepRet v e k) = Machine.stepRet (decode v) (decode e) (decode k) := by
  unfold stepRet Machine.stepRet
  simp only [← decode_left,← decode_right,← spine_exact,← get_exact,← nil_iff]
  split_ifs <;> simp only [decode_cons,decode_nil,decode_left,decode_right,decode_ofNat,ev_exact,ret_exact,get_exact]

theorem step_exact (d : Packed) :
    decode (stepData d) = Machine.stepData (decode d) := by
  unfold stepData Machine.stepData
  simp only [← decode_left,← decode_right,← nil_iff]
  split_ifs <;> simp only [stepEv_exact,stepRet_exact,decode_left,decode_right]

theorem step_cfg_exact (d : Packed) (c : Cfg) (h : decode d = c.toData) :
    decode (stepData d) = (step c).toData := by
  rw [step_exact,h,Machine.stepData_toData]

theorem iterate_exact (d : Packed) (n : Nat) :
    decode ((stepData^[n]) d) = (Machine.stepData^[n]) (decode d) := by
  induction n generalizing d with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply,ih,step_exact,Function.iterate_succ_apply]

/-- Logical size, rather than physical record count, determines
the charge even for compressed repeated data. -/
def charge (d : Packed) : Nat :=
  let p := d.left.right
  let e := d.right.left
  let k := d.right.right
  if d.left.left = .nil then
    if p.left.unaryToNat = 0 then (e.getList p.right.unaryToNat).size+1
    else if p.left.unaryToNat = 5 then 0
    else if p.left.unaryToNat = 6 then p.right.size
    else 1
  else if k = .nil then 0
  else if k.left.left.unaryToNat = 3 then 1 else 0

theorem charge_exact (d : Packed) (c : Cfg) (h : decode d = c.toData) :
    charge d = stepCost c := by
  simp only [charge,nil_iff,spine_exact,get_exact,size_exact,decode_left,decode_right,h]
  obtain ⟨ctrl,env,kont⟩ := c
  cases ctrl with
  | ev p =>
    cases p <;> simp [Cfg.toData,Ctrl.toData,Machine.evD,Prog.toData,stepCost,Data.getList_list]
  | ret v =>
    cases kont with
    | nil => simp [Cfg.toData,Ctrl.toData,Machine.retD,stepCost]
    | cons f k => cases f <;> simp [Cfg.toData,Ctrl.toData,Machine.retD,Frame.toData,stepCost]

def compactInput (B : Nat) (d : Data) : Packed :=
  .cons (Packed.ofNat B) (.cons (pack d) (pack (encode B)))

theorem compact_input_exact (B : Nat) (d : Data) :
    decode (compactInput B d) = WP45.innerInputP (d,unary B,B) := by
  simp [compactInput,WP45.innerInputP_correct]

theorem compact_input_size (B : Nat) (d : Data) :
    (compactInput B d).size = 2*B+d.size+esize B+3 := by
  rw [size_exact,compact_input_exact,WP57.raw_input_size]


/-- Number of syntax records plus bits of binary run counters.
A self-delimiting encoding would add at most polynomial overhead. -/
def units : Packed → Nat
  | .nil => 1
  | .run n a b => 1+Nat.size n+units a+units b

theorem units_pack (a : Data) : units (pack a) = a.size := by
  induction a with
  | nil => rfl
  | cons a b ha hb =>
    simp [pack,Packed.cons,units,ha,hb]
    omega

theorem units_unary (B : Nat) : units (Packed.ofNat B) ≤ Nat.size B+3 := by
  cases B with
  | zero => simp [Packed.ofNat,units]
  | succ n =>
    change 1+Nat.size n+1+1 ≤ Nat.size (n+1)+3
    have h : Nat.size n ≤ Nat.size (n+1) := Nat.size_le_size (Nat.le_succ n)
    omega

theorem compact_input_units (B : Nat) (d : Data) :
    units (compactInput B d) ≤ Nat.size B+d.size+esize B+5 := by
  have h := units_unary B
  simp only [compactInput,Packed.cons,units,units_pack,Nat.size_zero,esize]
  omega

inductive Clock
  | active (cfg : Packed) (rem fuel theta : Nat)
  | done (result : Packed)

def isFinal (d : Packed) : Prop := d.left.left ≠ .nil ∧ d.right.right = .nil

instance : DecidablePred isFinal := fun d => by unfold isFinal; infer_instance

theorem final_exact (d : Packed) (c : Cfg) (h : decode d = c.toData) :
    isFinal d ↔ IsFinal c := by
  simp only [isFinal,ne_eq,nil_iff,decode_left,decode_right,h]
  exact Machine.isFinalD_toData c

def tick (s : Clock) : Clock :=
  match s with
  | .done r => .done r
  | .active d rem fuel theta =>
    if isFinal d then .done (.cons (.cons .nil .nil) d.left.right)
    else if fuel = 0 then .done .nil
    else if charge d ≤ rem ∧ (stepData d).size ≤ theta then
      .active (stepData d) (rem-charge d) (fuel-1) theta
    else .done .nil

def Related : Clock → WP57.State → Prop
  | .done d, .done r => decode d = r
  | .active d rem fuel theta, .active c r f th =>
    decode d = c.toData ∧ rem = r ∧ fuel = f ∧ theta = th
  | _, _ => False

theorem tick_related (s : Clock) (t : WP57.State) (h : Related s t) :
    Related (tick s) (WP57.tick t) := by
  classical
  cases s with
  | done d =>
    cases t with
    | done r => exact h
    | active c r f th => contradiction
  | active d rem fuel theta =>
    cases t with
    | done r => contradiction
    | active c r f th =>
      obtain ⟨he,rfl,rfl,rfl⟩ := h
      have hf := final_exact d c he
      have hc := charge_exact d c he
      have hs := step_cfg_exact d c he
      by_cases fin : IsFinal c
      · have fin' := hf.mpr fin
        obtain ⟨v,e,rfl⟩ := fin
        simp [tick,WP57.tick,fin',IsFinal,Related,decode_left,decode_right,he,
          Cfg.toData,Ctrl.toData,Machine.retD,Cfg.val]
      · have fin' : ¬ isFinal d := fun x => fin (hf.mp x)
        by_cases hz : fuel = 0
        · simp [tick,WP57.tick,fin,fin',hz,Related]
        · by_cases hg : stepCost c ≤ rem ∧ (step c).toData.size ≤ theta
          · simp [tick,WP57.tick,fin,fin',hz,hg,Related,hs,hc]
          · simp [tick,WP57.tick,fin,fin',hz,hg,Related,hc,hs]

theorem iterate_related (s : Clock) (t : WP57.State) (h : Related s t) (n : Nat) :
    Related ((tick^[n]) s) ((WP57.tick^[n]) t) := by
  induction n with
  | zero => exact h
  | succ n ih =>
    rw [Function.iterate_succ_apply',Function.iterate_succ_apply']
    exact tick_related _ _ ih

noncomputable def compactInitial (B : Nat) (d : Data) : Clock :=
  let v := compactInput B d
  let p := selfClockedUniversal.univT
  let k := selfClockedUniversal.bound.eval v.size
  .active (.cons (evD (pack p.toData)) (.cons (.cons v .nil) .nil))
    k (3*k+1) (thetaFun (k+esize p+v.size))

theorem initial_related (B : Nat) (d : Data) :
    Related (compactInitial B d) (WP57.rawInitial (WP45.innerInputP (d,unary B,B))) := by
  simp [compactInitial,WP57.rawInitial,WP57.initial,WP57.outerK,Related,
    Cfg.toData,Ctrl.toData,Machine.evD,Data.list_cons,Data.list_nil,compact_input_exact]

theorem compact_terminal (B : Nat) (d : Data) :
    ∃ r : Packed,
      (tick^[3*WP57.outerK (WP45.innerInputP (d,unary B,B))+2]) (compactInitial B d) = .done r ∧
      WP57.decodeOutput (decode r) = WP45.rawAttempt selfClockedUniversal (d,unary B,B) := by
  obtain ⟨r,hr,hout⟩ := WP57.raw_attempt_terminal B d
  have h := iterate_related _ _ (initial_related B d)
    (3*WP57.outerK (WP45.innerInputP (d,unary B,B))+2)
  rw [hr] at h
  cases hs : (tick^[3*WP57.outerK (WP45.innerInputP (d,unary B,B))+2]) (compactInitial B d) with
  | active q rem fuel th => rw [hs] at h; contradiction
  | done q =>
    rw [hs] at h
    exact ⟨q,rfl,by rw [show decode q = r from h,hout]⟩

end PNPAbove.WP58
