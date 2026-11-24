# PREREGISTRATION FG-P1b — the struct-type entropy ordering (the
# H005 ordering leg; FG-P1's untested P-B, with the machinery that
# actually applies)

Written 2026-11-20, BEFORE any run. Binding bars below. Probe-grade
(first-hand execution acceptable; any FINDING-level claim requires
the second hand). Preconditions verified first-hand before this
prereg was frozen: e22probe.struct_key (via e15.structure) runs on
the E-FD-027-d [2,2,2,1] ensemble nets (6/6 distinct keys on the
first 6 nets, ~16 ms/net) — the machinery mismatch that voided
FG-P1's P-B does not arise here.

## Why this probe (recorded context)

FG-P1 (exp-039, frozen results) measured H(func)/H(par) = 0.868
(P-A REFUTED at scope) but its P-B ordering bar went UNTESTED: the
preregistered run_fb1b.type_key is built for the fb-family
architecture and threw TypeError on 1,968/2,000 attempts. The
[2,2,2,1] combinatorial type that DOES apply is the frozen exp-022
struct_key (dims1 + joint dims + FD set + FD term-merge partition;
coefficients ignored) — the same key the exp-029 census used as its
combinatorial-entry definition.

## Objective

On the SAME frozen E-FD-027-d ensemble (seed 20261120, [2,2,2,1],
values F(next(g) % 5 − 2), 10,000 nets, SAME net order), single
deterministic pass computing per net:

- **par_key** = sha256 of the canonical parameter tuple (FG-P1
  convention verbatim);
- **func_key** = sha256 of the canonical region JSON (reps.build;
  FG-P1 convention verbatim — recomputed, not imported, so this run
  is self-contained and per-net cross-tabs are possible);
- **struct_key** = sha256 of e22probe.struct_key(e15.structure(net)).

Store the per-net key triple (results JSON); entropies over the
reps.build survivors (skips recorded as in FG-P1).

## Frozen predictions (adjudication bars)

- **P-B1 (coarsening theorem check):** does same func_key imply
  same struct_key on this ensemble? 0 split function classes ⟹
  struct is a TRUE COARSING of function here (record as a positive
  structural fact, feeding H(struct) ≤ H(func)). ≥ 1 split class ⟹
  EXHIBIT the pair of same-function/different-struct nets (a real
  machinery finding: function-equivalent nets with non-equivalent
  combinatorial types — notable for canonicity).
- **P-B2 (the ordering bar FG-P1 could not test):** the ratio
  H(struct)/H(func). Bars: < 0.5 CONFIRMED-strong (the combinatorial
  type is a genuinely cheap sketch of the function on this
  ensemble); 0.5–<1 CONFIRMED-weak; ≥ 1 REFUTED (no coarsening
  headroom via THIS type machinery — the ordering-leg obituary,
  scoped to exp-022 struct_key, NOT to "types" in general).
- **P-B3 (atom structure, no gate):** report distinct counts and
  the top struct-class share alongside the ratios (honesty
  constraints on the report, per FG-P1's precedent).

## Registered execution plan

Single deterministic pass, executor `fg_p1b_struct_entropy.py` in
experiments/exp-039-fg1-entropy-headroom/ (same dir as FG-P1;
this is its sequel probe). Exact Fractions; no randomness beyond
the frozen LCG; full verbatim output + results JSON; dated results
layer in the dir README. Cache note: e15.structure recomputes per
call (no net-keyed memo; class-10 discipline recorded in output).
QUEUED behind the user's serial compute policy — do NOT launch
while the watcher queue (audits/serial-resume.log) is non-empty.

## Honest cost accounting

~50–60 min single-core (10,000 × reps.build ≈ 48 min dominates;
structure+struct_key ≈ 16 ms/net; hashing negligible). Result
storage: one JSON (~4 MB with key triples) + one output text.

## Out of scope (explicit)

- Any claim beyond the exp-022 struct_key as the type machinery.
- Trained nets (float parameters); transfer beyond [2,2,2,1]; any
  compression-schema claim (ratios bound OPPORTUNITY, not a coder).
