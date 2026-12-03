import SimLab

/-!
# Axiom audit

`scripts/check_axioms.py` builds this file and fails if any listed theorem depends on an
axiom other than `propext`, `Classical.choice`, `Quot.sound`, or on `sorryAx`.
Add every theorem declared "proved" in `research/THEOREMS.md` here.
-/

#print axioms SimLab.not_countable_obs
#print axioms SimLab.not_subset_of_countable
#print axioms SimLab.no_certificate_simulated
#print axioms SimLab.no_certificate_fundamental
#print axioms SimLab.not_verifiesInLimit_compl
#print axioms SimLab.not_decidesInLimit
#print axioms SimLab.mindChange_verifies
#print axioms SimLab.exists_verifiesInLimit_of_countable
#print axioms SimLab.asymmetry
#print axioms SimLab.simulable_countable
#print axioms SimLab.simulable_reproduces
#print axioms SimLab.turing_asymmetry
