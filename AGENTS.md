# AGENTS.md — common instructions for every AI working on this repository

Applies to Claude (Claude Code), Codex, and any other agent. `CLAUDE.md` adds Claude-specific notes.

## Mission
Determine, with mathematical rigour, whether and under which formal conditions an observer inside
a universe can discover that the universe is simulated rather than fundamental. Impossibility
theorems are as valuable as detectability theorems. Truth over confirmation: refuting the founders'
initial conjecture is an acceptable outcome.

## Where things are
| Path | Content |
|---|---|
| `RESEARCH_STATE.md` | current picture — read this first |
| `NEXT_TASKS.md` | prioritized tasks |
| `RESEARCH_LOG.md` | chronological log of successes **and failures** |
| `research/THEOREMS.md` | registry: PROVED (Lean) / PROVED (paper) / CONJECTURE / REFUTED |
| `research/HYPOTHESES.md` | physical hypotheses P1, P2, … (never theorems) |
| `research/cycles/CNNNN/` | per-cycle explorations, synthesis, formalization attempts, audit |
| `counterexamples/` | every refutation attempt (cross-critiques) |
| `literature/` | bibliography and per-cycle literature reviews |
| `lean/` | Lean 4 + Mathlib library `SimLab` (the only source of "PROVED (Lean)") |
| `experiments/` | numerical experiments (reproducible scripts only) |
| `paper/` | progressive draft of the article |
| `orchestrator/` | automated Claude × Codex cycle engine |
| `scripts/check_lean.py` | the verification gate (also run in CI) |

## Rules (non-negotiable)
1. **Lean is the judge.** A result is "PROVED (Lean)" only if `python scripts/check_lean.py` passes:
   `lake build` OK, no `sorry`/`admit`/`axiom`/`unsafe`/`implemented_by`/`native_decide`, and every
   theorem's `#print axioms` ⊆ {propext, Classical.choice, Quot.sound}.
2. **Never add an axiom** to get around a difficulty. Physical assumptions are *hypotheses of
   theorems* (explicit arguments), referenced to an ID in `research/HYPOTHESES.md`.
3. **Fidelity audit.** Every formalization is audited by the AI that did not write it: does the Lean
   statement say what the informal claim says? Are hypotheses vacuous or do they contain the
   conclusion? Is the result trivial once formalized?
4. **Separate** theorems / conjectures / physical hypotheses everywhere (`THEOREMS.md` statuses).
5. **A Lean proof is about the model, not about our Universe.** State the modelling gap.
6. **No invented references.** Mark unverified ones `UNVERIFIED`. Assess originality honestly.
7. **Keep failures.** Refuted claims go to `counterexamples/` and `RESEARCH_LOG.md`.
8. **Secrets.** Never write tokens, keys, `auth.json`, credentials, or e-mail addresses to the repo.
9. **Main is protected by process:** results reach `main` via pull requests whose CI (Lean gate) is
   green.

## Lean conventions
- Toolchain pinned in `lean/lean-toolchain`; Mathlib pinned in `lean/lakefile.toml`.
- New results: `lean/SimLab/<Topic>.lean` (manual) or `lean/SimLab/Cycles/CNNNN.lean` (orchestrator),
  imported from `lean/SimLab.lean`. Failed attempts go to `lean/drafts/` (not built).
- Build: `cd lean && lake exe cache get && lake build`; gate: `python scripts/check_lean.py`.

## Resuming work (any AI, any time)
Read `RESEARCH_STATE.md`, `research/THEOREMS.md`, `NEXT_TASKS.md`, the last entries of
`RESEARCH_LOG.md`, and `python orchestrator/lab.py status`. Then continue.
