# PREREGISTRATION FG-P1 — the arrangement/function-vs-parameter entropy
# headroom measurement (H005-P2), the F-G frontier's first probe

Written 2026-11-20, BEFORE any run of this probe. Binding prediction
layer below. Probe-grade (pre-registration discipline: predictions
frozen before execution; first-hand execution acceptable for probes;
any FINDING-level claim requires the second hand per the standing
protocol).

## Objective

Measure, on the deterministic 10,000-net small-integer ensemble
(seed 20261120, [2,2,2,1], values F(next(g) % 5 − 2), zeros allowed —
the E-FD-027-d ensemble, already frozen), the plug-in entropies of:

- **H(func)**: the FUNCTION key — SHA of the canonical region JSON
  (reps.build output; two nets have equal keys iff they compute the
  same f on the box, up to the machinery's canonicity);
- **H(type)**: the TROPICAL TYPE key (run_fb1b's canonical pruned
  type; error-class-10 guardrail: fb._dp_cache.clear() before every
  fresh-net call) — measured on a 2,000-net PREFIX subsample if the
  full pass is slow (pre-committed);
- **H(par)**: the PARAMETER tuple key — SHA of the raw
  (W1, b1, W2, b2, outw) tuple.

and the headroom ratios H(func)/H(par) and H(type)/H(par) (log base
2 throughout; plug-in entropy of the empirical distribution over the
survivors; skips from reps.build exceptions recorded with counts
and a classification sample).

## The floor lemma to be recorded with the results (P1, elementary)

Fix the ensemble. Any exactly-correct representation that
distinguishes all ensemble functions from one another must assign
distinct codewords to distinct function classes; by source coding its
average length is ≥ H(func) bits per net (Shannon). Since H(func) ≤
H(par) always (the function is a deterministic image of the
parameters), the RATIO H(func)/H(par) measures the information-theoretic
headroom of ANY function-side (canonical) exact representation vs
storing parameters. Scope: this ensemble only; rational quanta are a
modeling choice (H005-P4 scope honesty).

## Frozen predictions (adjudication bars)

- **P-A (headroom exists at this scale):** H(func)/H(par) < 0.5.
  Bars: ratio ≤ 0.35 CONFIRMED-strong; 0.35–0.5 CONFIRMED-weak;
  ≥ 0.5 REFUTED (no headroom at this scale — the honest obituary
  branch, recorded as a scoped negative).
- **P-B (ordering):** H(type) < H(func) ≤ H(par), all three within
  the same order of magnitude at this scale. Bar: H(type) must not
  exceed H(func) by more than 1 bit (if it does, the type key is
  finer than the function on this ensemble — a real finding about
  the type machinery, to be investigated before any use).
- **P-C (degenerate-mass):** the function distribution has a
  heavy atom (the collapsed/degenerate nets computing few distinct
  simple functions). Bar: the single most common function class
  covers ≥ 5% of survivors. If not, record.

## Registered execution plan

Single deterministic pass (probe executor `fg_p1_entropy.py`):
regenerate the ensemble (same LCG discipline as E-FD-027-d),
reps.build per net; on success hash region JSON; hash parameter
tuple; on the 2,000-net prefix also compute the tropical type key
(with the cache-clear guardrail); write results JSON + verbatim
output; a dated results layer in the exp dir
experiments/exp-039-fg1-entropy-headroom/ (new). No edits to frozen
files. Exact integers/Fractions; no randomness beyond the frozen LCG.

## Honest cost accounting

~25–35 min single-core (10,000 × reps.build + 2,000 × type_key);
CPU only. Result storage: one JSON + one output text.

## Out of scope (explicit)

- Any trained-net claim (float parameters — quanta are a modeling
  choice).
- Any claim that headroom at [2,2,2,1] transfers to depth/width ≥ 3.
- Compression-schema claims (the ratio bounds the OPPORTUNITY, not
  any particular coder's achievement).
