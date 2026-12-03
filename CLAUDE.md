# CLAUDE.md

Read and follow `AGENTS.md` first; it is authoritative. Claude-specific notes:

- **Model/effort.** The orchestrator calls `claude -p --model claude-opus-5-5 --effort max`
  (subscription auth). `claude-fable-5-2` requires paid usage credits on this account: do not
  switch to it without the owner's explicit approval.
- **Codex from Claude Code.** The official plugin `codex@openai-codex` is installed
  (`/codex:review`, `/codex:adversarial-review`, `/codex:rescue`, `/codex:status`, `/codex:result`).
  Use `/codex:adversarial-review` to get an independent challenge of a proof or formalization.
  Its optional stop-time review gate is deliberately **disabled** (it can loop and drain usage).
- **Direct debate with Codex (preferred for ad-hoc research).** `orchestrator/codex_channel.py`
  keeps a persistent Codex thread per topic (ChatGPT auth, read-only sandbox):
  `new <slug> --isolated < mission.md` (Codex cannot see the repo: independent first answer),
  `reply <slug> < message.md` (same thread, Codex keeps its context and may contest you),
  `show <slug>`, `list`. Transcripts: `research/dialogues/<slug>/`.
  Independence protocol: never send your own conclusions in the first message of a thread; share
  them only after Codex has committed to its own analysis.
- **Orchestrator.** `python orchestrator/lab.py status | run | pause | resume | report`.
  Never raise budget caps in `orchestrator/config.toml` without the owner's approval.
- **When proving in Lean:** search Mathlib before writing lemmas (`grep -rn` in
  `lean/.lake/packages/mathlib/Mathlib`), keep files compiling, run `python scripts/check_lean.py`
  before claiming anything is proved.
- **Windows paths.** The repo must stay at a short path (Mathlib exceeds MAX_PATH otherwise;
  `LongPathsEnabled=0` on the owner's machine).
