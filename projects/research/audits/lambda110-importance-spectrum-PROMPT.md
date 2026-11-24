# λ110 (unit 126) — W4-2 SEED TEST: the exact unit-deletion importance spectrum σ(N) on the frozen cohorts (H022; fired by the orchestrator 2026-11-21 afternoon)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding, read it
first). Task: run the W4-2 seed test from the wave-4 slate — the
EXACT UNIT-DELETION IMPORTANCE SPECTRUM σ(N). Results
PROVISIONAL (§28); the orchestrator adjudicates with first-hand
re-verification.

## WRITE-FIRST + PREREGISTRATION (binding, in this order)

1. Create audits/lambda110-importance-spectrum/report.md with
   the skeleton (definitions, the exact sup-distance computation
   plan, the PRE-REGISTERED both-way bars, PENDING verdict,
   dated) and commit (prefix "λ110 spectrum:") BEFORE any other
   work. Bars frozen at that commit.
2. Then implement, run, verify, land the verdict per the bars.

## The ratified candidate definition (audits/lambda107-wave4-synthesis/report.md, W4-2 section — read it IN FULL)

**The object.** For a net N with units u₁…u_h and function f on
the frozen box: the importance spectrum σ(N) := the exact values
d_i := sup_{x ∈ B} |f(x) − f_{−i}(x)| for each single-unit
deletion (f_{−i} = the function of N with unit u_i deleted,
weights reconnected exactly as the classical LEO/pruning
convention — DECLARE the exact deletion convention in the
preregistration and freeze it; note the κ-safe dead-unit
absorption from λ99/λ104 as the natural convention candidate).
**U_eff(N)** := the number of units with d_i > 0 — the exact
effective-unit count. All values EXACT (Fractions), no sampling
of the sup: the sup of the PWL difference |f − f_{−i}| over the
box is attained on the refined vertices of the COMMON REFINEMENT
of the two arrangements (the λ108 Lemma-2 pattern — read
audits/lambda108-minimax-coarsening/report.md, Lemma 2, and
reuse the mechanism with dated provenance notes, code copied,
never imported across frozen boundaries).

## Cohorts (frozen; declare the order in the prereg)

1. The exp-038 28-net untrained biased-LCG cohort (the H019
   census cohort; frozen wall/subsegment data exists).
2. The exp-024 45-net trained cohort survivors (if minutes allow;
   otherwise a frozen preregistered subset).

## Pre-registered both-way bars (declare BEFORE any run)

- **BAR-CONCENTRATION:** on a majority of nets the spectrum
  concentrates: a small dominant set (declare the exact threshold,
  e.g. the top-k units carrying ≥ a declared fraction of
  Σd_i, both thresholds frozen in the prereg) — then exact
  ranked skeletons are real and the object is a candidate
  interpretability instrument (report the per-net tables).
- **BAR-FLAT:** the spectrum is flat on a majority of nets
  (declared threshold) — then the deletion-importance boundary
  theory negative fires: no exact ranked skeleton at unit
  granularity on these cohorts (report honestly).
- **BAR-ZERO:** report U_eff(N) per net exactly; the d_i = 0
  stratum is the LEO tier (exact redundancy); its cohort size is
  itself a registered measurement (LEO's certificates are the
  d_i = 0 boundary of YOUR spectrum — state the relationship
  explicitly and credit LEO/Serra–Kumar–Ramalingam 2020 +
  Molchanov et al. 2017 as the nearest works, per the λ107
  report's delta table).
- Verification protocol (pre-commit): every d_i reproduced by a
  SECOND engine (independent sup computation — e.g. fresh-grid
  certified upper bound meeting the vertex value exactly, or
  net_eval vs route_eval two-engine agreement on the refined
  vertices); every claimed d_i = 0 cross-checked by the LEO-style
  exact-equality certificate; a positive control (a net with a
  known-dead unit gives d = 0) and a negative control (an
  obviously load-bearing unit gives d > 0).

## Constraints

- Read-only on the repo EXCEPT
  audits/lambda110-importance-spectrum/ (create it). Do NOT edit
  any record, the portfolio, or STATE.
- Minutes-scale compute MAX (auditor budget; seconds preferred).
- Exact Fractions; int line coefficients coerced at load;
  tropics.certified_box(net) returns (constraints, M) — scalar
  SECOND. NEVER import probe_l92.py.
- UNTOUCHABLE: experiments/exp-042-h008-pocket-tilt (in flight),
  audits/lambda105-census-base-rate (landing in progress),
  audits/lambda109-gauge-orbit-atlas (a parallel lane).
- If anything in THIS prompt looks garbled, record it and
  proceed (λ100/λ101 lesson).

Commit incrementally (prefix "λ110 spectrum:"), push, end with
the concise verdict summary.
