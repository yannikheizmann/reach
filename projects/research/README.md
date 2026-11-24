# Alternative Representations of Neural Networks — Research Programme

Autonomous, sustained research into novel, mathematically clever ways to
represent neural networks (interpretability · compute · storage). The binding
instructions live in [GOAL.md](GOAL.md) — stable; the agent does not edit it
except on explicit user request.

**To resume work, read in order:** [STATE.md](STATE.md) →
[logs/cycles.md](logs/cycles.md) → [knowledge/map.md](knowledge/map.md).
Check underlying artifacts before trusting any summary.

## Layout
- `GOAL.md` — the binding research prompt (authoritative).
- `STATE.md` — restart document: current state, strongest findings, next actions.
- `logs/` — `decisions.md` (why directions are chosen/paused/rejected),
  `cycles.md` (research cycle records).
- `knowledge/` — `map.md` (research landscape + statuses), `sources.md`
  (bibliography with precise claim locations), `definitions.md` (objects and
  notation), `open-questions.md`, `litnotes/` (per-front literature notes).
- `hypotheses/` — hypothesis portfolio (`PORTFOLIO.md`) and records `H###-*.md`.
- `math/` — derivations, proofs, proof sketches (`notes/M###-*.md`).
- `experiments/` — reproducible experiments (code, configs, raw results,
  analysis). Conventions in `experiments/README.md`.
- `src/` — shared research code.
- `tools/` — environment/reproducibility scripts.

## Conventions
- Every non-trivial claim carries a status: **conjectured · partially
  supported · proved under assumptions · empirically validated · refuted ·
  unresolved**. Sources are cited with precise locations (section/theorem/page).
- Negative results, counterexamples, and rejected approaches are kept.
- Experiments: CPU-first, seeds pinned, raw small results committed,
  scope of each claim stated before evaluation.
