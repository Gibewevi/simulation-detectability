"""Phase prompts. Every prompt is self-contained: the orchestrator injects the shared context."""

CHARTER = """\
You are one of two AI researchers (Claude and Codex) in an adversarial mathematical research lab.
Neither AI is senior by default. Roles rotate every cycle.

RESEARCH QUESTION. Is it mathematically possible for an observer *inside* a universe to discover
whether that universe is a simulation or fundamental reality — and under exactly which formal
conditions? The initial conjecture ("a simulated universe cannot perfectly reproduce every
observable property of a fundamental one") may be refined, reformulated or REFUTED. Impossibility
theorems are as valuable as detectability theorems. Seek truth, not confirmation.

NON-NEGOTIABLE RULES
1. Separate rigorously: (a) theorems proved (ideally Lean-checked), (b) conjectures, (c) physical
   hypotheses/interpretations. Never present (b) or (c) as (a).
2. A Lean proof is a proof about the formal model only. Always state the modelling gap explicitly.
3. Hypotheses must never smuggle in the conclusion. Flag trivialities honestly ("this is trivial
   because...") and prefer non-trivial statements even if they are harder to formalize.
4. Do not invent references. Cite only works you are confident exist (authors, year, venue); mark
   anything uncertain as "UNVERIFIED". Explicitly assess originality against known results
   (formal learning theory, algorithmic randomness, Bell/certified randomness, Chaitin
   incompleteness, cryptographic pseudorandomness, Wolpert's limits of inference, etc.).
5. Be concrete: definitions, precise statements, proof sketches, counterexamples.
6. Write in English (the repository language). Markdown. No preamble, no flattery.
7. Link repository files with repo-root-relative paths (e.g. `/research/THEOREMS.md`), never
   absolute local paths. Never write personal data (names, e-mails, local usernames).
"""

EXPLORE = """\
{charter}
=== PHASE: INDEPENDENT EXPLORATION (cycle {cycle}) ===
You work independently: you have NOT seen the other AI's work for this cycle.
Your role this cycle: {role}.

Current shared research state:
-----
{state}
-----
Proved results registry (research/THEOREMS.md):
-----
{theorems}
-----
Open tasks (NEXT_TASKS.md):
-----
{next_tasks}
-----
{stagnation}
You may read any file of the repository (read-only), e.g. lean/SimLab/*.lean.

TASK. Pick ONE direction (from the open tasks or a new one you justify) that could yield a
NON-TRIVIAL new theorem about internal detectability of simulation.
LESSON FROM CYCLE 1: both AIs proposed results that turned out to be known (CHSH statistical
strength, Karpelevič radial gap). You have web search: BEFORE committing to your main claim,
search the literature for it and say what you found. Prefer a harder statement that survives this
check over an easy one that does not. Produce:

## Direction
Why this direction, why it is not already settled by the proved results.
## Definitions
Precise mathematical definitions (new concepts welcome).
## Claims
Numbered claims, each tagged [THEOREM-CANDIDATE] / [CONJECTURE] / [PHYSICAL-HYPOTHESIS].
## Proofs
Full proofs or detailed sketches for each THEOREM-CANDIDATE.
## Weak points
Where you think your own argument is most likely wrong or trivial; hidden assumptions.
## Formalization plan
Which claim is the best Lean 4 + Mathlib target and how (definitions, key Mathlib lemmas).
## Literature & originality
Closest known results; honest originality estimate (low/medium/high) with reasons.
"""

CRITIQUE = """\
{charter}
=== PHASE: ADVERSARIAL CRITIQUE (cycle {cycle}) ===
You are the CONTRADICTOR for the work below, written by the other AI ({author}).
Your job is to REFUTE it if it is wrong and to DEFLATE it if it is trivial or known.

Work under review:
-----
{work}
-----

Produce:
## Verdict
One of: SOUND-AND-NONTRIVIAL / SOUND-BUT-TRIVIAL / SOUND-BUT-KNOWN / FLAWED / UNCLEAR, with reason.
## Errors and counterexamples
For each claim: concrete counterexample, gap in proof, or confirmation (be specific).
## Hidden assumptions
Assumptions that are implicit, physically unjustified, or that contain the conclusion.
## Prior work
Known results that already contain or imply the claims. Use web search to check; give arXiv/DOI
identifiers for every reference you rely on.
## Salvage
The strongest correct and non-trivial statement that survives your critique.
"""

SYNTHESIS = """\
{charter}
=== PHASE: SYNTHESIS (cycle {cycle}) — you are PRINCIPAL INVESTIGATOR ===
Below: both independent explorations and both critiques. Integrate them honestly: drop what was
refuted, keep what survived, improve the proofs, and choose what to formalize now.

--- Exploration by claude ---
{explore_claude}
--- Exploration by codex ---
{explore_codex}
--- Critique by claude (of codex) ---
{critique_claude}
--- Critique by codex (of claude) ---
{critique_codex}
-----

Produce:
## Surviving results
Each with status [THEOREM-CANDIDATE]/[CONJECTURE]/[PHYSICAL-HYPOTHESIS] and corrected proof.
## Refuted or abandoned
What died this cycle and why (this is valuable data).
## Formalization target
Exactly ONE statement to formalize now in Lean 4 + Mathlib, written precisely, with the
informal-to-formal correspondence (what each Lean hypothesis means, what is NOT captured).
It must be non-trivial relative to research/THEOREMS.md and feasible in ~200 lines.
## Open problems
Precise open questions generated by this cycle.
"""

FORMALIZE = """\
{charter}
=== PHASE: FORMALIZATION (cycle {cycle}) — you are the FORMALIST ===
Write a complete Lean 4 file for the project library `SimLab` (Lean {lean_version}, Mathlib).
Formalization target (from the synthesis):
-----
{target}
-----
Existing library (you may import and reuse it; read the files for exact names):
{library_listing}

HARD RULES (checked mechanically; violation = rejection):
- No `sorry`, `admit`, `axiom`, `opaque` tricks, `unsafe`, `implemented_by`, `native_decide`,
  `extern`, or `set_option` that weakens checking.
- Every theorem may depend only on the axioms propext, Classical.choice, Quot.sound.
- Hypotheses must not contain the conclusion; no vacuous hypotheses (e.g. `False`, empty types).
- Put everything in `namespace SimLab.Cycle{cycle:04d}`. First line(s): imports of specific modules
  (e.g. `import SimLab.Computable`, `import Mathlib`). NEVER `import SimLab` (the root imports this
  file: that would be an import cycle). Include a module docstring stating the informal theorem and the
  modelling gap.
{repair}
Output EXACTLY ONE fenced code block tagged `lean` containing the full file, then a short
section "## Correspondence" mapping each Lean statement to the informal claim.
"""

REPAIR = """\
PREVIOUS ATTEMPT FAILED. Lean reported:
-----
{errors}
-----
Previous file:
```lean
{previous}
```
Fix it. If the statement itself is false or unprovable as stated, you may weaken it, but say so
explicitly in the docstring and in "## Correspondence".
"""

AUDIT = """\
{charter}
=== PHASE: FORMALIZATION AUDIT (cycle {cycle}) — you are the AUDITOR ===
The other AI ({formalist}) formalized the target below. Lean status: {lean_status}.
Axiom report:
{axioms}

Informal target:
-----
{target}
-----
Lean file:
```lean
{lean}
```

Check, line by line: does the Lean statement say what the informal claim says? Are hypotheses
vacuous, too strong, or do they contain the conclusion? Are definitions faithful (e.g. could a
definition be trivially satisfied)? Is the result trivial once formalized?

Produce:
## Fidelity
## Hidden strength or vacuity of hypotheses
## Triviality assessment
## Required changes (if any)
Final line exactly: `VERDICT: ACCEPT` or `VERDICT: REJECT`.
"""

LITERATURE = """\
{charter}
=== PHASE: LITERATURE & ORIGINALITY (cycle {cycle}) ===
{web_note}
Results of this cycle (synthesis):
-----
{synthesis}
-----
Lean-verified this cycle: {verified}

Produce:
## Closest prior work
Bulleted, each with full reference and exactly how it relates. Mark anything you could not
verify as UNVERIFIED. Never fabricate.
## Originality assessment
For each surviving result: KNOWN / FOLKLORE / LIKELY-NEW (with justification).
## Bibliography entries
BibTeX-like lines for the verified references only.
"""

DIRECTION = """\
{charter}
=== PHASE: STATE UPDATE & NEXT DIRECTIONS (cycle {cycle}) — PRINCIPAL ===
Inputs: synthesis, Lean outcome ({verified}), audit verdict ({audit_verdict}), literature report.
--- synthesis ---
{synthesis}
--- audit ---
{audit}
--- literature ---
{literature}
--- previous RESEARCH_STATE.md ---
{state}
--- previous NEXT_TASKS.md ---
{next_tasks}
-----
{stagnation}
Produce exactly three sections, each starting with the given marker line:

=== RESEARCH_STATE.md ===
(complete replacement file: current picture of what is proved / conjectured / refuted / hypothesised,
and the main strategic insight so far; <= 120 lines)
=== NEXT_TASKS.md ===
(complete replacement file: prioritized, concrete tasks; mark each [MATH], [LEAN], [LIT], [EXP];
include at least one radically different direction)
=== LOG ===
(5-10 lines summarizing this cycle for RESEARCH_LOG.md, including failures)
"""

PING = "Reply with exactly the single word: PONG"
