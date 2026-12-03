# Formalization attempt 1 by claude

```lean
import Mathlib

/-!
# Cycle 1 — CHSH winning probability under average total-variation setting dependence

## Informal statement

Let `Λ` be a finite set of hidden states. For every recorded setting pair `(x, y) : Bool × Bool`,
let `μ x y` be a probability law on `Λ`; the hidden state may depend on the settings. Let `ν` be
any setting-independent reference law on `Λ`, and let `A B : Λ → Bool → Bool` be local
deterministic responses: Alice's output `A l x` does not depend on Bob's setting `y`, and Bob's
output `B l y` does not depend on `x`. With the four setting pairs weighted uniformly, the CHSH
winning probability

  `p = (1/4) * ∑_{x,y} ∑_l μ x y l * [A l x ⊕ B l y = x ∧ y]`

satisfies

  `p ≤ min 1 (3/4 + Δ)`,  where  `Δ = (1/4) * ∑_{x,y} TV(μ x y, ν)`  and
  `TV(u, v) = (1/2) * ∑_l |u l - v l|`.

When `Δ = 0` this is the CHSH bound `p ≤ 3/4` for local deterministic models whose hidden
variable is independent of the settings. In general, the amount by which `p` exceeds `3/4` is at
most the average total-variation dependence `Δ` of the hidden state on the settings.

## Formal content

* `chsh_parity`, `chsh_no_perfect_local`, `chsh_local_le_three`: for each hidden state, at most
  three of the four CHSH winning conditions hold. The XOR of the four left-hand sides is `0`;
  the XOR of the four right-hand sides is `1`.
* `sum_mul_le_sum_mul_add_tv`: for normalized `u, v` and `0 ≤ f ≤ 1`,
  `E_u f ≤ E_v f + TV(u, v)`.
* `sum_ref_winInd_le_three`, `winProb_le_one`, `winProb_le_three_quarters_add`, and the target
  theorem `chsh_tv_bound`.
* Sanity checks:
  * `winProb_le_three_quarters_of_independent`: the classical CHSH bound when `μ x y = ν` for
    all settings.
  * `chsh_tv_bound_attained`: the hypotheses can all hold at once, and one hidden state with
    `A = B = false` gives `p = 3/4` with `Δ = 0`.

## Modelling gap

* This is a theorem about finite real arrays satisfying `IsLaw`, not about our Universe.
* Locality is built into the types of `A` and `B`. This is hypothesis P9, proposed in the
  cycle-1 synthesis but not yet registered in `research/HYPOTHESES.md`. Nothing here shows that
  a simulating host obeys it.
* Two more physical premises are needed to apply the theorem, and neither is established here:
  faithful records without post-selection (proposed P10), and a quantified bound on setting
  dependence (proposed P11, which relaxes the registered P7).
* The factor `1/4` encodes uniformly distributed *recorded* setting pairs. It does not assert
  that the hidden state is independent of the settings: that dependence is measured by `Δ`.
* Single round only: no repeated trials, memory, statistics or KL budgets. The sequential
  results of the cycle-1 synthesis are not formalized.
* Finite `Λ` and deterministic responses only. Randomized local responses reduce to this case
  by enlarging `Λ`, but that reduction is not formalized here.
* No quantum mechanics appears, and the Tsirelson value `(2 + √2)/4` is not formalized. Nothing
  here shows that an experiment exceeds `3/4 + Δ`, or that exceeding it identifies a simulation
  or a fundamental reality.
* Sharpness of `3/4 + Δ` for `0 < Δ ≤ 1/4` is not formalized; only attainment at `Δ = 0` is.

## Status and originality

This is known mathematics: the CHSH inequality (J. F. Clauser, M. A. Horne, A. Shimony,
R. A. Holt, Phys. Rev. Lett. 23, 880 (1969)), relaxed by a total-variation measure of setting
dependence. This follows the measurement-dependence literature (e.g. M. J. W. Hall, Phys. Rev.
Lett. 105, 250404 (2010)); whether this exact statement appears there is UNVERIFIED.
Originality: LOW. The argument is elementary, and it does not restate any theorem already
registered for SimLab.
-/

namespace SimLab.Cycle0001

open scoped BigOperators

noncomputable section

variable {Λ : Type*} [Fintype Λ]

/-! ### Definitions (as specified by the cycle-1 synthesis) -/

/-- `p` is a probability law on the finite hidden-state space `Λ`. -/
def IsLaw (p : Λ → ℝ) : Prop :=
  (∀ l, 0 ≤ p l) ∧ (∑ l, p l = 1)

/-- CHSH win indicator at settings `x, y` with outputs `a, b`: it is `1` iff `a ⊕ b = x ∧ y`. -/
def winInd (x y a b : Bool) : ℝ :=
  if Bool.xor a b = (x && y) then 1 else 0

/-- Total-variation distance between two finite real-valued laws. -/
noncomputable def tv (p q : Λ → ℝ) : ℝ :=
  (1 / 2 : ℝ) * ∑ l, |p l - q l|

/-- CHSH winning probability: uniformly weighted recorded setting pairs, setting-conditional
hidden-state laws `μ x y`, and local deterministic responses `A l x`, `B l y`. -/
noncomputable def winProb
    (μ : Bool → Bool → Λ → ℝ)
    (A B : Λ → Bool → Bool) : ℝ :=
  (1 / 4 : ℝ) *
    ∑ x : Bool, ∑ y : Bool, ∑ l,
      μ x y l * winInd x y (A l x) (B l y)

/-- Average total-variation distance of the setting-conditional hidden laws from a
setting-independent reference law `ν`. -/
noncomputable def settingDependence
    (μ : Bool → Bool → Λ → ℝ)
    (ν : Λ → ℝ) : ℝ :=
  (1 / 4 : ℝ) *
    ∑ x : Bool, ∑ y : Bool, tv (μ x y) ν

/-! ### The win indicator takes values in `[0, 1]` -/

theorem winInd_nonneg (x y a b : Bool) : 0 ≤ winInd x y a b := by
  unfold winInd
  split_ifs <;> norm_num

theorem winInd_le_one (x y a b : Bool) : winInd x y a b ≤ 1 := by
  unfold winInd
  split_ifs <;> norm_num

/-! ### Step 1: the CHSH parity obstruction -/

/-- **CHSH parity obstruction (bit level).** No four response bits satisfy all four CHSH
winning conditions: XOR-ing the four left-hand sides gives `false`, XOR-ing the four right-hand
sides gives `true`. -/
theorem chsh_parity (a₀ a₁ b₀ b₁ : Bool) :
    ¬ (Bool.xor a₁ b₁ = (true && true) ∧ Bool.xor a₁ b₀ = (true && false) ∧
        Bool.xor a₀ b₁ = (false && true) ∧ Bool.xor a₀ b₀ = (false && false)) := by
  cases a₀ <;> cases a₁ <;> cases b₀ <;> cases b₁ <;> decide

/-- No local deterministic strategy wins the CHSH game at all four setting pairs. -/
theorem chsh_no_perfect_local (a b : Bool → Bool) :
    ¬ ∀ x y : Bool, Bool.xor (a x) (b y) = (x && y) := fun h =>
  chsh_parity (a false) (a true) (b false) (b true)
    ⟨h true true, h true false, h false true, h false false⟩

/-- For a fixed hidden state, a local deterministic strategy wins at most three of the four
setting pairs. -/
theorem chsh_local_le_three (a b : Bool → Bool) :
    ∑ x : Bool, ∑ y : Bool, winInd x y (a x) (b y) ≤ 3 := by
  have hpar := chsh_parity (a false) (a true) (b false) (b true)
  simp only [Fintype.sum_bool, winInd]
  split_ifs <;>
    (try exact (hpar ⟨by assumption, by assumption, by assumption, by assumption⟩).elim) <;>
    norm_num

/-! ### Step 2: the total-variation expectation inequality -/

/-- For normalized `u, v` and `0 ≤ f ≤ 1`: `∑ u f ≤ ∑ v f + TV(u, v)`. Proof: centre `f` at
`1/2`, use `∑ (u - v) = 0` and `|f - 1/2| ≤ 1/2`. -/
theorem sum_mul_le_sum_mul_add_tv (u v f : Λ → ℝ) (hu : ∑ l, u l = 1) (hv : ∑ l, v l = 1)
    (hf0 : ∀ l, 0 ≤ f l) (hf1 : ∀ l, f l ≤ 1) :
    ∑ l, u l * f l ≤ ∑ l, v l * f l + tv u v := by
  have hpt : ∀ l, u l * f l ≤ v l * f l + 1 / 2 * |u l - v l| + 1 / 2 * (u l - v l) := by
    intro l
    have habs : |f l - 1 / 2| ≤ 1 / 2 :=
      abs_le.mpr ⟨by linarith [hf0 l], by linarith [hf1 l]⟩
    have hprod : (u l - v l) * (f l - 1 / 2) ≤ |u l - v l| * (1 / 2) :=
      calc (u l - v l) * (f l - 1 / 2)
          ≤ |(u l - v l) * (f l - 1 / 2)| := le_abs_self _
        _ = |u l - v l| * |f l - 1 / 2| := abs_mul _ _
        _ ≤ |u l - v l| * (1 / 2) := mul_le_mul_of_nonneg_left habs (abs_nonneg _)
    have hid : u l * f l = v l * f l + (u l - v l) * (f l - 1 / 2) + 1 / 2 * (u l - v l) := by
      ring
    linarith [hprod, hid]
  have hsum : ∑ l, u l * f l ≤ ∑ l, (v l * f l + 1 / 2 * |u l - v l| + 1 / 2 * (u l - v l)) :=
    Finset.sum_le_sum fun l _ => hpt l
  have hsplit : ∑ l, (v l * f l + 1 / 2 * |u l - v l| + 1 / 2 * (u l - v l))
      = ∑ l, v l * f l + 1 / 2 * ∑ l, |u l - v l| + 1 / 2 * (∑ l, u l - ∑ l, v l) := by
    first
      | rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
          Finset.sum_sub_distrib]
        done
      | simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
        done
  have htv : tv u v = 1 / 2 * ∑ l, |u l - v l| := rfl
  linarith [hsum, hsplit, hu, hv, htv]

/-! ### Step 3: averaging the parity bound against the reference law -/

/-- Averaged against a setting-independent law `ν`, the four win indicators sum to at most
`3`. -/
theorem sum_ref_winInd_le_three (ν : Λ → ℝ) (hν : IsLaw ν) (A B : Λ → Bool → Bool) :
    ∑ x : Bool, ∑ y : Bool, ∑ l, ν l * winInd x y (A l x) (B l y) ≤ 3 := by
  have hswap : ∑ x : Bool, ∑ y : Bool, ∑ l, ν l * winInd x y (A l x) (B l y)
      = ∑ l, ν l * ∑ x : Bool, ∑ y : Bool, winInd x y (A l x) (B l y) := by
    calc ∑ x : Bool, ∑ y : Bool, ∑ l, ν l * winInd x y (A l x) (B l y)
        = ∑ x : Bool, ∑ l, ∑ y : Bool, ν l * winInd x y (A l x) (B l y) := by
          refine Finset.sum_congr rfl fun _ _ => ?_
          exact Finset.sum_comm
      _ = ∑ l, ∑ x : Bool, ∑ y : Bool, ν l * winInd x y (A l x) (B l y) := Finset.sum_comm
      _ = ∑ l, ν l * ∑ x : Bool, ∑ y : Bool, winInd x y (A l x) (B l y) := by
          simp only [Finset.mul_sum]
  have hle : ∑ l, ν l * ∑ x : Bool, ∑ y : Bool, winInd x y (A l x) (B l y)
      ≤ ∑ l, ν l * 3 :=
    Finset.sum_le_sum fun l _ =>
      mul_le_mul_of_nonneg_left (chsh_local_le_three (A l) (B l)) (hν.1 l)
  have h3 : ∑ l, ν l * 3 = (∑ l, ν l) * 3 := (Finset.sum_mul Finset.univ ν 3).symm
  linarith [hswap, hle, h3, hν.2]

/-! ### Step 4: the probability cap -/

theorem sum_mul_winInd_le_one (p : Λ → ℝ) (hp : IsLaw p) (x y : Bool)
    (A B : Λ → Bool → Bool) :
    ∑ l, p l * winInd x y (A l x) (B l y) ≤ 1 := by
  have h : ∑ l, p l * winInd x y (A l x) (B l y) ≤ ∑ l, p l :=
    Finset.sum_le_sum fun l _ => mul_le_of_le_one_right (hp.1 l) (winInd_le_one _ _ _ _)
  linarith [h, hp.2]

theorem winProb_le_one (μ : Bool → Bool → Λ → ℝ) (A B : Λ → Bool → Bool)
    (hμ : ∀ x y, IsLaw (μ x y)) :
    winProb μ A B ≤ 1 := by
  have h : ∑ x : Bool, ∑ y : Bool, ∑ l, μ x y l * winInd x y (A l x) (B l y)
      ≤ ∑ x : Bool, ∑ y : Bool, (1 : ℝ) :=
    Finset.sum_le_sum fun x _ => Finset.sum_le_sum fun y _ =>
      sum_mul_winInd_le_one (μ x y) (hμ x y) x y A B
  have h4 : ∑ x : Bool, ∑ y : Bool, (1 : ℝ) = 4 := by
    norm_num [Fintype.sum_bool]
  have hw : winProb μ A B
      = 1 / 4 * ∑ x : Bool, ∑ y : Bool, ∑ l, μ x y l * winInd x y (A l x) (B l y) := rfl
  linarith [h, h4, hw]

/-! ### Step 5: the target theorem -/

theorem winProb_le_three_quarters_add (μ : Bool → Bool → Λ → ℝ) (ν : Λ → ℝ)
    (A B : Λ → Bool → Bool) (hμ : ∀ x y, IsLaw (μ x y)) (hν : IsLaw ν) :
    winProb μ A B ≤ 3 / 4 + settingDependence μ ν := by
  have hxy : ∀ x y, ∑ l, μ x y l * winInd x y (A l x) (B l y)
      ≤ ∑ l, ν l * winInd x y (A l x) (B l y) + tv (μ x y) ν := fun x y =>
    sum_mul_le_sum_mul_add_tv (μ x y) ν (fun l => winInd x y (A l x) (B l y)) (hμ x y).2 hν.2
      (fun _ => winInd_nonneg _ _ _ _) (fun _ => winInd_le_one _ _ _ _)
  have hsum : ∑ x : Bool, ∑ y : Bool, ∑ l, μ x y l * winInd x y (A l x) (B l y)
      ≤ ∑ x : Bool, ∑ y : Bool, (∑ l, ν l * winInd x y (A l x) (B l y) + tv (μ x y) ν) :=
    Finset.sum_le_sum fun x _ => Finset.sum_le_sum fun y _ => hxy x y
  have hsplit :
      ∑ x : Bool, ∑ y : Bool, (∑ l, ν l * winInd x y (A l x) (B l y) + tv (μ x y) ν)
        = ∑ x : Bool, ∑ y : Bool, ∑ l, ν l * winInd x y (A l x) (B l y) +
          ∑ x : Bool, ∑ y : Bool, tv (μ x y) ν := by
    first
      | simp only [Finset.sum_add_distrib]
        done
      | rw [← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun _ _ => Finset.sum_add_distrib
  have h3 := sum_ref_winInd_le_three ν hν A B
  have hw : winProb μ A B
      = 1 / 4 * ∑ x : Bool, ∑ y : Bool, ∑ l, μ x y l * winInd x y (A l x) (B l y) := rfl
  have hd : settingDependence μ ν = 1 / 4 * ∑ x : Bool, ∑ y : Bool, tv (μ x y) ν := rfl
  linarith [hsum, hsplit, h3, hw, hd]

/-- **Target theorem (cycle 1).** CHSH winning probability under average total-variation
setting dependence, including the probability cap. -/
theorem chsh_tv_bound
    (μ : Bool → Bool → Λ → ℝ)
    (ν : Λ → ℝ)
    (A B : Λ → Bool → Bool)
    (hμ : ∀ x y, IsLaw (μ x y))
    (hν : IsLaw ν) :
    winProb μ A B ≤
      min (1 : ℝ)
        ((3 : ℝ) / 4 + settingDependence μ ν) :=
  le_min (winProb_le_one μ A B hμ) (winProb_le_three_quarters_add μ ν A B hμ hν)

/-! ### Sanity checks -/

theorem tv_self (p : Λ → ℝ) : tv p p = 0 := by
  simp [tv]

theorem settingDependence_eq_zero_of_independent (μ : Bool → Bool → Λ → ℝ) (ν : Λ → ℝ)
    (hind : ∀ x y, μ x y = ν) : settingDependence μ ν = 0 := by
  simp [settingDependence, hind, tv_self]

/-- **Classical CHSH bound** (the case `Δ = 0`): if the hidden law does not depend on the
settings, a local deterministic model wins with probability at most `3/4`. -/
theorem winProb_le_three_quarters_of_independent (μ : Bool → Bool → Λ → ℝ) (ν : Λ → ℝ)
    (A B : Λ → Bool → Bool) (hν : IsLaw ν) (hind : ∀ x y, μ x y = ν) :
    winProb μ A B ≤ 3 / 4 := by
  have hμ : ∀ x y, IsLaw (μ x y) := fun x y => by
    rw [hind x y]
    exact hν
  have h := winProb_le_three_quarters_add μ ν A B hμ hν
  have h0 := settingDependence_eq_zero_of_independent μ ν hind
  linarith [h, h0]

/-- **Non-vacuity and attainment at `Δ = 0`.** The hypotheses of `chsh_tv_bound` can all hold at
once, and the bound `min 1 (3/4 + 0) = 3/4` is attained. The witness has one hidden state, a
setting-independent hidden law, and both parties always output `false`. -/
theorem chsh_tv_bound_attained :
    ∃ (μ : Bool → Bool → Unit → ℝ) (ν : Unit → ℝ) (A B : Unit → Bool → Bool),
      (∀ x y, IsLaw (μ x y)) ∧ IsLaw ν ∧ settingDependence μ ν = 0 ∧
        winProb μ A B = 3 / 4 := by
  have hlaw : IsLaw (fun _ : Unit => (1 : ℝ)) := ⟨fun _ => zero_le_one, by simp⟩
  have e₁ : winInd true true false false = 0 := by
    unfold winInd
    exact if_neg (by decide)
  have e₂ : winInd true false false false = 1 := by
    unfold winInd
    exact if_pos (by decide)
  have e₃ : winInd false true false false = 1 := by
    unfold winInd
    exact if_pos (by decide)
  have e₄ : winInd false false false false = 1 := by
    unfold winInd
    exact if_pos (by decide)
  refine ⟨fun _ _ _ => 1, fun _ => 1, fun _ _ => false, fun _ _ => false,
    fun _ _ => hlaw, hlaw, ?_, ?_⟩
  · simp [settingDependence, tv]
  · simp only [winProb, Fintype.sum_bool, Fintype.sum_unique, e₁, e₂, e₃, e₄]
    norm_num

end

end SimLab.Cycle0001
```

## Correspondence

| Lean | Informal claim (cycle-1 synthesis, Result 1, upper bound) |
|---|---|
| `IsLaw p` | `p` is a probability vector on the finite hidden space `Λ`. |
| `winInd x y a b` | Win indicator `1[a ⊕ b = x·y]` (`Bool.xor`, with `&&` as the product). |
| `tv p q` | `TV(p,q) = ½ Σ_λ \|p(λ) − q(λ)\|`. |
| `winProb μ A B` | `p = ¼ Σ_{x,y} Σ_λ μ_{xy}(λ) w_{xy}(λ)`: uniform recorded settings, hidden laws conditional on the settings, local deterministic responses. Locality (proposed P9) is built into the types of `A` and `B`. |
| `settingDependence μ ν` | `Δ = ¼ Σ_{x,y} TV(μ_{xy}, ν)`. |
| `chsh_parity`, `chsh_no_perfect_local`, `chsh_local_le_three` | Proof step 1: the four CHSH equations cannot all hold, so `Σ_{x,y} w_{xy}(λ) ≤ 3` for every λ. |
| `sum_mul_le_sum_mul_add_tv` | Proof step 2: `Σ_λ (u − v) f ≤ TV(u,v)` for normalized `u, v` and `0 ≤ f ≤ 1`. |
| `sum_ref_winInd_le_three` | Proof step 3: `Σ_{x,y} E_ν w_{xy} ≤ 3`. |
| `winProb_le_one` | Proof step 4: `p ≤ 1`. |
| `winProb_le_three_quarters_add` | `p ≤ 3/4 + Δ`. |
| **`chsh_tv_bound`** | **Target:** `p ≤ min{1, 3/4 + Δ}`. The five definitions and this statement are copied unchanged from the synthesis. |
| `winProb_le_three_quarters_of_independent` | The `Δ = 0` case, i.e. the classical CHSH bound. It follows directly from the target and is trivial once the target holds. |
| `chsh_tv_bound_attained` | Non-vacuity: the hypotheses can all hold at once. One hidden state with `A = B = false` gives `p = 3/4` and `Δ = 0`, so the bound is reached. |

- **The hypotheses do not assume the conclusion.** `hμ` and `hν` only require nonnegativity and normalization; they say nothing about win probabilities. Measurement independence (P7) is not assumed; how far it is violated is measured by `Δ`.
- **Not captured:**
  - sharpness for `0 < Δ ≤ 1/4`;
  - randomized responses;
  - repeated rounds and the KL results;
  - the Tsirelson value;
  - any physical reading. Proposed P9–P11 remain premises, not results.
- **Verification status: not compiled.** This run had no shell, so I could not run `lake build` or `python scripts/check_lean.py`.
  - I checked every Mathlib and core name used against the pinned sources: `lean/.lake/packages/mathlib` and toolchain `v4.36.0`.
  - In this Mathlib version, `norm_num` does not fail when it makes no progress or reduces a goal to `False`. The proofs therefore never rely on it to trigger a fallback, and each fallback ends with `done`.
  - The 16-case CHSH check uses `decide` and `split_ifs`, so it does not depend on `simp` evaluating `Bool.xor`.
  - None of this should be registered as **PROVED (Lean)** until the gate passes and the other researcher has audited it.
- **Wiring.** The file imports only `Mathlib`, so `lean/SimLab.lean` needs the line `import SimLab.Cycles.C0001`. Importing `SimLab` from this file instead would create an import cycle.

## Lean gate: PASS
```
SimLab/Cycles/C0001.lean:173:8: warning: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
SimLab/Cycles/C0001.lean:174:8: warning: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
SimLab/Cycles/C0001.lean:172:8: warning: Unused tactic linter: there are no goals left for `done`.

Note: This linter can be disabled with `set_option linter.unusedTactic false`
SimLab/Cycles/C0001.lean:173:8: warning: Unused tactic linter: `simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]` is never executed.

Note: This linter can be disabled with `set_option linter.unusedTactic false`
SimLab/Cycles/C0001.lean:174:8: warning: Unused tactic linter: `done` is never executed.

Note: This linter can be disabled with `set_option linter.unusedTactic false`
SimLab/Cycles/C0001.lean:241:8: warning: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
SimLab/Cycles/C0001.lean:242:8: warning: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
SimLab/Cycles/C0001.lean:240:8: warning: Unused tactic linter: there are no goals left for `done`.

Note: This linter can be disabled with `set_option linter.unusedTactic false`
SimLab/Cycles/C0001.lean:241:8: warning: Unused tactic linter: `rw [← Finset.sum_add_distrib]` is never executed.

Note: This linter can be disabled with `set_option linter.unusedTactic false`
SimLab/Cycles/C0001.lean:242:8: warning: Unused tactic linter: `exact Finset.sum_congr rfl fun _ _ => Finset.sum_add_distrib` is never executed.

Note: This linter can be disabled with `set_option linter.unusedTactic false`
SimLab/Cycles/C0001.lean:293:10: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
SimLab/Cycles/C0001.lean:296:10: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
SimLab/Cycles/C0001.lean:299:10: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
SimLab/Cycles/C0001.lean:302:10: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲

```
