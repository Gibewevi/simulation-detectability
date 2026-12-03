# Cycle 1 — audit by codex

## Fidelity

**The formalization faithfully proves the selected statement, including the probability cap.** The definitions and target signature match the specification. The compilation status and `AXIOM-AUDIT checked=68 bad=0` are supplied results; I did not independently rerun the gate.

| Definition or proof component | Audit |
|---|---|
| `IsLaw` | Exactly nonnegativity and total mass one over the entire finite hidden-state space. No conclusion is embedded. |
| `winInd` | Correct CHSH predicate: output XOR equals setting AND. Its values are real numbers zero and one. |
| `tv` | Correct finite total variation, including the essential factor `1/2`. |
| `winProb` | Correct uniformly weighted sum over all four setting pairs and all hidden states. The factor `1/4` is real division. |
| `settingDependence` | Exactly the average of the four TV distances to the same reference law. |
| `winInd_nonneg`, `winInd_le_one` | Correct elementary indicator bounds. |
| `chsh_parity` | Exhausts all sixteen assignments of the four local response bits and excludes simultaneous satisfaction of all four winning conditions. Ordinary `decide` supplies a checked proof. |
| `chsh_no_perfect_local` | Correctly specializes a purported universally winning strategy to the four contradictory conditions. |
| `chsh_local_le_three` | Expands the four indicators, excludes the all-winning branch using parity, and bounds every remaining branch by three. |
| `sum_mul_le_sum_mul_add_tv` | Correct centering argument: `|f − 1/2| ≤ 1/2`, followed by cancellation of `∑(u − v)`. The correction is precisely TV, with no missing factor of two. |
| `sum_ref_winInd_le_three` | Correctly exchanges finite sums, factors out the common reference weight, and uses its nonnegativity and normalization. |
| `sum_mul_winInd_le_one`, `winProb_le_one` | Correctly obtain each conditional probability bound from nonnegative weights and indicators at most one, then average the four bounds. |
| `winProb_le_three_quarters_add` | Applies the TV estimate separately at each setting pair, sums, and divides by four. The result is exactly `3/4 + settingDependence μ ν`. |
| `chsh_tv_bound` | `le_min` correctly combines the independently proved probability cap and CHSH–TV bound. |
| `tv_self`, `settingDependence_eq_zero_of_independent` | Correct zero-distance simplifications. |
| `winProb_le_three_quarters_of_independent` | Correctly reconstructs the conditional-law hypotheses from the common law and substitutes zero dependence. |
| `chsh_tv_bound_attained` | Supplies an actual normalized singleton model. Constant-false responses win at exactly three settings, giving `Δ = 0` and probability `3/4`. |

The TV helper does not require nonnegative `u` and `v`. This is a valid strengthening: its algebra needs equal total mass and a bounded test function. Nonnegativity is used where required in the reference averaging and probability-cap arguments.

## Hidden strength or vacuity of hypotheses

- **No circularity:** neither `hμ` nor `hν` assumes a CHSH bound, small dependence, or the conclusion.
- **Nonvacuity:** if `Λ` is empty, normalization is impossible, so that particular instance has contradictory premises. The explicit `Unit` witness establishes substantive nonempty instances. No additional `Nonempty Λ` hypothesis is needed.
- **Consistent probability interpretation:** any family satisfying `hμ` defines a joint law
  \[
  P(X=x,Y=y,L=l)=\tfrac14\mu(x,y,l).
  \]
  Thus the four conditional laws require no additional compatibility assumption.
- **Locality is conditional on the hidden state:** the response types exclude direct dependence on the remote setting. They do not prevent indirect dependence through setting-dependent hidden states, or imply observed no-signalling. This matches the intended relaxation.
- **The reference is arbitrary:** `ν` need not equal the hidden-state marginal or minimize average TV. Consequently, `settingDependence μ ν` is a reference-dependent distance, not automatically an intrinsic or experimentally measurable dependence parameter. A poor reference can weaken the bound.
- **Scope restrictions are explicit:** finiteness, deterministic responses, and uniform setting weights match the target. Arbitrary real weights and `noncomputable` definitions impose no computational resource restriction.

The modelling gap remains substantial: the theorem does not establish physical locality, faithful records, an observable upper bound on dependence, or any distinction between simulation and fundamental reality. P10 and a numerical P11 dependence budget are premises for a subsequent experimental interpretation, not additional assumptions secretly used in this algebraic proof.

## Triviality assessment

**Elementary and known, but not tautological.** The substantive ingredients are the local parity obstruction and the TV perturbation estimate. The final `le_min` step and probability cap are routine.

For `Δ < 1/4`, the conclusion restricts winning probability below one. For `Δ ≥ 1/4`, it reduces to the ordinary probability cap; that loss of discriminatory power is correctly represented.

Locality does real work. If Bob could directly access Alice’s setting, choosing \(a=0\) and \(b=x\land y\) would win every round even with a singleton, setting-independent hidden state. The formal response type excludes precisely that strategy.

Originality is **LOW**: this combines classical CHSH mathematics—Clauser, Horne, Shimony and Holt, *Physical Review Letters* **23**, 880 (1969)—with a standard TV expectation inequality. Hall, *Physical Review Letters* **105**, 250404 (2010), provides relevant measurement-dependence context; attribution of this exact formulation remains **UNVERIFIED**, as stated.

## Required changes (if any)

**None to the selected theorem or proof.**

For later physical applications, register the proposed P9–P11 hypotheses and justify any claimed experimental bound on `Δ`. The unformalized randomized-response reduction, positive-dependence sharpness, and statistical extensions are outside this target and do not block acceptance.

VERDICT: ACCEPT
