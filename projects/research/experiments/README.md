# Experiment Conventions

- One directory per experiment: `experiments/<id>-<slug>/`.
- Every experiment directory contains:
  - `README.md`: research question, precise claim under test (stated before
    looking at results), method, expected support/refute evidence, limitations.
  - code (self-contained; pin seeds; no network at runtime).
  - `results/`: raw outputs (JSON/CSV) — committed if small (<1 MB total);
    larger artifacts: keep the generator script, commit only summaries.
  - `analysis.md`: interpretation, honest cost accounting (include conversion
    cost, routing cost, auxiliary structures), what would falsify next.
- Environment: record python/lib versions and hardware per experiment
  (reference `experiments/environment/`).
- Baselines: always include the straightforward dense implementation and any
  relevant known method (add once lit fronts identify them).
- Negative results are kept and linked from `logs/decisions.md`.
