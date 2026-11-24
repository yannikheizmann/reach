# H023 — The certified resolution ladder r(N) (wave-4 candidate W4-3; record opened 2026-11-21 afternoon at the λ111 seed-test adjudication, per the declared wave-4 record-creation convention)

**Status: SEED-TESTED — POSITIVE (headroom).** Family:
certified storage. λ-number: λ111 (unit 127). Audit:
audits/lambda111-resolution-ladder/ (report.md — skeleton + frozen
bars ba926bc; results cd00671; adjudicated ACCEPT after full
orchestrator re-run, byte-matching).

## The object

For a net N: **r(N) := min{g ∈ {2,…,256} : CERT(g, N)}** where
CERT(g, N) is H018's validated two-face certification of the
g-rationalized core (realized exact drift d*_g ≤ the closed-form
δ_D-tube constant ∧ d*_g ≤ the frozen G-2 gate 1/16) — the
minimal quantization grid whose exact certification still holds:
a per-net storage invariant with a certificate (the
exact-arithmetic answer to the PTQ bits question).

## Seed-test results (λ111, adjudicated)

- **BAR-HEADROOM fires: r(N) ≤ 64 on 44/45 frozen exp-024 nets**
  (threshold 23/45): the certified-storage headroom is REAL —
  the exact certification survives grids 2–6 bits/weight coarser
  than the 1/256 training convention (histogram: 2:10, 4:1,
  8:13, 16:3, 32:10, 64:7, 128:1, 256:0). **BAR-FLOOR refuted
  (0/45): no net needs full training resolution.** Median at the
  5–6 bits/weight boundary.
- **The two-ladder separation datum (the garble's honest
  resolution):** the SECONDARY closed-form ladder r_cf (the
  ratified W4-3 object: min{g : δ_D^(g) ≤ 1/16}) saturates at
  training resolution (r_cf ≥ 256 on 26/45, ∞ on 10/45) even
  where the certification has bits of headroom — **H018's
  closed-form constants are CONSERVATIVE on this cohort, not
  tight.** Both readings preserved; neither silently dropped.
- **Verification:** 385/385 checks PASS (71.5 s): two-engine exact
  δ constants on all 450 (net, rung) pairs; 122 coarser-rung
  failures each with an exact witness point, hand-re-verified;
  357k fresh-point second-engine evaluations, zero violations;
  the positive control (CERT(256) on all 45) re-verified live;
  5 non-monotone pairs recorded, never massaged.

## Honest scoping

- Cohort scope: the frozen exp-024 45-net cohort (36 trained + 9
  random); the G-2 face is grid-sampled (~8k exact points/net).
  No scale or inference claim (§27 amendment honored).
- The certified-ladder answer is a per-net invariant, not a
  cohort bit-width.

## Nearest works (scan-grade; §29 re-audit owed before any FINDING-level claim)

Not the PTQ line (approximate, empirical, retraining-aware);
not QEBVerif (threshold object, no per-net minimal grid); not
H018 itself (H018 measured the cohort's δ_D(256) spread — the
LADDER below training resolution, with the realized-drift face,
is the new measurement).

## Follow-on options (registered)

1. The conservative-constants datum → an H018 tightening question
   (is the closed-form δ_D loose by a computable factor?).
2. The trained-vs-random ladder split (trained-36 median at
   16/32; random-9 concentrated at 8) — descriptive, flagged.

---

## DATED §29 GATE LAYER (per λ116, adjudicated 2026-11-21 afternoon): PASSED — BAR-NOVEL; the ladder claims are citable at FINDING-eligible scope

The §29 re-audit engaged the quantization-verification
literature first-hand (QEBVerif 2212.02781 in full — ε and grid
are INPUTS (Def. 3), the threshold-for-given-grid class; the
Quadapter FM 2024 OA text — PROPERTY-RELATIVE per-layer minimal
bit-width via under-approximate preimages, unknown on failure;
Giacobbe–Henzinger–Lechner TACAS 2020 — bits with
point-verification + non-monotonicity; Aster — sound min-bits
for USER-GIVEN ε; CEG4N; GPTQ/Gholami/GPFQ surveys): **no
engaged source defines or measures a per-net minimal certified
quantization grid (the ladder r(N) with an exact two-face
certification) or a certified-headroom-below-training-resolution
census.** Each nearest work is credited as such in the record.
Cohort-scoped (§27); the FINDING-eligible statement is the
44/45 headroom census + the two-ladder separation datum.
