import SimLab.Detectability

/-!
# The positive side: every countable simulator class is verifiable in the limit

Given an enumeration `e : ℕ → Obs` of the simulable streams, the *mind-change observer*
conjectures the least index `i ≤ |σ|` whose stream is compatible with the history `σ`,
and answers `true` exactly when this conjecture did not change at the last step.

If the world is `e j` (with `j` minimal), every earlier candidate is eventually refuted, the
conjecture stabilises on `j`, and the observer eventually always says `true`.
If the world is not enumerated, the conjecture can never stabilise (a stable conjecture `c`
would be compatible with arbitrarily long histories, forcing `e c` to equal the world).

This observer is in general **not computable** (it needs an enumeration of `S`, and for
`S = computable streams` such an enumeration is not computable). Whether a *computable*
observer can verify "simulated" in the limit is recorded as an open task.
-/

namespace SimLab

open Filter Set

noncomputable section

open Classical in
/-- Least index `i ≤ |σ|` such that `e i` is compatible with `σ` (or `|σ|+1` if none). -/
def firstIdx (e : ℕ → Obs) (σ : List Bool) : ℕ :=
  if h : ∃ i, i ≤ σ.length ∧ Extends (e i) σ then Nat.find h else σ.length + 1

/-- The mind-change observer: `true` iff the current conjecture did not change at this step. -/
def mindChangeObserver (e : ℕ → Obs) : Observer :=
  fun σ => decide (firstIdx e σ = firstIdx e σ.dropLast)

theorem hist_succ_dropLast (x : Obs) (n : ℕ) : (hist x (n + 1)).dropLast = hist x n := by
  apply List.ext_getElem (by simp)
  intro i h1 h2
  rw [List.getElem_dropLast]
  simp only [hist, List.getElem_ofFn]

theorem extends_hist_iff (y x : Obs) (n : ℕ) :
    Extends y (hist x n) ↔ ∀ j < n, y j = x j := by
  unfold Extends
  rw [length_hist]
  exact hist_eq_iff

variable (e : ℕ → Obs)

theorem firstIdx_spec {σ : List Bool} {c : ℕ} (hc : firstIdx e σ = c) (hle : c ≤ σ.length) :
    Extends (e c) σ ∧ ∀ i < c, ¬ Extends (e i) σ := by
  classical
  unfold firstIdx at hc
  split_ifs at hc with h
  · subst hc
    refine ⟨(Nat.find_spec h).2, fun i hi hi' => Nat.find_min h hi ⟨?_, hi'⟩⟩
    exact le_trans hi.le (Nat.find_spec h).1
  · omega

theorem firstIdx_eq {σ : List Bool} {c : ℕ} (hle : c ≤ σ.length) (hc : Extends (e c) σ)
    (hmin : ∀ i < c, ¬ Extends (e i) σ) : firstIdx e σ = c := by
  classical
  have h : ∃ i, i ≤ σ.length ∧ Extends (e i) σ := ⟨c, hle, hc⟩
  unfold firstIdx
  simp only [h, ↓reduceDIte]
  rw [Nat.find_eq_iff]
  exact ⟨⟨hle, hc⟩, fun i hi hi' => hmin i hi hi'.2⟩

/-- The mind-change observer verifies `range e` in the limit. -/
theorem mindChange_verifies : VerifiesInLimit (mindChangeObserver e) (Set.range e) := by
  classical
  intro x
  constructor
  · intro hx
    have hex : ∃ j, e j = x := hx
    have hej : e (Nat.find hex) = x := Nat.find_spec hex
    have hlt : ∀ i < Nat.find hex, e i ≠ x := fun i hi => Nat.find_min hex hi
    -- every earlier candidate is eventually refuted by the data
    have hev : ∀ᶠ n in atTop, ∀ i ∈ Finset.range (Nat.find hex), ¬ Extends (e i) (hist x n) := by
      rw [Filter.eventually_all_finset]
      intro i hi
      have hne := hlt i (Finset.mem_range.1 hi)
      obtain ⟨m, hm⟩ : ∃ m, e i m ≠ x m := by
        by_contra hcon
        push Not at hcon
        exact hne (funext hcon)
      filter_upwards [eventually_gt_atTop m] with n hn hext
      exact hm ((extends_hist_iff _ _ _).1 hext m hn)
    have hK : ∀ᶠ n in atTop, firstIdx e (hist x n) = Nat.find hex := by
      filter_upwards [hev, eventually_ge_atTop (Nat.find hex)] with n hn hjn
      apply firstIdx_eq
      · simpa using hjn
      · rw [hej]
        exact (extends_hist_iff _ _ _).2 fun _ _ => rfl
      · intro i hi
        exact hn i (Finset.mem_range.2 hi)
    obtain ⟨N, hN⟩ := eventually_atTop.1 hK
    rw [eventually_atTop]
    refine ⟨N + 1, fun n hn => ?_⟩
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    simp only [mindChangeObserver, hist_succ_dropLast, decide_eq_true_eq]
    rw [hN (m + 1) (by omega), hN m (by omega)]
  · intro h
    obtain ⟨N, hN⟩ := eventually_atTop.1 h
    have hstep : ∀ n ≥ N, firstIdx e (hist x (n + 1)) = firstIdx e (hist x n) := by
      intro n hn
      have := hN (n + 1) (by omega)
      simpa [mindChangeObserver, hist_succ_dropLast] using this
    have hconst : ∀ n ≥ N, firstIdx e (hist x n) = firstIdx e (hist x N) := by
      intro n hn
      induction n, hn using Nat.le_induction with
      | base => rfl
      | succ n hn ih => rw [hstep n hn, ih]
    refine ⟨firstIdx e (hist x N), funext fun m => ?_⟩
    have hnN : N ≤ max (max N (firstIdx e (hist x N))) (m + 1) :=
      le_trans (le_max_left _ _) (le_max_left _ _)
    have hcn : firstIdx e (hist x N) ≤ max (max N (firstIdx e (hist x N))) (m + 1) :=
      le_trans (le_max_right _ _) (le_max_left _ _)
    have hmn : m < max (max N (firstIdx e (hist x N))) (m + 1) :=
      lt_of_lt_of_le (Nat.lt_succ_self m) (le_max_right _ _)
    have hspec := firstIdx_spec e (hconst _ hnN) (by rw [length_hist]; exact hcn)
    exact (extends_hist_iff _ _ _).1 hspec.1 m hmn

end

/-- **Positive theorem.** Every countable class of streams is verifiable in the limit by some
(possibly non-computable) observer. -/
theorem exists_verifiesInLimit_of_countable {S : Set Obs} (hS : S.Countable) :
    ∃ f : Observer, VerifiesInLimit f S := by
  rcases S.eq_empty_or_nonempty with rfl | hne
  · refine ⟨fun _ => false, fun x => ?_⟩
    simp only [Set.mem_empty_iff_false, Bool.false_eq_true, false_iff, eventually_atTop]
    push Not
    exact fun n => ⟨n, le_rfl, trivial⟩
  · obtain ⟨e, rfl⟩ := hS.exists_eq_range hne
    exact ⟨mindChangeObserver e, mindChange_verifies e⟩

/-- **Asymmetry theorem (abstract form).** For a countable class `S` that reproduces every finite
history: "simulated" (`S`) is verifiable in the limit, "fundamental" (`Sᶜ`) is not, the question
is not decidable in the limit, and no finite history certifies either hypothesis. -/
theorem asymmetry {S : Set Obs} (hcount : S.Countable)
    (huniv : ∀ σ : List Bool, ∃ x ∈ S, Extends x σ) :
    (∃ f : Observer, VerifiesInLimit f S) ∧
    (¬ ∃ f : Observer, VerifiesInLimit f Sᶜ) ∧
    (¬ ∃ f : Observer, DecidesInLimit f S) ∧
    (∀ σ, ¬ Certifies σ S) ∧
    (∀ σ, ¬ Certifies σ Sᶜ) :=
  ⟨exists_verifiesInLimit_of_countable hcount,
   not_verifiesInLimit_compl hcount huniv,
   not_decidesInLimit hcount huniv,
   no_certificate_simulated hcount,
   no_certificate_fundamental huniv⟩

end SimLab
