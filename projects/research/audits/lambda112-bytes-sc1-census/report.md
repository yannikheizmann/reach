# λ112 (unit 128) — W4-7 SEED TEST: the bytes_SC1 census (H027; closing H006's open storage-shape question)

Status: **COMPLETE — VERDICT LANDED (MIXED; see the Verdict section;
dated 2026-11-21 evening).** Fired by the orchestrator 2026-11-21
afternoon per audits/lambda112-bytes-sc1-census-PROMPT.md. Worker lane;
results PROVISIONAL (§28); the orchestrator adjudicates with first-hand
re-verification. Read-only on the repo EXCEPT this directory.
exp-042, the λ109 lane, and the λ111 lane: UNTOUCHED.

## Prompt-garble / quote-check (λ100/λ101 lesson; recorded BEFORE any work)

- **The bytes_mom convention pointer does not resolve as written.** The
  prompt says bytes_mom is "whatever moment/monomial representation the
  H006 record compares (read the H006 record for the exact incumbent
  convention)". Read first-hand: the H006 record's own byte comparison is
  the JUMP-SHEAF vs PIECE-TABLE accounting (169 nonzero run scalars vs
  3·190 = 570 piece numbers; "sheaf ≈ 610–780 numbers vs REGION ≈ 1008 +
  2^W") — it defines NO moment/monomial representation. The RATIFIED
  candidate definition (λ107 W4-7, which the prompt directs me to read in
  full) pins it: **bytes_mom = H014's frozen exp-050 column** (the pinned
  FING encoding of the zeroth W-moment fingerprint; measured 25–33 bytes
  vs bytes_region 304–904, adjudicated λ86 ACCEPT, finding layer λ89).
  I proceed per λ107 (the ratified definition), with H006's own
  per-section comparison recorded as context, and the
  fingerprint-vs-representation caveat (moments cannot evaluate f)
  restated with numbers per λ107's cross-column note.
- **Bars:** this lane's prompt bars (BAR-SC1-LEAN / BAR-SC1-FAT, below)
  are BINDING. λ107's W4-7 draft bars (BAR-SMALL: bytes_SC1 ≤ 0.5·
  bytes_region on ≥ 80% of nets; BAR-INFLATE: median bytes_SC1 ≥
  bytes_region) are reported as SECONDARY descriptive readings — both
  declared now, before any run.
- All other prompt facts quote-checked against the records: the λ103
  SC1 census convention (H019 dated L3 layer: d = (det(a₂,a₃),
  det(a₃,a₁), det(a₁,a₂)), s(φ) = d, adopted at k = 3 flats — verbatim
  consistent); the exp-038 28-net LCG cohort as primary (frozen NETS
  list verified verbatim against exp-051 §1: [2,3,5,6,15,22,23,27,30,
  7,8,9,10,11,12,14,16,17,18,19,20,21,24,26,29,1,4,25]); the frozen
  columns (bytes_region 304–904 and bytes_mom_W 25–33 verified
  first-hand in exp-050's results-e050.json AND exp-051's
  results-e051.json — the two lanes' bytes_region columns AGREE 28/28;
  kink-escape count 0/28). The exp-024 trained survivors are OPTIONAL
  and are NOT part of this census (the primary cohort suffices; the
  trained column would inherit exp-042-adjacent machinery and
  attrition bias — out of scope here, declared).

## The object (the ratified W4-7 definition)

For each of the 28 frozen exp-038 LCG nets N, the byte-cost census over
three representations of N's exact rational function f_N:

- **bytes_SC1(N)** — the serialized byte cost of the SC1-normalized
  Kahlert–Chua GLOBAL form (the λ103 census convention): on the frozen
  exp-018 region rep's certified box B = [−M, M]² with the rep's frozen
  sorted wall-line list ℒ = (ℓ_1..ℓ_n), the expansion

    f_N = a₀ + a_x·x + a_y·y + Σ_w γ_w·|ℓ_w(x)| + Σ_F β_F·φ_F^{SC1}(x)

  where the flat sum runs over IN-BOX flats F (points where k_F ≥ 3
  wall lines concur, |x_F| ≤ M, |y_F| ≤ M), each k = 3 flat carries ONE
  SC1-normalized generator φ_F = φ/κ with s(φ) = κ·d, normalized to
  s(φ_F) = d exactly (the canonical-at-3-flats convention; the
  generator CHOICE is the λ103 deterministic rule — declared below),
  and any k ≥ 4 flat carries δ_F = k_F − 2 star-convention generators
  (angle-sorted hub = first two lines under the λ103 canon_key order,
  one SC1-normalized 3-term max per star sub-triple), FLAGGED per net
  (choice-laden by the λ103 D4 impossibility lemma; none expected as
  primary-stratum on this cohort, but the certified box is larger than
  the C-CENSUS box W = [−4,4]², so the contingency is live and
  declared). All arithmetic exact Fractions; coefficients solved by the
  λ103 exact overdetermined solve (cell vertices + centroids of the
  wall arrangement on B).
- **bytes_region(N)** — the frozen region-representation byte cost
  (the registered exp-018 model over the SAME frozen rep: cells glued
  to pieces by equal affine term + per-piece affine terms + wall lines
  + dense pattern routing table):
  `bytes_region = 16·3·(#pieces + #walls) + 2^#walls + 8`
  (reps.py, read first-hand). NOT recomputed by any new formula;
  reproduced from the rebuilt frozen rep and checked against the
  frozen exp-050/exp-051 columns (which agree 28/28).
- **bytes_mom(N)** — the frozen H014 column bytes_mom_W: UTF-8 length
  of `FING:<netid>|0,0|<∫_W f_N dA>` (the single zeroth moment on the
  frozen working box W = [−4,4]², canonical lowest-terms Fraction
  string; exp-050 §4.2 pinned convention). Fingerprint caveat: moments
  do not evaluate f — the column is a comparison instrument, and the
  caveat is restated with numbers in the results.
- **bytes_par(N)** — the registered parameter model 16·(#params) + 16
  (reps.py bytes_net) — reported for context.

**The census question (H006's owed storage-shape datum):** does the
canonical SC1 form cost MORE or FEWER bytes than the region and moment
forms — per net, in aggregate, and as a function of net complexity
(walls n, flats, Σδ, certified-box M)? Reported: the full per-net table,
aggregate medians/ratios, and the count-vs-inflation decomposition
(coefficient COUNT is predictable: 3 + n + Σδ coefficients + 3n line
rationals + 1 box rational; the unknown — declared in λ107 as the
measurement's content — is the rational-encoding inflation under the
pinned convention).

## THE SERIALIZATION CONVENTION (frozen at this commit; the bars read it)

**FING-SC1 (PINNED, primary accounting).** The serialized form is the
UTF-8 string

    SC1:<netid>|<M>|<LINES>|<AFFINE>|<HINGES>|<FLATS>

with byte count = len(s.encode('utf-8')) (ASCII-only in practice), and:

- `<netid>`: the frozen cohort id (`rand02`, …).
- `<M>`: str(Fraction) of the certified box bound of the frozen rep.
- `<LINES>`: the frozen rep's wall list in ITS OWN sorted order (the
  reps.py sorted tuple order — the serialization inherits the frozen
  rep's order verbatim; no re-sorting), each line as
  `a,b,c` (str(Fraction) each, canonical lowest terms as Python
  renders), lines joined by `;`.
- `<AFFINE>`: `a0,ax,ay` (str(Fraction) each).
- `<HINGES>`: `γ_1;…;γ_n`, the hinge coefficients in the SAME frozen
  line order.
- `<FLATS>`: entries `;`-joined, each entry `i,j,m=β` where (i,j,m) is
  the entry's star sub-triple of wall-line indices (0-based, in the
  frozen line order; for a k = 3 flat the single entry is the flat's
  three line indices sorted ascending), and β = str(Fraction) the
  SC1-normalized flat coefficient. Flats are ordered by (x_F, y_F)
  exact lexicographic coordinates of the concurrence point, then by
  the sorted line-index tuple; entries within one k ≥ 4 flat by the
  star convention's angle-sorted order. Empty flat set → empty field
  (`SC1:…||…` style, exactly as the H014 FING empty-field convention).
- The SC1 generator RULE (frozen, the λ103 rule): per flat, use the
  stored line reps; canonicalize rep signs for KEYING only; enumerate
  strict valid 3-term maxes max(0, εᵢℓᵢ, εⱼℓⱼ) (third-line coincidence
  required); order by (canon_key(i), canon_key(j), ε) lexicographic;
  take the first; SC1-normalize by κ (s(φ) = κ·d ⇒ φ_SC1 = φ/κ).
  Determinism of the rule is re-verified per flat under input line
  relabelings (the λ103 C1-B5 check).

**Convention-honesty / sensitivity (reported, never bar-reading):**
1. **A-UNI16 (uniform 16-bytes-per-rational accounting):**
   bytes_SC1_16 = 16·R + I + 8, where R = 1 (M) + 3n (lines) + 3
   (affine) + n (hinges) + Σδ (betas) rationals, I = Σ_F 3·δ_F
   line-index integers at 1 byte each, +8 structural overhead
   (mirroring the exp-018 model's +8). The region model IS already a
   16-per-rational accounting — so the A-UNI16 column is the
   encoding-neutral SC1-vs-region comparison, and the FING/A-UNI16
   ratio per net is the convention-sensitivity datum.
2. **Line-normalization sensitivity:** byte delta under gcd-reduction
   of the line triples (the frozen rep stores raw (a,b,c) — the
   serialization inherits them; the delta is reported, not applied).
3. The moment column stays FING-pinned (its own frozen convention);
   no re-encoding games.

## PRE-REGISTERED BOTH-WAY BARS (frozen at this commit; the thresholds declared BEFORE any run)

Denominator: all 28 cohort nets (kink-escape count 0/28 per the frozen
exp-050 column; if a rebuilt rep disagreed with the frozen kink-escape
column the run HALTS as a reproduction failure, not a bar reading).

- **BAR-SC1-LEAN:** #{N : bytes_SC1(N) < min(bytes_region(N),
  bytes_mom(N))} ≥ **15** (a strict majority: > 50% of 28; 14 = a tie,
  not a majority) → the canonical form is ALSO the lean one; the
  storage question closes in the canonical form's favor.
- **BAR-SC1-FAT:** #{N : bytes_SC1(N) ≥ bytes_region(N) AND
  bytes_SC1(N) ≥ bytes_mom(N)} ≥ **15** → the canonical form costs a
  byte premium (the price of canonicity — itself a clean closing datum
  for H006).
- **MIXED (third outcome, preregistered per the both-way discipline):**
  neither bar reaches 15 → verdict MIXED. The closing datum is then
  the SC1-vs-region sub-comparison (the only representation-vs-
  representation leg of H006's question), reported with exact counts
  #{bytes_SC1 < bytes_region} and #{bytes_SC1 < bytes_mom}; the moment
  column is reported under its fingerprint caveat. No post-hoc bar
  refinement.
- Secondary descriptive readings (λ107's draft bars, reported
  regardless): BAR-SMALL' = #{bytes_SC1 ≤ 0.5·bytes_region} ≥ 23/28
  (80%); BAR-INFLATE' = median(bytes_SC1) ≥ median(bytes_region).

## VERIFICATION BATTERY (pre-committed; every count from a battery whose controls behave)

- **V1 (frozen-rep reproduction):** the rebuilt rep per net (frozen
  loaders, imported unmodified) reproduces the frozen bytes_region
  column (exp-050 § bytes_region_e018_convention == exp-051 §
  bytes_region_e018_column == my rebuild) 28/28, and the frozen
  kink-escape column 28/28.
- **V2 (per-net exact expansion):** for every net: (a) dim S(A,B)
  measured by the λ103 copied dimension machinery == 3 + n + Σδ_F
  (the classical Kahlert–Chua count, per net); (b) the exact
  overdetermined solve of the expansion is CONSISTENT with rank
  exactly 3 + n + Σδ (spanning + uniqueness); (c) fresh-point
  reproduction: the expansion evaluated on an off-grid exact rational
  sweep equals net_eval (the frozen ground truth) at EVERY point.
- **V3 (SC1 normalization per net, per flat):** the copied λ103
  switching-vector machinery verifies s(φ_F^{SC1}) = d exactly for
  every flat of every net (with the classical per-ray rank-one and
  closure conditions asserted exactly); the generator rule is
  deterministic under line relabelings (C1-B5-style check per flat).
- **V4 (positive controls, the λ103 registered values):** (a) witness
  #2's udeep net flat {x=0, y=0, x+2y=0}: β_SC1 = −1/2 exactly
  (λ103 C2-B8); (b) the C1 seed test f = max(0,x,−y) + |x+y| on
  {x=0,y=0,x+y=0}: β_SC1 = 1/2 exactly (λ103 C1-B6). Both must
  reproduce before any bar is read.
- **V5 (two independent serializers per byte count):** every byte
  count (bytes_SC1, bytes_region, bytes_mom) is computed by TWO
  independent implementations of the declared convention and must
  match exactly, per net: S1 = whole-string join + len(encode) vs
  S2 = token-wise arithmetic (an independently written
  fraction formatter on (numerator, denominator) + combinatorial
  separator accounting); region = the frozen formula vs an
  independent arithmetic path + the frozen-column equality; mom = the
  frozen column's encoding re-derived by MY independent integral
  engine (V6) and re-encoded by both serializers.
- **V6 (bytes_mom independent engine):** ∫_W f_N dA recomputed by an
  independent exact integrator (my arrangement-cell machinery:
  cells of the frozen wall lines clipped to W, exact shoelace areas,
  polygon centroids, f at centroid via net_eval — a different path
  from exp-050's per-piece Green's-theorem clipping) must equal the
  frozen moments_W['0,0'] value EXACTLY, 28/28.
- **V7 (contingencies, declared):** (a) any k ≥ 4 flat → star
  convention, per-net flag kge4, reported, never silently folded;
  (b) any geometric-duplicate wall lines in a rep (same line,
  different scaling — would degenerate the basis) → gcd-dedupe with a
  per-net flag, recorded; (c) any solve inconsistency → HALT, record
  honestly (a genuine counterexample to the K-C expansion on this
  cohort would be a finding, not a bug to fix around).

## Machinery provenance (declared BEFORE implementation)

- **λ103 machinery: copied, NOT imported.** Import safety verified
  first-hand BEFORE this skeleton (recorded): importing
  l103_l3_canonical.py EXECUTES the entire verification battery at
  import time (top-level script; a failing bar raises SystemExit
  inside the importer — observed: the import ran the full battery and
  printed its output). NOT import-safe ⇒ the prompt's sanctioned
  alternative: COPY the needed functions
  (cells_of/cons_for/line_points/shared_edge_nondeg/rank_exact/dim_S,
  cell_constraint_pts, solve_exact, cmp_angle/rays_of/
  sector_samples/grad_at/switching_vector, det_class/prop_factor/
  valid_maxes, canon_key + the rule) with dated provenance notes
  (copied 2026-11-21 from
  audits/lambda103-h019-l3-canonical-generator/l103_l3_canonical.py,
  which itself carries dated provenance to the h019 battery scripts).
- **Frozen loaders: imported UNMODIFIED** (the exp-051 discipline):
  exp-028 run_fc1.py (guarded by `if __name__ == "__main__"` — verified
  first-hand; provides random_net(k) and, via run_fc1.reps, the
  exp-018 reps.build machinery read-only). **probe_l92.py is NEVER
  imported** — verified: run_fc1.py's import chain (reps → tropics →
  e2b/e4) does not reach probe_l92.py, and my code adds no path to it.
- Exactness guard (the H019 lesson): ALL line/weight values coerced to
  Fraction at load; no float enters any arithmetic; assertions
  everywhere (rank-one jumps, closure, affinity).

## Compute plan

Seconds-scale (the slate's cheapest item): n ≤ 7 walls per net on this
cohort (verified in the frozen columns), so the 2ⁿ cell enumeration,
the exact solves, and the switching-vector checks are all trivial; the
independent moment integrals add ≤ seconds. Whole census well under
the 60 s cap; single CPU.

## Verdict

**MIXED — the preregistered third branch (landed 2026-11-21 evening).**
Neither both-way bar reached the 15/28 threshold:

- **BAR-SC1-LEAN: 0/28** — no net has bytes_SC1 < min(bytes_region,
  bytes_mom).
- **BAR-SC1-FAT: 0/28** — no net has bytes_SC1 ≥ both.

Per the frozen MIXED branch, the closing datum is the
SC1-vs-region sub-comparison (the only representation-vs-
representation leg of H006's storage-shape question):

- **#{bytes_SC1 < bytes_region} = 28/28.** The canonical SC1 form is
  UNIFORMLY leaner than the region representation — bytes_SC1
  85–180 (median 141) vs bytes_region 304–904 (median 656); the
  per-net ratio bytes_SC1/bytes_region spans 0.175–0.306 (median
  0.211, i.e. the SC1 form costs ≈ 21% of the region form's bytes).
  The uniformity (28/28, no exception, ratio never above 0.31) is
  itself the datum: on this cohort the canonical global form is a
  strict byte improvement over the piece table, with the margin
  tracking complexity (n=3 nets sit at 0.28–0.31; n=7 nets at
  0.175–0.23 — the region model's 2^n routing table and 3·(pieces+
  walls) rationals inflate superlinearly in n, while the SC1 form's
  coefficient count grows only as 3 + n + Σδ).
- **#{bytes_SC1 < bytes_mom} = 0/28.** Every net's moment fingerprint
  is cheaper (bytes_mom_W 25–33 vs bytes_SC1 85–180). **Fingerprint
  caveat restated with numbers (per the prereg and λ107's cross-column
  note):** bytes_mom buys NO evaluation of f — it is a single
  canonical Fraction ∫_W f dA plus a netid, 25–33 bytes that cannot
  answer any query about f off the integral, whereas bytes_SC1 buys
  the exact global function (evaluation, comparison, composition).
  The 3.1–6.9x per-net byte gap (e.g. rand14: 85 vs 27; rand22: 173
  vs 25) is the price of a
  representation over a fingerprint, and the comparison is an
  apples-to-oranges instrument — recorded, not adjudicated here.

**Secondary descriptive readings (λ107 draft bars, reported per the
prereg):** BAR-SMALL' PASSES at 28/28 (≥ 23/28 threshold;
bytes_SC1 ≤ 0.5·bytes_region on every net); BAR-INFLATE' FAILS
(median bytes_SC1 141 < median bytes_region 656). Both are consistent
with the primary MIXED reading: the SC1 form is genuinely small, just
not smaller than a 1-number fingerprint.

## Results (the census; run 2026-11-21 evening; wall-clock 19.0 s; all arithmetic exact Fractions)

Battery outcome: **V1–V7 all PASS** (V4 positive controls exact: C1
seed β_SC1 = 1/2, C2 udeep β_SC1 = −1/2; V1 frozen-column reproduction
28/28 vs exp-050 AND exp-051; V2 dim law 28/28 measured ==
3 + n + Σδ with consistent exact solves and 81-point fresh sweeps; V3
SC1 normalization s(φ_F) = d exact at every flat of every net with
rank-one/closure asserted; V5 both serializers agree on every byte
count; V6 independent moment engine reproduces the frozen
moments_W['0,0'] 28/28 exactly). **No V7 contingency fired: no k ≥ 4
flats (kge4 = False on all 28), no rescaled-fallback generators
(strict rule picks everywhere), no geometric-duplicate walls, no solve
inconsistency.** Cohort totals: 56 flats (1–3 per net), Σδ = 56, all
k = 3, n = 3–7, pieces = 3–9, certified boxes M = 47/3 … 595/2 — all
containing W = [−4,4]² (kink-escape 0/28 confirmed by rebuild).

Per-net table (FING-SC1 primary accounting; A-UNI16 = encoding-neutral
sensitivity column; ratio = SC1/region):

| net | M | n | pieces | flats | Σδ | bytes_SC1 | bytes_region | bytes_mom | A-UNI16 | ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| rand02 | 81 | 7 | 7 | 3 | 3 | 174 | 808 | 27 | 577 | 0.215 |
| rand03 | 331/15 | 5 | 7 | 2 | 2 | 136 | 616 | 25 | 430 | 0.221 |
| rand05 | 607/21 | 4 | 6 | 1 | 1 | 101 | 504 | 30 | 347 | 0.200 |
| rand06 | 1498/75 | 7 | 9 | 3 | 3 | 169 | 904 | 26 | 577 | 0.187 |
| rand15 | 74/3 | 4 | 5 | 1 | 1 | 94 | 456 | 27 | 347 | 0.206 |
| rand22 | 179/6 | 7 | 9 | 3 | 3 | 173 | 904 | 25 | 577 | 0.191 |
| rand23 | 809/45 | 6 | 7 | 2 | 2 | 134 | 696 | 29 | 494 | 0.193 |
| rand27 | 445/33 | 6 | 8 | 2 | 2 | 151 | 744 | 28 | 494 | 0.203 |
| rand30 | 217/30 | 4 | 6 | 1 | 1 | 114 | 504 | 30 | 347 | 0.226 |
| rand07 | 1177/56 | 7 | 6 | 3 | 3 | 172 | 760 | 28 | 577 | 0.226 |
| rand08 | 263/15 | 7 | 9 | 3 | 3 | 180 | 904 | 28 | 577 | 0.199 |
| rand09 | 126/11 | 7 | 9 | 3 | 3 | 170 | 904 | 30 | 577 | 0.188 |
| rand10 | 47/3 | 4 | 6 | 1 | 1 | 96 | 504 | 27 | 347 | 0.190 |
| rand11 | 595/2 | 3 | 3 | 1 | 1 | 93 | 304 | 28 | 283 | 0.306 |
| rand12 | 4964/63 | 6 | 7 | 2 | 2 | 151 | 696 | 29 | 494 | 0.217 |
| rand14 | 107/3 | 3 | 3 | 1 | 1 | 85 | 304 | 27 | 283 | 0.280 |
| rand16 | 3314/51 | 4 | 6 | 1 | 1 | 111 | 504 | 25 | 347 | 0.220 |
| rand17 | 142/3 | 7 | 8 | 3 | 3 | 150 | 856 | 26 | 577 | 0.175 |
| rand18 | 2630/147 | 6 | 5 | 2 | 2 | 143 | 600 | 31 | 494 | 0.238 |
| rand19 | 877/60 | 7 | 9 | 3 | 3 | 180 | 904 | 28 | 577 | 0.199 |
| rand20 | 78/5 | 7 | 8 | 3 | 3 | 177 | 856 | 28 | 577 | 0.207 |
| rand21 | 147/2 | 5 | 7 | 2 | 2 | 132 | 616 | 29 | 430 | 0.214 |
| rand24 | 83/5 | 5 | 7 | 2 | 2 | 134 | 616 | 26 | 430 | 0.218 |
| rand26 | 148/3 | 6 | 8 | 2 | 2 | 144 | 744 | 29 | 494 | 0.194 |
| rand29 | 599/75 | 6 | 9 | 2 | 2 | 150 | 792 | 33 | 494 | 0.189 |
| rand01 | 2129/36 | 4 | 6 | 1 | 1 | 110 | 504 | 26 | 347 | 0.218 |
| rand04 | 488/21 | 6 | 5 | 2 | 2 | 139 | 600 | 28 | 494 | 0.232 |
| rand25 | 521/66 | 4 | 5 | 1 | 1 | 106 | 456 | 30 | 347 | 0.232 |

Aggregates: bytes_SC1 min 85 / median 141 / max 180; bytes_region 304 /
656 / 904; bytes_mom_W 25 / 28 / 33; bytes_par = 256 on all 28 (context
column). Per-net SC1/region ratio 0.175–0.306, median 0.211.

**Count-vs-inflation decomposition (the preregistered unknown).** The
coefficient count is fully predicted by structure (3 + n + Σδ
coefficients + 3n line rationals + 1 box rational = 17–35 rationals
per net) — the measured content is the FING rational-token inflation:
rational tokens cost a mean of 2.74–3.81 bytes each (median 3.4) — NOT
16 — so token bytes are ≈ 68% of total bytes (cohort 2637 rational+
index bytes vs 1232 structural bytes). The pinned FING encoding is
therefore ≈ 4.7x leaner than a uniform-16 encoding of the same form
(median 141 vs A-UNI16 median 494).

**Convention sensitivity (reported, never bar-reading):**
- **A-UNI16 (encoding-neutral):** bytes_SC1_16 = 283–577 (median 494)
  — and even under this neutral accounting SC1-16 < bytes_region on
  **28/28** (the region model is itself a 16-per-rational accounting),
  so the SC1-vs-region sub-comparison's direction is
  CONVENTION-STABLE, not a FING artifact. The SC1-vs-mom direction is
  also stable (mom's single rational would be ~16 + overhead ≪ SC1's
  17–35 rationals under any uniform encoding).
- **Line-normalization:** gcd-reducing the wall triples changes the
  cohort total by **1 byte** (one line on one net shortens) — the
  frozen rep's raw triples are already near-reduced; the serialization
  convention's line handling is immaterial.
- **Coefficient inflation:** max single-token length across all
  3 + n + Σδ coefficients of all nets = 9 chars (e.g. −31799/108-style
  values at the large-M nets) — no pathological denominators on this
  cohort; the exact-arithmetic inflation feared in λ107's framing is
  mild at this scale.

## Dated log

- 2026-11-21 (afternoon): task read (GOAL.md binding; λ107 W4-7 in
  full; H19 λ103 L3 layer + C-CENSUS + cohort-attribution correction;
  H006 all dated layers; H014 record + exp-050 prereg §4.2/§5; reps.py
  first-hand). Frozen columns extracted and cross-checked first-hand
  (exp-050 ≡ exp-051 bytes_region 28/28; bytes_mom_W 25–33; kink-escape
  0/28). λ103 import-safety checked first-hand (NOT import-safe — see
  provenance). Skeleton + preregistration written and committed BEFORE
  any implementation or run. Bars frozen at this commit (d4aa28f).
- 2026-11-21 (evening) — implementation, run, and verdict. Census
  script `l112_bytes_sc1_census.py` written (clean rewrite; λ103
  machinery copied with dated provenance + the four DECLARED
  ADAPTATIONS of the prereg, all marked ADAPTED in-file). Three
  machinery bugs were hit during bring-up and fixed — recorded
  honestly per the mandate (each fix is machinery-only; NO bar logic
  was touched, and no fix was bar-driven — all three fired before any
  bar was read, on assertions/side-checks):
  1. **V7b duplicate-wall check false-fired on rand02** — the check
     tested only `c1·a2 == c2·a1` for parallel walls, which is
     vacuous (0==0) when both lines have a=0; rand02's walls
     y=10 and y=2 are parallel-DISTINCT, not duplicates. Fixed to
     full triple proportionality (a1·c2==a2·c1 AND b1·c2==b2·c1).
     No genuine V7b contingency exists on this cohort.
  2. **ser2 (the arithmetic serializer) double-counted the intra-wall
     commas** — the per-wall loop already adds 2 commas, and the
     separator line added `2·nw` again (a 14-byte overcount on a
     7-wall net; caught by the V5 serializer-agreement assertion on
     rand02). Fixed to add only the between-wall semicolons. S1/S2
     then agreed 28/28.
  3. **V6 moment engine centroid divisor off by 2x** — the polygon
     centroid is Σ(xᵢ+xᵢ₊₁)·crossᵢ/(6A) with A = A2/2; the draft
     divided by 6·A2, placing every centroid at half its true
     position (areas unaffected, so the Σ=64 coverage gate passed
     while all 28 V6 comparisons failed — caught by V6 itself).
     Unit-square check added in the fix comment. After the fix the
     independent engine reproduced the frozen moments_W['0,0'] values
     EXACTLY, 28/28 (e.g. rand02: −68987/1782).
  Final run: all V1–V7 bars PASS (19.0 s wall); verdict MIXED landed
  per the frozen bars (0/28 lean, 0/28 fat; SC1 < region 28/28,
  SC1 < mom 0/28). `results-l112.json` written (per-net records, bars,
  verdict, wall-clock). Results PROVISIONAL (§28) — the orchestrator
  adjudicates with first-hand re-verification; no post-hoc bar
  refinement.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — the MIXED verdict stands; H006's storage-shape question CLOSES with the SC1-vs-region datum; the bytes_mom pointer defect confirmed as the ORCHESTRATOR's own prompt error

First-hand re-verification performed before acceptance:

1. **Full re-run (18.3 s):** byte-matching on the verdict (MIXED;
   lean 0/28, fat 0/28, SC1 < region 28/28, SC1 < mom 0/28;
   medians 141 vs 656; A-UNI16 sensitivity SC1-16 < region also
   28/28; line-gcd delta 1 byte over the cohort; no V7
   contingencies). Only wallclock residue (restored; tree clean).
2. **Per-record spot-check:** rand02 = bytes_SC1 174 vs
   bytes_region 808 (ratio 0.215 ✓ the report table), bytes_mom
   27 ✓; the bars block reproduces the report's numbers exactly.
   Cross-lane consistency noted: rand02's flats include the
   (5/3,3) flat on lines {2,3,4} — the same flat λ108's minimax
   witness pentagon lives on; independent lanes agreeing on the
   frozen cohort's geometry.
3. **The prompt garble confirmed as MY prompt defect (§28 rule
   8):** the prompt's bytes_mom pointer ("whatever moment/
   monomial representation the H006 record compares") does not
   resolve — the H006 record's byte comparison is the
   jump-sheaf-vs-piece-table accounting and defines NO moment
   representation. The lane's resolution (the λ107 RATIFIED
   definition: bytes_mom = H014's frozen exp-050 column, verified
   first-hand in both exp-050 and exp-051, columns agreeing
   28/28) is correct and was the intended referent; the
   fingerprint-vs-representation caveat is properly restated with
   numbers.
4. **The closing datum is honest and clean:** the canonical SC1
   global form is UNIFORMLY leaner than the region representation
   (28/28, median ratio 0.211, margin tracking complexity), while
   the 25–33-byte moment fingerprint is cheaper still but buys
   no evaluation of f. The apples-to-oranges caveat is recorded,
   not adjudicated — correct handling.

**VERDICT: ACCEPT — H027 opens at SEED-TESTED (MIXED, closing
datum landed):** H006's open storage-shape question closes at
this cohort's scope — the SC1-normalized Kahlert–Chua global
form costs ≈ 21% of the piece table's bytes (uniformly, with a
widening margin in complexity), and the price of a full
representation over a 1-number fingerprint is the 3.1–6.9× gap.

---

## DATED CORRECTION NOTE (per the λ118 adversarial review, adjudicated 2026-11-21 afternoon): the "≈ 4.7×" encoding-leanness headline conflates per-token with total-encoding ratios — both recorded with their exact derivations

The sentence "The pinned FING encoding is therefore ≈ 4.7×
leaner than a uniform-16 encoding of the same form (median 141
vs A-UNI16 median 494)" mixes two distinct quantities:

- **Per-token leanness: 4.7×** = 16 bytes/token (uniform-16)
  vs the FING median 3.4 bytes/token — the encoding's per-token
  compression.
- **Total-encoding leanness: 3.50× at the medians** (A-UNI16
  median 494 vs FING median 141) **and 3.34× at the cohort
  totals** (12,936/3,869, the orchestrator's recount of the
  frozen results JSON).

The parenthetical exhibits the TOTAL ratio while the headline
states the PER-TOKEN ratio. Both numbers are correct for their
respective quantities; the sentence's conflation is corrected
here. The MIXED verdict and every bar are unaffected (the
claim's role is convention-sensitivity reporting, never a bar).
Dated, not retro-edited; the λ118 reviewer caught the
inconsistency.
