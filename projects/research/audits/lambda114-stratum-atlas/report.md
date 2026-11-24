# λ114 (unit 130) — W4-6 SEED TEST: the degeneracy stratum atlas over the frozen universe (H026)

**Lane**: λ114 (worker lane, PROVISIONAL under §28 — the orchestrator
adjudicates with first-hand re-verification). Fired by the orchestrator
2026-11-21 afternoon per `audits/lambda114-stratum-atlas-PROMPT.md`.
Executes the RATIFIED W4-6 candidate definition
(`audits/lambda107-wave4-synthesis/report.md`, W4-6 section, read in
full): the degeneracy stratum atlas — the family-level "periodic table"
of coincidence-profile types over the frozen 10,000-net universe,
joining the λ99-validated P(N) machinery-safety classes with the λ105
census strata (the ADJUDICATED `census-records.jsonl` is the frozen
input), with preregistered both-way bars.

**Status (this file)**: PREREGISTERED — skeleton + atlas definition +
join plan + BOTH-WAY bars frozen at the commit creating this file
(WRITE-FIRST MANDATE: no join number, no profile recomputation, no
census recount preceded this commit). Results landed as a dated layer
below (VERDICT there; still PROVISIONAL under §28).

## 0. Prompt-garble check (λ100/λ101 lesson; recorded per the task spec)

No material garbles found. Two precision notes, recorded before any
work:

1. The prompt lists the λ105 census strata as "flat-rich /
   piece-merge / k-histogram / clean-complete / build-fail". Read
   against the adjudicated λ105 record: "clean-complete" is a COHORT
   CONDITION (clean ∧ census-complete, the primary denominator
   7,754), not a stratum; the prompt's own Q2 additionally names
   "census-incompletes" (the 1,067 clean FAIL class), which is a
   genuine λ105 stratum. The strata set used by this lane is declared
   in §3 below (superset of the prompt's list, each anchored to the
   frozen record).
2. The prompt's "the λ105 addendum: flat-rich 3737/7754 overall"
   quote-checks exactly against the adjudicated λ105 record (p̂ =
   3,737/7,754 = 0.481945, BAR-SURPRISING strong; ACCEPT
   2026-11-21 afternoon). The 0.4819 figure and all other prompt
   constants (140 skips, 828/203/172 detector strata, κ gauge scope,
   658 const-row nets, build_params single-call rule, probe_l92
   prohibition, minutes-scale budget) quote-check against the frozen
   records.

## 1. The object (the ratified W4-6 definition, operationalized)

The **atlas** := the finite two-level poset of coincidence-profile
types over the frozen 10,000-net universe:

- **Universe**: the pinned LCG stream (seed 20261120; values
  F(next(g) % 5 − 2); draw order W1(4), b1(2), W2(4), b2(2), outw(2);
  10,000 [2,2,2,1] nets; 1-based ids, net n ↔ params[n−1]) — the
  λ92/exp-039 universe, as validated byte-for-byte by λ99 (J3 stream
  fidelity) and carried (params + par_key) in the frozen λ105 census
  records.
- **Frozen input (READ-ONLY)**:
  `audits/lambda105-census-base-rate/census-records.jsonl` — the
  adjudicated 10,000-record census (one JSON record per net: net id,
  par_key, exact-Fraction params, status ∈ {ok, build_fail}, the λ92
  detector stratum flags, and — for status ok — the census block:
  flat_rich, piece_merge_net, flats_func (with per-flat k and
  cross_axis), n_walls, n_onbox, n_functional, n_dead_on_box,
  n_flats_all, n_flats_func, census_box_exceeds_certified,
  certified_M, wall lines with origins and functional flags).
- **P(N) machinery-safety machinery (validated)**:
  `audits/lambda99-h017-profile-seed/profile.py` — importable and
  safe (module level only defines functions + a fresh, unconsumed
  generator); its `profile`, `level1_census`, `state_profile`,
  `state_masked_forms`, `detectors_l92`, `par_key`, `build_params`
  are the λ99-adjudicated implementations. `probe_l92.py` is NEVER
  imported (stateful module-level execution).
- **The join**: per net, its coincidence-profile type (below) × its
  λ105 census record → the atlas table: which profile types
  co-occur with which machinery behaviors (build-fail; the
  missing-hazard-wall proxy, §4) and which census strata
  (flat-rich, piece-merge, k-histogram, census-incomplete,
  no-functional-wall), with the wall-structure statistics
  (walls/net, functional walls, dead walls, flats) as per-type
  annotations.

### 1.1 The fine coincidence-profile type T(N) (declared convention;
### parameter-side, box-free, permutation-invariant)

T(N) := (L1(N), states(N)):

**(a) Level-1 code L1(N)** — per level-1 row i the 3-vector
v_i = (W1[i][0], W1[i][1], b1[i]) is: a **ZERO** row (all zero), a
**CONST** row ((W1[i][0], W1[i][1]) = (0,0), b1[i] ≠ 0 — the λ104
convention-gap class, κ undefined there), or a **LINE** row. Then:

| code | condition |
|---|---|
| `LL`   | two LINE rows, NOT proportional (no P2a) |
| `PA1`  | two proportional LINE rows, κ = 1 (identical rows) |
| `PA+`  | two proportional LINE rows, κ > 0, κ ≠ 1 |
| `PA−`  | two proportional LINE rows, κ < 0 |
| `LC`   | one LINE row + one CONST row (not proportional ⇒ no P2a) |
| `CC`   | two CONST rows (proportional ⇒ detector-P2a BY THE λ92 CONVENTION; recorded separately — κ undefined) |
| `LZ`/`CZ`/`ZZ` | ≥ 1 ZERO row (P2b), other row LINE / CONST / ZERO |

(The profile.py/λ92 detector convention flags `CC` as P2a — both
const rows are "line"-typed and proportional in
`level1_census`/`detectors_l92`; this lane's L1 code separates `CC`
from genuine-line P2a so the table is honest about the convention
gap. The M-class below follows the DETECTOR convention for flag
aggregation, so frozen aggregates reproduce exactly.)

**(b) State codes** — for each parent state s ∈ {00, 01, 10, 11},
classify the LIVE units (outw[j] ≠ 0) by their masked forms
z_j(s) = (Σ_{s_i=1} W2[j][i]·W1[i][0..1], b2[j] + Σ_{s_i=1}
W2[j][i]·b1[i]):

| code | condition |
|---|---|
| `E`  | 0 live units |
| `M`  | 1 live unit, line form ((r0,r1) ≠ (0,0)) |
| `N`  | 1 live unit, const/zero form |
| `Q`  | 2 live units, exactly one line form (no class possible) |
| `R`  | 2 live units, no line form (both const/zero) |
| `P`  | 2 live units, both line forms, DISTINCT geometric zero lines |
| `D`  | 2 live units, one 2-member class with IDENTICAL forms (λ = 1; regime-A duplicate — machinery-harmless per λ92) |
| `G−`/`G+` | 2 live units, one 2-member proportional-DISTINCT class (λ ≠ 1), λ < 0 / λ > 0, class-sum A == B (GLUE) |
| `K−`/`K+` | same but A ≠ B (KINK — the λ92 regime-B hazard face) |

states(N) := the SORTED 4-multiset of state codes (states unlabeled —
permutation-invariant, the κ convention). Note (structural fact of
[2,2,2,1]): state 00 always has const/zero forms, so its code ∈
{E, N, R}.

**T(N) := (L1(N), states(N))** — a coarsening of P(N): it forgets the
exact lines/values, keeps the coincidence STRUCTURE. The set of
realized T values over the universe is the atlas's fine level.

### 1.2 The machinery-safety class M(N) (the λ99-validated detector
### machinery; coarser; DERIVABLE from T(N) — the poset's top level)

M(N) := one label from the ordered partition (first match wins):

1. `KINK` — ≥ 1 regime-B class candidate with A ≠ B at any state
   (the λ92 rb2 hazard face; per-state codes K−/K+ present);
2. `GLUE` — rb2 candidates present, all A == B (codes G−/G+ present,
   no K);
3. `P2A` — no rb2; level-1 P2a config under the DETECTOR convention
   (L1 ∈ {PA1, PA+, PA−, CC});
4. `P2B` — no rb2, no P2a; ≥ 1 zero row (L1 ∈ {LZ, CZ, ZZ});
5. `DUP` — no detector flags; ≥ 1 D-class at any state (regime-A
   duplicates: the non-flagged, non-empty-profile residue);
6. `CLEAN` — empty profile (the λ99 strong control definition:
   level-1 simple AND no multi-unit class at any state).

Orthogonal annotations recorded per net (not class-splitters):
`n_const_rows` ∈ {0,1,2}, `n_dead_units` ∈ {0,1,2}, the per-state
code multiset (T's states), the P2a κ face, and the rb2 λ-face set.
Expected anchor sizes (frozen, to be reproduced first-hand):
KINK ∪ GLUE = 828 (A≠B 683 / A==B 161 net-face counts, overlap 16);
P2A + P2B = the lvl1 375 (P2a 203 incl. CC, P2b 172); KINK∪GLUE∪P2A∪P2B
= 1,179 flagged; DUP + CLEAN = 8,821 clean; CLEAN = 8,491 empty
profiles ⇒ DUP ≈ 330 (all class-λ=1 residues).

## 2. The census questions (preregistered)

1. **Structured or diffuse?** Is the realized T-type set small and
   structured (a few dominant types + a tail) or diffuse?
2. **Does P(N) predict the census machinery?** Are the λ105
   build-fails / census-incompletes concentrated in specific
   machinery-safety classes (the H017 machinery-safety claim
   extended from the build machinery to the CENSUS machinery)?
3. **Flat-richness decomposition.** Does the universe base rate
   3,737/7,754 = 0.481945 decompose into per-type rates with
   structure (what is flat-richness WITHIN each profile type)?

## 3. The join plan (frozen)

- **Census strata / columns read per net** (all from the frozen
  record): `status` (build-fail 140); `census.census_box_exceeds_certified`
  (census-incomplete); `census.flat_rich`; `census.piece_merge_net`;
  per-net k-multiset from `census.flats_func` (k-histogram);
  `n_walls`, `n_onbox`, `n_functional`, `n_dead_on_box`,
  `n_flats_func`, `n_flats_all`, `cross_axis` per flat.
- **Cohorts** (λ105 conventions, frozen): ALL = 10,000; BUILT =
  status ok (9,860); PRIMARY = clean ∧ census-complete (7,754).
  Flat-rich / piece-merge / k-histogram / wall statistics are
  reported on PRIMARY (the λ105 primary denominator), with the
  all-built raw column as secondary.
- **Machinery-behavior columns** (parameter-side × record join):
  build-fail (the λ92 skip class); the **missing-hazard-wall proxy**
  — for KINK nets, whether the kinked class's geometric line
  (R1-normalized) is ABSENT from the record's built wall set
  (R1-normalized); for P2A nets, whether the shared level-1 kink
  line is absent. Declared scope: a NECESSARY condition for the λ92
  silent-misroute face (line-absence), NOT the full grid-probe
  misroute verdict (which needs box sampling); exact line matching
  after a shared R1 normalization applied to both sides.
- **Outputs**: `atlas-join.json` (per-net join rows: id, M, T,
  annotations, census columns), `atlas-tables.json` (the aggregate
  atlas: per-M-class × strata, per-T-type × strata, the flat-rich
  decomposition, wall statistics per type), this report's dated
  results layer.

## 4. PREREGISTERED BOTH-WAY BARS (FROZEN at this commit)

Threshold provenance: the ratified W4-6 bars (λ107 report, BAR-TABLE
≤ 64 types ∧ ≥ 80% mass in ≤ 16 types; BAR-DIFFUSE ≥ 500 types) are
adopted verbatim as numbers; the association/prediction thresholds
are declared here for the first time, before any computation.

- **BAR-STRUCTURED fires iff ALL of:**
  (S1) the number of realized T-types ≤ 64;
  (S2) the top-16 T-types cover ≥ 80% of the 10,000-net universe;
  (S3) ≥ 1 CLEAN type↔machinery-behavior association: a T-type with
       n ≥ 100 in the relevant denominator whose rate for a census
       stratum S ∈ {build-fail (denominator ALL), census-incomplete
       (denominator BUILT), flat-rich, piece-merge, no-functional-wall
       (denominator PRIMARY)} satisfies rate ≥ 5× the universe rate
       for S OR |rate − universe rate| ≥ 0.20.
  → the periodic-table claim lands: the atlas is a compact
  dominant-type structure with at least one clean type↔behavior
  association.

- **BAR-DIFFUSE fires iff:** the realized T-type count ≥ 500 OR the
  top-16 T-types cover < 50% of the universe.
  → the family-level atlas is honestly recorded as high-entropy
  (itself a datum: the universe's coincidence structure does not
  compress into a small poset). Mutually exclusive with
  BAR-STRUCTURED by construction (S1 vs ≥ 500; S2 vs < 50%).

- **Intermediate band**: neither bar fires → the measured numbers are
  reported as an honest intermediate (no forced verdict).

- **BAR-PREDICT fires iff ALL of:**
  (P1) build-fail concentration: ≥ 1 M-class with n ≥ 50 and
       build-fail rate ≥ 5× the universe rate (1.40% → ≥ 7.0%), AND
       ≥ 90% of the 140 build-fails fall in detector-flagged
       M-classes (KINK/GLUE/P2A/P2B);
  (P2) census-incomplete prediction: ≥ 1 M-class with n ≥ 100
       (within BUILT) whose census-incomplete rate is ≥ 5× the
       universe BUILT rate OR ≥ 0.20 above it;
  (P3) flat-rich decomposition structure: within PRIMARY, ≥ 2
       T-types with n ≥ 100 each whose flat-rich rates differ by
       ≥ 0.20 (max − min).
  → the H017 extension fires: the P(N) machinery-safety class
  predicts the census strata, not just the build machinery.
  **BAR-PREDICT dies** iff any conjunct fails → the extension dies
  honestly: P(N) stays a build-machinery predictor only (its λ99
  scope), recorded as such.

## 5. Verification protocol (pre-commit; frozen)

- **V1 (total-record integrity)**: 10,000/10,000 records; ids
  exactly {1..10,000}, unique; every record's `par_key` ==
  profile.py `par_key(record.params)` recomputed from the record's
  own params; the pinned stream reproduced: `profile.build_params()`
  called EXACTLY ONCE (the λ109 single-call rule — it consumes the
  module-global LCG), its 10,000 tuples equal the record params
  net-by-net, and the 10,000 recomputed par_keys byte-match the
  frozen `experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json`.
- **V2 (frozen aggregate reproduction, first-hand)**: the lane's own
  independent detector recomputation reproduces the λ92/λ99
  aggregates exactly — rb2 candidate nets 828; net-face counts
  A==B 161 / A≠B 683; class faces λ<0 A≠B 561, λ<0 A==B 160,
  λ>0 A≠B 254, λ>0 A==B 30 (= 1,005 class candidates); lvl1 flagged
  375 (P2a 203, P2b 172); flagged total 1,179; empty profiles 8,491;
  all 140 build-fail ids detector-flagged AND dangerous — AND
  per-net record-level agreement with the census record's own
  `stratum` field (flagged / lvl1_config / regimeB_candidates) on
  ALL 10,000 nets.
- **V3 (profile cross-check on a frozen sample)**: the lane's
  independent typing arithmetic (own code, own exact-Fraction
  implementation of the masked-form/line/class algebra) agrees 100%
  with profile.py's own `profile()` output on the PINNED sample =
  nets 1–100 ∪ {113, 175, 2193, 968, 3906, 7843, 44, 167, 189, 64,
  88, 134, 243, 833, 852, 950} (level-1 configs incl. P2a/P2b/const
  rows; per-state classes, members, lines, A/B, verdicts; live
  sets).
- **V4 (independent recount of every join number)**: every headline
  number in the results layer is reproduced by a second, independent
  code path (`verify_atlas.py`: fresh parse of the frozen records,
  independent re-derivation of types/strata/cohorts, independent
  counting); the λ105 headline aggregates are re-reproduced from the
  records by the lane's own recount (primary 3,737/7,754; cross-axis
  5,588/5,660; k-hist {3: 5,625, 4: 35}; PM 3,763/3,734 + 29
  counterexamples; raw 4,295/9,860; flagged 393/1,039 built, 660
  complete; walls context: mean 2.870, 0-wall 1,195, no-functional
  1,215).
- **V5 (compute discipline)**: single process, nice 19, python3 -u,
  minutes-scale max (profile over 10k nets is seconds-scale per
  λ99 J3); wall-clock recorded; read-only on the repo EXCEPT
  `audits/lambda114-stratum-atlas/`; probe_l92.py never imported;
  exp-042 and the λ113 lane untouched.

## 6. Deliverables

- `atlas.py` — the join script (independent typing arithmetic +
  profile.py cross-check modes + frozen-aggregate reproduction).
- `atlas-join.json` / `atlas-tables.json` — the per-net join and
  the aggregate atlas.
- `verify_atlas.py` + `verify-output.txt` — the independent recount
  (V4).
- `run-output.txt` — the main run transcript.
- This report's dated results layer + the mechanical verdict.

## Dated log

- 2026-11-21 (afternoon): skeleton created and committed (WRITE-FIRST
  mandate honored: no measurement preceded this commit). VERDICT:
  PENDING.
- 2026-11-21 (afternoon): join implemented (atlas.py), run (2.7 s,
  single process), all verification anchors reproduce; independent
  recount (verify_atlas.py, 87 checks) PASS; artifacts committed.
- 2026-11-21 (afternoon): results layer + mechanical verdict appended
  (below).

---

## RESULTS (dated layer, worker first-hand; all numbers exact counts,
## rates as exact fractions displayed decimal; PROVISIONAL §28)

Artifacts: `atlas.py` (the join), `verify_atlas.py` + `verify-output.txt`
(the 87-check independent recount), `atlas-join.json` (per-net join
rows), `atlas-tables.json` (the aggregate atlas), `run-output.txt` (the
verbatim transcript).

### Verification (all PASS, preregistered §5 protocol)

- **V1 — total-record integrity**: 10,000/10,000 records; ids exactly
  {1..10,000}; `build_params()` called EXACTLY ONCE (single-call rule
  honored; result indexed by the pinned net-id convention); the stream
  equals the record params on all 10,000 nets; `par_key(record
  params)` byte-matches each record's own `par_key` AND the frozen
  `keys-fg-p1b.json` (10,000/10,000, 0 mismatches on both).
- **V2 — frozen aggregate reproduction (first-hand, independent
  arithmetic)**: rb2 candidate nets 828; A==B nets 161 / A≠B nets 683;
  class faces λ<0 A≠B 561, λ<0 A==B 160, λ>0 A≠B 254, λ>0 A==B 30;
  lvl1 P2a 203 / P2b 172; flagged 1,179; empty profiles 8,491; 140
  build-fail records, 140/140 dangerous and flagged — ALL exact. NEW:
  per-net record-level agreement with the census record's own
  `stratum` field (flagged ∧ lvl1_config ∧ regimeB_candidates) on
  **10,000/10,000** nets. Bonus anchor: const-row nets = LC 649 + CC
  6 + CZ 3 = **658**, matching λ104's convention-gap count exactly.
  Build-fail M-level faces reproduce λ92's skip-overlap aggregates
  EXACTLY: GLUE-class skips 56 = λ92 "A==B 56"; KINK-class skips 4 =
  "A≠B 4"; lvl1-flagged skips 80 (P2A) + 4 (KINK∧lvl1) + 1 (GLUE∧lvl1)
  = 85 = "lvl1 85".
- **V3 — profile.py cross-check**: the lane's independent typing
  arithmetic vs profile.py's own `profile()` on the pinned 116-net
  sample (nets 1–100 + the frozen witness ids): **0 mismatches**
  (level-1 configs incl. P2a/P2b/const rows; per-state class
  structure, members, lines, A/B, verdicts; detector rb2 candidates
  and lvl1 strings). A SECOND cross-check (verify_atlas.py, different
  104-net sample: 5001–5100 + witnesses) also 0 mismatches. One
  verification-script bug was caught BY the verification itself
  (verify's state coder returned `AeqB=None` for D-classes where
  profile.py legitimately computes A/B) — fixed before landing;
  atlas.py was unaffected (it computes D-class A/B correctly, and no
  M/T assignment depends on D-class verdicts).
- **V4 — independent recount**: `verify_atlas.py` (fresh parse,
  independently structured re-derivation, nothing imported from
  atlas.py; profile.py's own `norm_line` used as the second engine's
  normalization): **87/87 checks PASS** — every headline number below
  (M sizes, per-M build-fail/incomplete, the flat-rich decomposition
  for every quoted type, the k-histogram split, the hazard proxies,
  the λ105 headlines incl. the 29 PM counterexample ids) reproduced.
  Same-author caveat recorded: "independent" = second implementation
  + second parse, not a second author; the orchestrator's adjudication
  is the external check. A MECHANISTIC spot-check also passed: all
  **208 built LC|P,P,R,R nets have pairwise-parallel wall lines**
  (0 non-parallel pairs) — the ridge-collapse explanation for that
  type's structural flat-rich zero is verified, not just asserted.
- **V5 — compute discipline**: atlas.py 2.7 s; verify ~10 s; single
  process, nice 19; minutes-scale budget respected with two orders of
  magnitude to spare; repo read-only outside this directory; exp-042
  and the λ113 lane untouched; probe_l92.py never imported.

### The atlas (the two-level poset, top level = the periodic table)

**Machinery-safety classes M (6 rows — the atlas's top level):**

| M | n | build-fail | built | census-incomplete | PRIMARY n | PRIMARY flat-rich | hazard proxies |
|---|---|---|---|---|---|---|---|
| CLEAN | 8,491 | 0 | 8,491 | 1,036 | 7,455 | 3,558 (0.4775) | — |
| KINK | 683 | 4 | 679 | 154 | 0 | — | kinked-line absent: 460/679 = 0.677 |
| DUP | 330 | 0 | 330 | 31 | 299 | 179 (0.5987) | — |
| P2A | 183 | 80 | 103 | 87 | 0 | — | lvl1-kink absent: 97/97 = 1.000 |
| P2B | 168 | 0 | 168 | 128 | 0 | — | build-fails 0/168 (hamming-1 rescue holds) |
| GLUE | 145 | 56 | 89 | 10 | 0 | — | — |

**Fine types T**: 125 realized types; **top-16 cover 8,875/10,000 =
0.8875**; 17 types have n ≥ 100; 39 singleton types; the tail beyond
top-16 is 1,125 nets across 109 types. Per-M type counts: CLEAN 17,
KINK 42, P2A 31, GLUE 17, P2B 11, DUP 7 (the M→T refinement is a
partition — M is derivable from T, as preregistered). Full per-net and
per-type tables: `atlas-join.json` / `atlas-tables.json`.

**Machinery behaviors at universe scale (new columns, first time
measured beyond λ92/λ99's probed witnesses):**

- The P2a missing-wall face is UNIVERSAL: **97/97** built non-CC P2A
  nets carry their level-1 kink line ABSENT from the built wall set
  (λ92's 6/6 witnesses extend to the whole stratum; CC nets excluded —
  no line, the λ104 convention gap).
- The regime-B KINK missing-wall face: **460/679** built KINK nets
  (67.7%) carry ≥ 1 kinked class line absent (219/679 have all hazard
  lines present in the built set). This is the silent-misroute
  NECESSARY condition at universe scale — the λ99 J2 grid-probed
  misroute witnesses were 3; the stratum-level incidence is now
  measured (declared scope: line-absence, not the full grid verdict).
- The P2b hamming-1 rescue holds universally: **0/168** P2B build-fails.
- The A==B (GLUE) face still asserts: **56/145** GLUE skips — glue
  classes are not machinery-safe even though they are function-safe
  (non-kink); the λ92 A==B skip-overlap face (56) is exactly the
  GLUE class.

**Census-incomplete mechanism (honest breakdown)**: P2A incompletes
are 76/87 oracle-depth (oracle checked < 8 cells — degenerate nets
have FEW CELLS) + 44/87 certified-box; P2B: 58 box + 70
oracle/origin-violation. The P2 association is thus substantially a
CERTIFICATION-DEPTH effect: degenerate strata → fewer distinct cells →
shallower oracle/certification → census-incomplete. A real structural
datum (the census machinery's certification depth is type-dependent),
recorded as the mechanism behind BAR-PREDICT's P2 conjunct.

### Q3 — the flat-richness decomposition (the 0.4819 base rate has
### massive per-type structure)

Within the λ105 primary cohort (clean ∧ census-complete; 3,737/7,754
= 0.481945 overall), by fine type (all rates independently
recounted):

| T-type | n (primary) | flat-rich | rate |
|---|---|---|---|
| LL\|D,P,P,R (DUP, fully live) | 125 | 104 | **0.8320** |
| LL\|P,P,P,R (generic, fully live) | 1,604 | 1,318 | **0.8217** |
| LL\|M,M,M,N (one dead unit, all parents live) | 1,617 | 1,003 | 0.6203 |
| LL\|P,P,Q,R | 1,857 | 1,095 | 0.5897 |
| LL\|Q,Q,Q,R | 248 | 142 | 0.5726 |
| LL\|D,P,Q,R (DUP) | 102 | 58 | 0.5686 |
| LL\|D,D,D,R (DUP, triple) | 41 | 17 | 0.4146 |
| LL\|M,M,N,N (dead unit, one parent dead) | 782 | 0 | **0** |
| LL\|P,Q,Q,R | 307 | 0 | **0** |
| LL\|E,E,E,E (f ≡ 0) | 264 | 0 | **0** |
| LL\|P,P,R,R | 204 | 0 | **0** |
| LC\|P,P,R,R (ridge collapse) | 150 | 0 | **0** |
| LL\|Q,Q,R,R / LL\|N,N,N,N / LC\|M,M,N,N / LC\|Q,Q,R,R | 134/89/84/88 | 0 | **0** |

(CLEAN 3,558 + DUP 179 = 3,737 ✓.) Three structural findings:

1. **The dominant type is 82% flat-rich**: the universe base rate
   0.4819 is a MIXTURE of high-rate fully-live types (0.57–0.83) and
   structural zeros. The λ105 "2.07× cohort enrichment" is therefore
   substantially a COMPOSITION effect: the biased cohort (W1 = I,
   all-live design) sits in the highest-rate strata; at type level
   its 28/28 is a ~1.2× enrichment over the dominant type's 0.82.
   Descriptive datum for the H019 record's enrichment reading — the
   atlas decomposes it.
2. **The structural zeros are mechanistic**: LC nets (one saturated
   level-1 row) are ridge-collapsed — every wall is parallel to the
   surviving row's direction, so ≥ 3-line concurrence is impossible
   (mechanically verified: 208/208 built LC|P,P,R,R nets have
   pairwise-parallel walls). f ≡ 0 nets (E,E,E,E), one-parent-dead
   types (M,M,N,N), and unit-disconnection types (P,Q,Q,R) are
   structurally flat-poor the same way.
3. **Coincidence does not depress flat-richness**: DUP-class nets are
   as flat-rich as the generic type (0.832 vs 0.822) — degeneracy of
   the harmless (regime-A) kind is flat-neutral; the flat-poor types
   are degenerate in the DEAD/SATURATED directions, not the
   coincident direction.

**k-histogram datum**: all 35 k=4 flats of the universe sit in
DUP-class nets (DUP: {k3: 239, k4: 35}; CLEAN: {k3: 5,386}; total
{3: 5,625, 4: 35} ✓ λ105) — k=4 concurrence is a duplicate-form
phenomenon in this universe.

### Mechanical bar reading (the FROZEN §4 bars only)

- **BAR-STRUCTURED: does NOT fire.** S1 FALSE (125 realized T-types >
  the declared ≤ 64); S2 TRUE (top-16 coverage 0.8875 ≥ 0.80); S3
  TRUE (18 clean type↔stratum associations at the declared ≥ 5× /
  |Δ| ≥ 0.20 / n ≥ 100 thresholds — e.g. LL|P,P,P,R flat-rich 0.8217
  vs universe 0.4819; LL|E,E,E,E no-functional-wall 1.000 vs 0.1567;
  LC|M,M,N,N census-incomplete 0.475 vs 0.1467). The conjunct S1
  fails ⇒ the bar does not fire, per the frozen declaration.
- **BAR-DIFFUSE: does NOT fire.** 125 < 500 types; top-16 coverage
  0.8875 ≥ 0.50.
- **Q1 verdict — the declared INTERMEDIATE BAND**: the fine
  coincidence-profile type set is neither compact-64 nor
  diffuse-500; it is a genuine dominant-types-plus-tail structure
  (top-16 = 88.75%, 17 types ≥ 100 nets, 39 singletons) with strong
  type↔behavior associations. Honest reading recorded per the frozen
  bars, no bar-shopping: the periodic-table claim does NOT land at
  the declared fine-type granularity — while the atlas's TOP level
  (the machinery-safety classes) is 6 rows, trivially compact. The
  Q1 outcome is granularity-dependent by construction (the declared
  T convention is fixed in the preregistration, and the bars were
  frozen on it); a coarser declared convention would read
  differently — that is a datum about the convention, not a verdict
  revision.
- **BAR-PREDICT: FIRES (all three conjuncts).**
  - **P1** (build-fail concentration): P2A 80/183 = **0.437** (31×
    the universe rate 0.0140), GLUE 56/145 = **0.386** (28×); 140/140
    build-fails in detector-flagged M-classes (≥ 90% ✓). KINK itself
    asserts rarely (4/683 = 0.006) — the assert face is concentrated
    in P2A and GLUE, not in the kink face: a sharper universe-scale
    refinement of the λ92 skip classes.
  - **P2** (census-incomplete prediction): P2A 87/103 = **0.845**
    (5.8× the built-universe rate 1,446/9,860 = 0.1467; +0.70
    absolute), P2B 128/168 = **0.762** (5.2×) — both far past the
    declared ≥ 5× OR +0.20 thresholds.
  - **P3** (flat-rich decomposition structure): 12 primary T-types
    with n ≥ 100; max − min = 0.8320 − 0.0000 = **0.832** ≥ 0.20.
  - The **H017 machinery-safety extension fires**: the P(N) class
    predicts the CENSUS machinery's strata (build-fail,
    census-incomplete via the certification-depth mechanism,
    flat-rich/piece-merge structure), not just the build machinery
    (its λ99 scope).

## VERDICT (worker, mechanical reading of the frozen bars;
## PROVISIONAL §28 — the orchestrator adjudicates)

**The degeneracy stratum atlas lands as a two-level structure, and
BAR-PREDICT fires.** At the machinery-safety level the atlas is a
6-row compact table that predicts the census machinery: build-fails
are concentrated 43.7%/38.6% in P2A/GLUE (140/140 flagged);
census-incompleteness runs 5.8×/5.2× the universe rate on the P2A/P2B
strata (substantially a certification-depth effect — degenerate nets
have few cells); and the flat-rich base rate 0.4819 decomposes into
per-type rates from 0.832 (fully-live generic and DUP types) down to
mechanistic structural zeros (ridge collapse, f ≡ 0, dead-parent
types) — the λ105 cohort enrichment is thereby decomposed as largely
a composition effect. New universe-scale machinery-behavior columns:
the P2a missing-wall face is universal on its stratum (97/97), the
KINK missing-wall face carries 67.7% of built kink nets, the P2b
rescue never asserts (0/168), and k=4 flats are exclusively a
duplicate-form phenomenon (35/35). At the fine-structure level the
type set is an honest INTERMEDIATE (125 types; top-16 = 88.75%;
neither BAR-STRUCTURED nor BAR-DIFFUSE fires on the frozen
thresholds), so the "periodic table" claim lands at the
machinery-safety level, not at the declared fine-type granularity.
Every join number is reproduced by an independent 87-check recount;
total-record integrity 10,000/10,000; every frozen λ92/λ99/λ105
anchor reproduced exactly, including three λ92 skip-overlap
aggregates (56/4/85) now pinned at class level.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — BAR-PREDICT stands; the two-level atlas reading is correct; the k=4-flat duplicate-form attribution verified by an independent orchestrator path

First-hand re-verification performed before acceptance:

1. **Full re-runs:** atlas.py (2.6 s) byte-matches every headline
   number (BAR-PREDICT P1: 80/183 P2A + 56/145 GLUE, 140/140
   flagged; P2: 87/103 = 0.8447 and 128/168 = 0.7619 vs universe
   1446/9860 = 0.1467; P3: 12 primary types, max 0.832, min 0.0,
   spread fires; the 6-class poset with its top fine-type
   children); verify_atlas.py: VERIFICATION PASSED — every frozen
   λ92/λ99/λ105 anchor reproduced, including the λ105 29-net
   PM-counterexample list verbatim and the ridge-collapse
   mechanistic check (208/208 pairwise-parallel). The re-run left
   only a wall-clock line of residue (restored; tree clean).
2. **The class partition hand-checked:** 8,491 + 683 + 330 + 183 +
   168 + 145 = 10,000 — the six machinery-safety classes
   partition the universe exactly.
3. **The k=4-flat duplicate-form attribution verified by an
   INDEPENDENT orchestrator path:** the orchestrator re-derived it
   from the frozen λ105 records + the λ99-adjudicated profile.py
   (its own calls, no λ114 code): exactly 35 k=4 functional flats
   over 35 host nets in the clean census-complete stratum
   (matching the frozen k-histogram {3: 5,625, 4: 35}); every one
   of the 35 hosts carries a multi-unit coincident-kink class at
   some state with no level-1 detector flags — DUP-structure
   35/35. Since the stratum filter already excludes the four
   flagged classes (KINK∪GLUE∪P2A∪P2B = the 1,179 flagged), all
   35 are DUP-class. The claim stands.
4. **Process note (on the orchestrator's own verification, per
   §28 rule 8):** the orchestrator's first spot-check of this
   claim produced a false discrepancy (44 nets with k=4 flats, 0
   duplicate forms) caused by TWO of its own errors — a missing
   stratum filter (counting flagged-stratum nets: 44−35 = 9
   extra) and testing raw L1-row duplication instead of the
   state-level coincident-kink structure that defines the DUP
   class. Both diagnosed inside the same verification pass,
   before any alarm was recorded against the lane. The lesson
   chain now reads: λ106 cohort attribution → λ110 cohort
   identification → λ109 stream statefulness → λ114 stratum
   filter + claim-definition lookup before spot-testing.
5. **The bar reading verified as mechanical:** neither
   BAR-STRUCTURED (125 > 64 types) nor BAR-DIFFUSE (< 500, top-16
   88.75% ≥ 50%) fires on the frozen thresholds — the honest
   INTERMEDIATE at the fine granularity, compact at the
   machinery-safety level; no bar-shopping (the thresholds were
   frozen at 83d40d7, before any computation; the
   granularity-dependence is stated, not adjudicated).

**Adjudicated results:**

- **BAR-PREDICT fires on all three conjuncts — the H017 screen
  EXTENDS from the build machinery to the census machinery**
  (H026's central claim): build-fails concentrate 31× in P2A and
  in GLUE (140/140 flagged); census-incompleteness runs
  5.8×/5.2× the universe rate on P2A/P2B — substantially a
  certification-depth effect (degenerate nets have few cells),
  itself a structural datum; and the flat-rich base rate 0.4819
  DECOMPOSES by profile type from 0.832 (fully-live generic and
  DUP) down to mechanistic structural zeros (ridge collapse,
  f ≡ 0, dead-parent) — **the λ105 2.07× cohort enrichment is
  largely a composition effect**, a sharpening of the H019
  record's discriminative-leg interpretation.
- **New universe-scale machinery columns:** the P2a missing-wall
  face is universal on its stratum (97/97); the KINK missing-wall
  face carries 67.7% of built kink nets; the P2b rescue NEVER
  asserts (0/168); k=4 concurrence is exclusively duplicate-form
  (35/35, orchestrator-verified).
- **DUP flat-neutrality:** coincidence does not depress
  flat-richness (DUP 0.832 ≈ generic 0.822) — the flat-poor
  types are degenerate in the DEAD/SATURATED directions, not the
  coincident one.

**VERDICT: ACCEPT — H026 opens at SEED-TESTED (PREDICT positive,
Q1 intermediate): the degeneracy stratum atlas is a real,
verified, two-level instrument; the H017 screen's extension to
the census machinery is the registrable result.**

---

## DATED ORCHESTRATOR ADDENDUM (critic pass, 2026-11-21 afternoon, AFTER the adjudication above): the "largely a composition effect" phrasing — mine, repeated from the worker verdict — is corrected

First-hand follow-up computation (the H019 record's dated rider
carries the numbers): the cohort-contrast computation against
the architecture-matched LL stratum (the W1 = I cohort's
guaranteed class) gives flat-rich 3,737/7,396 = 0.5053 → a
**1.98×** cohort contrast (1.70× at the fully-live LL
restriction) — the enrichment barely moves from the
all-degeneracies 2.07×. The verdict sentence "the λ105 cohort
enrichment is thereby decomposed as largely a composition
effect" (the worker's §Verdict, repeated in my adjudication's
P3 bullet) is CORRECTED to: **the composition decomposition
explains the base rate's internal per-type structure
(0.832 → mechanistic zeros) but does NOT dissolve the cohort
contrast, which is robust at 1.70–1.98× at the matched stratum.**
Per the frozen-layer discipline this addendum is dated, not
retro-edited. The P3 bar reading itself (spread ≥ 0.20 fires)
is unaffected — the mechanistic decomposition is real; only the
enrichment INTERPRETATION is corrected.
