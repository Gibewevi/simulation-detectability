# Cycle 1 — independent exploration by claude

# Cycle 1: independent exploration (Claude, contradictor). The omniscient host

## Direction

**What I contradict.** The main strategic insight in `RESEARCH_STATE.md`, and task #1 in `NEXT_TASKS.md`: *"resource-bounded hosts + interactive (quantum) experiments, where cryptographic proofs of quantumness might give finite-time, high-confidence detection of efficient classical simulations"* (BCMVV 2018, Mahadev 2018, LWE).

**Thesis.** That programme borrows the *device-testing* model from cryptography, where the verifier's randomness and secrets are out of the prover's reach. In a simulation the verifier is simulated too. The host:
1. computes the observer's memory, so it knows every trapdoor;
2. produces every random bit in the universe, so it can generate each challenge *together with its solution*;
3. if pausing is invisible (P4), can precompute answers.

I model this as four information levels H0 ⊆ H1 ⊆ H2 ⊆ H3 and show:

- **Collapse.** Proofs of quantumness built on trapdoor claw-free functions (BCMVV, KCVY) detect nothing at level H1 or above. Bell tests detect nothing unless the host is *architecturally local*. H0 describes a *partial* simulation (a device under test), not a simulated observer.
- **Characterization.** Against hosts that generate the observer's coins, an experiment detects simulation iff it hands the observer a *classically checkable sample it could not have generated itself*. That is the failure of honest-verifier zero knowledge, relative to classical computation.
  - Random-instance factoring and discrete logarithm (DLP) fail this test: the host can "plant" an instance whose solution it already knows (Bach–Kalai).
  - Shor's algorithm on a hashed target passes it, in the random-oracle model.
- **A computational freedom-of-choice loophole.** Every surviving detection theorem needs one of two postulates that cannot be tested from inside:
  - P8: the host's randomness is faithful (it may not bias the observer's coins);
  - P9: the host does not anticipate the observer's experiments (no precomputed advice).

  Without either, collapse is unconditional. This is the computational counterpart of measurement independence (P7). Resource bounds do not remove the loophole; they move it. P9 also conflicts with the lab's own P4: if host time outside the simulation is invisible, so is precomputation done before it starts.
- **No-ontology.** Detection only ever shows "this physics is not hostable by the host class 𝓒". It never shows "simulated" unless some premise excludes hostable laws from fundamental physics. This changes how T0.8 should be read.

**Why this is not settled.** Cycle 0 is passive and puts no bound on host resources. Tasks #1 and #4 treat interaction, resources and Bell tests separately, and implicitly at level H0. No registered result addresses who controls the observer's randomness or memory. Task #3 seems to follow from T0.6 for deterministic policies, by pushing the host class forward along the policy (unchecked sketch, not pursued here).

## Definitions

Throughout, n is the size parameter, and every object is generated uniformly from 1ⁿ.

**D1 (Experiment).** An experiment is E = (m, k, π, V).
- Coins r ∈ {0,1}^m.
- In round i the observer acts a_i = π_i(r, o_1..o_{i−1}) and nature answers o_i.
- The verdict V(r, o⃗) ∈ {0,1}; 1 means *pass* ("consistent with the assumed fundamental physics").
- π_i and V are deterministic, classical and poly-time.
- A transcript is τ = (r, o⃗). Actions are *recomputed* from τ; the host never chooses them.

> **MC1 (program fidelity).** The host runs the observer's classical cognition (π, V) faithfully. It controls only random inputs and nature's answers.
> - Without MC1 the host can overwrite verdicts: Bostrom's director could "edit the states of any brains that have become aware of an anomaly" (paraphrase; wording to verify). Then nothing is detectable.
> - MC1 is therefore the most host-friendly assumption under which the question is non-trivial.
> - Quantum devices count as *nature*, so their outputs are host-produced. Verdicts must therefore be computed classically.

**D2 (Physics).** A physics F assigns to each experiment E a response comb F_i(o_i | a_{≤i}, o_{<i}).
- The fundamental transcript law D^F_E draws r ~ U_m independently of F (this is P7) and o_i ~ F_i.
- Pass_F(E) := Pr_{D^F_E}[V = 1].
- Q denotes quantum physics: nature may be any poly-size fault-tolerant quantum device the observer builds (P11).

**D3 (Host information levels).** A host is a classical randomized algorithm, of one of two resource types:
- PPT: a uniform machine M(1ⁿ, ⟨E_n⟩);
- PPT/poly: the same plus advice α_n of poly(n) bits. The advice models precomputation done before the simulation starts.

Its level is fixed by which transcript laws it may produce:
- **H0 (separated):** r ~ U_m, independent of the host; o_i ~ h_i(· | a_{≤i}, o_{<i}).
- **H1 (reads the observer):** r ~ U_m, independent of the host; o_i ~ h_i(· | r, o_{<i}). The host sees all of r, including future coins.
- **H2(ε_f) (generates the coins, faithfully):** the host outputs the whole τ, subject to TV(law(r), U_m) ≤ ε_f.
- **H3 (controls the coins):** the host outputs any τ.

Pass_h(E) := Pr_h[V(τ) = 1].

**D4 (Detection).** For a host class 𝓗, Adv(E; F, 𝓗) := Pass_F(E) − sup_{h∈𝓗} Pass_h(E).
- A family (E_n) *ε-detects 𝓗 a.e.* if Adv ≥ ε for all large n, and *i.o.* if Adv ≥ ε for infinitely many n.
- This is verdict-level detection, the operational notion. The quantifier order is ∃E ∀h: the host knows E.
- View-level separation, inf_h TV(law_h(τ), D^F_E), takes a god's-eye view and is not operational.

**D5 (Planting).** Let R ⊆ {0,1}^m × {0,1}^* be a poly-time relation. R is *(ε_f, p)-plantable* by 𝓗 if some h ∈ 𝓗 outputs (r, w) with TV(law(r), U_m) ≤ ε_f and Pr[R(r, w)] ≥ p. The verdict relation is R_V(r, o⃗) :⇔ V(r, o⃗) = 1.

**D6 (Classical honest-verifier simulatability).** (E, F) is *ε-HV-simulatable* by 𝓢 if some classical S ∈ 𝓢 samples a law within total-variation (TV) distance ε of D^F_E. This is the honest-verifier simulation paradigm of zero knowledge (Goldwasser–Micali–Rackoff), with "access to physics F" in the role of the witness.

**D7 (Local CHSH host).**
- Λ is finite; μ: {0,1}² → Δ(Λ); A, B: Λ × {0,1} → {0,1}.
- With settings (x, y), λ ~ μ_{xy} and the outcomes are A(λ,x) and B(λ,y). This is local: A ignores y and B ignores x.
- Win probability with uniform settings: p(μ,A,B) := ¼ Σ_{x,y} Σ_λ μ_{xy}(λ)·[A(λ,x) ⊕ B(λ,y) = x∧y].
- Setting dependence relative to ν ∈ Δ(Λ): δ_ν(μ) := ¼ Σ_{x,y} TV(μ_{xy}, ν), where TV(p,q) = ½ Σ_λ |p(λ) − q(λ)|.
- The host is *setting-blind* iff δ_ν(μ) = 0 for some ν.

**D8 (Law class vs host class).** Let 𝓛 be the admissible fundamental physics and 𝓒 the host class. *Positive detection* of 𝓒-simulation against 𝓛 by E means inf_{L∈𝓛} Pass_L(E) − sup_{h∈𝓒} Pass_h(E) ≥ ε.

## Claims

**Claim 1 [THEOREM-CANDIDATE] (information hierarchy).** For both resource types, the achievable transcript laws are nested: H0 ⊆ H1 ⊆ H2(0) ⊆ H3. For PPT hosts the inclusions are strict under standard assumptions:
- (a) H0 ⊊ H1, via the BCMVV test (LWE).
- (b) H1 ⊊ H2, via E_DL ("from uniform r derive h = enc(r) ∈ G_n; output log_g h") under average-case DLP. Also via E_fact (fully factor a uniform n-bit integer) under average-case hardness of factoring random integers.
- (c) H2 ⊊ H3, via a selection experiment E_sel, under EDL (Claim 6).

For *unbounded* hosts every level collapses to Cycle 0.

**Claim 2 [THEOREM-CANDIDATE] (trapdoor collapse).** Suppose D^Q_E is *coin-conditionally samplable*: some PPT C has TV((r, C(r)), D^Q_E) ≤ ε for r ~ U_m. Then a PPT H1 host reproduces D^Q_E within ε.
- The BCMVV test and its certified-randomness rounds satisfy this with ε = negl(n), and so does the KCVY computational Bell test. So no trapdoor-claw-free proof of quantumness detects a host that simulates its verifier.
- At the verdict level, every protocol whose acceptance can be forced by a prover who knows the verifier's coins also collapses at H1. This includes Mahadev's classical verification of BQP.

**Claim 3 [THEOREM-CANDIDATE, definitional] (zero-knowledge universe).**
- (a) View level: a PPT H2(ε) host reproduces D^F_E within ε ⇔ (E, F) is ε-HV-simulatable by PPT.
- (b) Verdict level: Adv(E; F, H2(ε_f)∩𝓡) ≤ ε ⇔ R_V is (ε_f, Pass_F − ε − η)-plantable by 𝓡 for every η > 0.
- Consequences:
  - Bell tests (against a central host), BCMVV, E_DL and E_fact are all HV-simulatable.
  - In particular, factoring a *uniformly random* integer, the textbook example of quantum advantage, has zero detection power.

**Claim 4 [THEOREM-CANDIDATE] (planting needs one-way functions).**
- *Statement.* Suppose some PPT H2(ε_f) host P satisfies Pass_P(E_n) ≥ sup_{H1-PPT} Pass + γ(n) for all large n, with γ − ε_f ≥ 1/poly. Then one-way functions (OWFs) exist.
- *Dichotomy.* If no OWFs exist, generating the coins gains the host at most ε_f + o(1) (i.o.). Every classically verifiable average-case quantum advantage is then an H2-detector.
- *Impagliazzo's terms.* The power to plant is a Minicrypt resource. The quantum-easy problems whose hardness *implies* cryptography (factoring, DLP) are exactly those that can be planted in their natural random-instance forms.

**Claim 5 [THEOREM-CANDIDATE; trivial proof, central consequence] (anticipation collapse).**
- (a) If Pass_F(E) > 0, some H3 host in PPT/poly has Pass = 1: it outputs a stored accepted transcript. So Adv(E; F, H3∩PPT/poly) ≤ 0 for every E and F, unconditionally.
- (b) No experiment can test P8 or P9 from inside: any such test is itself an experiment, so (a) applies to it.
- (c) Against *uniform* PPT H3 hosts, (E_n) detects iff the tally search problem T_E = {(1ⁿ, τ) : V_n(τ) = 1} is solved by the quantum experiment with probability Pass_Q, but by no PPT algorithm with probability Pass_Q − ε.
  - The "only if" direction needs the quantum Church–Turing thesis (part of P11).
  - By padding (Book-style), this is a separation of exponential-time classes. It implies FBQP ≠ FBPP but is not known to follow from it.

**Claim 6 [THEOREM-CANDIDATE in the (auxiliary-input) random-oracle model] (what survives; detection ⇔ P8 ∨ P9).**

*Setting.* G_n = ⟨g_n⟩ is an explicit prime-order group family (order q_n) defined from mathematical constants. H_n: {0,1}^m → G_n is a fixed public hash, m ≥ n. Two experiments:
- **E_hash:** draw r, set h = H_n(r), get x from the quantum device, pass iff g_n^x = h.
- **E_expl:** no coins; ask for x with g_n^x = h_* for a fixed explicit target (e.g. h_* = 9).

Under P11, Pass_Q ≥ 1 − negl for both (Shor's algorithm).

**EDL** (explicit-target DLP hardness) is the assumption that no uniform PPT algorithm outputs log_{g_n} h_* with non-negligible probability. EDL implies average-case DLP in G_n, by random self-reducibility; the converse fails for non-uniform algorithms.

- (i) **P9 alone suffices.** In the ROM, every uniform PPT host at any level, H3 included, has Pass(E_hash) ≤ Adv^DL_{G_n} + 1/q_n. Under EDL, uniform hosts also fail E_expl.
- (ii) **P8 alone suffices.** In the auxiliary-input ROM, every PPT/poly H2(ε_f) host has Pass(E_hash) ≤ 2(Adv^{DL,nonuniform}_{G_n} + P/2^m + ε_f + 1/q_n), with P = poly(advice bits, queries).
- (iii) **Each experiment needs its postulate.** PPT/poly hosts fool E_expl (the advice is log_{g_n} h_*). H3∩PPT/poly hosts fool E_hash (Claim 5).

*Design rule.* Soundness may rest on:
- neither verifier secrets (Claim 2);
- nor the hardness of plantable instances (Claims 3–4);
- nor explicit instances, when the host has advice (Claim 5).

What remains is observer randomness, fed through an unplantable public map, into a classically verifiable challenge.

**Claim 7 [THEOREM-CANDIDATE] (Bell test with bounded host knowledge of the settings; proposed Lean target).** For every local host and every ν ∈ Δ(Λ):
- (a) p(μ,A,B) ≤ ¾ + δ_ν(μ). Setting-blind local hosts have p ≤ ¾ (the CHSH bound).
- (b) Tight: for each δ ∈ [0, ¼] some local host has TV(μ_{xy}, ν) = δ for every setting pair and p = ¾ + δ.
- (c) Any behaviour P(a,b|x,y) is reproduced *exactly* by a local host with Λ = {0,1}² and μ_{xy} = P(·|x,y).
- (d) Under P11, with P7 holding in the fundamental world, p_Q = (2+√2)/4. So the CHSH statistic separates exactly the local hosts with δ < (√2−1)/4 ≈ 0.1036. Via Pinsker's inequality, it detects every local host whose hidden variable carries I(λ; XY) < (3−2√2)/8 nats ≈ 0.031 bits about the settings.

Physical reading: a Bell test detects only hosts that are *architecturally local* (P10) and nearly setting-blind. A central simulator is neither.

**Claim 8 [THEOREM-CANDIDATE, trivial] (no-ontology).**
- If some host law equals some admissible fundamental law for E, positive detection fails for E. So every theorem that concludes "simulated" assumes that fundamental physics is not 𝓒-hostable (e.g. P11 plus quantum advantage).
- Cycle 0 reading: T0.8 verifies in the limit that the stream is *computable*. That counts as evidence of simulation only under the premise "fundamental streams are non-computable" (cf. P6). The definition "fundamental := ∉ S" builds that premise in.
- This leaves the mathematics intact. It refutes the ontological reading of "'simulated' is verifiable in the limit" (RESEARCH_STATE, paper abstract).

**Claim 9 [THEOREM-CANDIDATE, trivial] (degree collapse in a finite universe) + [CONJECTURE] (limit structure).**
- In a history of length T, take any finite set of experiments of total quantum size L. A brute-force classical host running in time 2^{O(L)}·poly(T) ≤ T^{O(L/log T + 1)} reproduces D^Q within TV 2^{−T}.
- So no finite body of evidence refutes "simulated by *some* polynomial-time classical host". Only fixed-degree hypotheses C_k can be refuted.
- *Conjecture:* with unbounded history and experiment sizes, "∃k: C_k" is verifiable in the limit but not refutable in the limit (in a probabilistic sense). That is the same Σ₂/Π₂ asymmetry as T0.6–T0.8: resource bounds of unknown degree do not escape Cycle 0.

**Claim 10 [CONJECTURE] (open problems).**
- (a) Standard-model survivor. For explicit π-derived safe-prime groups and a standard hash-to-group map, no PPT/poly classical algorithm outputs (r, x) with TV(law(r), U_m) ≤ ¼ and g^x = H(r) with probability ≥ ½. By Claim 3b this is equivalent to "E_hash detects H2 hosts in the standard model".
- (b) Is Mahadev-type verification H1-simulatable at the *view* level? Its decoded statistics seem to require quantum simulation, yet no efficient classical test may tell them apart.

**Claim 11 [PHYSICAL-HYPOTHESIS] (proposed additions to `HYPOTHESES.md`).**

| ID | Hypothesis | Doubts |
|---|---|---|
| P8 | Faithful randomness: the host reproduces the law of physical random sources (H2, not H3) | Cannot be tested from inside (Claim 5b). Natural for fidelity-seeking "ancestor simulations"; false for adversarial hosts |
| P9 | No anticipation: the host cannot precompute answers to future challenges (uniform host: no dry run, no pause) | Conflicts with P4; cannot be tested from inside |
| P10 | The host is architecturally local (needed for Bell) | A central computer is non-local for free |
| P11 | Quantum mechanics holds, fault-tolerant devices of poly(n) size work, and fundamental experiment laws are QPT-samplable | Without it, "detection" just means discovering that physics is classically hostable (Claim 8) |
| P12 | Concrete host budget B (needed for any conclusion about a single universe; Claim 9) | Cannot be known from inside |

**Summary.** Verdict-level detection, assuming P11 and MC1.

| Host | Detecting experiment | Assumptions | Collapses at this level |
|---|---|---|---|
| H0, PPT | BCMVV | LWE | — |
| H1, PPT | E_DL, E_fact | average-case DLP / factoring | BCMVV, KCVY, Mahadev (verdict), certified randomness |
| H2, PPT | E_expl, E_hash | EDL / ROM + DLP | E_DL, E_fact (planting) |
| H2, PPT/poly (P8) | E_hash | AI-ROM + non-uniform DLP | E_expl (advice) |
| H3, PPT (P9) | E_expl, E_hash | EDL / ROM + DLP | challenges whose difficulty varies with r (E_sel) |
| H3, PPT/poly | **none** (Claim 5) | — | everything |
| Local, nearly setting-blind (P10) | CHSH | δ < (√2−1)/4 | — |
| Quantum or unbounded host | **none** | — | everything |

## Proofs

**Claim 1.**
- *Inclusions.*
  - An H0 kernel is an H1 kernel that ignores r.
  - An H1 host that first samples r ~ U_m itself is an H2(0) host with the same law.
  - H2 ⊆ H3: drop the faithfulness constraint.
- *(a)* BCMVV's soundness theorem: under LWE, any PPT prover blind to the verifier's coins passes their combined test with probability bounded away from the honest quantum value (constants to re-check). The H1 collapse is Claim 2.
- *(b), E_DL.* Let enc(r) = (r mod p)² ∈ QR_p = G_n, with p = 2q + 1 and m ≥ n + 128 so that r mod p is statistically uniform.
  - An H1 host gets a uniform target it did not choose, so it faces average-case DLP.
  - An H2(0) host samples x ← Z_q and sets h = g^x. It then samples r uniformly from enc⁻¹(h): a random square root of h (easy mod p), plus a uniform multiple of p. So r is uniform and Pass = 1.
- *(b), E_fact.* The H1 host must factor a uniform integer. The H2 host runs Kalai's algorithm, which outputs an exactly uniform integer in [1, N] with its factorization, using an expected O(log² N) primality tests; restrict to [2^{n−1}, 2^n) by rejection.
- *(c), E_sel.* Draw r; if r = 0^m the challenge is trivial, otherwise it is E_expl.
  - An H3 host sets r = 0^m and passes.
  - A PPT H2(ε_f) host has Pass ≤ ε_f + 2^{−m} + Pr[a uniform PPT algorithm computes log_g h_*].
- *Unbounded hosts.* An unbounded H0 host samples D^Q_E by computing amplitudes exactly. ∎

**Claim 2.**
- *Generic H1 host.* It computes o⃗ = C(r) at round 0, which it can do because it sees all of r, and reveals o_i at round i. Actions are recomputed from (r, o_{<i}), so the transcript law is that of (r, C(r)).
- *BCMVV.* Write (k, t) = Gen(r) and c for the challenge.
  - Sample (b, x) uniformly and y ~ f_{k,b}(x). This is exactly the law of the honest y-measurement on Σ_{b,x}|b,x⟩|f_{k,b}(x)⟩.
  - Compute (x₀, x₁) = Inv(t, y). The honest post-measurement state is √w₀|0,x₀⟩ + √w₁|1,x₁⟩, with weights w_b computable from (k, y, x_b).
  - c = 0: output b with probability w_b, then x_b.
  - c = 1: output d uniform, and u with Pr[u = d·(J(x₀) ⊕ J(x₁))] = (1 + 2√(w₀w₁))/2. This comes from the Hadamard-basis amplitude ∝ √w₀(−1)^{d·J(x₀)} + √w₁(−1)^{u + d·J(x₁)}.
  - Discretization error is negligible. To verify against the NTCF definitions in BCMVV.
- *KCVY.* With the trapdoor (p, q) the host computes both square roots. The post-measurement state is then a known two-branch state, and the challenge-dependent single-qubit measurement has explicit outcome probabilities.
- *Mahadev (verdict level).* The host knows the trapdoors and which Hamiltonian term and basis will be tested. It chooses openings whose decoded values satisfy that term; Hadamard-round decodings are steered through the choice of d. It can accept with probability 1, or with exactly Pass_Q by failing on purpose. ∎

**Claim 3.**
- (a) If TV(law_h, D^F_E) ≤ ε, data processing gives TV(law_h(r), U_m) ≤ ε, so h is an H2(ε) host and a simulator. The converse holds by definition.
- (b) An H2(ε_f) host's output (r, o⃗) is literally a planter for R_V with success Pass_h.

The proof is trivial. The content is the identification of undetectability with zero knowledge. Bostrom's director who could "skip back a few seconds and rerun the simulation" (wording to verify) is a zero-knowledge simulator's rewinding, and H2/H3 coin control already covers it. ∎

**Claim 4.**
- *Setup.* The planter P(s) = (r, w) yields the whole transcript in one shot (as in Claim 2), with success p. H1-Pass is the best PPT success at solving R_V on uniform r. Let f(s) := the r-part of P(s).
- *Inverting f.* Suppose f is not distributionally one-way. Then for every polynomial q there is a PPT I with TV((I(f(s)), f(s)), (s, f(s))) < 1/q for infinitely many n.
- *Solver.* Let A(r) := the w-part of P(I(r)). The event R(r, w-part of P(s*)) is a function of (s*, r) and has probability p under (s, f(s)). So:
  - on r ~ law(f(U)), A succeeds with probability ≥ p − 1/q;
  - on r ~ U_m, A succeeds with probability ≥ p − 1/q − ε_f.
- *Conclusion.* This contradicts a gain γ > ε_f + 1/q holding for all large n. So f is distributionally one-way, and by Impagliazzo–Luby (1989) OWFs exist.
- *Caveats.* The i.o./a.e. bookkeeping is sketched. For PPT/poly hosts the result is an auxiliary-input OWF. ∎

**Claim 5.**
- (a) Pass_F > 0 implies that an accepted τ* exists, of length poly(n). Store it as advice α_n := τ* and output it. MC1 holds because τ* is a transcript of E.
- (b) Immediate from (a).
- (c) T_E is a poly-time tally relation. Under P11 the fundamental experiment is a QPT witness-finder, and every PPT algorithm *is* a uniform H3 host. Conversely, from a tally relation that is hard for PPT and solvable by QPT, build "ask the quantum device for w; pass iff R(1ⁿ, w)". Padding as in Book (1974). ∎

**Claim 6.**
- (i) ROM, uniform host, free to choose r.
  - The reduction gets a DLP challenge h* and answers each new oracle query with H(r_j) := h*·g^{t_j}, t_j ← Z_q. These answers are i.i.d. uniform, so the simulation is perfect.
  - If the host outputs (r_j, x) with g^x = H(r_j), then log_g h* = x − t_j.
  - If it outputs an unqueried r, it succeeds with probability 1/q_n.
  - E_expl is covered by EDL directly.
- (ii) Auxiliary-input ROM.
  - By presampling (Coretti–Dodis–Guo–Steinberger 2018; parameters UNVERIFIED), an S-bit-advice, T-query adversary in an unpredictability game is matched, up to a factor 2, in a model where P = poly(S,T) oracle points are fixed and the rest are random.
  - A faithful r hits a fixed point with probability ≤ P/2^m + ε_f. This is the only place P8 enters.
  - Otherwise apply (i), with the advice passed on as non-uniform advice.
- (iii) Store log_{g_n} h_* as advice to fool E_expl; apply Claim 5(a) to E_hash. ∎

**Claim 7.** Write w_{xy}(λ) := [A(λ,x) ⊕ B(λ,y) = x∧y].

1. *Deterministic case.* For fixed λ, Σ_{xy} w_{xy}(λ) ∈ {1, 3}. The XOR of the four A_x ⊕ B_y is 0 (each variable appears twice), while the XOR of the four x∧y is 1. So an odd number of the four conditions fails.
2. *Shift lemma.* If Σμ = Σν and 0 ≤ w ≤ 1, then Σ(μ−ν)w = Σ(μ−ν)(w − ½) ≤ ½Σ|μ−ν| = TV(μ, ν).
3. *Bound.* p ≤ ¼Σ_{xy}[Σ_λ ν w_{xy} + TV(μ_{xy}, ν)] = Σ_λ ν(λ)·¼Σ_{xy} w_{xy}(λ) + δ_ν ≤ ¾ + δ_ν.

*(b) Tightness.* Take Λ = {0,1}².
- Strategy λ = (x₀,y₀): A = x·¬y₀ ⊕ ¬x₀·¬y₀ and B = ¬x₀·y. Then A ⊕ B = x∧y ⊕ [x=x₀ ∧ y=y₀], so this strategy loses exactly at setting λ (checked for all four λ).
- Take ν uniform and μ_{xy} := ν − δ·e_{(x,y)} + δ·e_{(¬x,y)}.
- Then TV = δ. At setting (x,y) only the mass ¼ − δ on strategy (x,y) loses, so p = ¾ + δ.

*(c)* Take A(λ,x) = λ₁, B(λ,y) = λ₂ and μ_{xy} = P(·|x,y).

*(d) Threshold, mutual information and finite samples.*
- (2+√2)/4 = ¾ + (√2−1)/4.
- Pinsker plus Jensen give δ_ν̄ ≤ √(I/2), with ν̄ = ¼Σμ_{xy}. So matching p_Q needs I ≥ (3−2√2)/8 nats.
- Finite samples. Suppose that, given the past, each round's setting dependence is ≤ δ. Azuma–Hoeffding then bounds both error types by exp(−2Nγ²), with threshold (p_Q + ¾ + δ)/2 and γ = (p_Q − ¾ − δ)/2. This covers hosts with memory. ∎

**Claim 8.** If law_h = law_L, then inf Pass_L − sup Pass_h ≤ 0. ∎

**Claim 9.** With a finite algebraic gate set, the exact amplitudes of a size-L circuit take 2^{O(L)} time to compute, and sampling adds poly(T). Then 2^{cL} = T^{cL/log T}. ∎

## Weak points

1. **The core is definitional.** Claims 3, 5 and 8 are near-tautologies once D1–D8 are fixed. Their value stands or falls with the model, especially MC1 and the H-levels. The model is the right target for attack: for example, does requiring the host to reproduce *unobserved* physics constrain H3?
2. **Quantifier order.** I use ∃E ∀h. A "∀h ∃E" or population-of-observers notion would reopen Claim 5. I argue that an observer's whole lifetime program is a single E whose poly-many answers the host can store, so ∃E ∀h is the operational order. This deserves a challenge.
3. **The random-oracle model carries Claim 6.** In the standard model, Claim 10(a) comes close to restating "E_hash detects", which risks smuggling the conclusion (rule 3). The presampling parameters are cited from memory.
4. **The BCMVV and KCVY samplers** were checked against idealized claw-free functions. The noisy versions still need checking against the papers.
5. **Asymptotics vs one universe.** Every PPT statement here is asymptotic. Without P12, Claims 1–6 say nothing about our single finite universe (Claim 9). The only non-asymptotic detection result is Claim 7, and it needs P10, which a central simulator violates for free.
6. **"The host is at least H2" is an argument, not a theorem.** A sealed-randomness architecture, or a partial simulation of a single device, would restore H1 or H0. There the lab's original plan is valid.
7. **P11 carries the load.** A failed Shor run is equally explained by fundamental classical physics or by noise. Claim 8 states the ambiguity; it does not resolve it.
8. **Claim 4:** the i.o./a.e. and non-uniform variants are only sketched.
9. **Claim 1(b):** E_fact rests on a non-standard average-case assumption and is only illustrative; E_DL carries the separation.
10. **Claim 7(d):** Pinsker is loose. Known measurement-dependence models give *sufficient* amounts of setting knowledge, and the gap between those and my necessary bound is open. Their constants are not quoted (UNVERIFIED).

## Formalization plan

**Target: Claim 7(a)–(c) plus the detection corollary.** File `lean/SimLab/Cycles/C0001.lean`, namespace `SimLab.Cycle0001`. About 150–200 lines, finite, no measure theory.

```lean
def winInd (x y a b : Bool) : ℝ := if (a ^^ b) = (x && y) then 1 else 0
variable {Λ : Type*} [Fintype Λ]
noncomputable def tv (p q : Λ → ℝ) : ℝ := (1/2) * ∑ l, |p l - q l|
noncomputable def winProb (μ : Bool → Bool → Λ → ℝ) (A B : Λ → Bool → Bool) : ℝ :=
  (1/4) * ∑ x : Bool, ∑ y : Bool, ∑ l, μ x y l * winInd x y (A l x) (B l y)

lemma det_wins_le_three (a b : Bool → Bool) :
    ∑ x : Bool, ∑ y : Bool, winInd x y (a x) (b y) ≤ 3
lemma shift_le_tv (p q w : Λ → ℝ) (hw0 : ∀ l, 0 ≤ w l) (hw1 : ∀ l, w l ≤ 1)
    (hpq : ∑ l, p l = ∑ l, q l) : ∑ l, p l * w l ≤ ∑ l, q l * w l + tv p q
theorem chsh_local_bound (μ : Bool → Bool → Λ → ℝ) (ν : Λ → ℝ)
    (hν0 : ∀ l, 0 ≤ ν l) (hν1 : ∑ l, ν l = 1) (hμ1 : ∀ x y, ∑ l, μ x y l = 1)
    (A B : Λ → Bool → Bool) :
    winProb μ A B ≤ 3/4 + (1/4) * ∑ x : Bool, ∑ y : Bool, tv (μ x y) ν
theorem chsh_setting_blind (ν : Λ → ℝ) (hν0 : ∀ l, 0 ≤ ν l) (hν1 : ∑ l, ν l = 1)
    (A B : Λ → Bool → Bool) : winProb (fun _ _ => ν) A B ≤ 3/4
theorem chsh_bound_tight (δ : ℝ) (h0 : 0 ≤ δ) (h1 : δ ≤ 1/4) :
    ∃ (μ : Bool → Bool → Bool × Bool → ℝ) (ν : Bool × Bool → ℝ)
      (A B : Bool × Bool → Bool → Bool),
      (∀ x y l, 0 ≤ μ x y l) ∧ (∀ x y, ∑ l, μ x y l = 1) ∧ (∀ l, 0 ≤ ν l) ∧
      ∑ l, ν l = 1 ∧ (∀ x y, tv (μ x y) ν = δ) ∧ winProb μ A B = 3/4 + δ
theorem exact_reproduction (P : Bool → Bool → Bool → Bool → ℝ) :   -- P x y a b
    ∃ (μ : Bool → Bool → Bool × Bool → ℝ) (A B : Bool × Bool → Bool → Bool),
      ∀ x y a b, ∑ l, μ x y l * (if A l x = a ∧ B l y = b then 1 else 0) = P x y a b
theorem chsh_detects (μ ν A B) (hν0 hν1 hμ1) (pQ δ : ℝ)
    (hδ : (1/4) * ∑ x : Bool, ∑ y : Bool, tv (μ x y) ν ≤ δ) (h : 3/4 + δ < pQ) :
    winProb μ A B < pQ
```

**Proof routes:**
- `det_wins_le_three`: case split on `a false`, `a true`, `b false`, `b true`, then `simp [winInd, Fintype.sum_bool]` and `norm_num`. Alternatively, `decide` on a `Prop` version using `Fintype (Bool → Bool)`.
- `shift_le_tv`: `Finset.sum_sub_distrib` and `Finset.mul_sum`. Rewrite Σ(p−q)w as Σ(p−q)(w−½), then use `Finset.sum_le_sum`, `abs_mul`, `le_abs_self`, and |w−½| ≤ ½ via `abs_le`.
- Main bound: `Finset.sum_le_sum`, then `Finset.sum_comm` to pull Σ_l outside, then `Finset.mul_sum` and `mul_le_mul_of_nonneg_left` with `det_wins_le_three`.
- Tightness: `Fintype.sum_prod_type`, `Fintype.sum_bool`, `abs_of_nonneg`/`abs_of_nonpos`, `norm_num`.
- p_Q enters as a hypothesis. The identity (2+√2)/4 = ¾ + (√2−1)/4 is `ring`, so no `Real.sqrt` lemmas are needed.

**Modelling gap (not captured):**
- Quantum mechanics itself: the Tsirelson value is a hypothesis (P11).
- Finite Λ. This is without loss of generality for deterministic local responses (push forward to the 16 response pairs), but that reduction is not formalized.
- Expectation level only: no Azuma bound and no memory across rounds.
- Locality (P10) is built into the types of `A` and `B`.
- The Pinsker form of 7(d): Mathlib has measure-theoretic `klDiv` (`Mathlib/InformationTheory/KullbackLeibler/Basic.lean`) but no Pinsker inequality.

**Secondary target (~40 lines).** An abstract finite version of Claims 5(a) and 8: coins `R`, responses `O`, and `V : R → O → Bool`.
- If some r and o satisfy V, a point-mass H3 host has pass probability 1.
- If two laws coincide, the advantage is ≤ 0.

It is trivial, but it gives the freedom-of-choice-loophole statement a formal anchor. Claims 4 and 6 need complexity theory (PPT, OWFs, the ROM) that Mathlib lacks, so they stay on paper.

## Literature & originality

Entries marked UNVERIFIED need checking in the literature phase.

- **Bell / measurement dependence.**
  - Bell, *Physics* 1:195 (1964). Clauser–Horne–Shimony–Holt, *PRL* 23:880 (1969).
  - Hall, *PRL* 105:250404 (2010); Hall, *PRA* (2011) (UNVERIFIED details).
  - Barrett–Gisin, "How much measurement independence is needed to demonstrate nonlocality?", *PRL* 106:100406 (2011) (UNVERIFIED pages).
  - Brans, *Int. J. Theor. Phys.* 27 (1988) (UNVERIFIED). 't Hooft, *The Cellular Automaton Interpretation of Quantum Mechanics*, Springer (2016). Toner–Bacon (2003), relevant to P10.
  - Claim 7 is **known in spirit**: relaxing measurement independence weakens CHSH. The exact tight average-TV form may already exist. Originality LOW.
- **Proofs of quantumness and verification.**
  - BCMVV (FOCS 2018; *J. ACM* 2021); Mahadev (FOCS 2018).
  - Kahanamoku-Meyer–Choi–Vazirani–Yao, *Nature Physics* 18 (2022) (UNVERIFIED pages).
  - Yamakawa–Zhandry, "Verifiable Quantum Advantage without Structure" (FOCS 2022): a public, trapdoor-free candidate. With a salt it might join E_hash (UNVERIFIED fit).
  - Claim 2 is folklore as mathematics: private-coin soundness disappears once the prover knows the verifier's secrets. Using it to refute "proofs of quantumness detect simulation" is not in the literature as far as I know. LIKELY-NEW as an observation, LOW as mathematics.
- **Zero knowledge.**
  - Goldwasser–Micali–Rackoff, *SIAM J. Comput.* 18(1) (1989).
  - Bostrom, *Phil. Quarterly* 53 (2003): the "edit brains" and "skip back … rerun" passages (wording to verify).
  - Claim 3 is a definitional identification, LIKELY-NEW as a framing.
- **Planting.**
  - Bach, *SIAM J. Comput.* 17(2) (1988); Kalai, *J. Cryptology* 16(4) (2003) (UNVERIFIED pages).
  - Impagliazzo–Luby (FOCS 1989); Impagliazzo, "A personal view of average-case complexity" (1995).
  - "Hard and solved-samplable implies OWF" is folklore. The detection dichotomy is a new application. LOW–MEDIUM.
- **Padding.** Book, *Information and Control* 26 (1974); Hartmanis–Immerman–Sewelson (1985) (UNVERIFIED pages). Claim 5(c) is routine.
- **Random oracles with advice.** Unruh (CRYPTO 2007); Coretti–Dodis–Guo–Steinberger (EUROCRYPT 2018) (UNVERIFIED parameters).
  - Claim 6's reduction is the standard embedding by random self-reduction.
  - The design rule, as necessary and sufficient against coin-generating hosts, is LIKELY-NEW. MEDIUM.
- **"Nothing-up-my-sleeve" groups.** π-derived MODP groups in IETF RFC 2409/3526; hash-to-curve in RFC 9380 (UNVERIFIED numbering).
- **Sampling vs searching.** Aaronson, *Theory Comput. Syst.* (2014) (UNVERIFIED pages): the tool for view-level questions.
- **Limits of inference.** Wolpert (2008) and Breuer (1995) concern self-measurement, not adversarial hosts. I know of no overlap with Claims 1–6.

**Overall originality.** MEDIUM for the framework: the information hierarchy, the zero-knowledge characterization, and "detection ⇔ P8 ∨ P9" as the computational counterpart of measurement independence. LOW for the individual lemmas.

**Recommended changes to the plan.** Task #1 as written targets H0, which is device testing, not a simulated observer. I recommend:
1. formalizing Claim 7 now;
2. making P8–P12 explicit premises of every future detection theorem;
3. treating Claim 10(a), unplantable verifiable quantum advantage in the standard model, as the real open problem.
