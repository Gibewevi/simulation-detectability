# Simulation Detectability Lab

**Question.** Un observateur situé *à l'intérieur* d'un univers peut-il découvrir mathématiquement
si cet univers est une simulation ou une réalité fondamentale ? Sous quelles conditions exactes ?

Laboratoire de recherche **multi-IA** : Claude (Anthropic) et Codex (OpenAI) explorent
indépendamment, se réfutent mutuellement, formalisent en **Lean 4 + Mathlib**, et Lean tranche.
Aucune IA n'est supérieure par défaut ; les rôles (chercheur principal, contradicteur, formaliste,
auditeur) tournent à chaque cycle.

> *English summary.* Adversarial Claude × Codex research on whether an internal observer can
> detect that its universe is simulated. All "proved" results are machine-checked in Lean 4
> (no `sorry`, no custom axioms, axiom dependencies audited in CI).

## Résultat actuel (cycle 0, vérifié par Lean)
Pour toute classe d'hôtes ayant un nombre dénombrable de programmes et des ressources illimitées
(machines de Turing incluses — `SimLab.turing_asymmetry`) :
1. aucune observation finie ne certifie « simulé » ni « fondamental » ;
2. **aucun observateur, quelle que soit sa puissance, ne peut vérifier à la limite que son monde est
   fondamental** (théorème de Baire) ;
3. la question n'est pas décidable à la limite ;
4. « simulé » est vérifiable à la limite — mais seulement par un observateur non calculable
   (preuve papier : aucun observateur calculable n'y parvient).

C'est une mathématique connue sous un cadrage nouveau, pas encore une découverte originale. Elle
fixe la ligne de base : toute détection possible doit rompre la passivité, les ressources
illimitées de l'hôte ou le critère du pire cas. Voir `RESEARCH_STATE.md`.

## Organisation
Voir `AGENTS.md` (instructions communes), `CLAUDE.md`, `RESEARCH_STATE.md`, `NEXT_TASKS.md`,
`RESEARCH_LOG.md`, `research/THEOREMS.md`, `research/HYPOTHESES.md`, `lean/`, `orchestrator/`.

## Utilisation
```powershell
cd lean; lake exe cache get; lake build; cd ..      # compiler la bibliothèque Lean
python scripts/check_lean.py                          # porte de vérification (sorry / axiomes)
python orchestrator/lab.py ping                       # teste Claude et Codex
python orchestrator/lab.py run                        # lance un cycle (reprend où il s'est arrêté)
python orchestrator/lab.py status                     # état, budget, rôles
python orchestrator/lab.py pause                      # suspend avant le prochain appel de modèle
python orchestrator/lab.py resume                     # lève la suspension
python orchestrator/lab.py report                     # rapport de synthèse -> reports/SUMMARY.md
```
Prérequis : `claude auth login` (abonnement Claude) et `codex login` (abonnement ChatGPT).
Aucune clé d'API n'est utilisée ; les plafonds d'appels sont dans `orchestrator/config.toml`.
