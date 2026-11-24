# H035 — The distributional standard: exact ∫|f−g| certificates under a declared query distribution — is the typical-behavior object smaller than the weights?

**Status:** REGISTERED 2026-11-22 (embryonic; scan cleared, `knowledge/frontiers/NOVELTY-SCAN-LOG.md` 2026-11-22 entry). Probe not yet run.
**Goal property:** STORAGE (+ interpretability: an exact expected-behavior
table). **Scale:** the trained toy corpus (22 certified-nonconstant nets).
**Plain-language question:** *instead of storing what a network does at
every input — the standard whose cheap-certification route NOTE-9 just
measured dead — can we store what it does TYPICALLY: a tiny surrogate
with an EXACTLY COMPUTED bound on its distribution-matched error, and is
that object smaller than the network's weights?*

## The insight

NOTE-9's law is a WORST-CASE law: the certified-bound classes cannot
serve sup-error gates. The distributional standard is a different
currency — and for PLNNs it is EXACTLY computable per net with no
bound propagation at all: per-cell rational integration of |f − g|
over the certified partition (∫, ∫f, ∫|f−g| in exact Fractions).
No sampling, no blindness — the certificate is the partition's own
arithmetic. The question is whether the currency shift pays in BYTES:
a surrogate whose exact distributional error is certified at the
declared gate, priced against the weights' own entropy floor (~7–11 B
at toy scale). Either direction is packageable: a win registers the
first confirmed non-exact-representation-family storage anchor; a
kill extends the H032/NOTE-9 boundary law across the sup→L¹ line
("typicality does not rescue what worst-case killed") — a clean
negative completing NOTE-9's positive-negative pair.

## The cheap falsifier (probe design)

For each of the 22 nets: (i) import the certified partition machinery
and row-zero byte conventions VERBATIM; (ii) the declared distribution
for the primary standard: UNIFORM on B (exact per-cell integration);
the training-data empirical distribution reported as context; (iii)
two pre-registered surrogate members, both with EXACT certificates:
  - **F0 = the exact L¹-optimal constant** — the exact median of f
    under the distribution (computable exactly from the partition);
  - **F1 = the exact-L²-optimal affine** (exact least squares from
    the partition moments) with its exact L¹ certificate — declared
    NOT L¹-optimal (the honest caveat; a stronger member would only
    strengthen a kill's caveat, and a win registers regardless);
(iv) byte price per the row-zero conventions (quantized parameter
field, H032-style honest accounting, identity ≠ cost); (v) the gate:
∫|f−g| ≤ 1/16 under the declared distribution (same number as the
bake-off gate, DIFFERENT meaning, declared as such) with the
relative version ∫|f−g| ≤ 25%·∫|f−median| as context.

**Bars (frozen before the run, both ways honest):**
- **W-DIST-STORAGE registers** iff min-byte certified member beats
  the row-zero entropy floor on ≥ 11/22 nets at the declared 1/16
  distributional gate.
- **K-DIST-STORAGE registers** iff no certified member beats row
  zero on ≥ 18/22 nets (the boundary law extends across the
  sup→L¹ line, with F1's non-optimality as the declared caveat).
- Between: MIXED with exact numbers.
- CPU: minutes-class, one process, nice 19 (heavy slot untouchable).

## Nearest works (≥3, exact deltas; scan-cleared)

1. **PLT — Piecewise Linear Transformation for aleatoric uncertainty
   propagation (AAAI 2024)** — OWNS: propagating input distributions
   through PLNNs with grid-refinement exactness limits, Monte-Carlo
   ground truth. DELTA: limit-exactness vs our exact rational
   per-cell certificates; and uncertainty propagation, not byte-
   priced certified surrogates.
2. **Actor, Huang & Trask, "Polynomial-Spline Neural Networks with
   Exact Integrals" (2021)** — OWNS: architectures with closed-form
   exact integrals (train-time, for variational/PDE problems). DELTA:
   purpose-built training-time architectures vs post-hoc exact
   certificates of TRAINED nets priced for storage.
3. **ExactLine (exact linear restrictions; exact Integrated
   Gradients) + OpenBox (closed-form PLNN regions)** — OWN: exact
   1D/region computation of PLNNs for interpretation. DELTA: exact
   box-level distributional-error certificates as a STORAGE
   standard, priced in bytes against the weights' own floor.
4. **Kolmogorov–Donoho rate-distortion over function classes (the
   deep-approximation survey framing)** — OWNS: class-level
   L² rate-distortion theory. DELTA: per-net, per-instance exact
   certificates and byte prices, not class sup-bounds. Named risk:
   classical L¹ piecewise-linear approximation theory (affects the
   surrogate family's optimality constants, not this measurement).

## What the outcome changes

Either the first confirmed outside-the-exact-family storage anchor
(the §28 rule-14 standing requirement, currently unmet since the
bake-off arc closed), or the NOTE-9 boundary law's extension across
the worst-case→distributional line — a packageable negative that
would make NOTE-9's story complete (both standards measured, both
priced, one law).

## Standing riders respected

Sampled supports never ground laws: all integrals and moments are
exact per-cell rational arithmetic over certified partitions; the
POOLING BAN holds (per-net tables); identity ≠ cost; the surrogate
carries its own honest parameter field; SC1-exclusion and the frozen
22-net fight set as in the bake-off.
