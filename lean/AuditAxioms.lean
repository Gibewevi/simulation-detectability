import SimLab

/-!
Axiom audit (run with `lake env lean AuditAxioms.lean` from `lean/`).

For every theorem declared in a `SimLab.*` module, compute its axiom dependencies with Lean's
own `collectAxioms` and report any axiom outside {propext, Classical.choice, Quot.sound}
(this catches `sorryAx`, i.e. `sorry`, as well). Any `axiom` declared inside a SimLab module is
reported too. Output lines start with `AXIOM-AUDIT` and are parsed by scripts/check_lean.py.
-/

open Lean Elab Command

#eval show CommandElabM Unit from do
  let env ← getEnv
  let allowed : List Name := [``propext, ``Classical.choice, ``Quot.sound]
  let mut bad : Array (Name × Name) := #[]
  let mut checked : Nat := 0
  for (name, info) in env.constants.toList do
    let some idx := env.getModuleIdxFor? name | continue
    let modName := env.header.moduleNames[idx.toNat]!
    unless (`SimLab).isPrefixOf modName do continue
    match info with
    | .axiomInfo _ =>
        bad := bad.push (name, name)
    | .thmInfo _ =>
        checked := checked + 1
        let axs ← collectAxioms name
        for a in axs do
          unless allowed.contains a do
            bad := bad.push (name, a)
    | _ => pure ()
  logInfo m!"AXIOM-AUDIT checked={checked} bad={bad.size}"
  for (n, a) in bad do
    logInfo m!"AXIOM-AUDIT-BAD {n} depends on {a}"
