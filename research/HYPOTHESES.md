# Physical hypotheses and modelling choices (NOT theorems)

Everything here is an assumption linking the formal model to the physical world. A Lean proof
never establishes any item of this file. Each hypothesis has an ID that results must cite.

| ID | Hypothesis | Used by | Status / doubts |
|---|---|---|---|
| P1 | All information available to an internal observer can be encoded as one binary stream indexed by observer time | all of Cycle 0 | Reasonable for a single observer; multi-observer / relativistic settings need partial orders, not ℕ |
| P2 | "Simulated" = the stream is produced by a member of a *fixed* host class `S` | Cycle 0 | The host class is a parameter; results are relative to it |
| P3 | Host classes with countably many programs (Turing, oracle machines, finite-precision engines) are the relevant ones | T0.3, T0.6–T0.11 | Fails for analog/real-valued hosts (uncountably many "programs") |
| P4 | Host resources are unbounded relative to simulated time (host time is invisible to the observer) | T0.4, T0.6 | Physically natural: a paused simulation is undetectable from inside. Breaking it needs an explicit resource model |
| P5 | Observer is passive (its choices do not influence the stream) | Cycle 0 | Unrealistic for experimentalists; see NEXT_TASKS (interactive model) |
| P6 | Quantum measurement outcomes are part of the stream and, in a fundamental world, are not computable | (future) | Contested; Calude & Svozil-style arguments rely on value indefiniteness (Kochen–Specker) — to be verified |
| P7 | Free choice / measurement independence of the observer's settings | (future, Bell) | Exactly what a global simulator can violate: any Bell-type certification must address it |
| P8 | The host emulates an internal device through a narrow command interface with bounded persistent memory and no access to the observer's memory | R1 | Strong; true for a sub-simulator/device, unjustified for a whole-universe host |
