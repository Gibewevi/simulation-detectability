import Mathlib

/-!
# Observation streams, histories and internal observers

This file fixes the *mathematical* (not physical) setting of the project.

* An **observation stream** `x : Obs` is the complete, infinite binary record that an
  internal observer will ever receive (one bit per time step).
* A **history** is a finite prefix of such a stream (`List Bool`).
* An **observer** is *any* function from histories to verdicts — no computability,
  memory or resource bound is imposed. Impossibility results proved for this class therefore
  hold *a fortiori* for every physically realisable observer.

`Obs = ℕ → Bool` carries the product (Cantor) topology inherited from Mathlib.

Physical interpretation (NOT part of the formal content; see `research/HYPOTHESES.md`):
binary encoding of any countable-alphabet record is w.l.o.g. up to a computable bijection.
-/

namespace SimLab

open Filter Topology Set

/-- An observation stream: the whole infinite record available to an internal observer. -/
abbrev Obs := ℕ → Bool

/-- The history of the first `n` observations of `x`. -/
def hist (x : Obs) (n : ℕ) : List Bool := List.ofFn fun i : Fin n => x i

@[simp] theorem length_hist (x : Obs) (n : ℕ) : (hist x n).length = n := by
  simp [hist]

/-- `x` is compatible with (extends) the finite history `σ`. -/
def Extends (x : Obs) (σ : List Bool) : Prop := hist x σ.length = σ

/-- An unrestricted observer: any map from finite histories to a Boolean verdict. -/
abbrev Observer := List Bool → Bool

/-- Two streams that agree below `n` have the same `n`-history. -/
theorem hist_eq_of_agree {x y : Obs} {n : ℕ} (h : ∀ i < n, x i = y i) :
    hist x n = hist y n := by
  unfold hist
  congr 1
  funext i
  exact h i i.isLt

/-- Equal `n`-histories means agreement below `n`. -/
theorem agree_of_hist_eq {x y : Obs} {n : ℕ} (h : hist x n = hist y n) :
    ∀ i < n, x i = y i := by
  intro i hi
  have h' := List.ofFn_inj.mp h
  exact congrFun h' ⟨i, hi⟩

theorem hist_eq_iff {x y : Obs} {n : ℕ} : hist x n = hist y n ↔ ∀ i < n, x i = y i :=
  ⟨agree_of_hist_eq, hist_eq_of_agree⟩

/-! ## Topological facts about histories -/

/-- Any property of the `n`-history defines an open set of streams. -/
theorem isOpen_setOf_hist (n : ℕ) (P : List Bool → Prop) :
    IsOpen {x : Obs | P (hist x n)} := by
  rw [isOpen_iff_mem_nhds]
  intro x hx
  -- the cylinder of all streams agreeing with `x` below `n` is a neighbourhood of `x`
  have hcyl : (⋂ i ∈ Finset.range n, (fun y : Obs => y i) ⁻¹' {x i}) ∈ 𝓝 x := by
    refine (Filter.biInter_finset_mem _).2 fun i _ => ?_
    exact (continuous_apply i).continuousAt.preimage_mem_nhds (isOpen_discrete _ |>.mem_nhds rfl)
  refine Filter.mem_of_superset hcyl fun y hy => ?_
  simp only [Set.mem_iInter, Finset.mem_range, Set.mem_preimage, Set.mem_singleton_iff] at hy
  have : hist y n = hist x n := hist_eq_of_agree hy
  simpa [Set.mem_ofPred_eq, this] using hx

/-- Any property of the `n`-history defines a closed set of streams. -/
theorem isClosed_setOf_hist (n : ℕ) (P : List Bool → Prop) :
    IsClosed {x : Obs | P (hist x n)} := by
  have := isOpen_setOf_hist n (fun σ => ¬ P σ)
  rw [← isOpen_compl_iff]
  simpa [Set.compl_ofPred] using this

/-- If streams in `S` reproduce every finite history, then `S` is dense. -/
theorem dense_of_extends {S : Set Obs} (hS : ∀ σ : List Bool, ∃ x ∈ S, Extends x σ) :
    Dense S := by
  intro x
  choose s hsS hsE using fun n : ℕ => hS (hist x n)
  have hlim : Tendsto s atTop (𝓝 x) := by
    rw [tendsto_pi_nhds]
    intro i
    apply tendsto_const_nhds.congr'
    filter_upwards [eventually_gt_atTop i] with n hn
    have h := hsE n
    unfold Extends at h
    rw [length_hist] at h
    exact (agree_of_hist_eq h i hn).symm
  exact mem_closure_of_tendsto hlim (Eventually.of_forall hsS)

/-! ## Cardinality: every cylinder is uncountable -/

/-- Cantor's diagonal argument: the space of streams is not countable. -/
theorem not_countable_obs : ¬ Countable Obs := by
  intro hc
  obtain ⟨e, he⟩ := exists_surjective_nat Obs
  obtain ⟨k, hk⟩ := he fun n => !(e n n)
  have := congrFun hk k
  cases h : e k k <;> simp_all

/-- Concatenate a finite history with an arbitrary continuation. -/
def splice (σ : List Bool) (y : Obs) : Obs := fun n =>
  if h : n < σ.length then σ[n] else y (n - σ.length)

theorem splice_extends (σ : List Bool) (y : Obs) : Extends (splice σ y) σ := by
  unfold Extends hist splice
  apply List.ext_getElem (by simp)
  intro i h1 h2
  simp

theorem splice_injective (σ : List Bool) : Function.Injective (splice σ) := by
  intro y z h
  funext m
  have := congrFun h (m + σ.length)
  simpa [splice] using this

/-- No countable set contains all streams extending a given history. -/
theorem not_subset_of_countable {S : Set Obs} (hS : S.Countable) (σ : List Bool) :
    ¬ ∀ x, Extends x σ → x ∈ S := by
  intro hsub
  apply not_countable_obs
  have hrange : Set.range (splice σ) ⊆ S := by
    rintro _ ⟨y, rfl⟩
    exact hsub _ (splice_extends σ y)
  have hc : (Set.range (splice σ)).Countable := hS.mono hrange
  have : Countable (Set.range (splice σ)) := hc.to_subtype
  have hinj : Function.Injective (Set.rangeFactorization (splice σ)) :=
    fun a b h => splice_injective σ (congrArg Subtype.val h)
  exact hinj.countable

end SimLab
