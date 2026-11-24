# λ111 (unit 127) — W4-3 SEED TEST: the certified resolution ladder r(N) (H023; fired by the orchestrator 2026-11-21 afternoon)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding, read it
first). Task: run the W4-3 seed test from the wave-4 slate — the
CERTIFIED RESOLUTION LADDER r(N). Results PROVISIONAL (§28); the
orchestrator adjudicates with first-hand re-verification.

## WRITE-FIRST + PREREGISTRATION (binding, in this order)

1. Create audits/lambda111-resolution-ladder/report.md with the
   skeleton (definitions, the ladder-search plan, the
   PRE-REGISTERED both-way bars, PENDING verdict, dated) and
   commit (prefix "λ111 ladder:") BEFORE any other work. Bars
   frozen at that commit.
2. Then implement, run, verify, land the verdict per the bars.

## The ratified candidate definition (audits/lambda107-wave4-synthesis/report.md, W4-3 section — read it IN FULL; also read the H018 record + its dated layers)

**The object.** For a net N: the **resolution ladder** r(N) := for
each candidate quantization grid 1/g (g = the grid denominator —
the ladder), the status of the closed-form exact rational
certification δ_D (H018's machinery: the certified core + the
δ-tube constants) when N's parameters are rationalized to that
grid. r(N) := the MINIMAL g such that the exact δ_D certification
still holds on the frozen box — a per-net storage invariant with
a certificate (the exact-arithmetic answer to the PTQ bits
question). Declare and freeze: the rationalization convention
(the H018/exp-024 1/256 convention generalized to 1/g), the
certification predicate (exact δ_D ≤ the certified bound — read
the H018 record for the precise stored-(core, δ) framing), and
the ladder step set (e.g. g ∈ {2, 4, 8, 16, 32, 64, 128, 256,
512, 1024} — freeze the exact set).

**Cohort:** the exp-024 45-net trained cohort (the H018/exp-024
machinery exists; if the full 45 is too slow, preregister a
frozen subset + declare the full census as the follow-up —
prefer the full 45 if it fits the minutes budget).

## Pre-registered both-way bars (declare BEFORE any run)

- **BAR-HEADROOM:** r(N) is meaningfully BELOW the 1/256 training
  grid on a majority of nets (declare the threshold) → the
  certified-storage headroom is real: the certificate survives
  coarser grids than training used (report the per-net ladder
  tables).
- **BAR-FLOOR:** r(N) = the training grid (or above) on a
  majority — the certification needs the full training
  resolution; the storage question closes at the floor (report
  honestly — either outcome CLOSES the certified-storage
  question, per the slate).
- Verification (pre-commit): every claimed certification
  reproduced by a second engine (fresh-point exact evaluation
  within the δ-tube vs the certified core); every claimed
  FAILURE at coarser grids cross-checked (the failure is real,
  not a machinery artifact — exhibit the exact failure point);
  positive control (the net's own training grid certifies:
  r(N) ≤ 256 must hold for every net or the machinery is broken).

## Constraints

- Read-only on the repo EXCEPT audits/lambda111-resolution-ladder/
  (create it). Do NOT edit any record, the portfolio, or STATE.
- MINUTES-scale compute MAX (auditor budget; if the ladder search
  exceeds it, preregister the subset rule — never silently
  truncate).
- Exact Fractions; int coefficients coerced at load;
  tropics.certified_box(net) returns (constraints, M) — scalar
  SECOND. NEVER import probe_l92.py; copy frozen code with dated
  provenance notes.
- UNTOUCHABLE: experiments/exp-042-h008-pocket-tilt (in flight),
  audits/lambda109-gauge-orbit-atlas (a parallel lane).
- If anything in THIS prompt looks garbled, record it and
  proceed (λ100/λ101 lesson).

Commit incrementally (prefix "λ111 ladder:"), push, end with the
concise verdict summary. If you exit without committing the
skeleton first, that is a mandate violation — record any failure
honestly rather than exiting silently.
