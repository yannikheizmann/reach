# exp-032 — the Wall Law closed form: derivation + census audit (probe)

Status: **DERIVATION LAYER + PRE-PREREG PROBE AUDIT: 552/552 exact.**
The mathematical write-up is
knowledge/frontiers/FB/PROOF-ATTEMPT-wall-law.md (the Closed-Form
Theorem, lemmas L1–L5, corollaries C1–C3).  This directory freezes
the audit that implements the theorem's right-hand sides verbatim
and compares the FULL canonical type (per-parent surv/cells +
small/certified glue counts) against the frozen exp-026 machinery
at every parameter point the programme has ever adjudicated:
the 408-point census universe + the 144 exp-031 fresh points,
walls and superpositions included.

**Result: 552/552 exact, 0 mismatches (26 s, CPU-only, exact
Fractions).**  During development one formula bug was found and
fixed against the machinery (the big-box Q_B merge term applies
only for ν ≥ 0); the fix and the honest note are in the proof
document §5.

## Why this matters

The wall law's two halves — walls = carrier box-events (exp-030)
and jumps = carrier-attached components (exp-031) — are now
COROLLARIES of an explicit closed form for the entire canonical
type: every component is a formula in the indicators
[δ<2W], [δ>−2W], [ν>0 ∧ −2W<δ<2W+2ν], [ν=1], [ν=0], [ν≥0], and
the wall locus is exactly the flip locus of these indicators
(C1); the Union Law is the term-by-term flip table (C2).  The
forward function of the family is constant (y = ReLU(x₂)); the
entire structure lives in the representation.

## Provenance (honesty record)

- The closed form was derived by hand from the machinery
  semantics BEFORE the audit ran; the audit was then run as a
  probe (all 552 points were previously-adjudicated parameters —
  no fresh prediction was tested by it).
- The registered OUT-OF-SAMPLE confirmation (fresh random
  parameters, kill criteria pre-committed) is FB-P3, executed as
  exp-033; prereg committed before that run.
- Second hand for the derivation + audit: λ69 (re-derive L1–L5
  independently; adversarially check the L5 equal-key enumeration
  and the L2 certified-box containment; re-run the audit).
