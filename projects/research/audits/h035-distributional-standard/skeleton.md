# H035 — The distributional storage standard: exact ∫|f−g| certificates under uniform-on-B, byte-priced against row zero — PREREGISTRATION (write-first, frozen BEFORE any run)

Probe lane for `hypotheses/H035-distributional-standard-exact-L1-certificates.md`
(REGISTERED 2026-11-22, scan-cleared). All results PROVISIONAL (§18/§28)
until the orchestrator adjudicates. **Both-way bars frozen below, never
shopped; either direction is a clean finding and is reported honestly.**

**Plain-language question:** is a tiny surrogate with an EXACTLY COMPUTED
distribution-matched error bound — the partition's own rational
arithmetic, no sampling, no bound propagation — smaller in bytes than the
network's weights at the 1/16 gate? **Goal property: STORAGE. Scale: the
frozen 22 certified-nonconstant trained nets** (the bake-off fight set;
the 14 certified-constant nets are excluded — a constant's ~2-byte
degenerate win is HC-DIST-D below, not a finding).

## 1. BINDING imports (never re-derived, never recomputed)

1. **Corpus + conventions:** `audits/wp-harness-protocol/executor.py`
   (commit 176bef9) is IMPORTED as a module: its census rebuild path
   (`CEN`, `rebuild_corpus`, `loader_controls`), its quantizer `q_b`
   (floor(2^b·v+1/2)/2^b, ties toward +∞), its certified-error instrument
   (`build_ipnet` line sets + `certified_error` overlay-vertex scan, the
   §1.2 theorem), its `net_params`/`EDGES`/`BOX` conventions — all
   verbatim by import. B = [−2,2]² BINDING.
2. **Row zero:** `audits/wp-harness-protocol/results-wph.json` IMPORTED —
   per-net `bytes_star_1_16` (ent-bytes floor at the certified sup gate),
   `ent_bytes_b8`, and the exact per-b `err` strings + `raw_bytes` (the
   raw floor at the sup gate is DERIVED from the imported curve by exact
   Fraction comparison — no ε recomputation anywhere).
3. **The certified partition machinery:** the exp-018 F-A cells
   machinery (`experiments/exp-018-exact-rep-efficiency/reps.py` →
   `R.tropics`, `R.e2b`, `R.e4`): `masked_forms_direct`,
   `certified_box`, `net_sigma1`, `net_outw`, `subset_cells`,
   `e2b.unit_cons_from_state`, `e4.dim2d`, `net_eval`. The per-net
   partition is EXACTLY `R.build`'s own parent→subset_cells loop
   (reps.py l.262–274), executed with those imported functions; the
   cell's `term` ((t0,t1),tb) is f's affine form on the cell. The big
   certified box has M = 2+M0+M2 ≥ 2 by construction, so B ⊆ big box.
4. **The fight set:** `audits/wp-p7-canonical-form/results-wpp7.json`
   `classification.const_tags` IMPORTED (14 tags); the 22 = complement.
   Re-verified first-hand by the imported certified-error instrument
   (P-CONST below).

## 2. The declared distribution and the gate's meaning

- **PRIMARY (all bars):** UNIFORM on B, as a probability measure:
  E[g] := (1/16)·∫_B g dA. **The 1/16 distributional gate means
  E[|f−g|] ≤ 1/16** — same number as the bake-off sup gate, DIFFERENT
  meaning (mean error, not worst case; declared as such, per the H035
  record). All integrals are exact per-cell rational arithmetic over the
  certified partition — Fractions throughout, no sampling, no floats.
- **Relative context (no bar):** E[|f−g|] ≤ 25%·E[|f−m*|], m* = the
  exact median (§4).
- **Empirical context (no bar):** the census training data
  (`make_task(task, 300, TASK_SEED[task])`, regenerated verbatim;
  float64 coordinates converted to exact dyadic Fractions — the
  sanctioned census-mirror float use, declared). Reported: the empirical
  L¹ of the ideal members and of the empirical-median constant.

## 3. The certified partition, its clipping to B, and its certification

Per net: run build's loop over all 2^n1 layer-1 states s:
`cons1 = e2b.unit_cons_from_state(sigma1, s) + big`; skip if
`e4.dim2d(cons1) != 2`; `cL,_ = tropics.subset_cells(forms_all[s],
live, wF, cons1)`. Each cell carries `cons` (constraints a·x ≤ c,
exact Fractions, big box included) and `term`. **Clip to B:** add the 4
box constraints; the cell∩B polygon = all pairwise intersections of
constraint lines feasible w.r.t. all constraints (each such point is a
vertex — two non-parallel tight constraints force a 0-face), deduped,
sorted CCW by an exact comparator (no floats); cells with < 3 vertices
or zero area are dropped (measure zero). f is affine on every cell (the
WP-H §1.2 theorem's argument: parent pins layer-1 signs; the combo pins
each live layer-2 unit's masked-form sign; output linear).
**Certification bars:** P-COV (Σ clipped areas == 16 exactly, per net);
P-TERM (per cell, term == `R.net_eval` at EVERY polygon vertex and at
the vertex centroid — byte-equal); P-LINE (every canonicalized cons
line ∈ the WP-H `build_ipnet` line set ∪ box edges ∪ big-box lines);
P-GRID (exact-grid point-location routing vs `net_eval`: full 64×64
exp-024 probe grid on pwl3-a0-s0, fold-a1-s1, bump-a0-s1; 17×17 on the
rest).

## 4. Exact integration machinery (all Fractions unless stated)

- **Moments:** per polygon, fan triangulation from vertex 0; per
  triangle (CCW, J = cross(v1−v0, v2−v0) > 0): ∫1 = J/2;
  ∫x = J(x0+x1+x2)/6; likewise ∫y; ∫h (h affine) = J·(h0+h1+h2)/6;
  ∫x², ∫xy, ∫y² by the reference-triangle expansion (∫u=∫v=1/6,
  ∫u²=∫v²=1/12, ∫uv=1/24). Global moments by exact summation.
- **∫|h| (h piecewise affine):** per cell, split the polygon by the
  zero line of h (Sutherland–Hodgman clip against {h ≤ 0} and {h ≥ 0},
  exact); ∫|h| = ∫_{P+} h − ∫_{P−} h via the triangle formula.
- **measure(f ≤ t):** Σ_cells area(clip(cell, {term ≤ t})) — exact for
  any rational t. Between consecutive vertex values of f (the global
  breakpoint set V), measure is a quadratic Q(t) (per cell: sub-level
  caps shrink quadratically); the crossing piece is found by exact
  bisection over V; Q is pinned by 3 exact evaluations and GUARDED by a
  4th (P-MED-Q).
- **The exact median m*:** the smallest t with measure(f ≤ t) ≥ 8
  (half of 16) — the canonical L¹-optimal constant. If the crossing is
  at a breakpoint: m* ∈ ℚ. Else: solve Q(t) = 8 exactly; m* is rational
  or a quadratic algebraic a0+a1·√D (D square-free, a1 ≠ 0),
  represented exactly; roots selected by the crossing rule and guarded
  by monotonicity asserts. **Quantization of an algebraic m*:** q_b(m*)
  computed by exact field comparisons (sign of a0+a1√D via squaring) —
  no floats.
- **∫|f − m*| (relative-gate context, algebraic case included):** the
  same split machinery instantiated over ℚ(√D) (closed under the
  +,−,×,÷-by-rational the formulas need; triangle formula needs no
  centroid division).
- **F1's L² fit:** the exact L²-optimal affine g = αx+βy+γ solves the
  3×3 normal equations M[α,β,γ]ᵀ = [∫fx, ∫fy, ∫f]ᵀ, M = the exact Gram
  of {x,y,1} on B — solved by exact Fraction Gaussian elimination.

## 5. The two pre-registered members (both with EXACT certificates)

- **F0 = the exact L¹-optimal constant** = q_b(m*) at budget b: the
  quantized exact median (frozen tie rule; the member is the STORED
  object, so the certificate is on the quantized value — no shopping).
- **F1 = the exact-L²-optimal affine** (α,β,γ from §4) quantized
  componentwise by q_b — **declared NOT L¹-optimal** (the honest
  caveat, frozen: a stronger member would only strengthen a kill's
  caveat, and a win registers regardless).
- Certificate per (member, b): E[|f − member_b|] computed exactly on
  the partition. A member is CERTIFIED at the gate iff E ≤ 1/16
  (exact Fraction compare). If no (member, b) is certified, the net has
  no certified member (counts on the K side; reported).

## 6. Byte accounting (frozen; both directions of every bias stated)

- **Member field:** #p(F0) = 1, #p(F1) = 3 (the surrogate carries its
  own honest parameter field). Field bits = b·#p (the row-zero RAW
  convention, b ∈ {0..10} sweep verbatim). **member_bytes(b) =
  ceil(b·#p/8) + 1**: the +1 is the family-selector header byte (1 bit,
  conservatively ceil'd; P7's tag precedent). The budget b itself is
  NOT charged to either side (the frozen row-zero sweep convention,
  declared identically for row zero and members).
- **Entropy accounting for members: EXCLUDED, declared** — an order-0
  stream of 1–3 symbols has empirical entropy 0 bits: the model-cost
  exclusion that is conservative at n = 19–25 is ANTI-conservative at
  n ≤ 3 (the value would never be conveyed). Members are priced at
  raw + header; row zero is priced at its OWN frozen ent floor — the
  conservative direction for W (members overcharged, floor
  undercharged).
- **Row zero per net (imported):** PRIMARY floor = `bytes_star_1_16`
  (ent bytes at certified sup error ≤ 1/16). Context floors:
  `ent_bytes_b8`; the raw floor (min `raw_bytes` over the imported
  curve at exact err ≤ 1/16).
- **Beat:** min member bytes (over certified {F0,F1}×{0..10}) STRICTLY
  below the floor. Ties are not beats (honest both ways; tie counts
  reported). max|parameter| recorded per member (all O(1) at this
  scale — the b-bit raw charge mirrors row zero's own convention).

## 7. Hand cases (fully computed here; the smoke battery's pins)

- **HC-DIST-A (f = relu(x₁) on B; net [2,1,1,1]: W1=[[1,0]], b1=[0],
  W2=[[1]], b2=[0], W3=[[1]], b3=[0]):** partition = 2 cells (x₁ ≤ 0:
  f ≡ 0; x₁ ≥ 0: f = x₁). ∫_B f dA = 8 (E[f] = 1/2). measure(f ≤ t):
  0 (t<0), 4(t+2) (0≤t≤2), 16 → **median m* = 0 exactly** (measure
  hits 8 at the breakpoint). F0 = 0: ∫|f−F0| = 8. **F1 = (1/2, 0,
  1/2)** exactly (α = (32/3)/(64/3), γ = 8/16): **∫|f−F1| = 4** (four
  unit-contributions: [−2,−1] 1 + [−1,0] 1 + [0,1] 1 + [1,2] 1, each
  ×4). **F1 at b=0 = (1,0,1)** (tie rule): g = x+1 → **∫|f−g| = 12**
  (x≤0: |−x−1| integrates to 4 over [−2,0]; x≥0: |−1| integrates to 8).
- **HC-DIST-B (tent: f = 3 − |x−1| − |y−1|; net [2,4,1,1]: W1 =
  [[1,0],[−1,0],[0,1],[0,−1]], b1 = [−1,1,−1,1], W2 = [[−1,−1,−1,−1]],
  b2 = [0], W3 = [[1]], b3 = [3]):** ∫_B f dA = 48 − 5 − 5 = **38**
  (∫|x−1| over [−2,2] = 9/2+1/2 = 5, twice). Super-level sets = L1
  diamonds D_s centered (1,1), s = 3−t: measure(f ≤ t) = 16 − area(D_s
  ∩ B): area = 2s² (s ≤ 1); = 2s² − 2(s−1)² (1 ≤ s ≤ 2); = 4s − 2 +
  (s−2)²/2 (2 ≤ s ≤ 3, the two edge caps (s−1)² each overlap in a
  corner triangle (s−2)²/2). **Pins: measure(f ≤ 2) = 14; measure(f ≤
  3/2) = 12; measure(f ≤ 0) = 11/2.** The median: 16 − area = 8 on the
  third piece → s² + 4s − 16 = 0 → **s = 2√5 − 2, m* = 5 − 2√5**
  (IRRATIONAL — the algebraic path's pin; ∈ (0,1), the s ∈ (2,3)
  regime). **q_0(m*) = 1** (exact: 5.5 − 2√5 ≥ 1 ⟺ 81/4 ≥ 20 ✓;
  < 2 ⟺ 49/4 < 20 ✓). **∫|f − 3| = ∫|x−1| + ∫|y−1| = 10** (the
  |·|-split machinery's nontrivial pin).
- **HC-DIST-C (frozen tie-rule pins, re-verified via the imported
  q_b):** q_0(1/256) = 0; q_0(1/2) = 1; q_0(−1/2) = 0; q_1(3/4) = 1;
  q_1(1/3) = 1/2 (WP-H HC4 verbatim).
- **HC-DIST-D (constant net [2,1,1,1], zero weights, b3 = 5/8):**
  single cell (B), term (0,0),5/8. m* = 5/8 (measure(5/8) = 16);
  F0 = 5/8 with certificate 0; F1 = (0,0,5/8) with certificate 0;
  **first certified budget b = 3** (q_3(5/8) = 5/8 exact; b ≤ 2 errs
  3/8, 1/8, 1/8 > 1/16), **min member bytes = 2** (ceil(3/8)+1) — the
  degenerate constant-net win that the 22-net convention excludes.

## 8. RED controls (each must fire; silence = FAIL)

1. **RED-partition:** HC-DIST-A with the partition replaced by one
   whole-box cell (term (0,0),0) → P-TERM must fail (net_eval(2,0) = 2
   ≠ 0).
2. **RED-term:** HC-DIST-A with the right cell's term biased by +1/8 →
   P-TERM must fail.
3. **RED-coverage:** HC-DIST-A with the left cell dropped → P-COV must
   fail (Σ areas = 8 ≠ 16).
4. **RED-median:** the measure machinery with a flipped clip inequality
   → HC-DIST-B's pins (12 at 3/2; m* = 5−2√5) must NOT reproduce →
   fires.
5. **RED-float:** a float term coefficient; a float cons coefficient; a
   float in the median path → each must raise (declared type guard).

## 9. Production self-checks (P-bars; any failure = KILL, record, stop)

- **P1–P4:** loader-divergence controls verbatim (the imported
  `loader_controls`): 36/36, 9/9 keys; sizes 45/45; drift BITWISE equal
  to frozen run-3 on 45/45, all ≤ 1/16; final_mse bitwise 36/36.
- **P-CONST:** the imported certified-error instrument vs the
  constant-b3 net finds EXACTLY the 14 frozen const_tags (imported);
  the 22-net fight set is the complement. Spot re-derivation: ε_cert
  at b=0 and b=8 on pwl3-a0-s0 and xor4-a1-s2 equals the imported
  curve's exact err strings (b=8: "0").
- **P-COV, P-TERM, P-LINE, P-GRID:** as §3 (P-TERM and P-COV on every
  cell of every net; P-GRID as declared).
- **P-MED-Q:** the median piece's 4th-point quadratic consistency, and
  the monotonicity asserts around the root, on every net.
- **P-LC (layer-cake cross-path):** on xor4-a0-s0, ∫|f − b3| by the
  split machinery == ∫₀^∞ measure(|f−b3| > s) ds computed exactly from
  the measure machinery (piecewise-quadratic in s, 3-point fits +
  4th-point guards, exact piece integrals) — independent code paths.
- **P-EMP:** the 300 regenerated training points per task: count,
  |x| ≤ 2 (dyadic-exact), byte-identical regeneration.
- **P-DET:** the smoke battery AND the full registered computation each
  run TWICE in-process → byte-identical serialization.

## 10. Frozen both-way bars (never shopped)

- **W-DIST-STORAGE registers** iff the min-byte certified member
  STRICTLY beats the imported ent-floor `bytes_star_1_16` on ≥ 11 of
  the 22 nets at the declared distributional gate E[|f−g|] ≤ 1/16.
- **K-DIST-STORAGE registers** iff NO certified member beats row zero
  on ≥ 18 of the 22 (infeasible-member nets count on the K side).
- **Between: MIXED**, reported with exact per-net numbers.
- **Context (no bar):** the same counts against the raw-floor and the
  ent_bytes_b8-floor; the header-less variant (sensitivity); the
  relative-gate counts (E ≤ 25%·E[|f−m*|], ideal and stored members);
  per-net ideal-member L¹s (E[|f−m*|], E[|f−F1|]); the empirical-L¹
  context table; per-net argmin (family, b, bytes).

## 11. Executor + outputs

One script (`executor.py`), ONE process, `nice -n 19`, ≤ 10 CPU-min
(expected: minutes — the machinery is pure exact arithmetic over ≤ ~128
cells/net; the 45 census trainings ≈ seconds). Smoke battery first; the
registered run proceeds only if the battery behaves as preregistered.
Outputs: `results-h035.json` (compact, one net per line, exact
Fraction/Quad strings, per-member per-b certificates, bars) +
`report.md`; **wc -l of the two together ≤ 150, verified before
commit**; clock stamps verbatim from `date`. Lane touches only
`audits/h035-distributional-standard/`; targeted git add only. Commit
order: this skeleton FIRST, then executor, then run artifacts; push
each milestone. Pooling ban: per-net tables only; no sampled support
grounds any bar.

## 12. DATED PRE-RUN CORRECTION (2026-11-23, orchestrator first-hand re-derivation, BEFORE any executor run)

1. **HC-DIST-B's two AREA pins in §7 were 1-D conflations** in the
   hand derivation (the 1-D integral ∫_{−2}^{2}|x−1|dx = 5 was used
   without the y-extent 4):
   - `∫_B f dA = 38` → **8** (E[f] = 1/2): ∫_B(3−|x−1|−|y−1|)dA =
     3·16 − 4·5 − 4·5 = 8.
   - `∫|f−3| = 10` → **40** (E = 5/2): ∫_B(|x−1|+|y−1|)dA = 20+20.
   The measure pins (measure(f≤2)=14; ≤3/2:12; ≤0:11/2), the median
   m* = 5−2√5 (re-derived: measure(t) = 11/2+5t−t²/2 on t∈(0,1);
   t²−10t+5=0 → t = 5−2√5), and q_0(m*)=1 are re-derived first-hand
   and STAND. HC-DIST-A's pins (incl. ∫|f−F1| = 4, re-derived
   segment by segment) and HC-C/D STAND. Drift-risk (vi) named this
   defect class for this lane before the run; the smoke battery
   implements the CORRECTED pins.
2. **P-CONST's "constant-b3 net" is read as "the constant net with
   value f(0,0)"** (P7's rule_C1 convention, which the imported
   const_tags follow): a PLNN constant on B need not have its
   constant equal to b3 (hidden units can contribute a constant
   active part). The test: certified_error(A, [2,0,0,1] with
   b3 = f(0,0)) == 0 exactly. The 14 imported tags must reproduce.
3. **Cell-term convention (verified first-hand at the machine):**
   subset_cells' term is the PRE-b3 composite; f's affine form on a
   cell is term + b3 (P-TERM's definition enforces exactly this
   against net_eval at every vertex + the centroid). Declared here
   so the executor's +b3 is explicit, not silent.
4. **HC-DIST-B's net construction in §7 is a third hand defect,
   caught by the smoke battery BEFORE any run (2026-11-23):** the
   literal construction (W2 = (−1,−1,−1,−1), W3 = [[1]], b3 = 3)
   computes f ≡ 3 identically — z = −(|x−1|+|y−1|) ≤ 0 makes
   relu(z) = 0 everywhere, i.e. it is itself a certified-constant
   net. The §7 pins (measure values, m* = 5−2√5, ∫f = 8,
   ∫|f−3| = 40) unambiguously describe the TENT
   f = 3 − |x−1| − |y−1|, whose correct construction at the same
   sizes [2,4,1,1] is **W2 = (1,1,1,1), b2 = 0, W3 = [[−1]], b3 = 3**
   (z = |x−1|+|y−1| ≥ 0, so relu(z) = z and f = −z + 3). The
   smoke battery implements the corrected construction; all §7
   tent pins (as corrected by items 1–2) then reproduce exactly.

## §12(5) — DATED PRE-RUN CORRECTION 5, 2026-11-22 20:14 (the
## registered run of 20:09 was KILLED before its first production
## pass, still in smoke, after this defect was verified first-hand
## in the P-N1 lane + a scratch)

**Defect:** P-CONST's comparison set was TRAINED ∪ RANDOM against
the 14 TRAINED-only imported const_tags — unintentionally requiring
ZERO functionally-constant RANDOM nets. First-hand verification:
2/9 random nets ARE functionally constant (rnd-a0-s0, rnd-a0-s2,
certified_error(A, const f(0,0)) == 0); the TRAINED-const set
reproduces the imported 14 exactly (missing = ∅). The instrument is
sound; the check was false-fatal.

**Correction:** the comparison set is TRAINED-only; the random-cohort
consts are reported as context (a descriptive datum: 2/9 random
inits land on constant functions at these scales), never a control
failure. Statistics, bars, and every other control unchanged.
The killed run produced no data (stdout block-buffered, results
never written); the relaunched run is the run of record.

## 13. DATED ENVELOPE AMENDMENT (2026-11-23, orchestrator first-hand,
## WHILE the run of record is in flight; before any landing/adjudication)

The §11 declaration "≤ 10 CPU-min (expected: minutes — the
machinery is pure exact arithmetic over ≤ ~128 cells/net)" was
based on the pre-fire pathology diagnostic, which timed ONLY the
partition phase (measured total 1.3 s over all 36 nets, no slow
or pathological nets). The run's DOMINANT cost is the
certificate phase the diagnostic did not time: exact_median +
breakpoints + net_members per fight net, which run in the exact
Quadratic-field (Quad) arithmetic — denominators of the
partition scales alone reach ~4·10¹⁸ (diagnostic M values), and
the Quad certificate integrals grow far beyond that. First-hand
work-structure re-derivation while in flight: ~2–4 CPU-min per
fight net × 22 nets ≈ 60–90 CPU-min true envelope. Observed at
amendment time: 71:43 CPU-min at 100% CPU, healthy, consistent
with the run being in its final nets. AMENDED ENVELOPE: ≤ 120
CPU-min (≈ 2× the re-derived estimate). If the run exceeds 120
CPU-min it is a pathology: kill, diagnose, dated amendment,
clean re-fire per convention. The bars, machinery, gates, and
all other §1–§12 content are UNCHANGED — this amendment corrects
only the cost declaration's evidence base (partition-phase
timing), recorded before any results existed.

## 14. DATED ENVELOPE AMENDMENT #2 (2026-11-23 ~16:20 CET, orchestrator
## first-hand, WHILE the run of record is in flight; before any
## landing/adjudication; supersedes §13's envelope figure only)

§13's AMENDED ENVELOPE (≤ 120 CPU-min) is falsified by two first-hand
data points, and the §13 kill-trigger therefore fires on a wrong
premise. First-hand evidence, checked this turn:

1. Run 1 (the original, host-killed in the ~02:30 incident at
   347 CPU-min per the detached_fire.py incident record) had ALREADY
   run to 347 CPU-min without landing — 2.9× the §13 figure — before
   its external death. This datum was not available to §13 (written
   at run-1 minute 71:43).
2. Run 2 (the run of record, fired 10:30 via detached_fire.py) is at
   ~192 CPU-min, 99.5% CPU, RSS ~40 MB, no crash, no traceback — a
   HEALTHY certificate-phase run, 1.6× over the §13 figure, still
   unb landed.
3. The executor's registered run is x2 byte-identical passes over
   22 fight nets in exact Quad arithmetic — §13's 60–90 CPU-min
   re-derivation under-counted the certificate phase per net by the
   same kind of error §11 made for the partition phase.

DIAGNOSIS: no run pathology (continuous CPU, small stable memory,
both runs healthy until their deaths/now); the error is in the
ENVELOPE's evidence base, for the second time. AMENDED ENVELOPE #2:
≤ 560 CPU-min (≈ 1.6× run 1's observed minimum of 347 + margin over
run 2's current 192). If the run exceeds 560 CPU-min: kill, diagnose,
dated amendment, clean re-fire per convention. The bars, machinery,
gates, controls, and all other §1–§13 content are UNCHANGED — this
amendment corrects only the envelope figure and its evidence base,
recorded before any results exist. The run of record CONTINUES (a
kill+clean-re-fire now would destroy a healthy run only to reproduce
its identical state; §13's kill clause binds a pathology, and the
first-hand diagnosis finds none).

## 15. DATED ENVELOPE AMENDMENT #3 (2026-11-24 ~03:30 CET, orchestrator
## first-hand, WHILE the run of record is in flight; before any
## landing/adjudication; supersedes §14's envelope figure and its
## kill-trigger only)

§14's AMENDED ENVELOPE #2 (≤ 560 CPU-min) is BREACHED: run 2 stands at
722:04 CPU-min (16h55m wall, ~97% CPU continuous, RSS 31 MB stable, no
crash, no traceback, stdout 0 bytes = full block buffering exactly as
registered). §14's kill clause has fired on its stated trigger, so its
premise is re-diagnosed first-hand at the trigger, per the convention
§14 itself set:

1. NO PATHOLOGY: the process computes continuously at full CPU with
   small stable memory; there is no crash, traceback, or stall. For
   the third consecutive time the error is in the ENVELOPE's evidence
   base, not the run (§11 timed only the partition phase; §13
   under-counted the certificate phase ~2×; §14's 1.6×-over-observed
   heuristic was still too tight).
2. POSITION EVIDENCE: 722 ≈ 2.08× run 1's observed 347 CPU-min —
   consistent with the x2 byte-identical P-DET design being at or
   near its pass-1→pass-2 boundary (i.e. plausibly half-done). The
   sibling job P-S40 (same fire pattern) is demonstrably in its
   second pass (event-stream structure verified in its stdout).
3. ECONOMICS: a kill now destroys 722 CPU-min of healthy exact-Quad
   work and a clean re-fire needs ≥ another 722 CPU-min to reproduce
   the identical state — §14's own continue-clause ("a kill+clean-
   re-fire now would destroy a healthy run only to reproduce its
   identical state") applies a fortiori at 722.

DECISION (dated, recorded before any results exist): the runs of
record CONTINUE. The kill clause is converted to a pathology trigger:
kill immediately on any OBSERVED pathology (CPU collapse without
exit, crash, traceback, RSS blowup); otherwise the run lands and is
adjudicated per the frozen bars, or is re-examined at the next
orchestrator turn boundary under this clause. Bars, machinery,
gates, controls, and all other §1–§14 content UNCHANGED.

FORWARD RULE (binding on every future fire, recorded here as the
third-miss lesson): (i) exact-Quad certificate phases on this corpus
cost 10–100× the partition phase — every envelope must be derived
from a timed certificate-phase probe, never extrapolated from
build/partition timings; (ii) heavy fires carry the observable-
restart protocol (file progress + JSONL checkpoints + hard internal
ceiling) per the exp-045 mandate; the already-registered H052/H054/
batch-3 executors comply before firing.
