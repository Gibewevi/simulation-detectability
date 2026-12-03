import SimLab.Basic

/-!
# Detectability notions and the negative theorems

Let `S : Set Obs` be the class of streams that some admissible *simulator* could produce
("simulated" hypothesis); `Sᶜ` is the "fundamental" hypothesis (relative to that simulator class).

We study three increasingly weak success criteria for an internal observer
(terminology after Kelly, *The Logic of Reliable Inquiry*, 1996):

* `Certifies σ T`      — the finite history `σ` *proves* `T` (every compatible world is in `T`);
* `VerifiesInLimit f T` — `f` eventually stabilises on `true` **iff** the world is in `T`;
* `DecidesInLimit f T`  — `f` eventually stabilises on the correct verdict in every world.

Main results (for any `S` that is countable and reproduces every finite history):

* `no_certificate_simulated`, `no_certificate_fundamental` — no finite certificate either way;
* `not_verifiesInLimit_compl` — *no observer whatsoever* verifies "fundamental" in the limit;
* `not_decidesInLimit` — hence no observer decides the question in the limit.

The positive counterpart (`S` *is* verifiable in the limit) is in `SimLab.LimitVerifier`.
-/

namespace SimLab

open Filter Topology Set

/-- A finite history `σ` certifies hypothesis `T`: every stream compatible with `σ` lies in `T`. -/
def Certifies (σ : List Bool) (T : Set Obs) : Prop := ∀ x, Extends x σ → x ∈ T

/-- `f` verifies `T` in the limit: on every stream, `f` eventually always answers `true`
exactly when the stream belongs to `T`. -/
def VerifiesInLimit (f : Observer) (T : Set Obs) : Prop :=
  ∀ x, x ∈ T ↔ ∀ᶠ n in atTop, f (hist x n) = true

/-- `f` decides `T` in the limit: on every stream the verdict eventually stabilises on the truth. -/
def DecidesInLimit (f : Observer) (T : Set Obs) : Prop :=
  ∀ x, ∀ᶠ n in atTop, (f (hist x n) = true ↔ x ∈ T)

/-- The set of streams on which an observer says `true` infinitely often is a `Gδ`. -/
theorem isGδ_setOf_frequently (f : Observer) :
    IsGδ {x : Obs | ∃ᶠ n in atTop, f (hist x n) = true} := by
  have hset : {x : Obs | ∃ᶠ n in atTop, f (hist x n) = true}
      = ⋂ a : ℕ, ⋃ b : ℕ, {x : Obs | a ≤ b ∧ f (hist x b) = true} := by
    ext x
    simp [Filter.frequently_atTop]
  rw [hset]
  refine IsGδ.iInter_of_isOpen fun a => isOpen_iUnion fun b => ?_
  exact isOpen_setOf_hist b (fun σ => a ≤ b ∧ f σ = true)

/-- A limit decider yields a limit verifier for the complement. -/
theorem DecidesInLimit.verifies_compl {f : Observer} {T : Set Obs} (h : DecidesInLimit f T) :
    VerifiesInLimit (fun σ => !f σ) Tᶜ := by
  intro x
  constructor
  · intro hx
    filter_upwards [h x] with n hn
    have : f (hist x n) ≠ true := fun ht => hx (hn.1 ht)
    simpa using this
  · intro hev hx
    have hbad := (hev.and (h x)).exists
    obtain ⟨n, h1, h2⟩ := hbad
    have : f (hist x n) = true := h2.2 hx
    simp [this] at h1

/-- If an observer verifies `Tᶜ` in the limit then `T` is a `Gδ` set. -/
theorem isGδ_of_verifiesInLimit_compl {f : Observer} {T : Set Obs}
    (h : VerifiesInLimit f Tᶜ) : IsGδ T := by
  have hT : T = {x : Obs | ∃ᶠ n in atTop, (fun σ => !f σ) (hist x n) = true} := by
    ext x
    have hx := h x
    simp only [Set.mem_compl_iff] at hx
    simp only [Set.mem_ofPred_eq]
    have key : (∃ᶠ n in atTop, (!f (hist x n)) = true) ↔
        ¬ ∀ᶠ n in atTop, f (hist x n) = true := by
      rw [Filter.not_eventually]
      simp
    rw [key, ← hx, not_not]
  rw [hT]
  exact isGδ_setOf_frequently (fun σ => !f σ)

variable {S : Set Obs}

/-- **No finite certificate of simulation.** If the simulator class is countable, no finite
history proves that the world is simulated. -/
theorem no_certificate_simulated (hcount : S.Countable) (σ : List Bool) :
    ¬ Certifies σ S :=
  not_subset_of_countable hcount σ

/-- **No finite certificate of fundamentality.** If simulators can reproduce every finite
history, no finite history proves that the world is *not* simulated. -/
theorem no_certificate_fundamental (huniv : ∀ σ : List Bool, ∃ x ∈ S, Extends x σ)
    (σ : List Bool) : ¬ Certifies σ Sᶜ := by
  intro hcert
  obtain ⟨x, hxS, hxσ⟩ := huniv σ
  exact hcert x hxσ hxS

/-- The complement of a countable class is dense (every history has a non-simulable extension). -/
theorem dense_compl_of_countable (hcount : S.Countable) : Dense Sᶜ := by
  apply dense_of_extends
  intro σ
  by_contra hcon
  push Not at hcon
  exact not_subset_of_countable hcount σ fun x hx => by
    by_contra hxS
    exact hcon x hxS hx

/-- **Main negative theorem (one-sided limit impossibility).**
If the class `S` of simulable streams is countable and reproduces every finite history, then
*no observer whatsoever* — even one with unbounded computational power and perfect memory —
can verify in the limit that its world is **fundamental** (`∉ S`). -/
theorem not_verifiesInLimit_compl (hcount : S.Countable)
    (huniv : ∀ σ : List Bool, ∃ x ∈ S, Extends x σ) :
    ¬ ∃ f : Observer, VerifiesInLimit f Sᶜ := by
  rintro ⟨f, hf⟩
  have hGS : IsGδ S := isGδ_of_verifiesInLimit_compl hf
  have hGSc : IsGδ Sᶜ := hcount.isGδ_compl
  have hdS : Dense S := dense_of_extends huniv
  have hdSc : Dense Sᶜ := dense_compl_of_countable hcount
  have hboth : Dense (S ∩ Sᶜ) := Dense.inter_of_Gδ hGS hGSc hdS hdSc
  obtain ⟨x, hx⟩ := hboth.nonempty
  exact hx.2 hx.1

/-- **No limit decision.** Under the same hypotheses, no observer decides in the limit whether
its world is simulated. -/
theorem not_decidesInLimit (hcount : S.Countable)
    (huniv : ∀ σ : List Bool, ∃ x ∈ S, Extends x σ) :
    ¬ ∃ f : Observer, DecidesInLimit f S := by
  rintro ⟨f, hf⟩
  exact not_verifiesInLimit_compl hcount huniv ⟨_, hf.verifies_compl⟩

end SimLab
