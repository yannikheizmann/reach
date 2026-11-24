# H024 — Point-location exact evaluation: the compiled-structure compute census (wave-4 seed W4-4; the wave-1 E2 debt; record opened 2026-11-21 afternoon at the λ115 seed-test adjudication, per the declared wave-4 record-creation convention)

**Status: SEED-TESTED — POSITIVE (BAR-WIN fires decisively).**
Family: computational efficiency / representation-adjacent
instrument. λ-number: λ115 (unit 131). Audit:
audits/lambda115-point-location/ (report.md — prereg frozen at
11dda74 before any run; results layer dbd72c9; adjudicated
ACCEPT after the orchestrator's analysis.py re-run, independent
JSON parse, AND a full fresh 229 s census re-run matching the
frozen artifact with zero non-timing diffs across all 40 nets).

## The object

The **compute-side question of the E2 debt**: for a certified
region representation of an exact [2,2,w≤5,1] rational net, is
exact evaluation via a compiled point-location structure cheaper
than the alternatives — (a) the direct forward pass D, (b) the
linear cell scan L — at the cohort's realized scale? The
structure S: per-slab arrays with binary search (impl A) and the
Sarnak–Tarjan persistent sweep (impl B), built over the frozen
region representation (reps.build), queried under a frozen
op-accounting convention (exact rational mul+add+cmp; two
independent counters).

## Seed-test results (λ115, adjudicated)

- **BAR-WIN fires: S is the strict cheapest of {S, L, D} on
  28/28 primary nets** (frozen threshold ≥ 15/28): S mean-of-means
  **15.12** exact ops/query (range 11.95–16.97) vs **D = 24.0
  exactly on every primary net** (the registered 7w+10 model at
  w=2; measured 24/31/38/45 at w=2/3/4/5) vs L 60.44
  (46.31–77.49). S/D win 1.41–2.01× and GROWS with width
  (~2.6× at w=5); S/L win 3.11–5.90×; L never beats even D
  (0/40); S beats the dense region-pattern evaluation R on
  40/40.
- **The mechanism measured:** realized arrangements are coarse
  (6–16 computation-level cells vs capacity up to 128) — the
  log factor is ~2–3 comparisons while the dense forward pass
  pays for ALL units. The win lives in the
  overparameterized-but-coarse regime (exp-024's hunting
  ground, confirmed at exact-op-count level).
- **Boundary datum: c\* = c\*_D = 6 cells** — S beats both
  alternatives universally on the entire probed range (6–16
  cells, h ≤ 7); the crossover sits at or below the smallest
  realizable arrangements.
- **Integrity (G1): 0 mismatches on all 52,185 frozen queries**
  across five methods vs the independent machinery forward pass;
  impls A and B agree on every query; dual op counters agree
  exactly; red/green fires ≥ 154 mismatches/net when seeded.
- **Honest data:** Q\* amortization 51–225 queries (median 116)
  — the compiled form repays its build after ~10² exact
  queries; structure A storage 0.99–1.97× bytes_region;
  **persistence B loses space at this scale (1.14–2.26×)** —
  recorded against the classical Sarnak–Tarjan space credit.
- **A dated prereg correction:** the analytic aside's "D =
  5w+13" was a miscopy; measured/instrumented D = 7w+10; the
  bars gate on measured means, so the verdict is unaffected.

## Honest scoping (§27-compliant)

1. Exact-arithmetic op counts, NOT wall-clock; no latency claim.
2. 2D only; h ≤ 7; tiny scale (≤ 16 realized cells); the object
   does not lift to 3D flats (declared at prereg).
3. **NO trained-scale inference claim** (the §27 amendment).
4. The win's absolute size is modest (1.4–2.0× vs D) and its
   mechanism is arrangement coarseness relative to capacity.
5. The region-rep build (up to 80 s at w=5) is NOT amortized
   into the per-query claim — the pipeline is region-rep →
   structure (honest).
6. Cell-level compilation is the frozen convention; a
   piece-level structure could only improve S (not measured,
   not claimed).

## Prior-art status and the §29 debt

The point-location MACHINERY is classical and fully credited:
Lee–Preparata (slab decomposition), Sarnak–Tarjan (persistent
sweep), Kirkpatrick (hierarchical triangulation — structure not
chosen). The application package — exact NN evaluation compiled
over a certified arrangement with an exact-op-count census and
a both-way-bar'd boundary datum — is scan-grade scoped-novel;
**the full §29 first-hand re-audit is owed before any
FINDING-level claim** (search terms registered: "compiled model
evaluation", "point location inference", BDD-serving variants).

## Follow-on options (registered)

1. The §29 re-audit of the application package (the natural
   next gate if this is ever elevated).
2. A piece-level (glued equal-term) structure variant — could
   only improve S; would sharpen the boundary datum.
3. The 3D non-lift stands as declared; no follow-on there.

---

## DATED §29 GATE LAYER (per λ120, adjudicated 2026-11-21 evening): BAR-PARTIAL — the claim is NARROWED; two credit lines are MANDATORY in every restatement

The §29 re-audit (audits/lambda120-pointloc-reaudit/, adjudicated
ACCEPT after the orchestrator verified the decisive locator first-hand
at the author's own PDF) engaged sixteen sources across six fronts.
**The different-terminology trap fired a sixth time**: the
explicit-MPC world owns component (1) — compiling a certified
polyhedral partition into a point-location/search structure for exact
per-query affine evaluation — for PWA CONTROL LAWS (anchor:
**Tøndel–Johansen–Bemporad, "Evaluation of piecewise affine control
via binary search tree", Automatica 39(5):945–950 (2003)**, DOI
10.1016/S0005-1098(02)00308-4; supporting line: Baotić 2008, Bayat
2011/2012, Fuchs–Jones–Morari 2010, Mönnigmann 2011, Zhang 2016/2018,
Xiu 2018, Schulze–Bertol–Raffo 2022; context: Bemporad–Morari–Dua–
Pistikopoulos 2002; Knyazev–Zhu–Di Cairano 2015).

**The narrowed claim (binding language for every FINDING-level
restatement):** *"The application of certified-arrangement
point-location compilation to NEURAL NETWORK evaluation — compiling
a net's exact region representation (frozen certified-box machinery)
into slab/persistent point-location structures for exact per-query
evaluation — together with the first EXACT-OP-COUNT census (rational
mul+add+cmp, dual independent counters) of structure-vs-scan-vs-
forward-pass costs over a frozen net cohort, the c\* boundary datum
and the D = 7w+10 width-scaling mechanism, under preregistered
both-way bars. The partition-to-search-structure compilation itself
is classical in computational geometry (Lee–Preparata 1977 /
Sarnak–Tarjan 1986 / Kirkpatrick 1983) and is an established
application in explicit MPC for control laws (Tøndel–Johansen–
Bemporad 2003 et seq.); the NN instance, the exact-arithmetic census
against the forward pass, and the boundary datum are the delta."*

**Scope notes (binding):** (a) the census is tiny-scale, 2D, h ≤ 7,
exact-arithmetic — never wall-clock; §27 no-trained-scale-claim
intact; (b) **Aytekin 2022 (arXiv:2210.05189) must be cited as the
nearest NN-side exact-representation-with-toy-op-savings precedent**;
(c) the Hanin–Rolnick/Serra coarse-arrangement convergence is
mechanism context, not ours; (d) scan-grade negatives are dated
2026-11-21 and never load-bearing without re-scan at any future
elevation.

---

## DATED CORRECTION LINE (per the λ122 adversarial review, adjudicated 2026-11-21 night): the Q\* median

The "Q\* amortization 51–225 queries (median 116)" datum above:
the true primary-cohort median is **113.3** (midpair 111.1 and
115.5 over the 28 primary nets — orchestrator-recomputed from
the frozen results JSON); the lane's "116" was median_high
(115.5) rounded half-up. The range 51–225 is correct; the datum
is non-gating (no bar involved). Also corrected: the "0.50×–
2.53× vs the cells-rep byte model" storage figure in the λ115
report does not reproduce from the frozen JSON's fields; the
reproducible primary-cohort numbers are A/cellsrep 0.67–1.05
and cellsrep/region 1.09–2.62. The gating storage headliners
(A/region 0.99–1.97; B/region 1.14–2.26 — persistence loses
space at this scale) verify exactly.
