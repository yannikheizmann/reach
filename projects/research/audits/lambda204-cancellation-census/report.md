# λ204 (unit 220) — W15-E CANCELLATION-CENSUS: the full-matrix |A|≥2 zero-sum coincidence count (LEG 1) + the per-net cancellation-stratum census (LEG 2)

- **Status**: PREREGISTRATION SKELETON — committed + PUSHED FIRST per the
  write-first mandate, BEFORE any implementation or measurement. The bars
  below are the AMENDED wave-15 register's (§2 W15-E + the governing
  amendment layer, `audits/lambda197-wave15-register/report.md`, commit
  0d3fe4b — **the amendment GOVERNS**), transcribed VERBATIM from the
  firing prompt; frozen at THIS commit, never shopped, never re-worded.
- **Fired**: 2026-11-22, by the orchestrator per the wave-15 register §2
  W15-E + §3 ("FIRE AS SLOTS FREE … W15-E") + the register's DATED
  RENUMBERING AMENDMENT 2 (07:59 CET, b11504c). Clock stamp at compose:
  `date` read verbatim — "Sun Nov 22 08:04:11 CET 2026" (the
  timestamp-erratum binding rule).
- **Lane**: **λ204 / unit 220** (204+16=220 ✓ — the RENUMBERED-2 label
  GOVERNS per the register's second renumbering amendment; the register
  §3's original W15-E label λ202/218 is superseded twice-over — first by
  renumbering 1 (→ λ203/219), then by renumbering 2 (→ **λ204/220**);
  ALL THREE label sets carried here per the renumbering amendments'
  both-label-sets rule). Read first-hand at the CRITIC-PROTOCOL tail at
  this lane's opening: **NEXT FREE: λ203 / unit 219, HELD by the
  IN-FLIGHT W15-A FULL RUN lane** (machinery + smoke + a dated
  defect-fix layer on the wall; its files NEVER opened by this lane —
  status read at the tail + git log ONLY). This lane's pre-assigned held
  label: **λ204/220**. Results PROVISIONAL (§28 two-hands) until the
  orchestrator's first-hand adjudication.
- **Mode**: minutes-class compute lane. **Cost ceiling ≤ 5 CPU-min all-in
  (the composed limits: LEG-1 sub-stop 240 CPU-s + LEG-2 ≥ 60 CPU-s
  guard), nice 19, single process per registered stage,
  `__main__`-guarded.**

## 0. The record read FIRST-HAND (done before this skeleton; all read-only)

1. GOAL.md (the binding charter) + the AMENDED wave-15 register §2 W15-E
   IN FULL (the object VERBATIM; the bars as amended by the governing
   0d3fe4b amendment layer: the A5 corrections — S4 the 304-comparator
   fix, S5 the composed limits, S9 the LEG-2 framing fix, N4 the
   site-class rider, N7 the 170/195 citation split; the A6 pre-check
   template line BINDING) + the register's two renumbering amendments +
   the CRITIC-PROTOCOL tail at opening (NEXT FREE λ203/219, held by the
   in-flight W15-A full run — the race-guard §11 branch anticipated).
2. **λ195's record IN FULL** (the designed-cancellation-witness lane —
   this lane's direct predecessor on the same object):
   - the report (all layers incl. the adjudication): the ONE budgeted
     re-design (b2 [1,1] → [−4,0]); the re-designed witness net (sizes
     [2,3,2,1], the a1 ARCHS member); **the 2 witness pairs** (cells
     [9,13] and [19,20], both across wall {x=0}, switcher l1:0, dmap
     {l2:0, l2:1} BOTH ACTIVE both sides, per-unit products +1/−1,
     Σ_active = 0 exactly, Σ_full = 0) — **they live on the SYNTHETIC
     WITNESS NET, never the cohort**;
   - **the 0/58 per-net datum** (λ180's adjudicated cohort baseline,
     re-derived by λ195's F1 leg: mechanism_counts {isolation 58,
     cancellation 0, mixed 0}; 132/132 dmap unit-sides bits [0,0];
     n_dmap_active = 0 on 58/58; Σ_active = 0 vacuously; Σ_full ≠ 0 on
     58/58, extremes −888469/8192 … 160747/16384);
   - **the CO-1 238-cell slice** (CO-1: 0 of 238 nonempty
     A ⊆ dmap(pair) with Σ = 0 at the record's own per-unit products,
     exact Fractions; 238 = 42 two-unit pairs × 3 subsets + 16
     three-unit pairs × 7 subsets = 126 + 112; cohort-minimal |Σ| =
     69/32768) — **the L0 reproduction pin of LEG 1**;
   - **the union-304 pooling artifact** (CO-3: per-net 0 on ALL nets at
     the recovered-coupling grids R_n, but the cohort-UNION grid hosts
     304 ordered 2-tuple coincidences — λ195's cautionary rider, THE
     POOLING BAN's source; located first-hand in
     `results-l195.json` count195.co3: per_net_ordered_tuples 0,
     union_ordered_tuples 304, union_coupling_grid_size 56, 59
     distinct (tag,k,i) keys);
   - **the §12.6 descope** (the full-matrix G_n(W2) grids are NOT
     record-derivable — they exist only via the seeded train_mlp
     re-run, ≈170 CPU-s per §12.6 with the 195 CPU-s full-pipeline
     figure of P5(d) noted; the full-matrix count named as THIS
     wave-15 attachment);
   - the machine records `results-l195.json` (sha256
     **f06d0684eecd327b15c5382774c10e82980172a30cb1b203fa755bd030a6d13a**,
     re-hashed first-hand this session) and the executor
     `l195_combo_epilogue.py` (sha256
     **7a20e1cbce28959ccd5fde094e2643610d19f60fb218858b84198ccba3fd1e1c**,
     re-hashed first-hand this session — THIS lane's byte-copy source);
     `l195-f1f2-precheck.json`, `l195-wrapper.json`, `l195-cost.json`.
3. **λ180's combo-class records IN FULL** (the LEG-2 baseline's source
   and the machinery substrate): the report (all layers incl. the
   adjudication: 58/58 ISOLATION-BY-INACTIVITY, 0 cancellation, 0
   mixed; the per-pair membership test §4.3; the 42/16 two-/three-unit
   dmap split; the 25/33 dead/piece-local cross-tab; F1/F2 PASS; the
   195.08 CPU-s registered run); the machine records
   `results-l180.json` (sha256
   **891f4bb9d3d89d18e160f98a128d254710c3012a24aeac96c3f91961fc555f58**,
   byte-anchored, re-hashed first-hand this session;
   per-net combo-pair distribution extracted first-hand:
   bump-a0-s1 1, bump-a0-s2 6, bump-a1-s0 2, bump-a1-s1 5, bump-a1-s2 6,
   fold-a0-s2 1, fold-a1-s0 6, fold-a1-s2 4, pwl3-a0-s2 1, pwl3-a1-s1 6,
   xor4-a0-s0 1, xor4-a0-s1 5, xor4-a0-s2 1, xor4-a1-s0 7, xor4-a1-s1 6;
   Σ = 58 over 15 nets; 9 of the 24 nets carry 0 combo pairs);
   `l180_combo_column_repair.py` (sha256 9c28deb0…, the λ176 byte-copy
   lineage inside the λ195 copy); `l180-f1f2-precheck.json`,
   `l180-wrapper.json`, `l180-cost.json`.
4. The frozen substrates at source: `census.py` (exp-024; the
   registered teachers/seeds/train rule, `rat()` — floor(256·v+1/2)/256,
   every trained weight an exact multiple of 1/256, read first-hand at
   census.py l.219–223), `tropics.py` masked_forms_direct, the λ173
   module (pinned sha 279849a6… via the inherited executor's own
   assert), results-run3.json (FROZEN), results-l173.json,
   results-l176.json (sha256 34ed78f1293d3788… re-hashed first-hand),
   results-l186.json (sha256 357bdafbc2d72141… re-hashed first-hand —
   the c7_zvals substrate, joined read-only by λ195's P3; NOT needed by
   this lane's frozen legs).
5. The ledger tail FIRST-HAND: **NEXT FREE: λ203/unit 219** (held by
   the in-flight W15-A FULL RUN lane per its own pre-assignment; the
   tail's NOTE AT THIS MARKER pre-instructs: its close advances to
   **λ204/220 — THIS lane's own pre-assigned label**). Race guard §11.

## 1. THE OBJECT (the AMENDED wave-15 register §2 W15-E, VERBATIM binding)

> **OBJECT (VERBATIM from the AMENDED wave-15 register, §W15-E — the
> amendment GOVERNS, commit 0d3fe4b, file
> audits/lambda197-wave15-register/report.md):** Run the full-matrix
> |A|≥2 zero-sum coincidence count (the W14-F descope, adjudicated
> estimate ≈170 CPU-s — cited as 170 (§12.6) with 195 (P5(d)) noted) as
> leg 1, and census the cancellation strata per-net as leg 2, deciding
> against λ180's adjudicated 0/58 cohort baseline.

## 2. THE BARS (FROZEN, the AMENDED A-paragraphs govern — transcribed
## VERBATIM from the firing prompt; never shopped, never re-worded; read
## BOTH ways)

**LEG 1 (fire first):** the full-matrix count, per-net breakdown,
**LEG-1 sub-stop 240 CPU-s**. Binding clauses: run completes within
ceiling; **the CO-1 slice reproduces 0/238 exactly** (L0 pin — the
adjudicated value). The count itself resolves the null both ways (T = 0
the sparsity null confirmed; T ≥ 1 a discovery feeding λ195's codim-k
idiom); the FALSIFIABLE content is completion + reproduction.

**LEG 2:** per-net cancellation-stratum census over the same cohort,
**≥ 60 CPU-s guard**. **Both-way: 0 additional strata beyond the 2
adjudicated witness pairs ⇒ cohort-genericity re-confirmed (framed
against λ180's adjudicated 0/58 cohort baseline — NEVER "exhaustion":
the 2 witness pairs live on the synthetic witness net, not the cohort)
OR ≥ 1 new stratum ⇒ discovery.** The census scope (what constitutes a
stratum) PINNED AT FREEZE — state it numerically in the skeleton. **Per
-net counts ONLY.**

## 3. STRUCTURAL-CAP PRE-CHECK (frozen + the A5 correction + the A6
## template line BINDING)

- **0/238 is a reproduction target** (the adjudicated value — the CO-1
  slice's cell set is the 238 nonempty dmap subsets of the 58 recorded
  combo pairs: 42×3 + 16×7 = 238, NONEMPTY ON THE PINNED ARTIFACT —
  verified first-hand in results-l180.json/results-l195.json this
  session).
- **304 is the R_n-scale COMPARATOR, NOT a bound** (R_n ⊂ G_n(W2); the
  full-matrix count can differ in either direction per-net); per-net
  counts cannot exceed each net's cell counts (G_n(W2) has ≤ 6 entries
  per net at the frozen architectures — a0 [2,2,3,1]: 3 l2 × 2 l1 = 6
  entries; a1 [2,3,2,1]: 2 l2 × 3 l1 = 6 entries — so each net's
  ordered |A|=2 tuple count is structurally ≤ |G_n(w3)|² × 6² ≤ 324,
  and its |A|=3 tuple count ≤ |G_n(w3)|³ × 6³).
- **THE A6 TEMPLATE LINE (BINDING)**: "the clause's statistic is
  PRODUCIBLE by the declared probe at the declared size/ceiling, and
  each conjunct's cell set is NONEMPTY ON THE PINNED ARTIFACT."
  Discharged per clause: (i) LEG 1's statistic (per-net full-matrix
  |A|≥2 coincidence counts) is PRODUCIBLE by the declared probe (the
  seeded train_mlp re-run producing the rationalized W2 matrices — the
  λ176/λ180 F1-leg-1 rebuild machinery, byte-anchored, measured 173.5 s
  conversion-class over 24 nets; then exact-Fraction grid arithmetic,
  seconds-class at the measured grid sizes ≤ 6 values/net) at the
  declared ceiling (the 240-CPU-s LEG-1 sub-stop; the 195.08-CPU-s
  full-pipeline precedent measured by λ180's registered run — the
  estimate cited as 170 (§12.6) with 195 (P5(d)) noted); the grids'
  cell sets are NONEMPTY ON THE PINNED ARTIFACT (every net's realized
  W2 matrix has ≥ 1 entry by construction; the cohort is 24/24 in the
  frozen records). (ii) The CO-1 slice's cell set (238 subsets) is
  nonempty on the pinned artifact (λ195's registered CO-1). (iii) LEG
  2's census scope (the 58 combo pairs over 15 nets + the 9 zero-pair
  nets = the 24-net cohort) is NONEMPTY ON THE PINNED ARTIFACT
  (first-hand extraction above). **PASSES.**

## 4. LEG 1 — the full-matrix count, PINNED AT FREEZE (the λ195 §12.6
## descope's named attachment, now run)

**The grids (the λ186 §8 convention, frozen; the λ195 skeleton P2
definitions, carried VERBATIM)**: per net n of the 24-net cohort
(a0+a1, the λ173/λ176/λ180 conventions verbatim):
- **G_n(W2)** := the set of DISTINCT exact-Fraction values in n's
  FULL rationalized W2 matrix (W2[k][i] = net.layers[1][0][k][i], the
  λ180 §1(iii) indexing convention; all l2 units × all l1 units; read
  from the re-trained net at the same declared point as w3 — AFTER
  census.fix_output_bias, which touches only the rep's terms, never
  the net's weights).
- **G_n(w3)** := the distinct values of n's realized w3 row (the
  w3_out convention, net.layers[2][0][0][k]).
- The arithmetic-progression FACT (every value a multiple of 1/256,
  the rat() tie rule) is recorded as a property column, never the
  count's domain (the λ195 convention carried).

**The count legs (the λ195 implemented methods carried VERBATIM —
never re-invented; `_two_counts`/`_three_counts`, the byte-copy's own
functions):**
- **FM-2 (the |A|=2 joint-stratum class — the λ195-delivered CO-3's
  exact analogue at the full-matrix grids)**: per net n, the number of
  ordered (c0,c1,u,v) ∈ G_n(w3)² × G_n(W2)² with c0·u + c1·v = 0 and
  c0·u ≠ 0 (equivalently c0·c1·u·v ≠ 0 — the w3 grids have no zeros,
  CO-2 0/60 adjudicated; the product-dictionary method). Per-net count
  T2_n.
- **FM-2m (the measured-w3 |A|=2 reading — the original λ195-skeleton
  P2 CO-3 text's primary, co-reported)**: per net n, per l1 column i,
  per unordered l2 pair {k0,k1}: the number of (u,v) ∈ G_n(W2)² with
  w3_n[k0]·u + w3_n[k1]·v = 0 and u·v ≠ 0 (w3_n the MEASURED w3 row).
  Per-net count T2m_n (the per-column-pair detail recorded).
- **FM-3 (the |A|=3 class — CONDITIONAL, the λ195 P2 conditional
  carried verbatim: only if the |A|=2 cohort tally lands 0, i.e.
  Σ_n T2_n = 0 AND Σ_n T2m_n = 0; otherwise the hostability question is
  already answered at the smaller arity)**: per net n, the number of
  ordered (c0,c1,c2,u0,u1,u2) ∈ G_n(w3)³ × G_n(W2)³ with
  Σ c_k·u_k = 0, all c_k·u_k ≠ 0 (the `_three_counts` method verbatim
  at G_n(W2)). Per-net count T3_n. |A| ≤ 3 is the cohort-relevant
  bound (the cohort's own pair arities: 42 two-unit + 16 three-unit
  dmap pairs).
- **T := Σ_n (T2_n + T2m_n + [T3_n if run])** — **a per-net TALLY, the
  frozen bar's own statistic: the sum of the 24 per-net counts, NEVER a
  pooled-grid count.**

**THE POOLING BAN OPERATIONALIZED (binding, the falsifier class)**:
NO cohort-union grid is EVER CONSTRUCTED in this lane — no union
G_W2, no union G_w3, no union-grid count of any class appears in the
code, the record, or any layer of this report. The λ195
union-grid co-report (the 304 artifact's frame) is NOT re-run and NOT
restated as a number on this surface; the 304 comparator enters ONLY
as the A5-corrected R_n-scale comparator sentence (§3). Every count in
this lane is computed within a single net's own grids.

**The CO-1 slice (the L0 pin, binding)**: re-run CO-1 at the record's
own per-unit products (the λ195 method verbatim, read from
results-l180.json's combo_taxonomy per_pair + per-net
combo_sums.per_unit_products) → **must reproduce 0 of 238 exactly**
(DIVERGENCE = KILL); AND the same enumeration at THIS lane's re-run
in-process per-unit products (cross-verified against the record's —
equal by the l180-record control, independently re-enumerated) → also
0/238. Both routes recorded.

**The count's honest semantic (the λ195 P2 sentence carried)**: the FM
legs measure the ARITHMETIC layer ONLY — whether each net's realized
full-matrix value grids host the zero-sum coincidence — never a claim
that a full cancellation pair exists at grid level (the activity layer
is a separate sign condition). The CRITIC PIN (W14-F, carried): every
count a finite enumeration over declared finite sets with exact
Fractions; the word "codimension" appears ONLY inside the frozen bar
text; this lane's own statements say "coincidence count".

## 5. LEG 2 — the per-net cancellation-stratum census, SCOPE PINNED AT
## FREEZE (numerically)

**The cohort**: the 24 trained nets (a0+a1: 4 tasks {pwl3, xor4, bump,
fold} × archs {a0=[2,2,3,1], a1=[2,3,2,1]} × seeds {s0,s1,s2}; the
λ173/λ176/λ180 conventions verbatim; seeded deterministic
re-training — the F1 leg-1 rebuild control byte-anchors the nets to
results-run3.json's `trained` record, drift gate ≤ 1/16).

**The census frame (numerically)**: per net, the FULL equal-term pair
census of the λ176/λ180 pipeline (370 pairs cohort-wide at the
adjudicated record: 58 combo + 312 residual + 0 duplicate + 0
exceptions). **Stratum-eligible class: the 58 combo pairs** (exactly ONE
l1 switcher + nonempty dmap — the λ176 measured structure, re-asserted
in-run; the 312 residual pairs are form-wall extensions with no state
flip, structurally outside the stratum class — recorded per net,
report-only). **The stratum-eligible per-net frame, pinned from the
λ180 record FIRST-HAND (§0 item 3)**: the 58 combo pairs distribute as
{bump-a0-s1: 1, bump-a0-s2: 6, bump-a1-s0: 2, bump-a1-s1: 5, bump-a1-s2:
6, fold-a0-s2: 1, fold-a1-s0: 6, fold-a1-s2: 4, pwl3-a0-s2: 1,
pwl3-a1-s1: 6, xor4-a0-s0: 1, xor4-a0-s1: 5, xor4-a0-s2: 1, xor4-a1-s0:
7, xor4-a1-s1: 6}; the other 9 nets carry 0 combo pairs (their census
cells are structurally empty — recorded as 0, never silently dropped).

**The stratum definition (the frozen λ180 membership test §4.3,
VERBATIM — never re-invented; the byte-copy's own combo_taxonomy)**: a
cancellation stratum on net n = ONE equal-term combo pair with
n_dmap_active ≥ 1 (≥ 1 dmap unit bit-1 on BOTH sides) AND
Σ_{k∈dmap∩active} w3[k]·W2[k][i] = 0 (exact Fractions). The per-net
census count **S_n := #{such pairs on net n}**, with the isolation and
mixed counts recorded alongside per net (mixed counted, never
collapsed — the λ176 F3 precedence precedent).

**The comparison baseline**: λ180's ADJUDICATED **0/58** cohort
baseline (0 cancellation strata over the cohort's 58 combo pairs; the
per-net S_n = 0 on all 24 nets at the record). **The 2 adjudicated
witness pairs (λ195) are OUTSIDE the census scope** — they live on the
synthetic witness net, never the cohort; they are NEVER counted in any
S_n, NEVER pooled with the cohort counts, and the census read is
framed as "0 additional strata beyond the 2 adjudicated witness pairs"
per the frozen bar — cohort-genericity re-confirmed, NEVER "exhaustion"
(the A5 correction governs).

**Both-way (frozen)**: Σ_n S_n = 0 additional ⇒ cohort-genericity
re-confirmed against the 0/58 baseline; any S_n ≥ 1 ⇒ discovery.

**The honest scope note (declared at freeze, never silent)**: this
census is REPRODUCTION-GRADE by construction — the byte-copy discipline
+ the seeded deterministic training + the inherited per-net
unchanged-record controls (vs λ176 AND vs λ180, both KILL-class) pin the
pair census, the activity bits, and the w3·W2 products to the
adjudicated records; a measured S_n ≥ 1 would therefore first be a
KILL-class control divergence (a machinery or determinism defect,
recorded + investigated, never shopped as a discovery), and the
discovery branch is structurally guarded by the controls. The census
read is delivered AS MEASURED either way; both bar branches remain
registrable in principle (nondeterminism or a control-machinery defect
that leaves the stripped records clean would be the discovery-class
route — adjudicated, never self-executing).

**The witness control leg (declared, cheap, OUTSIDE the census
scope)**: the inherited λ195 witness machinery is re-run (its own
process class, ~0.4 CPU-s measured precedent) as a CONTROL — the 2
adjudicated witness pairs must re-classify CANCELLATION under the
pinned machinery (byte-reproducing results-l195.json's witness195
block, timing-free). Reported as the witness-net control datum ONLY —
a per-net count on the witness net, NEVER pooled with the cohort's
per-net counts, never inside any S_n.

## 6. F1/F2/F3 + THE CONTROLS (frozen HERE, before any run)

- **F1 (byte-copy executor)**: `l204_cancellation_census.py` =
  byte-copy of `l195_combo_epilogue.py` (sha256
  7a20e1cbce28959ccd5fde094e2643610d19f60fb218858b84198ccba3fd1e1c…,
  the byte-copy source sha-asserted at load) + ONLY this lane's marked
  λ204 additions: (1) λ204 provenance docstring + path redirects into
  audits/lambda204-cancellation-census/ (the λ195/λ186/λ180/λ176
  sources READ-ONLY — the λ194 precedent; the inherited λ195 output
  constants redirected to NEVER-USED paths in THIS directory); (2) the
  λ204 machinery block: the W2_fm per-net record addition (inside
  frame(), beside w3_out, at the declared post-fix_output_bias point)
  + its strip-list entries (BOTH strip functions — the λ176 and the
  λ180 controls must stay byte-clean); modes `run204` + `wrapper204`;
  the FM battery (§4), the CO-1 slice (both routes), the census table
  (§5), the witness control leg, the bars block; (3) main() dispatch —
  the inherited cohort `run` mode invoked ONLY through this lane's
  registered stage (the λ186/λ195 precedent inverted: this lane DOES
  run the cohort re-run — that IS the named attachment — under the
  inherited controls, KILL-enforced).
- **The inherited controls run unchanged inside the byte-copy** (all
  KILL-class): the F1 substrate-rebuild control both legs (leg 1: the
  rebuilt frozen columns byte-match results-run3.json's `trained`
  record + the drift gate ≤ 1/16; leg 2: the re-derived pair census
  byte-matches results-l173.json's 370 records); the per-net
  unchanged-pipeline control vs results-l176.json; the per-net
  λ180-record control vs results-l180.json; the top-level unchanged
  control vs results-l176.json; the wall-inventory asserts; the census
  cross-checks; the never-import asserts; the precheck() F1/F2 leg
  (39 const-neg sides = 7×3+9×2, the 9-dead + 7-piece-local join).
- **The λ195-record control (this lane's own addition)**:
  results-l195.json sha-asserted (f06d0684…) at the count legs' load —
  the CO-1 record-route reads the pinned record; DIVERGENCE = KILL.
- **F2 (floats)**: exact Fractions everywhere in the decision paths
  and recorded sums (the λ176/λ180/λ186/λ195 convention; floats ONLY
  in the quarantined conversion step + timing records — the λ173
  conversion quarantine carried VERBATIM).
- **F3 (freeze discipline)**: this skeleton (the census scope, the
  count definitions, the stratum definition, the T tally definition,
  the composed limits) frozen at THIS commit BEFORE any
  implementation; never shopped; mixed-activity pairs counted, never
  collapsed.

## 7. COST — THE COMPOSED-LIMITS ARITHMETIC (stated at freeze, as the
## firing prompt binds; ≤ 5 CPU-min all-in, nice 19)

- **The composition**: LEG-1 sub-stop 240 CPU-s + LEG-2 ≥ 60 CPU-s
  guard = **300 CPU-s = 5 CPU-min = the all-in ceiling** (the A5
  composed limits — the original 300-s leg-stop consumed the whole
  ceiling; the amendment splits it).
- **The estimate split**: the adjudicated ≈170 CPU-s (§12.6 — the
  seeded train_mlp re-run, the conversion-class leg; the λ176-measured
  conversion precedent 173.5 s over 24 nets) leaves **300 − 170 = 130
  CPU-s headroom ≥ the 60-s LEG-2 guard ✓**; the fuller figure 195
  CPU-s (P5(d) — the FULL pipeline re-run incl. the walk/census/
  attribution overhead ≈ 14.4 s cohort + the additions, λ180's
  registered run measured 195.08 CPU-s) leaves **300 − 195 = 105 CPU-s
  headroom** and sits **45 CPU-s under the 240-s LEG-1 sub-stop** —
  the single registered process serves BOTH legs (the grids from the
  re-trained nets; the census from the in-run taxonomy), the count/
  census arithmetic is seconds-class (grids ≤ 6 values/net; the FM-2
  dictionary ≤ 324 products/net; FM-2m ≤ 9 column-pairs × 36 tuples;
  FM-3 ≤ 216³-free product-dictionary method at the measured sizes),
  the CO-1 slice ≈ 1 CPU-s (238 subset sums), the witness control
  ≈ 0.5 CPU-s, the precheck ≈ 1 CPU-s.
- **The sub-stop read (the strictest attribution, declared)**: the
  LEG-1 sub-stop 240 CPU-s reads against the REGISTERED RUN's total
  process CPU (the single process that serves both legs — the
  conservative attribution; if the registered run's CPU ≤ 240, no
  sub-stop hit is possible under ANY attribution). The LEG-2 guard is
  a composition reservation (the arithmetic above), NOT a spending
  requirement — the census legs inside the registered run are
  O(ms)-class and the guard is discharged by the composition itself.
- **The wrapper (declared reading, recorded never silent)**: the
  wrapper re-run (the FULL registered stage into an isolated output
  path, a fresh nice-19 subprocess — projected ≈ the registered run's
  ≈ 195 CPU-s) is POST-REGISTRATION VERIFICATION COMPUTE, ISOLATED in
  the cost ledger per the firing prompt's "cost ledger isolated on
  re-runs" and the λ180 §6 declared idiom ("the wrapper's own cost
  recorded (post-registration verification compute, outside the
  registered ceiling, recorded never silent)"). **The declared
  reasoning, stated at freeze**: the firing prompt's own headroom
  arithmetic (≈170 leaves headroom within the 300-s all-in) is
  INCOHERENT under any wrapper-inclusive reading (170 + a ≥170-s
  wrapper re-run exceeds 300 before any census is counted), so the
  isolated reading governs; the registered-side all-in (precheck +
  smoke + the registered run + the count/census legs) is the figure
  reported against the ≤ 5 CPU-min ceiling, the wrapper's own cost
  reported separately in l204-wrapper.json + l204-cost.json, never
  silent. Any over-run of ANY declared limit is reported honestly as a
  cost defect (the λ196 precedent), never shopped.
- **Bring-up discipline (the λ180 defect-run lesson)**: smoke the
  additions on 1 net + the record-side legs (precheck, CO-1 slice, FM
  battery on the λ180 record's own w3/recovered-coupling frame) BEFORE
  the registered cohort run, so a bring-up defect cannot charge a
  second ~195-s run; any aborted attempt charged honestly in the cost
  ledger, never deleted.

## 8. THE FALSIFIERS + TRAP (frozen; the rider set BINDS every
## restatement)

- **Falsifiers**: CO-1 slice ≠ 0/238 (either route); any sub-stop hit
  (the registered run's CPU > 240 s — SCOPE LABEL MANDATORY, the scope
  never silently withdrawn); the registered-side all-in > 300 CPU-s;
  **ANY POOLED COUNT ANYWHERE IN THE REPORT (rider violation — the
  lane FAILS ON DISCIPLINE even if the numbers land)**.
- **Trap: MED** — the census scope + the count definitions must be
  pinned exactly as §4/§5 (any drift = a new dated note, never a
  retro-edit); the T tally must never be computed on a pooled grid;
  the witness control datum must never pool with the cohort.
- **RIDERS (BINDING on every restatement)**:
  1. **THE POOLING BAN (λ195's cohort-union-304 cautionary rider)
     restated VERBATIM on this surface — per-net counts only**:
     "pooling across nets manufactures arithmetic structure; a
     cautionary datum binding every future cross-net coincidence
     count" (the λ195 adjudication's emphasis) — NO union grid, no
     pooled count, anywhere.
  2. **The SITE-CLASS rider (N4)**: the W13-C kink-site L2 datum and
     the combo-site L1 datum are DISTINCT site classes — stated on
     every restatement; this lane's census counts combo-site
     (l1-switcher) pairs only.
  3. **The 2 witness pairs live on the SYNTHETIC WITNESS NET, never
     the cohort** — never counted in S_n, never pooled; the census is
     framed against λ180's 0/58 cohort baseline, NEVER "exhaustion".
  4. **Identity-grade ≠ cost-grade** (λ190): every count here is an
     arithmetic/grid datum or a pair-classification datum — no
     structural-identity claim anywhere.
  5. **f226537** (never-structural-identity): byte-identity claims
     are against pinned files only; byte-distinct-under-a-convention
     remains the strongest claim anywhere.
  6. **The λ187 no-general-statement scope rider**: every claim in
     this lane is cohort-scoped (the 24-net a0+a1 cohort, the
     λ173/λ176/λ180 conventions verbatim) and frame-scoped; NEVER an
     F-1 scope claim, never a general statement beyond the measured
     frame; the λ167 credit rule + F-1's MF bindings carried on every
     gluing-line restatement.

## 9. THE MACHINE WRAPPER VERDICT (required; the l178 idiom, the
## λ180 adaptation — this lane's records carry timing fields)

Snapshot results-l204.json + the precheck record (copy + shas) →
re-run the FULL registered stage into an isolated output path (a fresh
nice-19 subprocess, L204_OUTDIR; niceness inherited + re-asserted by
the pinned λ173 module — the λ195 wrapper bring-up lesson: NO nice
prefix on the child) → leaf-diff census: **ALL diffs timing-class
ONLY (times/drift records; the λ180 precedent: 172 diffs all
timing-class), 0 non-timing — any non-timing diff = FAIL** → the
registered records re-hashed BYTE-UNCHANGED (the sha equality IS the
restore verification) → l204-wrapper.json with the diff census + the
wrapper's own cost (post-registration verification compute, isolated,
recorded never silent) → the verdict DECLARED never silent. A
prose-only wrapper verdict is a defect. The cost ledger is ISOLATED on
re-runs: the wrapper child writes its cost entries into the isolated
OUTDIR's ledger, never the registered ledger.

## 10. DATED SCAN LAYER (2026-11-22, 08:0x CET — discharged AT THE
## SKELETON, this session; scan-grade only, never exhaustive, never
## verdict-bearing)

- **Control probe FIRST: LIVE** (the websearch route answered; no
  failure to record).
- **2608.06766 ("Hidden Gauge Controls Feature Specialization in ReLU
  Networks") — RE-ENGAGED FIRST-HAND this session** (abstract + v2
  listing page; the λ180 full-text HTML read carried): its object is
  gauge-scale-driven feature specialization in training dynamics; the
  flagged phrase "every other neuron's contribution vanishes" is the
  COEFFICIENT DECAY of redundant neurons during gradient-flow
  training. **Declared delta: DISJOINT OBJECT, vocabulary-only
  overlap** — their object is training-dynamics gauge scaling; this
  lane's object is the full-matrix |A|≥2 zero-sum coincidence count on
  a frozen trained cohort's realized rationalized grids at exact
  Fractions + a per-net cancellation-stratum census against an
  adjudicated baseline. No subsuming anticipation. (This lane touches
  cancellation vocabulary — the mandatory read discharged.)
- **2411.19920 ("Geometry of the fibers of the multiplication map of
  deep linear neural networks", Pepin Lehalleur–Rimányi) — read
  FIRST-HAND at abstract + key-section depth** (the register's §0
  genre-kin assignment for W15-E): the codim-k locus idiom's genre
  home — the algebraic geometry of zero-product fibers Σ = {tuples
  multiplying to zero}, codimension via a quadratic integer program,
  quiver-representation methods. **Declared delta: OBJECT-DISJOINT
  genre kin** — their object is continuous algebraic geometry of
  matrix-tuple products over algebraically closed fields (orbital
  degeneracy loci); this lane's object is a FINITE-COINCIDENCE count
  on discrete rationalized value grids at exact Fractions (the CRITIC
  PIN discipline: never a transplanted codimension claim). If LEG 1
  lands T ≥ 1, the discovery feeds the codim-k idiom as genre
  context, never as an imported theorem.
- **Targeted queries (coincidence-count / degeneracy-strata axis)**:
  the computational-complexity coincidence-problem line (#P-class,
  object-disjoint); the random-subset-sum / Strong-Lottery-Ticket line
  (probabilistic weight-cancellation existence, object-disjoint from
  an exact enumeration on measured grids); the tropical moduli
  stratification line (functional-equivalence strata,
  object-disjoint); 2609.32695 (Kac–Rice; the standing λ155-rider
  source) re-surfaced with its "Gaussian genericity excludes
  nontrivial cancellation" — the continuous-genericity cousin of this
  lane's sparsity null, object-disjoint (random initialization vs a
  frozen trained cohort at exact Fractions). **NO subsuming
  anticipation found.**
- **§29 claim-phrased re-audit (owed; discharged)**: the claim this
  lane registers — "the 24-net trained cohort's FULL rationalized W2
  value grids host (or do not host) |A|≥2 exact zero-sum
  coincidences, counted per net by finite exact-Fraction enumeration
  with the CO-1 record-slice reproducing 0/238, and the per-net
  cancellation-stratum census re-measures (or breaks) the adjudicated
  0/58 cohort baseline" — has no known anticipation at scan grade;
  the nearest published neighbors are the parameterization-degeneracy
  line (parameter-side), the 2411.19920 codim-k genre (continuous
  fiber geometry), and the Kac–Rice genericity line
  (initialization-side), all different-object.

## 11. THE LEDGER + STATE HANDLING (frozen; the race guard)

The tail was read FIRST-HAND at this lane's opening: **NEXT FREE:
λ203/unit 219, HELD by the IN-FLIGHT W15-A FULL RUN lane** (its
machinery + smoke + a dated defect-fix layer on the wall; its files
NEVER opened by this lane — status via the tail + git log ONLY). This
lane's pre-assigned label: **λ204/unit 220** (RENUMBERING AMENDMENT 2
governs). **The tail is re-read immediately before EVERY commit of this
lane.** The close branches, frozen from the firing prompt:

- **(a)** if NEXT FREE reads **λ204/220** at this lane's close (the
  W15-A full run closed first and advanced the marker): this lane's
  ONE dated amendment consumes **λ204/220** normally (single
  consumption, the λ172 idiom) and advances NEXT FREE to
  **λ205/unit 221** (205+16=221 ✓ — W15-F REALIZATION-EXTENDED's
  RENUMBERED-2 label).
- **(b)** if the tail STILL reads **λ203/219** (the full run in
  flight): this lane's ONE dated amendment consumes **λ204/220** WITH
  a dated interleaving note stating λ203/219 is concurrently held by
  the in-flight W15-A full run per pre-assignment (queue order
  preserved; never overwrite; never consume λ203/219 itself; the
  marker advances to λ205/221 with the λ203/219 holder noted as
  in-flight, its own close to reconcile per the skip precedent).
- **(c)** any other reading: the discrepancy recorded as a dated note
  and the pre-assigned label λ204/220 used; appends only, never a
  retro-edit; any discrepancy is a NEW dated amendment, never a
  retro-edit of any earlier one.

STATE.md: a dated tail entry at close; commit messages carry the
result claims; everything pushed; targeted git adds ONLY (never
`git add -A`); the untracked verify-output.txt NEVER staged; the
in-flight λ203 lane's untracked files NEVER staged, NEVER opened; on
.git/index.lock wait + retry.

## 12. HYGIENE (binding)

exp-045 (H009, the live heavy run — process-table check read-only at
open: PID 55101 ALIVE; never touched, never relaunched, never screened
against as if free); **audits/lambda203-pieces-quotient-full/ (the
in-flight W15-A FULL RUN lane) NEVER OPENED by this lane at any
point** — its status read at the ledger tail + git log + git status
ONLY; closed lanes (lambda180/λ186/λ195/λ176/λ173 et al.) read-only
for substrate joins only, never written, never staged;
probe_pair87.py / l78-fg-p1-verify.py / l78-fg-p1-verify2.py NEVER
imported (asserted at run end — the inherited never-import assert);
the untracked verify-output.txt NEVER staged; wrapper-rerun outputs
left untracked (the λ192/λ193/λ199/λ202 precedent).

## 13. THE PLAN

- **L0 (this commit)**: the skeleton (this file), committed + PUSHED
  before any implementation.
- **L1**: the executor (byte-copy + marked λ204 additions) → smoke
  (the record-side legs on the frozen λ180/λ195 records + 1-net
  pipeline smoke; bring-up fixes recorded never silent).
- **L2**: THE REGISTERED RUN (one process, nice 19): precheck (F1/F2,
  KILL on divergence) → the λ195-record sha assert + the CO-1 slice
  (both routes; 0/238 KILL-pin) → the full cohort re-run (the
  inherited machinery, all unchanged-controls KILL-enforced; the W2_fm
  grids recorded per net) → the FM battery per net (FM-2, FM-2m,
  FM-3 conditional) → the per-net census table (S_n + isolation/mixed
  per net) → the witness control leg → the bars block →
  results-l204.json (atomic).
- **L3**: the bars read VERBATIM both ways + the T-null read both ways
  + the census read vs the 0/58 baseline both ways + the dated results
  layer (this report) + the honest cost vs the composed limits.
- **L4**: the machine wrapper (§9) → l204-wrapper.json; l204-cost.json.
- **L5**: the STATE tail + the ONE ledger amendment (§11's branches —
  the tail re-read immediately before it).

*Register status: this skeleton is the write-first freeze. The scan
layer (§10) landed WITH this skeleton (dated above); the results
layers land as DATED layers after this commit. ALL PROVISIONAL §28 —
the orchestrator adjudicates from the machine records.*

## 14. DATED RESULTS LAYER (2026-11-22, 08:17:09 CET — `date` read
## verbatim at compose; the registered run fired 08:10:01 CET, the
## wrapper 08:13:36 CET; stamps from the run log + the cost ledger)

**The registered stage ran to completion in ONE process** (nice 19,
inherited via the pinned λ173 module's import; `run204`):
F1REPRO PASS (precheck F1 byte-consistent 39 const-neg sides =
7×3+9×2; F2 join reproduced 9-dead + 7-piece-local; the λ180
record byte-verified sha 891f4bb9…; 58/58+0/0 taxonomy + extremes
+ 132/132 bits [0,0] re-derived) → CO-1 route 1 → the FULL 24-net
cohort re-run (all inherited unchanged-controls CLEAN: per-net vs
λ176, per-net vs λ180, the top-level control CLEAN; 24/24 OK;
W2_fm recorded per net, shape 3×2 a0 / 2×3 a1) → CO-1 route 2 →
the FM battery → the census → the witness control → the bars →
results-l204.json (atomic). The close chain: skeleton e8adad9 →
executor + smoke (SMOKE204 ALL GREEN, 1.981 CPU-s honest bring-up
charge: CO-1 route 1 0/238; witness control byte-reproduced; the
FM-2 method byte-matched the λ195 record's co3 per-net blocks on
all 15 nets; toy FM-2 = 2 / FM-3 = 6 hand-verified; the census
freeze pin validated first-hand 58/15/9; the 1-net pipeline CLEAN
with W2_fm recorded — the strip-list entries proven through the
REAL controls) → the registered run (197.94 CPU-s) → the wrapper
(PASS) → this layer.

### 14.1 LEG 1 — the full-matrix count, read BOTH ways (the
### frozen §2 bar VERBATIM below)

> **"the full-matrix count, per-net breakdown, LEG-1 sub-stop
> 240 CPU-s. Binding clauses: run completes within ceiling; the
> CO-1 slice reproduces 0/238 exactly (L0 pin — the adjudicated
> value). The count itself resolves the null both ways (T = 0 the
> sparsity null confirmed; T ≥ 1 a discovery feeding λ195's
> codim-k idiom); the FALSIFIABLE content is completion +
> reproduction."**

- **Completion: DELIVERED.** The registered run's process CPU
  **197.94 s** — UNDER the LEG-1 sub-stop 240 CPU-s (42.06 s
  headroom, the strictest attribution per §7: the single process
  serving both legs) and UNDER the 300-CPU-s all-in ceiling. NO
  sub-stop hit, NO scope label required.
- **The CO-1 L0 pin: REPRODUCED 0/238 on BOTH routes.** Route 1
  (the record's own per-unit products, results-l180.json
  sha-asserted at load): 0/238, the λ195 record's co1 block
  byte-reproduced field-by-field (n_subsets 238 = 42×3 + 16×7;
  n_zero_sum 0; zero_detail []; per_pair_min_abs 58 entries;
  cohort min |Σ| = 69/32768). Route 2 (THIS lane's re-run
  in-process products, per-pair cross-verified 58/58 against the
  record): 0/238, matches route 1 byte-exact.
- **THE COUNT READS THE DISCOVERY BRANCH: T = 15.** The frozen
  bar's both-way clause resolves "T ≥ 1 a discovery" — the first
  measured full-matrix |A|≥2 zero-sum coincidences on the
  trained cohort, recorded never shopped, delivered to the
  adjudication:
  - **FM-2 (joint-stratum): Σ_n T2_n = 0** (all 24 nets; the
    full-matrix grids host NO |A|=2 ordered coincidence — the
    λ195 recovered-grid per-net 0 finding EXTENDS to the full
    rationalized W2 grids at |A|=2).
  - **FM-2m (measured-w3): Σ_n T2m_n = 0** (all 24 nets; every
    per-column-pair cell recorded, 6 cells/net a0 + 3 cells/net
    a1, ALL zero — the per-column-pair detail in
    results-l204.json).
  - **FM-3 (CONDITIONAL — ran, the |A|=2 tally being 0):
    Σ_n T3_n = 15**, concentrated on TWO nets: **fold-a0-s0
    T3 = 9** and **xor4-a0-s1 T3 = 6**; the other 22 nets 0.
  - **T = 0 + 0 + 15 = 15** (the per-net TALLY, NEVER a
    pooled-grid count; NO union grid constructed anywhere in
    this lane — machine-verified: the λ204 machinery block
    contains no union-grid construction; the inherited
    l195_count, whose co3/co4 legs co-report union grids, was
    NEVER invoked).
- **The 15 hits, audited three ways (never silent):**
  (1) *The semantics audit* — the frozen bar prose "all c_k·u_k
  ≠ 0" vs the frozen method's exact semantics (third-slot
  product ≠ 0) can diverge ONLY if 0 ∈ G_n(W2); the measured
  property column answers **zero_in_grid_W2 = FALSE on all 24
  nets** — the two readings COINCIDE cohort-wide, every hit is
  genuinely all-nonzero. (2) *The brute-force re-derivation* —
  an INDEPENDENT full enumeration of all ordered
  (c0,c1,c2,u0,u1,u2) tuples per net (≤ 5832/net, exact
  Fractions, all-products-nonzero + Σ = 0) matches the frozen
  product-dictionary method **per net on all 24 nets** (Σ 15).
  (3) *The structure* — fold-a0-s0's 9 are the (−2a, a, a)
  pattern: products (−1599/16384, 1599/32768, 1599/32768) etc.
  summing to 0 exactly, a = c·(123/256) for each of the 3 w3
  values × 3 orderings; xor4-a0-s1's 6 are the products
  (−3075/32768, 1107/65536, 5043/65536) —
  −6150 + 1107 + 5043 = 0 over 65536 — in 2 value-assignments ×
  3 orderings. The W2 grids carry exact rational ratio structure
  (−123/128 = −2·(123/256) on fold-a0-s0) that the |A|=2
  product-dictionary finds nothing for but the |A|=3 sum does.
- **The honest semantic (carried, binding):** these are
  ARITHMETIC-layer grid coincidences ONLY — whether each net's
  realized full-matrix value grids host the zero-sum coincidence
  — NEVER a claim that a full cancellation pair exists at grid
  level (the activity layer is a separate sign condition; LEG 2
  is the activity-layer read and it lands 0). The discovery
  feeds λ195's codim-k idiom as GENRE CONTEXT ONLY, never an
  imported theorem; this lane's own statements say "coincidence
  count". Identity-grade ≠ cost-grade: every number here is an
  arithmetic/grid datum, no structural-identity claim anywhere.
- **Property columns (recorded, never the count's domain):** the
  rat() arithmetic-progression property (all values multiples of
  1/256) holds on all 24 nets for BOTH grids; grid sizes (w3,
  W2) ∈ {(2,5), (2,6), (3,6)} — within the frozen structural
  caps (§3).

### 14.2 LEG 2 — the per-net census, read BOTH ways (the frozen
### §2 bar VERBATIM below)

> **"per-net cancellation-stratum census over the same cohort,
> ≥ 60 CPU-s guard. Both-way: 0 additional strata beyond the 2
> adjudicated witness pairs ⇒ cohort-genericity re-confirmed
> (framed against λ180's adjudicated 0/58 cohort baseline —
> NEVER 'exhaustion': the 2 witness pairs live on the synthetic
> witness net, not the cohort) OR ≥ 1 new stratum ⇒ discovery.
> The census scope (what constitutes a stratum) PINNED AT
> FREEZE. Per-net counts ONLY."**

- **The census frame reproduced exactly**: 370 pairs cohort-wide
  (58 combo + 312 residual + 0 duplicate + 0 exceptions; 24/24
  nets OK); the per-net combo-pair distribution byte-matches the
  freeze pin (§5) — the 15 named nets carry their pinned counts
  (Σ 58), the other 9 nets carry 0, recorded never silently
  dropped.
- **THE BOTH-WAY CLAUSE RESOLVES THE FIRST WAY: Σ_n S_n = 0 —
  0 additional strata beyond the 2 adjudicated witness pairs ⇒
  cohort-genericity re-confirmed** against λ180's adjudicated
  0/58 cohort baseline. mechanism_counts = {isolation 58,
  cancellation 0, mixed 0} (baseline_0_58_reproduced = True);
  every stratum-eligible combo pair classified isolation
  (n_dmap_active = 0); S_n = 0 on all 24 nets. NEVER "exhaustion"
  — the 2 adjudicated witness pairs live on the SYNTHETIC
  WITNESS NET, never the cohort.
- **The LEG-2 ≥ 60 CPU-s guard: discharged by the composition**
  (the §7 declared reading — a composition reservation, NOT a
  spending requirement): the registered run's single process
  serves both legs inside the 240-CPU-s sub-stop; the census
  legs measured O(ms)-class (census 0.000 CPU-s, FM battery
  0.016, CO-1 route 2 0.004; the witness leg 1.404).
- **The witness control leg (OUTSIDE the census scope,
  DELIVERED)**: the inherited λ195 witness machinery re-run —
  the 2 adjudicated witness pairs (cells [9,13] and [19,20],
  switcher l1:0, dmap {l2:0, l2:1} both active both sides,
  per-unit products +1/−1, Σ_active = 0) re-classified
  CANCELLATION and the λ195 record's witness195 block
  BYTE-REPRODUCED (timing-free). Reported as the witness-net
  control datum ONLY — never inside any S_n, never pooled.
- **The reproduction-grade scope note stands** (§5): the
  byte-anchored controls pin the pair census, activity bits and
  products to the adjudicated records; the census read is
  delivered AS MEASURED (0), both bar branches registrable in
  principle.

### 14.3 The machine wrapper verdict (§9, required)

**WRAPPER204 VERDICT: PASS** (l204-wrapper.json — the machine
record IS the verdict, declared never silent): snapshot shas → a
FRESH nice-19 subprocess re-ran the FULL registered stage into an
isolated L204_OUTDIR (TMPDIR/l204-wrapper-rerun; NO nice prefix
on the child — the λ195 bring-up lesson held; niceness inherited
+ re-asserted by the pinned λ173 module) → leaf-diff census:
**results-l204.json 0 diffs; l204-f1f2-precheck.json 0 diffs;
results-l204-cohort.json 178 diffs ALL timing-class
(times/drift_f/drift_frozen; 0 non-timing — the λ180 precedent:
172 all timing-class)** → the three registered records re-hashed
BYTE-UNCHANGED (the sha equality IS the restore verification) →
verdict PASS. **The cost ledger ISOLATED on the re-run held**: the
wrapper child's cost entries (193.18 CPU-s cumulative) landed in
the rerun dir's own l204-cost.json, NEVER the registered ledger;
the wrapper's own compute 193.296 CPU-s + 193.435 s wall reported
separately (post-registration verification compute, outside the
registered ceiling, recorded never silent). Wrapper-rerun outputs
left untracked (the λ192/λ193/λ199/λ202 precedent).

### 14.4 COST — honest, against the composed limits (§7)

- **The registered run**: 197.94 CPU-s process CPU (the LEG-1
  sub-stop 240 CPU-s read against the registered run's total
  under the strictest attribution — UNDER, 42.06 s headroom;
  66.0% of the 300-CPU-s all-in). Cost ledger legs: precheck +
  CO-1 route 1 0.352 cumulative, cohort re-run 196.16, CO-1
  route 2 + FM + census + witness + bars ≈ 1.42.
- **The registered-side all-in**: smoke 1.981 + run 197.599 =
  **199.58 CPU-s ≈ 3.33 CPU-min = 66.5% of the ≤ 5 CPU-min
  ceiling** — NO breach, NO descope, NO aborted attempt (the
  smoke discharged the bring-up discipline cleanly; no second
  ~195-s charge was ever needed).
- **The wrapper: ISOLATED** (193.296 CPU-s, post-registration
  verification compute; the declared wrapper-isolated reading of
  §7 — the firing prompt's own headroom arithmetic is
  wrapper-incoherent, the isolation governs) — recorded in
  l204-wrapper.json + the rerun dir's own ledger, never the
  registered ledger.

### 14.5 Surprises + defects, recorded never silent

1. **THE HEADLINE SURPRISE: LEG 1 lands the DISCOVERY branch —
   T = 15, not the sparsity null.** The wave-15 attachment
   (descoped at λ195 as record-underivable, run HERE at last)
   measures the first full-matrix |A|≥2 zero-sum coincidences on
   the trained cohort — all of them |A|=3, concentrated on 2 of
   24 nets, with |A|=2 dead cohort-wide at BOTH the
   joint-stratum (FM-2) and measured-w3 (FM-2m) readings. The
   census's activity-layer 0 and the FM battery's
   arithmetic-layer 15 are INDEPENDENT readings, both delivered
   as measured, never merged, never shopped.
2. The interleaving race resolved MID-LANE exactly as the
   skeleton's branch (a) covers: at this lane's opening the
   marker read λ203/219 held by the in-flight W15-A full run;
   its close (08:15:47 CET, mid-lane) consumed λ203/219 and
   advanced the marker to λ204/220 — THIS lane's own
   pre-assigned label, consumed normally at this close. The
   interleaving branch (b) never fired; the in-flight lane's
   files were NEVER opened by this lane at any point.
3. NO bring-up defects on the registered path (SMOKE204 caught
   everything it was designed to catch; zero aborted attempts).
   One cosmetic comment-level fix at compose time (a stray quote
   in a λ204 comment), never near any arithmetic.

**ALL PROVISIONAL §28** — the T = 15 discovery read, the CO-1
0/238 both routes, the census 0/58 re-confirmation, the wrapper
verdict, the cost figures and every number await the
orchestrator's first-hand two-hands adjudication against
results-l204.json, results-l204-cohort.json,
l204-f1f2-precheck.json, l204-wrapper.json, l204-cost.json and
this dated layer. Census implications fire only on adjudication.

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~08:19 CET — λ204 CLOSED)

**ADJUDICATED ACCEPT — BOTH LEGS DELIVERED, AND THE T-NULL READS THE DISCOVERY BRANCH: T = 15 — the FIRST measured full-matrix |A|≥2 zero-sum coincidences on the trained cohort** (fold-a0-s0: 9 hits; xor4-a0-s1: 6 hits), audited three ways and verified first-hand at results-l204.json. LEG-2 re-confirms cohort-genericity (Σ S_n = 0; isolation 58 / cancellation 0 / mixed 0) against λ180's adjudicated 0/58 baseline, framed never as exhaustion.

### First-hand verification (independent of the lane)

- **LEG-1 completion verified**: the registered run 197.94 CPU-s < the 240-s LEG-1 sub-stop (42.06-s headroom, strictest attribution); the CO-1 L0 pin **0/238 on BOTH routes** (co1_route_record = "0/238" byte-reproducing the λ195 record's co1 block incl. cohort min |Σ| = 69/32768; co1_route_rerun = "0/238" via the in-process re-enumeration, cross-verified 58/58).
- **The T = 15 discovery verified**: FM-2 Σ0 and FM-2m Σ0 cohort-wide (the λ195 per-net-0 extends to the full rationalized W2 grids at |A| = 2); **FM-3 conditional lands 15 hits — fold-a0-s0 = 9, xor4-a0-s1 = 6** — exact rational structures (fold-a0-s0's (−2a, a, a) at a = c·123/256; xor4-a0-s1's −3075/32768 + 1107/65536 + 5043/65536 = 0); `zero_in_grid_W2` FALSE on all 24 nets (no degenerate hits — the frozen prose and the frozen method's semantics coincide); the **independent brute-force enumeration matches the dictionary method 24/24**. **ARITHMETIC-LAYER coincidences ONLY — never an activity-layer cancellation claim** (the adjudication enforces this scoping on every restatement).
- **LEG-2 verified at the per-net table**: all 24 nets carry per-net S_n = 0 (the full table read at the record — bump/fold/pwl3/xor4 families, per-net n_cancellation = 0 everywhere); mechanism counts isolation 58 / cancellation 0 / mixed 0; sum_S_n = 0; mixed_counted_never_collapsed = True; the 370-pair frame reproduced; **the POOLING BAN held falsifier-class** — the per-net table IS the report format (no union grid ever constructed; the inherited l195_count never invoked, machine-verified); the 9 zero-pair nets recorded, never dropped. Framed against λ180's 0/58 baseline — **NEVER exhaustion** (the 2 witness pairs live on the synthetic witness net: witness_control n_cancellation_pairs = 2, outside the scope, never pooled).
- **The site-class rider (N4) verified bound**: the census counts combo-site (l1-switcher) pairs only — the W13-C kink-site L2 datum a DISTINCT site class, binding on every restatement.
- **Cost + wrapper verified**: registered 197.94 CPU-s; all-in ≈ 3.33 CPU-min = 66.5% of the ≤ 5 CPU-min ceiling; the LEG-2 ≥ 60-s guard discharged by composition; no sub-stop hit, no scope label; the wrapper's 193.296 CPU-s isolated in the rerun dir's own ledger per the freeze-time declared reading. Wrapper PASS — results 0 diffs, f1f2 0 diffs, cohort 178 diffs ALL timing-class (0 non-timing), all three registered records re-hashed byte-unchanged.
- **Race guard verified**: the λ203 full run's close (08:15:47) advanced the marker mid-lane — branch (a), λ204/220 consumed singly (ac534c4), the marker now NEXT FREE λ205/221 (W15-F's renumbered label). Close chain single-threaded: e8adad9 → a376133 → 4cb3a74 → ac534c4.

### The adjudicated governing statement

The λ176/λ195 cancellation program is now fully closed at both layers: the ARITHMETIC layer carries a real, previously unmeasured coincidence structure (15 exact-rational zero-sum triples on two trained nets — the first full-matrix |A|≥2 hits, feeding λ195's codim-k idiom as named), while the ACTIVITY-layer cancellation strata remain cohort-generic-zero (Σ S_n = 0; λ180's isolation-by-inactivity consummated a second time at the full-matrix frame). The two layers are DISTINCT claims — arithmetic coincidence ≠ activity cancellation — and every restatement carries both with the distinction explicit.

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator. Ledger: λ204/220 consumed (ac534c4), NEXT FREE λ205/221. **Both minutes slots now free (the λ203 full run closed mid-lane; its adjudication follows from the machine records). W15-F (λ205/221) + W15-G (λ206/222) fire next.** Lane CLOSED.
