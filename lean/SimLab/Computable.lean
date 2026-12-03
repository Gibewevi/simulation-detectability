import SimLab.LimitVerifier

/-!
# Instantiation: Turing-computable simulators

`Simulable` is the set of streams produced by some Turing machine, using Mathlib's
`Computable` (partial recursive functions with `Primcodable` encodings).

We prove the two structural facts needed by the abstract theorems:

* `simulable_countable` — there are countably many programs (`Nat.Partrec.Code`);
* `simulable_reproduces` — every finite history is produced by some program
  (output the history, then zeros).

and conclude the asymmetry theorem for Turing-computable simulations.

**Scope warning.** The theorems are about *streams of observations* and *unbounded
observers*. Physical interpretation (what counts as "the observation stream of our
Universe", whether quantum outcomes are part of it, etc.) is a separate, explicitly
non-formal layer documented in `research/HYPOTHESES.md`.
-/

namespace SimLab

open Filter Set

/-- Streams that some Turing machine can output: the "simulated" hypothesis. -/
def Simulable : Set Obs := {x | Computable x}

/-- There are only countably many Turing-computable streams. -/
theorem simulable_countable : Simulable.Countable := by
  have key : ∀ x : Obs, Computable x →
      ∃ c : Nat.Partrec.Code, c.eval =
        fun n => Part.bind (Encodable.decode (α := ℕ) n) fun a => (Part.some (x a)).map Encodable.encode := by
    intro x hx
    exact Nat.Partrec.Code.exists_code.1 hx
  let F : Simulable → Nat.Partrec.Code := fun x => Classical.choose (key x.1 x.2)
  have hF : Function.Injective F := by
    intro x y hxy
    have hx := Classical.choose_spec (key x.1 x.2)
    have hy := Classical.choose_spec (key y.1 y.2)
    have hxy' : Classical.choose (key x.1 x.2) = Classical.choose (key y.1 y.2) := hxy
    rw [hxy'] at hx
    apply Subtype.ext
    funext n
    have h := congrFun (hx.symm.trans hy) n
    simp only [Encodable.decode_nat, Part.coe_some, Part.bind_some, Part.map_some] at h
    exact Encodable.encode_injective (Part.some_injective h)
  exact Set.countable_coe_iff.1 hF.countable

/-- The stream that outputs `σ` and then zeros. -/
def padZero (σ : List Bool) : Obs := fun n => σ.getD n false

theorem padZero_computable (σ : List Bool) : Computable (padZero σ) :=
  ((Primrec.list_getD false).comp (Primrec.const σ) Primrec.id).to_comp

theorem padZero_extends (σ : List Bool) : Extends (padZero σ) σ := by
  unfold Extends hist padZero
  apply List.ext_getElem (by simp)
  intro i h1 h2
  simp

/-- Turing machines reproduce every finite history. -/
theorem simulable_reproduces : ∀ σ : List Bool, ∃ x ∈ Simulable, Extends x σ :=
  fun σ => ⟨padZero σ, padZero_computable σ, padZero_extends σ⟩

/-- **Asymmetry theorem for Turing-computable simulations.**

1. Some (non-computable) observer verifies "my world is Turing-simulable" in the limit.
2. No observer — of any computational power — verifies "my world is not Turing-simulable"
   in the limit.
3. No observer decides the question in the limit.
4–5. No finite history certifies either answer. -/
theorem turing_asymmetry :
    (∃ f : Observer, VerifiesInLimit f Simulable) ∧
    (¬ ∃ f : Observer, VerifiesInLimit f Simulableᶜ) ∧
    (¬ ∃ f : Observer, DecidesInLimit f Simulable) ∧
    (∀ σ, ¬ Certifies σ Simulable) ∧
    (∀ σ, ¬ Certifies σ Simulableᶜ) :=
  asymmetry simulable_countable simulable_reproduces

end SimLab
