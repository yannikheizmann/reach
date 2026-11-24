# exp-036 — FB-P6: the Wall–Carrier Law, THIRD direction (outw[0] output weight, 30-net cohort)

**Registered against `knowledge/frontiers/FB/PREREGISTRATION-FB-P6.md`
(commit 79bf92d, BEFORE this run).** Executor: `run_exp036.py`
(first-hand; frozen exp-026/028 machinery unmodified; class-10 cache
guardrail). Universe: the 30 pinned-LCG cohort nets, o = outw[0]
swept over [−6, 6]; scan grid = uniform 1/16 **augmented with all
predicted in-range event values** (mandatory: wall-only points
between grid points are scan-invisible); u = outw[1], W1, b₁, W2, b₂
fixed per net.

## Registered verdict (frozen in `run-output.txt`)

**ALL PASS: 118/118 jumps resolved (K1) and attached (K2), 30/30
nets. Zero K1 firings, zero K2 firings.**

- 154 predicted events in range (3–7 per net); **59 confirmed
  walls, 95/154 calm** (shadowing heavy in this direction too).
- **60 side-type wall-instances — ALL at o = 0**, the liveness
  triple point (left ≠ dead ≠ right), as predicted. **Every
  non-zero wall is WALL-ONLY** (29 distinct degeneration walls ×
  2 flanking intervals = 58 wall-only instances).
- The conditional machine-checked attachment map held everywhere:
  E0′@0 → all parts (including `cells`, which fired on nets where
  z₀ cuts a small-box parent region); ED2 → big_glob always,
  small_glob iff the at-o* degenerate constant coincides with a
  same-class realized cell term (the registered (0,0)-cell
  structural identity — fired exactly on the nets whose b₂ sign
  pattern matches the combo bits); surv of the affected parent iff
  per-parent survival actually differs (6 intervals had per-only
  mechs — the at-wall constant-dominance case — all attached);
  ED1/ED3/ED4 per the prereg.

## The finding (F-36.1-CANDIDATE, pending λ72)

**The generic Wall–Carrier Law, third direction (outw[0] output
weight, 30-net cohort):** every canonical-type jump sits exactly at
a predicted carrier event, every jumping component attaches to a
carrier at the wall. Three directions now landed (b₁ translation,
w₁₁ rotation, outw[0] output weight) under one principle: **the
canonical type key is piecewise-constant in each network
parameter, and every jump sits at an exactly-enumerable algebraic
event of the weighted forms** (weight-zero/liveness flips,
row-component zeros, full difference-row degenerations,
parallelism, form coincidences).

Direction-specific structure (all machine-verified):

1. **The liveness flip at o = 0 is a TRIPLE POINT** — three
   distinct keys; the only side-type wall in the direction (all
   geometry is fixed; only weights move).
2. **Certified-box POLES at degenerations (inverted E4):** as a
   P/Q difference row → (0,0), M has a pole AROUND the value
   (M(±ε) ≈ 9.3·10⁷) and is FINITE at it (the (0,0)-row line is
   excluded from the certificate collection exactly there) — the
   wall-only big_glob flips. Contrast the w₁₁ direction, where M
   was finite AT 0 and blew up away from it: same mechanism class,
   opposite pole orientation.
3. **The b₁-weighted cross-parent identity (NEW, derived):** at a
   full-degeneration value o*, the degenerate monomial's constant
   equals the (0,0)-parent cell term of the same class and
   matching bits, because every cross-parent form difference is
   b₁[i]·(row combo) and the row combo vanishes at the
   degeneration. This is UNIVERSAL across parent pairs, and it
   makes the small_glob attachment sign(b₂)-dependent: nets with
   b₂ > 0 flip both globs, nets with b₂ < 0 flip big only — both
   observed, both attached, zero firings.
4. **Structural subsumption:** ED3 (parallelism) and ED4
   (cross-parent term coincidences) add NO values beyond the
   ED1/ED2 component-zero/degeneration values for this
   [2,2,2,1] architecture — the fixed rows are level-1/z-forms
   whose parallelism conditions coincide with the moving rows'
   component zeros, and the cross-parent coincidences are forced
   by the b₁-weighted identity at exactly those values.
5. **Off-grid wall-only points are scan-INVISIBLE** (equal
   flanking keys): window 7's 1/16-only scan missed k=1's 11/12
   and k=3's −14/15, −1/12. The augmented grid is mandatory and
   now registered protocol. Irrational quadratic-parallelism
   roots (if any) are provably invisible to any rational grid and
   cannot create jump intervals — registered argument; none
   occurred in-cohort.

## Honest probe-bug record (pre-registered-run, first-hand)

The window-8 probe's ED3/ED4 arithmetic contained two bugs (a
flat-tuple unpack in the fixed-vs-moving det; a missing u-factor
in the ED4 row-1 weights). Both produced only spurious
predicted-CALM values; the probe's wall verification ran through
the correct ED1/ED2 enumeration and its 16/16-jumps-explained
conclusion is unaffected. The executor recomputed both classes
correctly; the subsumption result (item 4) replaced the garbage
values with a derivation. Recorded per the no-silent-fixes rule;
probe outputs preserved in the session transcript.

## Cost

30 nets × (~207 augmented-grid keys + wall/flank keys), **279 s**
CPU-only, exact Fractions. Outputs verbatim (`run-output.txt`,
`results-e036.json`).

## Provenance

Prereg (79bf92d) committed before the run; the two-window probe
chain (window 7: coarse+fine scans, the −11/4 discovery, the
wall-only diagnosis, the M-pole measurement; window 8: the full
enumerator, the (0,0)-cell identity, the subsumption derivation,
16/16 smoke) recorded in the session transcript and cited in the
prereg. Second hand: λ72 (UNIT 91) queued (environment:
heavy-subagent deaths 9/9; retry only on canary change).

## Scope honesty

F-36.1-CANDIDATE covers the outw[0] direction (output weight of
z₀), identity-W1 base, [2,2,2,1], the 30-net pinned-LCG cohort,
|o| ≤ 6. Other output weights (outw[1]), other W2 rows, other
architectures, and trained nets are explicitly NOT claimed. The
outw[1] direction is expected to be structurally analogous
(hypothesis, untested).

---

## ERRATUM E-036-audit (dated 2026-11-20, second-hand λ72, four FLAWs
## all verified first-hand before this erratum; the empirical core of
## F-36.1 stands — no observed wall, jump, or attachment is falsified;
## body above preserved verbatim)

1. **F1 — K1 criterion latent hole (criterion-level).** The frozen
   K1 check initializes `resolved = True` and only refines it
   `if walls:` — an interval with canon(a) ≠ canon(b) and NO
   confirmed wall is vacuously "resolved"; K1 as implemented cannot
   fire on the law's primary falsifier. In-cohort it never mattered
   (the auditor machine-verified all 118 intervals have ≥1 wall and
   ≥1 candidate, so the landed verdict stands), but the criterion
   must be FAIL-CLOSED before any future reuse.
2. **F2 — `class_rows` region bug → 12 phantom predicted events.**
   `class_rows(cls, region)` ignores the region for row-0
   membership (returns row 0 in the P pool for BOTH sign regions;
   the machinery defines Jp/Jm by the sign of outw); the ED3
   moving-line loop has the matching region-tagging defect.
   Consequence: 12 spurious symmetric ED3/ED4 candidates
   (±16/11, ±1/2, ±7/6, ±25/24, ±12/5, ±7/2) on 6 nets — ALL
   machine-verified calm (wall-only=False, canon-change=False;
   first-hand re-run). Honest census: **142 predicted events /
   83 calm**, not 154/95. Walls unchanged (59 confirmed; 29
   nonzero wall-only).
3. **F3 — two prose corrections.** (a) The ED4-subsumption claim is
   false AS WORDED: ED4 adds calm counterexamples (e.g. k=29's
   7/2 from the CORRECT pool — first-hand re-run). Corrected
   statement: "ED3 adds no values; ED4 adds only calm values,
   in-cohort." (b) The b₂-sign mechanism prose is wrong: the true
   in-cohort predictor is **sign(b₂[0])** (17/17 both-globs vs 5/5
   big-only); the b₁-weighted identity itself verified exactly
   29/29. Also the small_glob conditional is sound but NOT an
   "iff" (0 under-fires / 13 over-fires; the over-fire mechanism
   demonstrated: trivial empty-combo term matches).
4. **F4 — the census recount** (from F2): event/calm counts
   142/83; every other registered number (walls, mechs,
   attachments, K1/K2 instances) unchanged.
5. **STRENGTHENING recorded:** scan-invisibility is airtight and
   the irrational-ED3 case is VACUOUS IN-FAMILY — over 614,400
   moving pairs the discriminant is always a perfect square
   (symbolically disc = w₁²(ad−bc)²) — so no irrational ED3 value
   can ever arise in this family form.
