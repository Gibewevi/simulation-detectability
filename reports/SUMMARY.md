# Research summary (auto-generated)

Generated: 2026-12-03T03:53:32Z

Next cycle: 2 · roles: {'principal': 'claude', 'contradictor': 'codex', 'formalist': 'codex', 'auditor': 'claude'}

## Cycles

| cycle | Lean | audit | similarity | finished |
|---|---|---|---|---|
| 1 | PASS | ACCEPT | 0% | 2026-12-03T03:21:09Z |

## Model calls (last 24 h)

- claude: 4 calls, 103 min, 0 failed
- codex: 7 calls, 58 min, 0 failed

## Current research state

# Research state

_Last updated: 2026-12-02, Cycle 1. Principal: Codex; formalist: Claude; auditor: Codex._

Can an internal observer distinguish simulation from fundamental reality? Current results establish limitations and discrimination between specified mathematical models. They do not identify either model with physical ontology.

**Main strategic insight**

Universal unavoidable simulation artifacts are refuted within the operational models: exact emulation can produce identical observation laws. Positive results require independently justified restrictions on the host, experimental access, and reliable records. Classical computation alone implies neither local responses nor measurement independence.

Cycle 1 separates two materially different restrictions: an expected total dependence budget permits rare expensive attacks; a sufficiently small dependence budget at every history permits exponential statistical discrimination.

**PROVED (Lean)**

- **T0.1–T0.11:** For a fixed countable stream class reproducing every finite history, neither membership nor nonmembership has finite certificates; nonmembership is not verifiable in the limit; two-sided limit decision is impossible. Membership is verifiable by an unrestricted, potentially noncomputable observer. This includes the Turing-computable stream class.
- **Cycle 1:** `SimLab.Cycle0001.chsh_tv_bound`, in `lean/SimLab/Cycles/C0001.lean`, proves the finite CHSH bound
  \[
  p\le\min\{1,\tfrac34+\Delta\},\qquad
  \Delta=\tfrac14\sum_{x,y}\operatorname{TV}(\mu_{xy},\nu).
  \]
  Here settings are uniform, every conditional hidden-state law \(\mu_{xy}\) and the common reference \(\nu\) is nonnegative and normalized, and responses have the local forms \(A(\lambda,x)\), \(B(\lambda,y)\).
- Supporting results include the probability cap, measurement-independent CHSH bound, and an explicit singleton witness attaining \(p=3/4,\Delta=0\). Attainment at positive dependence is **not** Lean-verified.
- Recorded verification: `lean_ok: true`, first attempt, `AXIOM-AUDIT checked=68 bad=0` for the library; non-author fidelity audit **ACCEPT**. These records were inspected; the gate was not independently rerun during this update.

The CHSH proof is elementary but not tautological: locality supplies the parity obstruction, and normalization supplies the TV estimate and probability cap. Its reference-dependent \(\Delta\) is not automatically an observable dependence parameter.

**PROVED (paper), inherited from the registry**

- **C0.1 and D1.2:** No total computable observer verifies computable-stream membership in the limit. More strongly, eventual acceptance of every computable stream forces eventual acceptance throughout a dense open set.
- **D1.3:** For each \(\eta>0\), a computable observer can eventually accept every computable stream and eventually reject with fair-coin probability at least \(1-\eta\). Approximate probabilistic success differs from exact verification.
- **D1.1:** Uniformly computable finite-alphabet interactive kernels admit exact operational emulation using fresh randomness, unbounded resources, and almost-sure termination of each response.
- **R1–R3 and R1.L7:** Registered paper results concern bounded-memory command-interface simulation, including golden-angle memory growth \(\Theta(T^{1/3})\), resolvent bounds, and Diophantine variants. R3 remains partially audited; R1's novelty claim was withdrawn. Their physical interpretation requires P8.

**Cycle 1 paper candidates — not promoted by the CHSH audit**

The corrected arguments are in `research/cycles/C0001/synthesis.md`. Their scope is separate from the accepted Lean target.

| Candidate | Statement and qualification |
|---|---|
| Positive-dependence sharpness | Four hidden states attain \(p=3/4+d,\Delta=d\) for \(0\le d\le1/4\); larger budgets attain probability one. |
| Exact sequential expected-KL tradeoff | For \(E=\{\sum_{t=1}^nW_t\ge k\}\), \(s=\Pr\{\operatorname{Bin}(n,3/4)\ge k\}\), and \(B\ge0\), \(\sup_{K_n\le B}Q(E)=\max\{a\in[s,1]:d(a\|s)\le B\}\). Requires unrestricted joint setting kernels and the full hidden history. |
| Mean-rate cost and quantum overlap | If \(\bar w\ge3/4\), then \(K_n\ge n\,d(\bar w\|3/4)\). The ideal independent CHSH transcript law is attained at cost \(n\kappa_Q\), where \(w_Q=(2+\sqrt2)/4\) and \(\kappa_Q=d(w_Q\|3/4)\approx0.0462738469\) bits. |
| Minimum dependence compatible with observations | For settings uniform conditional on observable history, \(C_n(R)=\min_{P\in\mathcal L_n}D_{\mathrm{KL}}^{\mathrm{bits}}(R\|P)\), with arbitrary common past information allowed in sequential local laws. This determines minimum compatible cost, not actual hidden cost. |
| Computational lemmas | Efficient conditional transcript sampling suffices for verdict simulation; coin-controlling advice can hardcode acceptance; a specified planting gap implies OWFs; a uniform classical random-oracle DLP reduction survives without oracle-dependent advice. |
| Observational overlap | A shared transcript law forces uniform discrimination errors to satisfy \(\alpha+\beta\ge1\). A central sampler reproduces ideal CHSH without setting dependence by violating local response restrictions. |

Here
\[
K_n=\sum_t\mathbb E_Q D_{\mathrm{KL}}^{\mathrm{bits}}
(r_t(\cdot\mid H_t,\Lambda_t)\|u_4).
\]
It includes setting bias as well as hidden dependence; it equals accumulated conditional mutual information only when settings are uniform conditional on \(H_t\).

For \(k=\lceil nq\rceil\), \(3/4<q<1\), and \(c=d(q\|3/4)\), the candidate budget consequences are:

| Budget | Worst-case threshold-passing probability |
|---|---|
| Fixed expected total \(B>0\) | Asymptotic to \(B/(nc)\); at \(B=0\), exactly the reference tail. |
| Expected total \(\kappa n\) | Converges to \(\min\{1,\kappa/c\}\). |
| Expected single-round cost at most \(\kappa\) at every positive-probability full history | Exactly the binomial tail with parameter \(w_\kappa=\max\{w\in[3/4,1]:d(w\|3/4)\le\kappa\}\). |

Under the last restriction, \(\kappa<\kappa_Q\) permits exponentially small errors against the ideal independent quantum law. At \(\kappa\ge\kappa_Q\), the classes overlap.

**Refuted, withdrawn, or unsupported**

- **REFUTED:** Pointwise optimization over all PPT hosts gives computational detection. At each fixed length, an admissible machine can hardcode a finite response table. Asymptotic claims need one uniform experiment family and adversary-dependent eventual bounds; concrete claims must charge descriptions, advice, preprocessing, and runtime.
- **REFUTED:** Countably many stochastic programs imply countably many output streams. One fair-coin program produces noncomputable streams almost surely. Cycle 0 cannot be transferred by counting stochastic programs.
- **REFUTED:** Uniform marginal settings imply repeated-trial concentration. Reusing one uniform setting forever with \(A=B=0\) gives an empirical win rate of one with probability \(3/4\), for every sample size.
- **REFUTED:** Every useful Bell restriction requires dependence per round to vanish. A sufficiently small positive per-history budget suffices in the candidate analysis.
- **REFUTED:** Unbounded computation collapses every information-access class, or verdict-level simulation implies honest-view simulation.
- **ABANDONED:** “Detection iff faithful randomness or no anticipation.” Uniformity does not prohibit preprocessing; marginal coin faithfulness does not exclude advice correlated with the chosen challenge.
- **NOT ESTABLISHED:** General verifier-leakage attacks, exact bounded-time planting from expected-time samplers, fixed-hash security from random-oracle reductions, or a converse OWF characterization.
- **INSUFFICIENT FORMALIZATION:** An identity for signed arrays does not establish reproduction of probability laws without positivity and normalization.

**Physical hypotheses and modelling gap**

P1–P8 remain registered modelling assumptions with result-specific applicability. P8 retains its bounded-memory command-interface meaning. Proposed additions, still requiring registration, are P9: local host responses; P10: faithful verdicts and records without postselection; P11: a precisely conditioned dependence budget; P12: the specified quantum alternative and resources; P13: explicit computational quantifiers and resource accounting.

None follows from “the universe is computed classically.” Observations can constrain minimum compatible dependence, but cannot certify a small actual dependence cost: the same transcript law also admits a realization with \(K_n=2n\).

**Originality and open questions**

The TV bound and sharpness are **KNOWN**: Emmerson, *Quantum Reports* 8(1), 8 (2026), Theorem 2 and Proposition 5. The quantum KL optimum is **KNOWN** from Hall–Branciard, *Physical Review A* 102, 052228 (2020), with the same numerical statistical-strength value in van Dam–Gill–Grünwald, *IEEE Transactions on Information Theory* 51 (2005).

Grudka et al., *Physical Review Letters* 112, 120401 (2014), supply the single-round information/relative-entropy identity underlying the sequential characterization. The sequential extensions and computational lemmas combine established methods; priority of the complete sequential formulations remains **UNVERIFIED**. No medium or likely-new originality claim survives.

Open problems concern separate setting generators, protocol-specific verifier leakage, and standard-model resistance to joint challenge-and-witness generation. No new result about algorithmic randomness, Chaitin incompleteness, or general self-measurement is established.
