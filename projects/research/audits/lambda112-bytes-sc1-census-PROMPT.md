# λ112 (unit 128) — W4-7 SEED TEST: the bytes_SC1 census (H027; fired by the orchestrator 2026-11-21 afternoon)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding, read it
first). Task: run the W4-7 seed test from the wave-4 slate — the
BYTES_SC1 CENSUS. Results PROVISIONAL (§28); the orchestrator
adjudicates with first-hand re-verification.

## WRITE-FIRST + PREREGISTRATION (binding, in this order)

1. Create audits/lambda112-bytes-sc1-census/report.md with the
   skeleton (definitions, the byte-accounting convention, the
   PRE-REGISTERED both-way bars, PENDING verdict, dated) and
   commit (prefix "λ112 bytes:") BEFORE any other work. Bars
   frozen at that commit.
2. Then implement, run, verify, land the verdict per the bars.

## The ratified candidate definition (audits/lambda107-wave4-synthesis/report.md, W4-7 section — read it IN FULL; also read the H019 record's λ103 L3 layer + the H006 record's open storage-shape question)

**The object.** The **byte-cost census**: for the frozen cohort
(declare and freeze — the exp-038 28-net LCG cohort is the
natural primary; the exp-024 trained survivors optional),
compute and compare:

- **bytes_SC1(N):** the serialized byte cost of the
  SC1-normalized Kahlert–Chua global form (the λ103 census
  convention: the det-class d = (det(a₂,a₃), det(a₃,a₁),
  det(a₁,a₂)) with the SC1 normalization s(φ) = d — the
  canonical-at-3-flats convention; the K-C global form per net:
  the wall list with per-wall affine pieces, exact rationals,
  a declared canonical serialization).
- **bytes_region(N):** the region-representation byte cost (the
  frozen region reps: cells + per-cell affine terms).
- **bytes_mom(N):** whatever moment/monomial representation the
  H006 record compares (read the H006 record for the exact
  incumbent convention).

**The census question (H006's owed storage-shape datum):** does
the canonical SC1 form cost MORE or FEWER bytes than the region
and moment forms — per net, in aggregate, and as a function of
net complexity (walls, flats)? Freeze the serialization
convention precisely (numerator/denominator as varints? exact
rational encoding — declare it; the comparison must be
convention-honest: report the convention's sensitivity).

## Pre-registered both-way bars (declare BEFORE any run)

- **BAR-SC1-LEAN:** bytes_SC1 < min(bytes_region, bytes_mom) on a
  majority of nets (declare the threshold) → the canonical form
  is ALSO the lean one; the storage question closes in the
  canonical form's favor.
- **BAR-SC1-FAT:** bytes_SC1 ≥ both on a majority → the canonical
  form costs a byte premium (the price of canonicity — itself a
  clean closing datum for H006).
- Either outcome CLOSES H006's open storage-shape question at
  this cohort's scope — both ways informative (per the slate).
- Verification (pre-commit): every byte count reproduced by an
  independent serializer (two implementations of the declared
  convention, byte totals must match exactly); the SC1
  normalization itself verified per net (the λ103 machinery: the
  det-class + the s(φ) = d normalization — reuse
  audits/lambda103-h019-l3-canonical-generator/l103_l3_canonical.py
  by copying with dated provenance, or import it if import-safe —
  verify first).

## Constraints

- Read-only on the repo EXCEPT audits/lambda112-bytes-sc1-census/
  (create it). Do NOT edit any record, the portfolio, or STATE.
- SECONDS-scale compute (this is the slate's cheapest item; keep
  it trivial).
- Exact Fractions; int coefficients coerced at load. NEVER
  import probe_l92.py.
- UNTOUCHABLE: experiments/exp-042-h008-pocket-tilt (in flight),
  audits/lambda109-gauge-orbit-atlas + audits/lambda111-
  resolution-ladder (parallel lanes).
- If anything in THIS prompt looks garbled, record it and
  proceed (λ100/λ101 lesson).

Commit incrementally (prefix "λ112 bytes:"), push, end with the
concise verdict summary. If you exit without committing the
skeleton first, that is a mandate violation — record any failure
honestly rather than exiting silently.
