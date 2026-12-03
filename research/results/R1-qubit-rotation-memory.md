# R1 — Classical memory needed to simulate a fixed irrational qubit rotation: Θ(T^{1/3})

Origin: Codex (independent mission, `research/dialogues/mission-01-independent/02-codex.md`,
lower bound in `04-codex.md`). Audit: Claude (this file). Status: **PROVED (paper), cross-audited;
Lean formalization pending; novelty LIKELY-NEW but UNVERIFIED.**

## Model (hypothesis R1-H, physical relevance limited — see §4)
Qubit in |0⟩, commands R (rotation exp(−iθσ_y/2)) and M (computational-basis measurement),
θ = 2πα, α = (√5−1)/2. A classical simulator has N persistent states, fixed (time-homogeneous)
stochastic kernels per command, and receives ONLY the next command (no clock, no access to the
observer's memory or transcript): equation (6) of `04-codex.md`. Every persistent bit is counted.
N*(T) = least N such that sup over adaptive policies with ≤ T commands of the transcript TV
distance is ≤ 1/10.

## Theorem R1. N*(T) = Θ(T^{1/3}).

**Upper bound** (randomised phase grid). N = 2q with q a Fibonacci denominator; each R moves the
phase by one of the two grid increments around θ with probabilities making the mean phasor
r_N e^{iθ}; 1 − r_N = O(N^{-3}); measurement uses phase states 0 and N/2. Sequential coupling gives
total error ≤ T(1−r_N)/2 = O(T/N³). Checked by Claude (E[e^{iφ_k}] = (r e^{iθ})^k; 1−r ≈ d·tan(h/2)).

**Lower bound.** Key lemma (L7): for every N×N row-stochastic P and z = e^{iθ},
‖(zI−P)^{-1}‖_∞ ≤ 24N³.
Proof idea: K = conv{v_i}; zK ⊆ K + δB, iterate; an empty angular arc of length ≥ 2π/N among the
entries; a Fibonacci denominator q ∈ [6N,12N) makes {kα mod 1, k<q} a 3/(2q)-net, so some z^k v_{i0}
lands in the arc's middle at distance ≥ 1−cos(π/2N) ≥ 1/(2N²) from K, while it is within kδ < 12Nδ.
Then A_T = T^{-1} Σ z^{-k} μP^k(2f−1) is ≥ 1/4 by the accuracy requirement and ≤ 48N³/T by the
matrix geometric series. Hence N³ ≥ T/192 for large T; policies R^k M already force it.

**Claude's audit (2026-12-02):** every step re-derived; no error found. Points checked: convexity
of z·K inclusion and its iteration (|z| = 1); gap ≥ 2π/N; net radius 3/(2q) ≤ π/(2N) in angle;
support-function bound Re(ω̄u) ≤ cos(π/2N) on K (also for zero entries); 1−cos x ≥ 2x²/π² on [0,π];
geometric series with commuting factors; ‖I−(z^{-1}P)^T‖_∞ ≤ 2; |μw| ≤ ‖w‖_∞ for a probability vector.
Remark: L7 is a statement about *every* stochastic matrix (a pseudospectral exclusion of the
golden-angle point of the unit circle), stronger than eigenvalue location (Karpelevič region).

## Literature (checked 2026-12-02, shallow)
- Qualitative separation (no finite classical memory) known: Galvão & Hardy, PRL 90, 087902 (2003),
  arXiv:quant-ph/0110166 (V); Fanizza–Lumbreras–Winter arXiv:2209.11225 (cited by Codex).
- Karpelevič region papers (eigenvalue location, not resolvent bounds): arXiv:2110.01040, 2309.03849 (V).
- To read before any novelty claim: arXiv:2610.08038 (collective-spin memory separations),
  arXiv:2501.15807 (finite classical resources for qubit channels), arXiv:1802.07744
  (contextuality bounds on simulation memory), Zhao arXiv:2610.21797.

## Relevance to the simulation question (honest)
R1 bounds a *restricted* simulator architecture (command interface only). A host simulating the whole
universe can use the observer's own memory, so R1 does NOT detect simulation in general. It shows:
*if* a host is forced to emulate an isolated qubit device through a narrow interface with bounded
persistent memory, an internal experimenter running T ≈ 192N³ commands exposes it with constant
statistical advantage. Under which physical conditions a host is so constrained is open (P8 in
HYPOTHESES.md).
