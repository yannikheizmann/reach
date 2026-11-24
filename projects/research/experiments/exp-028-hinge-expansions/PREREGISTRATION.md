# PREREGISTRATION — exp-028 (probe FC-P1): exact hinge-product expansions

Date: 2026-11-19 (night). Executor: FIRST-HAND (subagent path down —
9 documented session deaths; probes may be executed first-hand per
GOAL.md; two-hands at REGISTRATION remains binding). Design source:
knowledge/frontiers/FC/scout-FC-report-2026-11-19.md §4 (P-FC-1..5
quoted verbatim in §6). Machinery (imported VERBATIM via importlib):
exp-018 reps.py (build/route_eval — walls + region ground truth), 
exp-013 net_wnu + WS/DS/NUS, exp-016 NETS, exp-007 rp. Exact
Fractions; CPU-only; no randomness except the PINNED deterministic
LCG below.

## §0 THE MANDATORY GATING CHECK (run FIRST-HAND before this
registration was finalized — the scout's §4 condition)

Live sources verified this session (websearch + webfetch):
1. MathOverflow q249691 "Is there any structure theorem for piecewise
   linear functions?" (H. Richman's answer, 2017): a finite sum of
   continuous 2-piece linear functions has break locus a HYPERPLANE
   ARRANGEMENT, so plain degree-1 hinge sums cannot represent e.g.
   max{0,x,y}; the (d+1)-piece max analogue also fails. ⟹ products
   (K ≥ 2) are structurally necessary in general; the answer does NOT
   settle arrangement-restricted spanning by hinge products.
2. Koutschan–Pfitzinger et al., arXiv:2305.16933 / 2406.02421; and
   Goujon–Campos–Unser, arXiv:2203.05261: every CPWL F: R^n → R is a
   linear combination of MAX of at most n+1 affine functions — the
   max-side (tropical) classical line. NOT an additive hinge-product
   basis; not arrangement-restricted; not a per-net conversion.
3. Dahmen–Micchelli truncated powers / box splines; Holtz–Ron "Power
   ideals of hyperplane arrangements"; De Concini–Procesi–Vergne
   (arXiv:1408.4041, the D(X)/DM(X) spaces "spanned by the local
   pieces of splines and vector partition functions"): products of
   ONE-SIDED powers of linear forms are the classical spanning
   toolkit for spline spaces on arrangements — but the span is
   CONFIGURATION-DEPENDENT (unimodularity phenomena; truncated-power
   spans can be proper subspaces of the full spline space).

**VERDICT (recorded before any run): the spanning lemma is
STANDING-ON-ADJACENT, NOT settled-classical.** No verified source
states "products of hinges of a fixed arrangement's defining forms
span its C⁰ PWL space" as a theorem; the configuration-dependence in
source 3 makes P-FC-1 a genuine empirical question whose FAILURE
would be a finding. NO novelty claim is made on the existence
mathematics. The open package (scout §3 verbatim): net-INDUCED
library + the bent-kink subtlety + exact per-net conversion + size
laws + measured costs + coefficient reading rules + dedup. The
bent-kink subtlety (scout §3, restated): a depth-2 unit's zero
locus is a BENT POLYLINE, so affine-argument atoms suffice only if
the library includes the subset-sum ("tropical monomial") affine
forms of each unit; Lu 2101.11286 shows plain degree-1 sums are
insufficient in general, so genuine products ARE needed.

## §1 The object

For a d=2 three-layer ReLU net, the expansion
  f(x) = c₀ + a₁x₁ + a₂x₂ + Σ_α c_α · Π_{k≤K} ReLU(s_{αk}·ℓ_{αk}(x)),
with K ≤ 2, affine forms ℓ drawn from the net's induced pattern-line
library, exact c_α ∈ ℚ.

**Library (pinned).** With level-1 unit affine forms u_k = W1[k]·x +
β_k (CORRECTION before the run: the family's W1 = diag(w,1), NOT the
identity — u₁ = w·x₁ + δ; the library uses the ACTUAL unit forms, so
no generality is lost; the 30 randoms and the six do have W1 = I),
level-2 rows (w_j, c_j), outw v, fold bias b3:
- L0: affine part {1, x₁, x₂} (always present, no hinge atoms).
- L1 forms: u_k = W1[k]·x + β_k for each level-1 unit k.
- L2 forms: for each row j and each subset S ⊆ {1,2}, S ≠ ∅:
  m_{j,S} = Σ_{k∈S} w_{jk}·(x_k + β_k) + c_j  (the masked forms).
- L3 forms (insurance/escalation only): for each subset T of rows:
  M_T = Σ_{j∈T} v_j·m_{j,{1,2}} + b3.
Atoms: single hinges (±ℓ)₊ for library forms ℓ; pairs (±ℓ)₊(±ℓ')₊
for forms with DISTINCT canonical lines (self-products and
same-line rescalings EXCLUDED — they are piecewise-quadratic;
noted); pairs with opposite signs of the same form vanish
identically and are dropped. Per matched wall line only ONE
representative library form is kept (first in enumeration order
L1→L2→L3).

**PRIMARY library (the wall-aligned pruned subset).** Only atoms
whose EVERY form ℓ satisfies: the canonicalized line {ℓ = 0} is in
the net's exp-018 WALL inventory (reps.build walls, canonical
lines, matched up to positive scaling). Rationale (hand derivation,
§3): f's kinks lie exactly on wall lines; wall-aligned atoms are the
canonical sparse vocabulary; non-aligned atoms can only participate
through cancellations. If a wall line matches NO library form, or the
pruned solve is inconsistent → escalation E-FC-a (§5).

**Atom order (canonical, binds the pivot rule):** 1, x₁, x₂; then
singles sorted by (form, sign: + before −); then pairs sorted by
(forms, signs). All sort keys on canonicalized string tuples —
deterministic.

## §2 Cost models (exp-018 conventions recited; new pins marked)

Recited: ops_NET = 5·n1 + 7·n2; bytes_NET = 16·#params + 16;
ops_REGION = 5W + 5; bytes_REGION = 16·3·(P+W) + 2^W + 8.
NEW (pinned): form eval = 5 ops (exp-018's wall-test convention);
single hinge atom = 5 + 1 (ReLU) + 1 (scale) + 1 (accumulate) = 8;
pair atom = 5 + 1 + 5 + 1 + 1 (multiply) + 1 (scale) + 1 (accumulate)
= 15; affine part = 4. So ops_atom = 4 + 8·(#singles) + 15·(#pairs).
bytes_atom (deduped forms) = 16·(3 + 3·#distinct-forms + #atoms) + 8;
the naive non-deduped variant also recorded.

## §3 Hand derivation (why wall-aligned K ≤ 2 should work at d=2,
and where it can fail)

f is CPWL with cell structure refined by the wall arrangement
(exp-018). Define the gradient-jump along a wall line ℓ_i = 0:
between consecutive crossings with other wall lines, the two adjacent
terms are fixed, so the jump is an UNIVARIATE AFFINE function of the
line parameter, with kinks exactly at crossings. Single hinges
(±ℓ_i)₊ supply CONSTANT jumps along their line; the pair (ℓ_i)₊(ℓ_j)₊
supplies along ℓ_i a hinge in the line parameter with kink at the
ℓ_i∩ℓ_j crossing (and vice versa on ℓ_j — the COUPLING). Univariate
PWL with knots at crossing points is classically spanned by hinges at
those knots. So wall-aligned K ≤ 2 atoms have exactly the vocabulary
needed — EXCEPT the coupling: one pair atom contributes linked
hinges on TWO lines with ONE coefficient, and the multivariate
system may be inconsistent for some configurations (the
power-ideal/configuration-dependence of §0.3). This is the precise
open point P-FC-1 adjudicates. Hand-pinned calibration instances
(derived before any run): family: f = σ(x₂) = (x₂)₊ → support 1
(the library contains u₂ = x₂); D1: f = (u₁)₊ + (u₂)₊ (verified by
hand on all four parents — support 2, coefficients (1,1)); D5: f
constant (support 0, pure affine part).

## §4 Universe (pinned)

(a) the 408-net exp-013 ν-family (enumeration verbatim
    WS×DS×NUS);
(b) the six exp-016 designed nets D1, D1p, D2, D3, D4, D5;
(c) 30 SEEDED deterministic rational nets (generic negative
    controls): [2,2,2,1], W1 = I; parameters from the pinned LCG
    x ← (1664525·x + 1013904223) mod 2³², seed = 1000·k + 7 for
    net k = 1..30; every draw r = (x mod 25 − 12)/6 ∈ {−2, …, 2}
    (denominator 6); b1 = (r, r), W2 rows ((r, r), (r, r)), b2 =
    (r, r), outw = (r, r); REDRAW (next LCG value) until nonzero
    for WEIGHTS only (outw components, W2 entries); biases may be
    zero. Fully reproducible; recorded in the script verbatim.

## §5 Method (pinned)

Per net: (1) reps.build → walls, terms, table, cells (ground truth
+ G-1). (2) Enumerate the full library forms; canonicalize; match
wall lines (positive scaling) → pruned atom list. (3) Interpolation
system: atom values at the grid (−4,4,1/2) (289 points, exp-018's
registered grid) = f (forward pass, exact). (4) Exact Gauss–Jordan
RREF with leftmost pivoting (the canonical order above), exact
Fractions: consistency ⟺ existence with the pruned library. (5)
Support minimization (E-FC-b, pre-registered): TRIGGERED ONLY when
the RREF support exceeds 15; literal greedy exact removal pass —
repeatedly, for each atom in the current support in ascending order
of |c_α|·sup_grid|atom|, re-solve the interpolation system over the
remaining support columns (exact RREF); remove the first atom whose
removal keeps the system consistent. Deterministic; strictly
support-shrinking so terminating; greedy ≠ global minimum (recorded
honestly as a bound, not "the" minimum).
(6) Validation gates: G-2: ZERO-TOLERANCE equality on the held-out
exact grid (−4,4,1/4) (81²... = 289→ step 1/4 gives 17×17 = 289?
no: (4−(−4))/(1/4) = 32 → 33×33 = 1089 points) against the forward
pass AND reps.route_eval independently; PLUS per-point contribution
recording for P-FC-4 on a 3-point sample. (7) Records: support
(RREF-canonical and minimized), ops/bytes per §2, coefficient
ranking |c_α|·sup_box|atom|, expansion canonical-form hash (P-FC-5).
Escalation E-FC-a: on unmatched wall or inconsistent pruned solve,
retry with the FULL library (all L1∪L2∪L3 forms, both signs, K ≤ 2);
still inconsistent → P-FC-1 FAILS for that net (the finding; record
the transcript).

## §6 Predictions (scout §4 verbatim) + calibration

- **P-FC-1 (existence):** "exact expansion exists for 100% of the
  universe with K ≤ 2 over the pattern-line library. Any exact-solve
  failure refutes the atom definition and is the finding."
  Calibration: family 408/408 PASS (f = (x₂)₊, hand-pinned); D-nets
  PASS (D1 support 2, D5 support 0, hand-pinned); randoms = the real
  test (configuration-dependence): NO directional prediction pinned —
  measured.
- **P-FC-2 (size/compression):** "generic support ≤ ~15 atoms;
  family nets collapse to 1 hinge (σ(x₂)); D-nets expose their dead
  rows as structurally-zero coefficient slots; support < trivial
  bound exactly when F-A's escape/wall census predicts degeneracy."
  Calibration: family 1 ✓ (pinned); D1 = 2 (pinned); D5 = 0 (pinned);
  dead rows (outw zero-entries) must contribute NO atoms (D1 row 1,
  D5 row 1&2-as-bent... recorded). Randoms: no directional pin.
  Caveat: the RREF-canonical support can exceed minimal; the
  minimized pass (E-FC-b) is the reported number.
- **P-FC-3 (one-shot evaluation, honest negative expected):**
  "atom-form ops ≥ 24 (LOSS vs forward pass) on generic nets; wins
  only on collapsed/degenerate nets. The registered comparison
  target is F-A's routed region form (10 ops) — the atom form is
  expected to LOSE to it; its value leg is interpretability +
  storage, and the probe must say so." Calibration: family:
  ops_atom = 12 < ops_NET = 31 and > ops_REGION = 10 (LOSES to
  REGION as predicted); D1: ops_atom = 4+16 = 20 < 24 ✓ wins;
  randoms: expected LOSS (pin: ≥ 24 on ≥ 25/30).
- **P-FC-4 (interpretability):** "the coefficient ranking constitutes
  an exact per-atom contribution decomposition f = Σ terms
  (verifiable per point); atom support recovers the same wall set as
  F-A's wall inventory (cross-strand consistency check)."
  Calibration note (honest): with the wall-aligned PRIMARY library,
  wall-recovery is true BY CONSTRUCTION (vacuous); its non-vacuous
  content = the exact per-point decomposition + which wall-aligned
  atoms carry nonzero coefficients; E-FC-a escalations (if any)
  would make wall-recovery non-trivial and are recorded as such.
- **P-FC-5 (dedup preview):** "the 414-net universe yields few
  distinct atom expansions (mirroring exp-018's 414→5), now as
  canonical closed forms without routing tables." Calibration: all
  408 family nets → ONE expansion ((x₂)₊, identical canonical form
  since the coefficient is exact and the form x₂ is shared); the six
  → ≤ 5 distinct; pinned: total distinct ≤ 8.

## §7 Gates

- G-1: reps.build matches exp-018 §4 frozen tables (family
  (2,1,154,10); D1/D1p/D2/D3/D4 (4,2,300,15); D5 (1,0,57,5)) — asserted.
- G-2: held-out zero-tolerance equality vs forward pass AND
  route_eval on the (−4,4,1/4) grid for every net — any failure
  halts for a dated layer.
- G-3: transcripts preserved verbatim; JSON per net; failed/escalated
  solves preserved.

## §8 Protocol

First-hand; pre-registration-first (this file precedes the run);
exact Fractions; freeze as experiments/exp-028-hinge-expansions/;
findings CANDIDATE pending second hand (λ65; subagent path down,
9/9 deaths documented; recovery conditions in STATE.md).
