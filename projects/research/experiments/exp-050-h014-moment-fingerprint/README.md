# exp-050 — H014: the exact moment-fingerprint census

**STATUS: EXECUTOR REGISTERED, NOT LAUNCHED** (`LAUNCHED = False` at
the top of `run_exp050.py`; the census is the orchestrator's launch
act — a one-line queue flip after executor review, then `--launch`).
The only execution performed at registration is the §7.3 self-test
battery (`--selftest`, sanctioned by the freeze layer):
**50/50 cases PASS** (transcript: `selftest-output.txt`, verbatim;
includes a 1.4 s single-net integrator smoke on rand02 — no census,
no results files).

## Frozen prereg (binding)

`knowledge/frontiers/FH/PREREGISTRATION-H014-EXP050.md` — all 13
sections including the §13 FREEZE LAYER (item 1: the corrected §7.3(ii)
control table, M_c(0,0) = 2, is the registered expected value set;
item 4, binding on this writer: the control runs the integrator on
the fixed [−1,1]² control domain via the same clipping path as the
§4.2 W-clipping, independent of the control net's certified box).

## What is registered

- `run_exp050.py` — the executor:
  - **§2.2 moment integrator, independently RE-DERIVED**: per cell,
    ∫_C x₁^a x₂^b (c₀+c₁x₁+c₂x₂) = c₀G(C;a,b)+c₁G(C;a+1,b)+c₂G(C;a,b+1)
    with G the Green polygon-monomial integral (∮ M dy,
    M = x^{p+1}y^q/(p+1), binomial edge expansion, exact rational
    edge parametrization; derivation in the module docstring).  Pure
    Fractions; NO floats in any reported value.  `w2_smoke.py`
    neither imported nor copied; the recorded smoke bugs (Green
    orientation slip; id()-cache) are discharged by laws L1 (the only
    cache is content-keyed on the canonical vertex ring + (p,q)) and
    L2 (green_G asserts a strictly positive signed area per content
    ring before producing any value; ccw_order checks and reverses).
  - **§2.3/§2.4**: the canonical α order (graded |α| ascending, then
    α₁ descending; 45 α's at M_cap = 8) fixes every "first"; the
    276-pair scan is exhaustive, exact Fraction comparisons.
  - **§4**: S_f greedy-distinguishing sets (canonical-order minimal);
    BOTH byte accountings — raw B (secondary) and the W = [−4,4]²
    PRIMARY (exact Sutherland–Hodgman clipping of the cells to W,
    Fractions) — with the pinned `FING:<netid>|<α-list>|<values>`
    encoding; the frozen exp-018 `bytes_region` column reproduced
    VERBATIM per net (`reps.bytes_region(region terms, walls)`,
    cross-asserted against `rep["region"]["bytes"]`), never
    recomputed by a new formula; the §4.3 kink-escape flag; the §4.2
    caveat output (whether the W-fingerprints alone separate the
    cohort, scanned on W-moments, reported).
  - **§7 gates in code**: exactness (floats only in clearly-marked
    `*_approx`/`*_meta` renderings); per-net coverage identities on
    BOTH domains (Σ cell areas = (2M)²; Σ clipped areas = 64;
    constant-1 identity for ALL 45 α's on both boxes, subsuming the
    zeroth-moment gate); the §7.3(i) closed-form identity control
    (J_p(L)J_q(L)) for all 45 α's at L = M per net and L = 4; the
    §7.3(ii) hand-computed control net relu(x₁)+relu(x₂) constructed
    in-format in the frozen [2,2,2,1] architecture, run on the fixed
    [−1,1]² control domain through the same clipping path, all 45
    moments vs the 17 corrected hand values AND the closed form, with
    the structural 4-cells/2-walls known-answer; the 60 s/net cost
    cap → INFEASIBLE with stage reached (≥1 forces MIXED), nets
    within 2× of the cap flagged regardless of outcome; the §7.5
    void rule (assert-class divergence → VOID recorded, never
    patched).
  - **§3 registered outputs**: per-net 45-moment vectors on B and W
    (exact strings), n_cells/n_walls/M/n_walls_clip_W/kink-escape/
    clipped cell count, per-net and per-stage wall-clock seconds;
    276 pair rows (α_p, m_p, exact differing values, UNSEPARATED);
    M\* and hardest pairs; both byte accountings + bytes_region.
  - **§5 branch adjudication in code**, pre-committed at the frozen
    bars (E/L/M, STORAGE-KILL at b ≤ 9/28, forced MIXED on gate
    breach / ≥5 kink-escapes / cost-cap breach; M\* = ∞ → the hard
    KILL marker; MIXED stays MIXED).  All bar comparisons exact
    Fractions.
  - Frozen machinery imported VERBATIM (reps.build / certified_box /
    net_eval / the exp-017–018 namespace; the exp-028
    `run_fc1.py::random_net` LCG loader for the frozen 28-net NETS
    list, unmodified); cells/terms obtained by CALLING the frozen
    functions and cross-asserted against `reps.build`.
  - CLI: `--selftest` (the battery), `--launch` (refuses unless
    LAUNCHED=True).  Launch mode runs the battery FIRST and gates all
    output; census writes `run-output.txt` + `results-e050.json`.

## Registered DECISIONS (executor dispositions; flagged for
## orchestrator review before launch — the exp-049 D-pattern)

- **D1 netid**: `rand%02d` (fixed width, 6 chars for all 28 ids —
  keeps the FING encoding byte-comparable across nets).
- **D2 kink-escape**: no REGION wall (the frozen exp-018 wall column)
  intersects the OPEN box (−4,4)² (exact corner sign-straddle);
  consistency assert: one affine term across all clipped cells.
- **D3 n_walls_clip_W**: region wall LINES meeting the CLOSED box.
- **D4 the ==64 clipped-coverage gate presupposes B ⊇ W**: registered
  as an explicit per-net assert (M ≥ 4).  Verified at registration:
  all 28 cohort nets have M ≥ 217/30 > 4 (probe run, seconds-scale,
  frozen machinery read-only), so a breach is an engine/gate failure →
  VOID, never a structural excuse.  If a future cohort net had M < 4,
  STOP and re-register — the §7.2(ii) gate would be structurally
  unsatisfiable for it (flagged ambiguity, not patched).
- **D5 control construction/domain** (per freeze item 4): cells from
  the frozen machinery on the control's own certified box
  (B_c = [−2,2]² ⊇ [−1,1]², asserted), clipped to the FIXED [−1,1]²
  by the same clipping path; structural known-answers on the clipped
  structure.
- **D6 VOID/INFEASIBLE handling**: recorded, census continues; pairs
  involving a bad net are "VOID-NET"-excluded from M*/S_f/b; any bad
  net forces MIXED, so exclusions never silently adjudicate.
- **D7 separation reads B-moments** (prereg D2); W-moments feed the
  normalized accounting, the W identity gates, and the caveat output.
- **D8 greedy semantics**: "not yet separated" tracked per pair;
  m_max = M* if finite else M_cap; UNSEPARATED pairs leave S_f with
  the honest caveat recorded; empty S_f encodes `FING:<netid>||`.
- **D9 cost-cap scope**: cap applied to per-net §2+§4 stages;
  cohort-level scans are meta-timed (trivial; any > 60 s cohort-level
  stage would itself be recorded + forced-MIXED as a breach).

## Development notes (honest record, the exp-049 pattern)

- Two battery-caught fixes during registration, both pinned by
  battery cases: (i) the slanted-clip hand area was miscomputed by
  the writer (12 → the correct 64−16 = 48; ∫x = −64/3 unchanged) —
  caught by re-derivation before first run; (ii) a REAL branch-logic
  bug in §5 adjudication (the 2 ≤ M\* ≤ 3 MID branch forced MIXED
  even at b ≥ 19/28) — caught by the synthetic adjudication cases,
  fixed, and pinned by three new boundary cases (b = 19/28, b = 9/28,
  b = 10/28).  This is the exp-049 attempt-1 lesson (cover the edges
  your engines can hit) working as designed: the scan/greedy/byte/
  adjudication paths are covered by SYNTHETIC battery inputs, not
  first exercised at launch.
- The §7.3(ii) "15 bidegree-≤4 moments" table actually carries 15
  |α|≤4 entries PLUS the two derivation spot values (4,2) = 19/90 and
  (4,4) = 2/15 (degree 6/8), which §13 item 1 includes among the
  freeze-verified values.  Registered as 17 hand values (all agree
  with the closed form; re-verified by hand by this writer).  A
  labelling tension in the prereg text, not a defect.

## Projection (§8 cost honesty)

Registration smoke: rand02 full per-net §2+§4 in **1.38 s**
(moments_B 1.32 s, clip+W 0.06 s).  Projected census: 28 nets ×
~0.5–2 s ≈ 15–60 s + battery (~25 s, 50 cases incl. the smoke) —
**well under 2 minutes single-CPU at nice 20** (LIGHT; the 60 s/net
cap has ≥ 40× margin; no near-cap flags expected).

## LAUNCH REVIEW (orchestrator, 2026-11-21 — the launch act's prerequisite)

Registration reviewed first-hand: self-test battery REPRODUCED by
the orchestrator (50/50 PASS; the rand02 single-net smoke 1.37 s,
seconds-scale as sanctioned); the adjudicate() function read at
review (bars exact Fractions B_EARLY = 19/28, B_KILL = 9/28,
inclusive boundaries per the frozen §5; the forced-MIXED ordering
correct: gate breaches → kink-escapes ≥ 5 → UNSEPARATED/∞ → E →
within-M; the b = None path unreachable since denom = 0 ⇒
escapes = 28 ≥ 5 fires first).

**D1–D9 ALL APPROVED** (fixed-width netid byte comparability; the
open-W kink-escape flag with the one-affine-term consistency
assert; closed-box wall counting; the M ≥ 4 per-net assert as the
honest registration of the §7.2(ii) B ⊇ W presupposition — cohort
min M = 217/30, moot for this cohort; the control via the frozen
machinery on its own certified box clipped to [−1,1]² per the
freeze layer's binding item 4; VOID/INFEASIBLE recorded-but-
continuing with MIXED forcing; the B/W split per prereg D2; the
greedy tracking; the per-net cap semantics).

**Ambiguity dispositions approved**: (1) the B ⊇ W presupposition
— explicit assert, re-registration decision noted for any future
M < 4 net; (2) 17 registered hand values (the 15 bidegree-≤4 table
+ the freeze layer's (4,2) = 19/90 and (4,4) = 2/15 — all
orchestrator-hand-verified at the freeze); (3) the open/closed
split (open for the flag, closed for the count) pinned.

**Development bugs accepted**: the clip-edge hand-value slip
(caught by the writer's re-derivation) and the REAL §5 branch bug
(the 2 ≤ M* ≤ 3 cell forced MIXED even at b ≥ 19/28 — caught by
the synthetic adjudication battery and pinned by three boundary
cases). The exp-049 attempt-1 lesson was applied deliberately:
every engine path (pair scan, greedy, encoding, adjudication,
degenerate clips) has battery cases.

**GAP-FILL RATIFIED (dated pre-launch clarification, before any
census data exists):** the frozen §5's within-M adjudication
assigns b ≤ 9/28 (STORAGE-KILL) and 9/28 < b < 19/28 (MIXED) but
leaves the 2 ≤ M* ≤ 3 ∧ b ≥ 19/28 cell UNASSIGNED. Ratified per
the executor's reading: **MID stands with the storage leg LIVE**
(b meets the E-branch byte threshold; only the separation order is
mid-range; forcing MIXED would discard the byte information,
claiming E would misstate the order). The second hand adjudicates
against this pinned rule.

LAUNCH DECISION: GO. The census is LIGHT (projected ≤ 2 min,
≥ 40× cap margin); the orchestrator flips LAUNCHED=True and
invokes --launch.

## RESULTS LAYER (2026-11-21 — PROVISIONAL until the λ86 second hand)

**Attempt 1 CRASHED** at the S_f/bytes stage (KeyError 'rand02'),
AFTER all per-net moments and the pair scan completed. Transcript
preserved: run-output-attempt1-CRASHED.txt. First-hand diagnosis: a
CALLER/CONVENTION MISMATCH — byte_accountings passed the single
net's moment dict to greedy_S_f, which is designed for a
whole-cohort dict keyed by net name. The isolated greedy battery
case used the function's own convention, so it passed while
production crashed; the production path had NO battery case (the
exp-049 lesson, second occurrence: a battery that never exercises
the production calling path misses its bugs). Repair (minimal,
caller aligned to the function's convention) + a NEW battery case:
byte_accountings END-TO-END on synthetic records (S_f, encodings,
byte counts, both W-win flag outcomes) — 51/51 PASS. The fresh
complete run SUPERSEDES attempt 1 entirely.

**Registered outcomes** (all exact Fractions; verified first-hand at
landing against results-e050.json + run-output.txt):
- 28/28 nets OK; 0 VOID/INFEASIBLE; 0 kink-escapes; all §7 gates
  pass (coverage identities both domains; constant-1 both boxes;
  battery 51/51 gate-then-run).
- **M\* = 0**: every one of the 378 pairs separates at the FIRST
  canonical moment α = (0,0) — the plain integral ∫_B f. No
  unseparated pairs. (Pair count: 378 = C(28,2) — the prereg's
  "276" prose is a miscount, §14 erratum layer; the scan itself
  covered all 378, verified.)
- W-fingerprint caveat output: the W-moments ALSO separate all 378
  pairs at (0,0) (M\*_W = 0, 378 W-rows) — the registered caveat
  (W-values may coincide for B-separated pairs) is MOOT on this
  cohort.
- S_f = [(0,0)] for every net (|S_f| = 1): the single zeroth
  moment is each net's full distinguishing set.
- Byte accountings: bytes_mom_B 27–41; bytes_mom_W (PRIMARY)
  25–33; bytes_region 304–904; every net wins on the W-accounting
  (28/28; region/W ratio 10.9×–36.2×).
- **b = 28/28 = 1 ≥ 19/28 → storage LIVE. BRANCH: EARLY (E)**
  (M\* = 0 ≤ 1 ∧ b = 1 ≥ 19/28), at the strongest possible
  reading of both legs.
- Cost: 17.4 s total wall-clock (per-net 0.16–1.4 s; cohort-level
  scans ~0.001 s) — LIGHT, ≥ 40× margin on the 60 s/net cap.

**Honest reading (registered):** on this cohort the moment
fingerprint's separating power is MAXIMAL AT ORDER 0 — one rational
number per net (∫_B f) distinguishes all 378 pairs, and its pinned
FING encoding is ~11–36× cheaper than the frozen region
representation. Convention caveats stand: byte counts are
pinned-format quantities (the FING convention, D5 — the ratio is
convention-dependent), and the cohort is ONE frozen 28-net sample —
no extrapolation beyond it is claimed (§9 scope). What the census
does NOT show: any statement about general architectures, wider
cohorts, or higher-order separation structure (M\* = 0 means the
higher moments were never NEEDED here — their discriminating power
is untested by this outcome).

Status: PROVISIONAL until λ86 (the NEW second hand) lands and is
adjudicated per §28.

## ADJUDICATION LAYER (orchestrator, 2026-11-21 — λ86 ACCEPT, D016)

The landing is FINAL (no longer PROVISIONAL). λ86's verdict ACCEPT
with 0 catches was re-verified first-hand at adjudication: its
independent battery re-run clean (0/45 B + W moment mismatches on
the 6-net sample via the triangle-fan/Beta engine — the higher
orders the M*=0 outcome never exercised); replay byte-identical
modulo timing meta; red/green revert checks passed. Its two
observations are dispositioned here: **OBS-1** (adjudicate's
literal-28 denominator) — recorded, unreachable divergence, no
action. **OBS-2** — `selftest-output.txt` is the REGISTRATION-ERA
transcript (the 50-case battery, pre-repair); the post-repair
51-case battery transcript lives in `run-output.txt` (the census
ran battery-first). Both artifacts stand as-is, un-retro-edited;
this note is their pinned interpretation.
