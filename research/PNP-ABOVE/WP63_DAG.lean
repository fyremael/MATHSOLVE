import PNPAbove.WP62Symbolic

namespace PNPAbove.WP63
open MIPRE MIPRE.Cost
open WP62

inductive Node
  | nil
  | r
  | a
  | cons (x y : Nat)
  deriving DecidableEq, Repr

structure Record where
  node : Node
  size : Fee
  deriving DecidableEq

abbrev Graph := List Record

def emptyRecord : Record := ⟨.nil,unitFee⟩
def read (g : Graph) (i : Nat) : Record := g.getD i emptyRecord

def nodeFee (g : Graph) : Node → Fee
  | .nil => unitFee
  | .r => ⟨2,0,1⟩
  | .a => ⟨0,2,1⟩
  | .cons x y => ((read g x).size.add (read g y).size).add unitFee

def localOK (g : Graph) (i : Nat) : Prop :=
  (read g i).size = nodeFee g (read g i).node ∧
  match (read g i).node with
  | .cons x y => x < i ∧ y < i
  | _ => True

instance (g : Graph) (i : Nat) : Decidable (localOK g i) := by
  unfold localOK
  split <;> infer_instance

def checkGraph (g : Graph) : Bool :=
  (List.range g.length).all (fun i => decide (localOK g i))

theorem check_local (g : Graph) (h : checkGraph g = true) (i : Nat) (hi : i < g.length) :
    localOK g i := by
  have hh := List.all_eq_true.mp h i (List.mem_range.mpr hi)
  exact of_decide_eq_true hh

/-- Mathematical meaning, not called by the graph checker. -/
def meaning (g : Graph) (i : Nat) : Shape :=
  match (read g i).node with
  | .nil => .nil
  | .r => .r
  | .a => .a
  | .cons x y =>
    if h : x < i ∧ y < i then .cons (meaning g x) (meaning g y) else .nil
termination_by i

theorem read_outside (g : Graph) (i : Nat) (h : g.length ≤ i) :
    read g i = emptyRecord := by
  unfold read
  rw [List.getD_eq_getElem?_getD,List.getElem?_eq_none (by omega)]
  rfl

theorem all_local (g : Graph) (h : checkGraph g = true) (i : Nat) :
    localOK g i := by
  by_cases hi : i < g.length
  · exact check_local g h i hi
  · rw [localOK,read_outside g i (by omega)]
    simp [emptyRecord,nodeFee]

theorem meaning_nil (g : Graph) (i : Nat) (h : (read g i).node = .nil) :
    meaning g i = .nil := by rw [meaning,h]

theorem meaning_cons (g : Graph) (i x y : Nat) (h : checkGraph g = true)
    (hn : (read g i).node = .cons x y) :
    meaning g i = .cons (meaning g x) (meaning g y) := by
  have hb := (all_local g h i).2
  rw [hn] at hb
  change x < i ∧ y < i at hb
  rw [meaning,hn]
  exact dite_eq_left hb

theorem cached_size (g : Graph) (h : checkGraph g = true) (i : Nat) :
    (read g i).size = (meaning g i).fee := by
  induction i using Nat.strong_induction_on with
  | h i ih =>
    obtain ⟨hf,hb⟩ := all_local g h i
    cases hn : (read g i).node with
    | nil => rw [meaning,hn,hf,hn]; rfl
    | r => rw [meaning,hn,hf,hn]; rfl
    | a => rw [meaning,hn,hf,hn]; rfl
    | cons x y =>
      rw [hn] at hb
      rw [meaning_cons g i x y h hn,hf,hn]
      simp only [nodeFee,Shape.fee,ih x hb.1,ih y hb.2]

theorem exact_logical_size (g : Graph) (h : checkGraph g = true) (i r a : Nat) :
    (read g i).size.value r a = ((meaning g i).value r a).size := by
  rw [cached_size g h i,shape_size]

/-- Search by child identities, never by expanded tree equality. -/
def findNode (g : Graph) (n : Node) : Option Nat :=
  (List.range g.length).find? (fun i => (read g i).node == n)

theorem find_node (g : Graph) (n : Node) (i : Nat)
    (h : findNode g n = some i) : (read g i).node = n := by
  have hp := List.find?_some h
  exact of_decide_eq_true (by simpa using hp)

theorem find_meaning (g : Graph) (h : checkGraph g = true) (n : Node) (i : Nat)
    (hf : findNode g n = some i) :
    meaning g i = match n with
      | .nil => .nil
      | .r => .r
      | .a => .a
      | .cons x y => .cons (meaning g x) (meaning g y) := by
  have hn := find_node g n i hf
  cases n with
  | nil => rw [meaning,hn]
  | r => rw [meaning,hn]
  | a => rw [meaning,hn]
  | cons x y => exact meaning_cons g i x y h hn

/-- Graph replay of literal source trees. -/
def literalRef (g : Graph) : Data → Option Nat
  | .nil => findNode g .nil
  | .cons x y => do
    let a ← literalRef g x
    let b ← literalRef g y
    findNode g (.cons a b)

theorem literal_ref_exact (g : Graph) (h : checkGraph g = true) (d : Data)
    (i : Nat) (hi : literalRef g d = some i) :
    meaning g i = literal d := by
  induction d generalizing i with
  | nil =>
    exact find_meaning g h .nil i hi
  | cons x y hx hy =>
    simp only [literalRef] at hi
    cases ha : literalRef g x with
    | none => simp [ha] at hi
    | some a =>
      cases hb : literalRef g y with
      | none => simp [ha,hb] at hi
      | some b =>
        have hc : findNode g (.cons a b) = some i := by simpa [ha,hb] using hi
        rw [meaning_cons g i a b h (find_node g _ _ hc),hx _ ha,hy _ hb]
        rfl


def envMeaning (g : Graph) (e : List Nat) : List Shape := e.map (meaning g)

theorem env_lookup (g : Graph) (e : List Nat) (i : Nat) :
    meaning g (e.getD i g.length) = (envMeaning g e).getD i .nil := by
  induction e generalizing i with
  | nil =>
    simp only [List.getD_nil,envMeaning,List.map_nil]
    exact meaning_nil g _ (by rw [read_outside g _ le_rfl]; rfl)
  | cons x e ih =>
    cases i with
    | zero => rfl
    | succ i => simpa only [envMeaning,List.map_cons,List.getD_cons_succ] using ih i

/-- Independently replay the source on the supplied shared graph.
The semantic meaning is never evaluated by replay. -/
def replay (g : Graph) : Prog → List Nat → Option (Nat × Fee)
  | .var i,e =>
    let v := e.getD i g.length
    some (v,(read g v).size.add unitFee)
  | .nil,_ => (findNode g .nil).map (fun i => (i,unitFee))
  | .const d,_ => (literalRef g d).map (fun i => (i,⟨0,0,d.size⟩))
  | .cons p q,e => do
    let (x,f) ← replay g p e
    let (y,k) ← replay g q e
    let v ← findNode g (.cons x y)
    pure (v,(f.add k).add unitFee)
  | .let_ p q,e => do
    let (x,f) ← replay g p e
    let (y,k) ← replay g q (x::e)
    pure (y,(f.add k).add unitFee)
  | .elim i p q,e =>
    match (read g (e.getD i g.length)).node with
    | .nil => (replay g p e).map (fun (v,f) => (v,f.add unitFee))
    | .cons x y => (replay g q (x::y::e)).map (fun (v,f) => (v,f.add unitFee))
    | _ => none
  | .loop _,_ => none

theorem replay_extract (g : Graph) (hg : checkGraph g = true)
    (p : Prog) (e : List Nat) (v : Nat) (f : Fee)
    (h : replay g p e = some (v,f)) :
    extract p (envMeaning g e) = some (meaning g v,f) := by
  induction p generalizing e v f with
  | var i =>
    simp [replay] at h
    obtain ⟨rfl,rfl⟩ := h
    change some ((envMeaning g e).getD i .nil,((envMeaning g e).getD i .nil).fee.add unitFee) = _
    rw [← env_lookup,cached_size g hg]
    rfl
  | nil =>
    cases hh : findNode g .nil with
    | none => simp [replay,hh] at h
    | some i =>
      simp [replay,hh] at h
      obtain ⟨rfl,rfl⟩ := h
      rw [meaning_nil g i (find_node g _ _ hh)]
      rfl
  | const d =>
    cases hh : literalRef g d with
    | none => simp [replay,hh] at h
    | some i =>
      simp [replay,hh] at h
      obtain ⟨rfl,rfl⟩ := h
      rw [literal_ref_exact g hg d i hh]
      rfl
  | cons p q hp hq =>
    simp only [replay] at h
    cases hx : replay g p e with
    | none => simp [hx] at h
    | some xf =>
      obtain ⟨x,b⟩ := xf
      cases hy : replay g q e with
      | none => simp [hx,hy] at h
      | some yf =>
        obtain ⟨y,c⟩ := yf
        cases hz : findNode g (.cons x y) with
        | none => simp [hx,hy,hz] at h
        | some z =>
          simp [hx,hy,hz] at h
          obtain ⟨rfl,rfl⟩ := h
          rw [meaning_cons g z x y hg (find_node g _ _ hz)]
          simp [extract,hp _ _ _ hx,hq _ _ _ hy]
  | let_ p q hp hq =>
    simp only [replay] at h
    cases hx : replay g p e with
    | none => simp [hx] at h
    | some xf =>
      obtain ⟨x,b⟩ := xf
      cases hy : replay g q (x::e) with
      | none => simp [hx,hy] at h
      | some yf =>
        obtain ⟨y,c⟩ := yf
        simp [hx,hy] at h
        obtain ⟨rfl,rfl⟩ := h
        have hh := hq _ _ _ hy
        change extract q (meaning g x :: envMeaning g e) = _ at hh
        simp [extract,hp _ _ _ hx,hh]
  | elim i p q hp hq =>
    change (match (read g (e.getD i g.length)).node with
      | .nil => (replay g p e).map (fun (v,f) => (v,f.add unitFee))
      | .cons x y => (replay g q (x::y::e)).map (fun (v,f) => (v,f.add unitFee))
      | _ => none) = some (v,f) at h
    have hl := env_lookup g e i
    cases hn : (read g (e.getD i g.length)).node with
    | nil =>
      rw [hn] at h
      cases hx : replay g p e with
      | none => simp [hx] at h
      | some xf =>
        obtain ⟨x,b⟩ := xf
        simp [hx] at h
        obtain ⟨rfl,rfl⟩ := h
        have hh := meaning_nil g _ hn
        rw [hh] at hl
        change (match (envMeaning g e).getD i .nil with
          | .nil => (extract p (envMeaning g e)).map (fun (q : Shape × Fee) => (q.1,q.2.add unitFee))
          | .cons x y => (extract q (x::y::envMeaning g e)).map (fun (q : Shape × Fee) => (q.1,q.2.add unitFee))
          | _ => none) = _
        rw [← hl]
        simp [hp _ _ _ hx]
    | r => rw [hn] at h; contradiction
    | a => rw [hn] at h; contradiction
    | cons x y =>
      rw [hn] at h
      cases hx : replay g q (x::y::e) with
      | none => simp [hx] at h
      | some xf =>
        obtain ⟨z,b⟩ := xf
        simp [hx] at h
        obtain ⟨rfl,rfl⟩ := h
        rw [meaning_cons g _ x y hg hn] at hl
        have hh := hq _ _ _ hx
        change extract q (meaning g x::meaning g y::envMeaning g e) = _ at hh
        change (match (envMeaning g e).getD i .nil with
          | .nil => (extract p (envMeaning g e)).map (fun (q : Shape × Fee) => (q.1,q.2.add unitFee))
          | .cons x y => (extract q (x::y::envMeaning g e)).map (fun (q : Shape × Fee) => (q.1,q.2.add unitFee))
          | _ => none) = _
        rw [← hl]
        simp [hh]
  | loop p hp => simp [replay] at h

theorem replay_sound (g : Graph) (hg : checkGraph g = true)
    (p : Prog) (e : List Nat) (v : Nat) (f : Fee)
    (h : replay g p e = some (v,f)) (r a : Nat) :
    Eval (envValue r a (envMeaning g e)) p ((meaning g v).value r a) (f.value r a) :=
  extract_sound p _ _ _ (replay_extract g hg p e v f h) r a


/-- Canonical construction by exact child identity. Linear search
makes no average-case hashing assumption. The checker is separate. -/
def intern (g : Graph) (n : Node) : Nat × Graph :=
  match findNode g n with
  | some i => (i,g)
  | none => (g.length,g ++ [⟨n,nodeFee g n⟩])

theorem intern_reuse (g : Graph) (n : Node) (i : Nat)
    (h : findNode g n = some i) : intern g n = (i,g) := by
  simp [intern,h]

theorem intern_growth (g : Graph) (n : Node) :
    g.length ≤ (intern g n).2.length ∧ (intern g n).2.length ≤ g.length+1 := by
  unfold intern
  split <;> simp

def buildLiteral (g : Graph) : Data → Nat × Graph
  | .nil => intern g .nil
  | .cons a b =>
    let (x,G) := buildLiteral g a
    let (y,H) := buildLiteral G b
    intern H (.cons x y)

def build (p : Prog) (e : List Nat) (g : Graph) : Option (Nat × Fee × Graph) :=
  match p with
  | .var i => do
    let x ← e[i]?
    pure (x,(read g x).size.add unitFee,g)
  | .nil =>
    let (x,G) := intern g .nil
    some (x,unitFee,G)
  | .const d =>
    let (x,G) := buildLiteral g d
    some (x,⟨0,0,d.size⟩,G)
  | .cons p q => do
    let (x,f,G) ← build p e g
    let (y,k,H) ← build q e G
    let (v,J) := intern H (.cons x y)
    pure (v,(f.add k).add unitFee,J)
  | .let_ p q => do
    let (x,f,G) ← build p e g
    let (y,k,H) ← build q (x::e) G
    pure (y,(f.add k).add unitFee,H)
  | .elim i p q => do
    let x ← e[i]?
    match (read g x).node with
    | .nil =>
      let (v,f,G) ← build p e g
      pure (v,f.add unitFee,G)
    | .cons x y =>
      let (v,f,G) ← build q (x::y::e) g
      pure (v,f.add unitFee,G)
    | _ => none
  | .loop _ => none

def checkReport (g : Graph) (p : Prog) (e : List Nat) (i : Nat) (f : Fee) : Bool :=
  checkGraph g && decide (replay g p e = some (i,f))

theorem report_sound (g : Graph) (p : Prog) (e : List Nat) (i : Nat) (f : Fee)
    (h : checkReport g p e i f = true) (r a : Nat) :
    Eval (envValue r a (envMeaning g e)) p ((meaning g i).value r a) (f.value r a) := by
  simp only [checkReport,Bool.and_eq_true,decide_eq_true_eq] at h
  obtain ⟨hg,hr⟩ := h
  exact replay_sound g hg p e i f hr r a

/-- Representation-specific necessary acquisition: every distinct
syntactic subtree must be represented by some graph node. -/
def subtrees : Shape → Finset Shape
  | .cons x y => insert (.cons x y) (subtrees x ∪ subtrees y)
  | x => {x}

theorem subtrees_cover (g : Graph) (hg : checkGraph g = true) (i : Nat)
    (s : Shape) (hs : s ∈ subtrees (meaning g i)) :
    ∃ j ≤ i, meaning g j = s := by
  induction i using Nat.strong_induction_on with
  | h i ih =>
    cases hn : (read g i).node with
    | nil =>
      rw [meaning_nil g i hn] at hs
      have he : s = Shape.nil := by simpa [subtrees] using hs
      exact ⟨i,le_rfl,(meaning_nil g i hn).trans he.symm⟩
    | r =>
      have he : meaning g i = .r := by rw [meaning,hn]
      rw [he] at hs
      have hh : s = Shape.r := by simpa [subtrees] using hs
      exact ⟨i,le_rfl,he.trans hh.symm⟩
    | a =>
      have he : meaning g i = .a := by rw [meaning,hn]
      rw [he] at hs
      have hh : s = Shape.a := by simpa [subtrees] using hs
      exact ⟨i,le_rfl,he.trans hh.symm⟩
    | cons x y =>
      have hb := (all_local g hg i).2
      rw [hn] at hb
      change x < i ∧ y < i at hb
      have he := meaning_cons g i x y hg hn
      rw [he] at hs
      simp only [subtrees,Finset.mem_insert,Finset.mem_union] at hs
      rcases hs with hh|hh|hh
      · exact ⟨i,le_rfl,he.trans hh.symm⟩
      · obtain ⟨j,hj,hv⟩ := ih x hb.1 hh
        exact ⟨j,by omega,hv⟩
      · obtain ⟨j,hj,hv⟩ := ih y hb.2 hh
        exact ⟨j,by omega,hv⟩

theorem distinct_subtree_floor (g : Graph) (hg : checkGraph g = true) (i : Nat)
    (hi : i < g.length) :
    (subtrees (meaning g i)).card ≤ g.length := by
  have hh : subtrees (meaning g i) ⊆ (Finset.range g.length).image (meaning g) := by
    intro s hs
    obtain ⟨j,hj,hv⟩ := subtrees_cover g hg i s hs
    exact Finset.mem_image.mpr ⟨j,Finset.mem_range.mpr (by omega),hv⟩
  exact (Finset.card_le_card hh).trans (by simpa using Finset.card_image_le (s := Finset.range g.length) (f := meaning g))

/-- Count the explicit source and literal syntax, not the substituted
result. A branch is charged its two syntactic possibilities here,
although at most one is executed by extraction. -/
def sourceUnits : Prog → Nat
  | .var _ | .nil => 1
  | .const d => d.size+1
  | .cons p q | .let_ p q | .elim _ p q => sourceUnits p+sourceUnits q+1
  | .loop p => sourceUnits p+1

theorem literal_growth (g : Graph) (d : Data) :
    (buildLiteral g d).2.length ≤ g.length+d.size := by
  induction d generalizing g with
  | nil => exact (intern_growth g .nil).2
  | cons a b ha hb =>
    cases h1 : buildLiteral g a with
    | mk x G =>
      cases h2 : buildLiteral G b with
      | mk y H =>
        have hA := ha g
        have hB := hb G
        rw [h1] at hA
        rw [h2] at hB
        change G.length ≤ g.length+a.size at hA
        change H.length ≤ G.length+b.size at hB
        simp only [buildLiteral,h1,h2,Data.size_cons]
        have hc := (intern_growth H (.cons x y)).2
        omega

theorem build_growth (p : Prog) (e : List Nat) (g G : Graph)
    (v : Nat) (f : Fee) (h : build p e g = some (v,f,G)) :
    G.length ≤ g.length+sourceUnits p := by
  induction p generalizing e g G v f with
  | var i =>
    cases hx : e[i]? with
    | none => simp [build,hx] at h
    | some x =>
      simp [build,hx] at h
      obtain ⟨_,_,rfl⟩ := h
      simp [sourceUnits]
  | nil =>
    simp [build] at h
    obtain ⟨_,_,rfl⟩ := h
    exact (intern_growth g .nil).2
  | const d =>
    simp [build] at h
    obtain ⟨_,_,rfl⟩ := h
    have hh := literal_growth g d
    simp only [sourceUnits]
    omega
  | cons p q hp hq =>
    simp only [build] at h
    cases hx : build p e g with
    | none => simp [hx] at h
    | some xf =>
      obtain ⟨x,b,H⟩ := xf
      cases hy : build q e H with
      | none => simp [hx,hy] at h
      | some yf =>
        obtain ⟨y,c,J⟩ := yf
        simp [hx,hy] at h
        obtain ⟨_,_,rfl⟩ := h
        have h1 := hp e g H x b hx
        have h2 := hq e H J y c hy
        have h3 := (intern_growth J (.cons x y)).2
        simp only [sourceUnits]
        omega
  | let_ p q hp hq =>
    simp only [build] at h
    cases hx : build p e g with
    | none => simp [hx] at h
    | some xf =>
      obtain ⟨x,b,H⟩ := xf
      cases hy : build q (x::e) H with
      | none => simp [hx,hy] at h
      | some yf =>
        obtain ⟨y,c,J⟩ := yf
        simp [hx,hy] at h
        obtain ⟨_,_,rfl⟩ := h
        have h1 := hp e g H x b hx
        have h2 := hq (x::e) H J y c hy
        simp only [sourceUnits]
        omega
  | elim i p q hp hq =>
    simp only [build] at h
    cases hx : e[i]? with
    | none => simp [hx] at h
    | some x =>
      rw [hx] at h
      change (match (read g x).node with
        | .nil => do
          let (v,f,G) ← build p e g
          pure (v,f.add unitFee,G)
        | .cons x y => do
          let (v,f,G) ← build q (x::y::e) g
          pure (v,f.add unitFee,G)
        | _ => none) = some (v,f,G) at h
      cases hn : (read g x).node with
      | nil =>
        rw [hn] at h
        cases hy : build p e g with
        | none => simp [hy] at h
        | some yf =>
          obtain ⟨y,c,J⟩ := yf
          simp [hy] at h
          obtain ⟨_,_,rfl⟩ := h
          have h1 := hp e g J y c hy
          simp only [sourceUnits]
          omega
      | r => rw [hn] at h; contradiction
      | a => rw [hn] at h; contradiction
      | cons x y =>
        rw [hn] at h
        cases hy : build q (x::y::e) g with
        | none => simp [hy] at h
        | some yf =>
          obtain ⟨z,c,J⟩ := yf
          simp [hy] at h
          obtain ⟨_,_,rfl⟩ := h
          have h1 := hq (x::y::e) g J z c hy
          simp only [sourceUnits]
          omega
  | loop p hp => simp [build] at h

end PNPAbove.WP63
