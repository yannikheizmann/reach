# PREREGISTRATION FB-P3 — the Wall Law closed form, out-of-sample confirmation (fresh random parameters)

**Registered 2026-11-19 (window 5), BEFORE any run.**
The closed form (exp-032; statement =
knowledge/frontiers/FB/PROOF-ATTEMPT-wall-law.md §1, lemmas §2)
was derived by hand and audited at the 552 previously-adjudicated
points (pre-prereg probe, 552/552).  **FB-P3 tests it at 400
fresh, never-adjudicated parameter triples.**  Kill criteria
pre-committed below; no post-hoc rescue.

## The prediction under test

For every registered triple (w, δ, ν): canonical(machinery key)
== canonical(closed-form key), comparing the FULL tuple (per-parent
(survP, survQ, cells); small_glob; big_glob), with the machinery
key from the frozen exp-026 code (key_at/canonical, unmodified)
and the closed-form key from the frozen exp-032 module
(fb2_closed_form.predicted_key, unmodified).

## Universe (400 fresh points, pinned deterministic)

Generator: the programme's pinned LCG (x ↦ 1664525·x + 1013904223
mod 2³²; same convention as exp-028), seeds 1000·k + 70007 for
k = 1..40, values v(k-step) = F(next(g) mod 25 − 12, 6) (rationals
in [−2, 2] with denominator 6), nonzero() = resample while 0.

- **Set A (wall-anchored δ), 240 points.**  Per k = 1..40:
  w = nonzero(), ν = v() (any value, 0 allowed), then six δ values:
  δ ∈ {2W, −2W, 2ν+2W, −(2ν+2W), v(), v()} (W = |w|).  The first
  four anchor the parameter ON each δ-wall formula value (or the
  predicted-calm shadowed loci; coincidences between them — e.g.
  at ν = 0 — are legitimate superposition tests, not exclusions);
  the last two are generic off-wall δ.  Every triple is fresh.
- **Set B (ν-anchored), 160 points.**  Per k = 1..40:
  w = nonzero(), δ = v() (any value, wall coincidences possible
  and legitimate), then four ν values: ν ∈ {0, 1, v(), v()}.
  ν ∈ {0, 1} anchor ON the ν-walls at fresh (w, δ); the other two
  are generic.

All 400 triples are recorded verbatim in the run output before
comparison (reproducible from the seeds alone).

## Kill criteria (pre-committed)

- K1: any triple where canonical(machinery) ≠ canonical(closed
  form) — recorded verbatim with the component-level diff.
- Verdict: 400/400 exact → the closed form holds out-of-sample at
  the registered universe; the Wall Law corollaries (C1–C3) stand
  at census + out-of-sample grade, pending only the second hand.
  ANY mismatch → the closed form is refuted or scoped by exactly
  the failing clause; every mismatch recorded verbatim.

## Cost (honest)

400 machinery type_key calls (each ≈ certified_box + box runs)
plus trivial closed-form evaluation; expected ≈ 2–5 min, CPU-only,
exact arithmetic.  Logged verbatim.

## Two-hands / provenance

Designer = this prereg + the committed exp-032 closed form (893ea20);
executor = first-hand script importing both frozen modules
unmodified.  The 552-point probe ran BEFORE this registration and
touched ONLY previously-adjudicated points.  Second hand: λ69
(re-derivation of L1–L5 + re-run of both audits + this run).
