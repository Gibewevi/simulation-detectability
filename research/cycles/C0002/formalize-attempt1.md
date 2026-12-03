# Formalization attempt 1 by codex

```lean
import SimLab.Computable

/-!
# Cycle 2: computable completeness forces a dense open acceptance set

A total computable observer eventually accepting every computable binary stream
eventually accepts every stream in a dense open set. Hence it cannot verify
computable-stream membership in the limit.

Modelling gap: streams are passive binary records, and "simulable" means
Turing-computable. These are the assumptions P1--P3, P5 and P14 (empty oracle),
not conclusions about physical observers, hosts, or our Universe.
The extension-search argument is classical; no mathematical originality is claimed.
-/

namespace SimLab.Cycle0002

open SimLab Filter Topology Set

private def cand (n : ℕ) : List Bool :=
  ((Encodable.decode n : Option (Bool × List Bool)).map
    (fun p => p.1 :: p.2)).getD [false]

private theorem cand_ne_nil (n : ℕ) : cand n ≠ [] := by
  unfold cand
  cases Encodable.decode (α := Bool × List Bool) n <;> simp

private theorem cand_surj {ρ : List Bool} (hρ : ρ ≠ []) :
    ∃ n, cand n = ρ := by
  obtain ⟨b, l, rfl⟩ := List.exists_cons_of_ne_nil hρ
  exact ⟨Encodable.encode (b, l), by simp [cand]⟩

private theorem cand_computable : Computable cand :=
  Computable.option_getD
    (Computable.option_map Computable.decode
      (Primrec.list_cons.to_comp.comp
        (Computable.fst.comp Computable.snd)
        (Computable.snd.comp Computable.snd)))
    (Computable.const [false])

/-- Combinatorial core: every history has an eventually always accepting cone. -/
theorem exists_accepting_cone (f : Observer) (hf : Computable f)
    (hcomplete : ∀ x ∈ Simulable, ∀ᶠ n in atTop, f (hist x n) = true)
    (σ : List Bool) :
    ∃ τ : List Bool, ∀ ρ : List Bool, ρ ≠ [] → f (σ ++ τ ++ ρ) = true := by
  classical
  by_contra h
  push Not at h
  have H : ∀ τ : List Bool, ∃ n, f (σ ++ τ ++ cand n) = false := by
    intro τ
    obtain ⟨ρ, hρ, hr⟩ := h τ
    obtain ⟨n, rfl⟩ := cand_surj hρ
    exact ⟨n, by simpa using hr⟩
  let idx : List Bool → ℕ := fun τ => Nat.find (H τ)
  have htest : Computable₂ (fun τ n => !(f (σ ++ τ ++ cand n))) :=
    (Primrec.dom_bool Bool.not).to_comp.comp
      (hf.comp (Primrec.list_append.to_comp.comp
        (Primrec.list_append.to_comp.comp (Computable.const σ) Computable.fst)
        (cand_computable.comp Computable.snd)))
  have hidx : Computable idx := by
    apply (Partrec.rfind htest.partrec₂).of_eq_tot
    intro τ
    apply Nat.mem_rfind.mpr
    constructor
    · change true ∈ Part.some (!(f (σ ++ τ ++ cand (Nat.find (H τ)))))
      simp only [Nat.find_spec (H τ), Bool.not_false, Part.mem_some_iff]
    · intro m hm
      change false ∈ Part.some (!(f (σ ++ τ ++ cand m)))
      have hmin : f (σ ++ τ ++ cand m) ≠ false := Nat.find_min (H τ) hm
      cases he : f (σ ++ τ ++ cand m) <;> simp_all
  let step : List Bool → List Bool := fun τ => τ ++ cand (idx τ)
  have hstep : Computable step :=
    Primrec.list_append.to_comp.comp Computable.id (cand_computable.comp hidx)
  let chain : ℕ → List Bool := Nat.rec [] (fun _ τ => step τ)
  have hchain : Computable chain :=
    Computable.nat_rec Computable.id (Computable.const [])
      (hstep.comp (Computable.snd.comp Computable.snd)).to₂
  have hsucc (k : ℕ) : chain (k + 1) = chain k ++ cand (idx (chain k)) := rfl
  have hlen : ∀ k, k ≤ (chain k).length := by
    intro k
    induction k with
    | zero => exact Nat.zero_le _
    | succ k ih =>
      have hp : 0 < (cand (idx (chain k))).length :=
        List.length_pos_iff.mpr (cand_ne_nil _)
      rw [hsucc, List.length_append]
      omega
  have hprefix : ∀ {k m : ℕ}, k ≤ m → σ ++ chain k <+: σ ++ chain m := by
    intro k m hkm
    induction m, hkm using Nat.le_induction with
    | base => exact ⟨[], by simp⟩
    | succ m hm ih =>
      exact ih.trans ⟨cand (idx (chain m)), by simp [hsucc, List.append_assoc]⟩
  let x : Obs := fun n => (σ ++ chain (n + 1)).getD n false
  have hx : Computable x :=
    (Primrec.list_getD false).to_comp.comp
      (Primrec.list_append.to_comp.comp (Computable.const σ)
        (hchain.comp Computable.succ)) Computable.id
  have hext (k : ℕ) : hist x (σ ++ chain k).length = σ ++ chain k := by
    apply List.ext_getElem (by simp)
    intro i hi hj
    have hil : i < (σ ++ chain (i + 1)).length := by
      have := hlen (i + 1)
      simp only [List.length_append]
      omega
    simp only [hist, List.getElem_ofFn]
    change (σ ++ chain (i + 1)).getD i false = (σ ++ chain k)[i]
    rw [List.getD_eq_getElem _ _ hil]
    rcases le_total (i + 1) k with hik | hki
    · exact (hprefix hik).getElem hil
    · exact ((hprefix hki).getElem hj).symm
  have hbad (k : ℕ) : f (σ ++ chain (k + 1)) = false := by
    rw [hsucc, ← List.append_assoc]
    exact Nat.find_spec (H (chain k))
  obtain ⟨N, hN⟩ := eventually_atTop.1 (hcomplete x hx)
  have hlarge : N ≤ (σ ++ chain (N + 1)).length := by
    have := hlen (N + 1)
    simp only [List.length_append]
    omega
  have hc := hN _ hlarge
  rw [hext (N + 1), hbad N] at hc
  cases hc

private theorem take_hist (x : Obs) {m n : ℕ} (h : m ≤ n) :
    (hist x n).take m = hist x m := by
  apply List.ext_getElem (by simp [Nat.min_eq_left h])
  intro i hi hj
  simp [hist, List.getElem_take]

/-- Registry D1.2: completeness forces acceptance throughout a dense open set. -/
theorem computable_complete_accepts_dense_open (f : Observer) (hf : Computable f)
    (hcomplete : ∀ x ∈ Simulable, ∀ᶠ n in atTop, f (hist x n) = true) :
    ∃ U : Set Obs, IsOpen U ∧ Dense U ∧
      ∀ x ∈ U, ∀ᶠ n in atTop, f (hist x n) = true := by
  let Good : List Bool → Prop := fun τ => ∀ ρ, ρ ≠ [] → f (τ ++ ρ) = true
  let U : Set Obs := ⋃ m : ℕ, {x | Good (hist x m)}
  refine ⟨U, isOpen_iUnion (fun m => isOpen_setOf_hist m Good), ?_, ?_⟩
  · apply dense_of_extends
    intro σ
    obtain ⟨τ, hτ⟩ := exists_accepting_cone f hf hcomplete σ
    let x := padZero (σ ++ τ)
    have hext : hist x (σ ++ τ).length = σ ++ τ := padZero_extends _
    refine ⟨x, ?_, ?_⟩
    · apply Set.mem_iUnion.mpr
      refine ⟨(σ ++ τ).length, ?_⟩
      change Good (hist x (σ ++ τ).length)
      rw [hext]
      exact hτ
    · change hist x σ.length = σ
      have hle : σ.length ≤ (σ ++ τ).length := by simp
      rw [← take_hist x hle, hext]
      simp
  · intro x hx
    obtain ⟨m, hm⟩ := Set.mem_iUnion.mp hx
    filter_upwards [eventually_gt_atTop m] with n hn
    have hdrop : (hist x n).drop m ≠ [] := by
      intro he
      have hh := congrArg List.length he
      simp only [List.length_drop, length_hist, List.length_nil] at hh
      omega
    have hsplit : hist x m ++ (hist x n).drop m = hist x n := by
      rw [← take_hist x hn.le]
      exact List.take_append_drop _ _
    rw [← hsplit]
    exact hm _ hdrop

/-- Registry C0.1: no total computable observer verifies simulability in the limit. -/
theorem not_verifiesInLimit_simulable_of_computable (f : Observer) (hf : Computable f) :
    ¬ VerifiesInLimit f Simulable := by
  intro hv
  obtain ⟨U, ho, hd, ha⟩ :=
    computable_complete_accepts_dense_open f hf (fun x hx => (hv x).1 hx)
  obtain ⟨x, hxU, hxnot⟩ :=
    (dense_compl_of_countable simulable_countable).inter_open_nonempty U ho hd.nonempty
  exact hxnot ((hv x).2 (ha x hxU))

/-- False acceptances contain a dense Gδ set, hence form a residual set. -/
theorem falseAcceptance_contains_dense_Gδ (f : Observer) (hf : Computable f)
    (hcomplete : ∀ x ∈ Simulable, ∀ᶠ n in atTop, f (hist x n) = true) :
    ∃ G : Set Obs, IsGδ G ∧ Dense G ∧
      ∀ x ∈ G, x ∉ Simulable ∧ ∀ᶠ n in atTop, f (hist x n) = true := by
  obtain ⟨U, ho, hd, ha⟩ := computable_complete_accepts_dense_open f hf hcomplete
  refine ⟨U ∩ Simulableᶜ, ho.isGδ.inter simulable_countable.isGδ_compl,
    Dense.inter_of_Gδ ho.isGδ simulable_countable.isGδ_compl hd
      (dense_compl_of_countable simulable_countable), ?_⟩
  intro x hx
  exact ⟨hx.2, ha x hx.1⟩

/-- T0.8 supplies a verifier, and every such verifier is noncomputable. -/
theorem exists_verifier_not_computable :
    ∃ f : Observer, VerifiesInLimit f Simulable ∧ ¬ Computable f := by
  obtain ⟨f, hf⟩ := turing_asymmetry.1
  exact ⟨f, hf, fun hc => not_verifiesInLimit_simulable_of_computable f hc hf⟩

/-- Non-vacuity: the constantly accepting observer satisfies both hypotheses. -/
theorem const_true_satisfies_hypotheses :
    Computable (fun _ : List Bool => true) ∧
      ∀ x ∈ Simulable, ∀ᶠ n in atTop, (fun _ : List Bool => true) (hist x n) = true :=
  ⟨Computable.const true, fun _ _ => Filter.Eventually.of_forall (fun _ => rfl)⟩

end SimLab.Cycle0002
```

## Correspondence

- `cand_ne_nil`, `cand_surj`, `cand_computable`: computable enumeration of all nonempty extensions.
- `exists_accepting_cone`: computable extension search and diagonal-stream contradiction.
- `take_hist`: truncating a history gives the shorter history.
- `computable_complete_accepts_dense_open`: D1.2, using the union of accepting cylinders.
- `not_verifiesInLimit_simulable_of_computable`: C0.1, using density of noncomputable streams.
- `falseAcceptance_contains_dense_Gδ`: residual false acceptance.
- `exists_verifier_not_computable`: T0.8’s verifier necessarily lacks computability.
- `const_true_satisfies_hypotheses`: explicit non-vacuity witness.

Checked with Lean 4.36.0 through standard input: all ten theorems use only the permitted axioms; forbidden-construct scan passed. The full repository gate remains pending in this read-only workspace.

## Lean gate: PASS
```

```
