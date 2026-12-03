# Problem statement

**Informal question (founders).** Is it mathematically possible for an observer located inside a
universe to discover whether that universe is a simulation or fundamental reality?

**Initial conjecture (founders, open to refutation).** Under certain constraints, a simulated
universe cannot perfectly reproduce every observable property of a fundamental universe.

**Working formalization (Cycle 0).** Fix a host class `S` of producible observation streams.
Ask which success criteria (finite certification, limit decision, limit verification,
probabilistic or resource-bounded detection, interactive detection) are achievable for the
hypotheses `x ∈ S` vs `x ∉ S`, by which classes of observers, under which explicit hypotheses
(`HYPOTHESES.md`). Cycle 0 settles the passive / worst-case / unbounded-host case
(`cycle0-foundations.md`): the initial conjecture is **false** in that regime — a host with
countably many programs and unbounded resources reproduces every finite observation, and even in
the infinite limit "fundamental" can never be verified. Whether it becomes true under resource
bounds, interaction, or probabilistic criteria is the live question.

Mobilised fields: quantum mechanics, information theory, computational complexity, Kolmogorov
complexity, computability, mathematical logic, certified quantum randomness, self-reference,
limits of internal observation. The list is not restrictive.
