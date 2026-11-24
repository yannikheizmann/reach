# λ192 (unit 208) — W14-C GHOST-ATLAS lane: the EXTENT-SCOPED WALL ATLAS on
# the 79-line cohort, priced on the declared axes + the SUBDIVISION-OVERHEAD
# op-attribution census (the C-2 GHOST-CIRCUIT held surface's CONSUMMATION)

- **Status**: PREREGISTRATION SKELETON — committed FIRST per the write-first
  mandate, BEFORE any implementation, scan pass, or run, and PUSHED before
  any measurement. The bars below are the wave-14 register's, transcribed
  VERBATIM (audits/lambda189-wave14-register/report.md §2 "W14-C —
  GHOST-ATLAS" — read FIRST-HAND IN FULL this session); frozen at THIS
  commit, never shopped, never re-worded. The operationalization (§3), the
  DENOMINATOR RESOLUTION (§2.1), the bar-reading protocol (§2.2), the
  extent-annotation encoding (§4 pin 4) and the census op-attribution rule
  (§4 pin 6) are THIS lane's L0 duty, frozen HERE before any pricing.
- **Composed (clock-read, the timestamp-erratum binding rule)**: `date` at
  compose time returned "Sun Nov 22 05:56:59 CET 2026" — copied verbatim.
- **Fired**: 2026-11-22 by the orchestrator per the wave-14 register §2
  W14-C + §3 "FIRE AS SLOTS FREE: W14-C (λ192/208)". This lane consumes
  **λ192/unit 208** (unit = λ+16: 192+16=208 ✓). The NEXT FREE marker was
  read FIRST-HAND this session: the tail reads **NEXT FREE: λ192/unit 208 —
  this lane's own held label** (set by the W14-A lane's single-consumption
  amendment cb8a9ee of 05:54:27 CET, which advanced the marker past the
  in-place-consumed λ191/207 (W14-B's 9aa5054) and pre-instructs THIS
  lane's close: "it consumes λ192/208 at its own close per its own
  declared plan → NEXT FREE λ193/209"). At close this lane therefore
  consumes **λ192/208 ONLY** → **NEXT FREE: λ193/unit 209** (193+16=209 ✓).
  The tail is re-read before EVERY commit (the race guard).
- **Lane**: λ192 / unit 208. Results PROVISIONAL (§28 two-hands) until the
  orchestrator's first-hand adjudication.
- **Mode**: minutes-scale compute lane. **Cost ceiling ≤ 10 CPU-min
  all-in, nice 19, single foreground process per stage,
  `__main__`-guarded.** The λ182 registered-run precedent ≈ 189.5 s wall
  (conversion-dominated: 174.4 s of 188.9 s the quarantined train/
  rationalize/drift stage); the λ173 pricing precedent (queries_battery
  11.8 s + battery_c 9.0 s cohort-wide) bounds this lane's added stages.
  The heavy slot is OCCUPIED by exp-045 and is NEVER touched (read-only
  process-table check only).
- **Coexisting lanes / exclusions (binding)**: W14-A (λ190/206) and W14-B
  (λ191/207) are CLOSED + ADJUDICATED (04f4b74 ACCEPT / b4397b0 ACCEPT —
  read at the ledger tail + the git log only; their directories are
  read-only if ever needed for substrate joins, NEVER opened, NEVER
  written, NEVER staged by this lane — this lane's substrate is
  λ173/λ176/λ182/λ185 + the register ONLY). `experiments/exp-045-*/`
  (H009, the live heavy run, PID 55101) and every other experiments/
  directory NEVER touched. The untracked `verify-output.txt` at repo root
  is NEVER staged. `probe_pair87.py` / `l78-fg-p1-verify.py` /
  `l78-fg-p1-verify2.py` NEVER imported (asserted at run end). Targeted
  git adds ONLY, never `git add -A`.

## 0. The record read FIRST-HAND (done before this skeleton; every
## grounding number re-verified at its machine record or source this
## session)

1. **The wave-14 register §2 W14-C IN FULL** (the object VERBATIM, the
   design consequences (i)–(iii), the bars VERBATIM, the falsifiers, the
   ≤ 10 CPU-min ceiling, the L0 pins + the CRITIC PIN, the scan flags) +
   §3's disposition + the adjudication layer + §6 provenance. Also the
   creative lane's scratch §W14-C (wave14-creative-report.md l.212–276,
   the register's declared composition source).
2. **λ182 (ADJUDICATED ACCEPT, 5a679ee)** — report IN FULL + the machine
   record: results-l182.json `nets[tag].ghost_coverage.lines` carries
   the per-line site lists (79 lines; per site: cells, seg [lo,hi] exact
   Fractions, term_eq, n_switch, switchers, n_dmap, parent states;
   per_line_table_delivered true) — THE certified kink-extent source,
   byte-match target (F1(b)). Verified first-hand: the per-net sums
   lines 79 / sites 449 / eq 312 / kink 137; kink hist {1:46, 2:14,
   3:14, 4:4, 5:1}; the 2×2 {312, 0, 0, 137, 0 exceptions}; 0/79
   globally inert; the λ182 executor l182_ghost_line_coverage.py (the
   pinned λ176 byte-copy + marked additions — THIS lane's byte-copy
   base).
3. **λ176 (ADJUDICATED)** — the 84.32% ghost-wall datum (312/370 residual
   share of the same-piece equal-term pairs, §10.2) + the perfect
   class × wall_kind separation (residual = form-line 312/312; combo =
   l1-line 58/58 — THE line-class dichotomy this lane's merge
   restriction rides) + §12.4(b) (the inertness license) + the executor
   l176_trained_anatomy.py at source (sha
   ab0673d6943882bc86ea01ae00ca081048481c4e454b29f1286d7e1923f06158,
   re-verified on disk this session).
4. **λ180 (ADJUDICATED, ea848e1)** — 0 cancellation / 58 isolation (the
   combo class's measured emptiness; read at the ledger tail +
   λ188's KB row) — the census's attribution-rule input.
5. **λ185 (ADJUDICATED, b3dddde)** — THE price-axis ruling: bytes_SC1 is
   LINE-SET-DETERMINED (the FING-SC1 artifact is the function's
   canonical form over the member's stored line set; the cell partition
   does not enter it) — the atlas keeps the line set identical → the
   SC1 axis CANNOT pay (§4 pin 1). ALSO the member byte convention
   verified at source: l185_probe.py l.449–459 — bytes_region(M) :=
   16·3·(pieces_M + W_M) + 2^W_M + 8 with pieces_M = THE MEMBER'S OWN
   CELL COUNT (S: len(structA["cells"]); S′: len(cells135) = derived
   cells; glued: n_glued_cells), the positive control reproducing the
   frozen λ115 bytes_region column over rep["region"]'s (pieces, walls)
   — re-computed first-hand this session (rand02: 48·14+128+8 = 808 ✓;
   rand03: 48·12+32+8 = 616 ✓).
6. **λ115 (the baseline op/structure conventions)** — report §2 (the
   frozen vertical-slab + binary-search structure, impl-A primary,
   cell level, the tie conventions) + §5 (the op accounting: 1 unit per
   exact rational mul/add-sub/cmp, index control flow uncounted, split
   (mul,add,cmp), per-net = MEAN over Q(net), dual counters) + §4 (the
   frozen query set V∪G∪P).
7. **λ135 (the S′ convention)** — the derived location structure over
   the certified walls; the trained-cohort realization verified at
   λ173's executor source (l.960: Sp = build_structure(fitted, M)).
8. **λ173 (the trained-cohort pricing substrate)** — report §3.1.10 IN
   FULL + the machine record: results-l173.json per net carries
   `perq_totals` {S, Sp, G} (the FULL per-query op columns, 1,298–1,314
   entries), `means` (exact Fractions), `ops_totals`, `census`,
   `line_stats`, `equalterm_pairs` (the 370 with wall indices),
   `merge_records`, `walk_site`/`glue_site` (the SITE op counters),
   `n_derived_cells`, `n_glued_cells`, `n_pieces`, `n_walls` (via
   λ176), `q_counts`/`n_query`. The cohort aggregates verified:
   n_processed 24, n_walled 20, pairs_nets 19, total_adj_pairs 652,
   total_equalterm_pairs 370, total_merges_done 270,
   total_merges_blocked 187, mean_of_means {S ≈ 18.5597,
   Sp ≈ 19.4455, glued ≈ 15.7489}. THE 19 equalterm-pair nets == THE
   19 residual-line-hosting nets (set-equality verified first-hand
   this session) — the 5-net zero-line complement {pwl3-a1-s0,
   pwl3-a1-s2, fold-a0-s0, fold-a1-s1, bump-a0-s0}.
9. **λ170 §11.7** — the record-grade rule (per-net claims from exact
   record columns, exact integer cross-multiplication, never display
   floats).
10. **λ178 (the wrapper idiom)** — the machine-wrapper-verdict duty:
    snapshot sha → fresh nice-19 re-run to an ISOLATED path →
    byte-compare normalized on timing-class fields ONLY → restore
    verified by sha equality; carried by λ182/λ185/λ186/λ191 verbatim.
11. **λ167 + F-1's MF bindings** (PORTFOLIO l.770) — the credit rule on
    every gluing-line restatement (§10 below).
12. **The ledger tail FIRST-HAND** (the race guard, re-read before every
    commit): NEXT FREE λ192/208 (W14-A's cb8a9ee); λ191/207 consumed in
    place (W14-B's 9aa5054); both lanes closed + adjudicated.

## 1. THE OBJECT (register §2 W14-C item 1, VERBATIM binding)

> The EXTENT-SCOPED WALL ATLAS on the 79-line cohort — each stored
> residual wall line annotated with its certified kink-extent (the
> Δ_state ≠ ∅ sites, 137 total, per-line hist {1:46, 2:14, 3:14, 4:4,
> 5:1}), priced on the declared price axes and co-reported with the
> SUBDIVISION-OVERHEAD op-attribution census (the walk+glue op share
> serving eq-term/Δ∅ segments vs kink-extent segments).

**Operationalization (frozen here, BEFORE any implementation)**: the
stored atlas = the trained net's stored wall inventory (W canonical
lines, the 79 residual lines included) + the derived subdivision (the
λ173 fitted cells) — the S′ structure at the λ115 conventions. The
EXTENT-SCOPED ATLAS = the SAME stored wall inventory (line set
IDENTICAL — the SC1-invariance pin), with (a) each residual line
annotated with its certified kink-extent (= its λ182 kink-site
segments, byte-matched — F1(b)), and (b) the stored cell subdivision
REPLACED by the extent-scoped one: the fitted cells MERGED across the
residual-class equal-term adjacencies (the 312 extent-free crossings;
shared wall ∈ the 79 certified lines) under the λ158/λ173 GA merge
algorithm (GA5 convexity checks, GA6 fixpoint; blocked merges recorded
never forced). The kink-extent segments stay cut (different terms —
never merge candidates), so every one of the 137 kink sites remains a
stored boundary (0 holes — verified, F3(d)). The pricing (§4 pins
1–2): the baseline S′ price vs the atlas price on the DECLARED axes.

## 2. THE BARS (register, FROZEN VERBATIM both-way; never shopped,
## never re-worded)

> **BAR-ATLAS-PAYS** fires iff, at the frozen λ115/λ135 baseline
> conventions as the declared baseline, the extent-scoped atlas's price
> on the DECLARED axis (bytes_region AND/OR the (mul, add, cmp)
> per-query columns at record grade, the λ170 §11.7 rule) is strictly
> smaller on ≥ 20/28 nets AND exactness is retained: a full-cohort
> byte-exact rebuild reproducing the partition function with every one
> of the 137 kink sites covered by its own line's certified extent (0
> holes) → the batch's closest object to the central ambition: a priced,
> exactness-certified per-line scoping of the stored atlas.
> **BAR-ATLAS-REFUSED** fires iff the extent annotations cost ≥ what
> they save on the declared axis (the subdivision spuriousness is real
> but NOT priceable at line level) OR any exactness hole appears → the
> honest negative: the ghost-wall phenomenon is subdivision-level AND
> storage-pricing-invariant; the λ148 line-set-reduction kill gets its
> scoped per-line companion. Graded middle (pays on the op axis,
> refuses on the byte axis, or per-net heterogeneity) = the measured
> per-net table, the λ185 co-report idiom (all axes co-reported, never
> shopped).

### 2.1 THE DENOMINATOR RESOLUTION (pinned at L0 BEFORE any
### measurement — the λ182 §2.1 precedent; both readings recorded;
### the bar text never re-worded)

The frozen bar text reads "strictly smaller on **≥ 20/28 nets**". The
"**/28**" is the exp-038 cohort size — the cohort of the λ115/λ135
*pricing records* — inherited by the register's composition (the
λ115/λ135 conventions are named IN the frozen bar text as the baseline
conventions). But the ATLAS OBJECT EXISTS ONLY on the trained a0+a1
**24-net cohort** (the "79-line cohort" — the object's own title; the
λ182 certified extents exist nowhere else; no exp-038 atlas can be
constructed inside this lane's frozen substrate, and constructing one
would be an unregistered machinery extension, forbidden by cost and
by §19). **DECLARED (frozen HERE): the per-net price table's
denominator = the 24-net trained cohort.** The frozen numerator 20 is
held as the exact-integer threshold: BAR-ATLAS-PAYS's net-count clause
reads #{nets of the 24 : strictly smaller on the declared axis} ≥ 20
(exact integer arithmetic, the λ170 §11.7 rule). The literal 20-of-28
reading is co-reported as N/A-on-this-cohort (no exp-038 atlas exists;
never shopped, never silently substituted).

**THE STRUCTURAL CAP (stated at L0, from λ182's adjudicated record,
never a bar re-word)**: only **19** of the 24 nets host residual lines
(the adjudicated 5-net zero-line complement — set-equality with λ173's
19 equalterm-pair nets verified first-hand, §0.8). A net hosting no
residual line carries no annotation and no merge candidate → its atlas
price EQUALS the baseline price (never strictly smaller). The maximal
strictly-smaller count is therefore **19 < 20** — the PAYS bar's
net-count clause is ARITHMETICALLY UNREACHABLE on the declared
denominator under the frozen numerator. This is recorded as the honest
pre-measurement reading (the same class as λ182's §2.1 denominator
resolution; a bar whose numerator exceeds the structural maximum
cannot fire — the register's own CRITIC PIN anticipates the double
refusal: "if BOTH axes refuse, the negative is the honest outcome,
still registrable"). The measurement still runs in full: the per-net
table (the graded-middle deliverable), the REFUSED cost-clause reads
(both levels, §2.2), and the census are the lane's decisive content.
The discrepancy between the frozen "/28" and the object's 24-net
cohort is recorded as a dated note at the results layer + this lane's
ledger amendment — never a retro-edit of the register.

### 2.2 The bar-reading protocol (frozen at THIS commit)

- **Per-net, per-axis verdicts** (all co-reported, never shopped):
  - **op axis (PRIMARY — the register's "REAL op-column axis", the
    CRITIC PIN's own defense)**: per-net price = the exact-Fraction
    MEAN over the frozen Q(net) of the per-query (mul,add,cmp) totals
    (the λ115 per-net convention); "strictly smaller" := mean_atlas <
    mean_S′ EXACTLY; the FULL per-query columns compared at record
    grade (list comparison; per-query strict/equal/greater counts
    co-reported — a single query MAY get more expensive under a
    shorter separator list (binary-search path-length variance); the
    mean is the declared per-net price, never the per-query column
    equality).
  - **byte axis**: bytes_region at the λ185 member convention
    (§4 pin 2): "strictly smaller" := bytes_atlas < bytes_S′ exactly
    (integers). The λ115 record-column reading (the formula over the
    AFFINE pieces — pieces are partition-function-determined; the
    atlas's pieces == the baseline's pieces by construction, savings
    exactly 0) is CO-REPORTED as convention-data: under that reading
    the byte axis refuses by construction — both readings on the
    wall, the declared primary stated at L0, never moved.
- **PAYS net-count clause**: #{strictly smaller} ≥ 20 over the declared
  denominator (24) — §2.1 (structurally capped at 19).
- **REFUSED cost clause**, read at BOTH declared levels (exact integer
  arithmetic, both co-reported): (a) per-net: the net's annotation
  bytes ≥ its byte-axis savings (integers); (b) cohort-aggregate: the
  cohort annotation-byte total ≥ the cohort byte-savings total. The
  op-axis cost reading (annotations cost ≥ op savings — ops and bytes
  are different currencies; declared NOT COMMENSURABLE at L0 — the
  op-axis "savings" is the mean-op drop × |Q| in op units, co-reported
  as its own datum, never traded against bytes).
- **Exactness clause (PAYS's second conjunct / REFUSED's second
  disjunct)**: the full-cohort rebuild battery, §4 pin 5 / F3 — any
  hole = REFUSED fires regardless of price.
- **Graded middle**: neither bar fires cleanly → the measured per-net
  table IS the deliverable (the λ185 co-report idiom).

## 3. L0 PINS (all frozen BEFORE any run)

1. **THE PRICE AXIS DECLARED (both, co-reported)**: (a) bytes_region at
   the λ185 member convention; (b) the per-query (mul, add, cmp) op
   columns at record grade (the λ115 unit convention, the λ170 §11.7
   rule). **THE SC1 EXCLUSION STATED (λ185, ADJUDICATED)**: bytes_SC1
   is LINE-SET-DETERMINED — the atlas keeps the stored line set
   IDENTICAL (the full wall inventory W stays stored; the extents are
   annotations, never line removals) → bytes_SC1(atlas) ==
   bytes_SC1(S′) BY CONSTRUCTION → the SC1 axis is EXCLUDED from the
   price declaration, stated here at L0, never shopped. Declaring the
   SC1 axis as payable would be the λ148-false-kill repeat.
2. **THE BASELINE CONVENTION PINNED (λ115/λ135)**: the baseline stored
   atlas = S′ = build_structure over the λ173 fitted cells (the λ135
   derived-form convention; the stored wall inventory W = rep["region"]
   ["walls"] from R.build — the certified walls), priced at the λ115
   conventions: impl-A slab structure, 1-unit-per-exact-rational-op
   accounting, per-net exact-Fraction mean over the frozen Q(net)
   (regenerated identically: make_queries over the compiled cells; the
   regenerated Q(net) + the regenerated S′ per-query column
   BYTE-MATCHED vs results-l173.json perq_totals['Sp'] per net —
   F1(e), the frame-equivalence control).
3. **THE ATLAS DEFINED (frozen)**: same stored wall inventory (line set
   identical); stored subdivision = the fitted cells merged across
   residual-class equal-term adjacencies ONLY (initial candidate set =
   the census equalterm_pairs whose shared wall is one of the 79
   certified residual lines — the λ176 perfect separation makes
   wall_kind == 'form' with ≥1 hosted residual pair equivalent to the
   residual class; fixpoint iterations admit ONLY pairs whose shared
   wall ∈ the 79 certified set; new equal-term pairs across ANY other
   line (l1, non-79 form) are NEVER merged — recorded if any arise, a
   first-class datum); merge machinery = the λ158/λ173 GA1–GA8
   algorithm TRANSCRIBED VERBATIM (the λ173 precedent: λ158's GA was
   itself consumed by transcription with every convention carried) +
   the class restriction (marked); GA5 convexity checks (blocked merges
   recorded, never forced, never retried); GA6 fixpoint gate (a
   remaining valid in-class merge = F2-grade abort). The annotations:
   per residual line, its certified kink-extent = its λ182 kink-site
   segments (seg [lo,hi] per kink site), byte-matched vs
   results-l182.json (F1(b)).
4. **THE EXTENT-ANNOTATION ENCODING FROZEN (the declared byte
   convention for an extent)**: per annotated line, ONE count slot +
   2 rational slots per kink segment, **16 B per slot** (the exp-018
   per-rational convention — the same 16 B that makes a stored line
   16·3 B; the count slot conservatively priced at the full 16 B,
   favoring REFUSED, never PAYS). Per line: 16·(1 + 2·n_kink(L)) B.
   Cohort total: Σ_L 16·(1 + 2·n_kink(L)) = 16·(79 + 2·137) =
   **5,648 B** (exact; per-net figures recorded). No alternative
   encoding is read as primary; the encoding sensitivity (a
   byte-packed count variant) is co-reported as convention-data,
   never shopped.
5. **THE EXACTNESS REBUILD BATTERY (the "full-cohort byte-exact
   rebuild reproducing the partition function... 0 holes" clause,
   frozen)**: per net — (a) eval_S(atlas) values == net_eval on ALL of
   Q(net), 0 mismatches (the partition function reproduced); (b)
   atlas values == S′ values per query (refinement consistency); (c)
   PIECES IDENTITY: pieces_of_cells(atlas cells) == pieces_of_cells
   (fitted cells) — same piece count AND same term multiset (the
   atlas's induced affine partition == the function's canonical
   partition — the partition-function rebuild); (d) **0 HOLES**: every
   one of the 137 kink sites' two cells map to DISTINCT atlas cells
   (every kink boundary preserved in storage; verified per site); (e)
   GLUE-COV analog: every query's located atlas cell is the unique
   cons-satisfying atlas cell (ties counted per the λ173 (d)
   convention); (f) the CF dual pass on the atlas's decision paths
   (ops == CNT agreement per query); (g) red/green: all atlas terms
   perturbed (+1 on tb) → mismatches == n_query (RUN-INVALID else).
6. **THE CENSUS OP-ATTRIBUTION RULE FROZEN (ops attributed by segment
   class: eq-term vs kink-extent)**: the census measures the
   walk+glue CONSTRUCTION stages' ops (the λ173 frame's SITE counters,
   walk_cells_173 + glue_cells_173 — the machinery that builds the
   stored subdivision from the full stored lines), attributed by the
   SEGMENT CLASS the ops serve:
   - **WALK layer (direct, exact)**: per-stored-wall insertion op
     counts via PREFIX RUNS of the pinned walk_cells_173 (st["walls"]
     truncated to walls[0..k], k = 0..W; the per-wall insertion ops =
     the SITE-counter deltas — no code change to the pinned machinery,
     the same function re-invoked on prefix inputs). Attributed per
     wall to its class {residual-79, l1, other}; then — the declared
     segment-class split of a residual wall's insertion ops — by the
     wall's site-class composition (kink vs eq site COUNT shares,
     exact Fractions; the on-box LENGTH share co-reported as
     convention-data; both declared, never shopped).
   - **GLUE layer (direct, exact)**: per-pair enumeration ops (the
     pinned module's own _edges_of + _shared_segment measured per
     adjacent pair with the λ115 op counters) attributed to the pair's
     class; + the merge-machinery ops (glue_site total − the measured
     enumeration ops) attributed by the merge records' class
     count-shares (exact Fractions).
   - **CLASSES**: residual-eq (the 312), residual-kink (the 137),
     l1-eq (the 58 combo), l1-kink, other-wall. **HEADLINE**: the
     eq-term/Δ∅ (subdivision-only) share vs the kink-extent share of
     the walk+glue total (mul+add+cmp; the walk's div counter
     co-reported separately, never folded into the λ115 axes, never
     hidden). All class shares co-reported.
7. **THE 84.32% GHOST-WALL DATUM RESTATED WITH ITS RIDERS (λ176)**:
   312/370 = 84.32% of the same-piece equal-term pairs are residual
   (ghost) class. RIDERS binding every restatement: (i) the perfect
   class × wall_kind separation (residual = form-line 312/312, combo =
   l1-line 58/58); (ii) λ182's 0/79 globally-inert scoping — the
   phenomenon is SUBDIVISION-LEVEL ONLY (the storage-spuriousness
   reading is dead; every stored line carries live kink action
   on-box); (iii) the site-class rider: the kink-site datum is
   L2-carried (137/137, one unit per site), the combo-site datum is
   L1-carried — DISTINCT site classes, stated on every restatement;
   (iv) the f226537 never-structural-identity correction; (v) the
   λ173 scope rule: never an F-1 scope claim; trained-side outcomes
   never restated as corpus claims.
8. **THE DENOMINATOR RESOLUTION + THE STRUCTURAL CAP** (§2.1): 24-net
   declared denominator; numerator 20 held; cap 19 stated. Both
   readings of the frozen "/28" recorded; never shopped.
9. **THE REFUSED-CLAUSE LEVELS** (§2.2): per-net and cohort-aggregate
   readings, exact integer arithmetic, both co-reported.
10. **THE ENUMERATION BOUND (declared BEFORE any run)**: per net ≤ 2
    structure builds (S′ + atlas) + ≤ (W+1) walk prefix runs + ≤ 652
    pair-enumeration op measurements + the atlas merge fixpoint (the
    GA6 gate bounds it) + ≤ ~1,314 queries × ≤ 6 evaluation passes
    (S′, atlas, net_eval, CF dual ×2, red/green) + the census
    arithmetic. NO SEARCH ANYWHERE; every stage is a bounded
    enumeration over frozen inputs. The registered run is ONE
    full-cohort pass; the wrapper re-run is a SECOND full-cohort pass
    to an isolated path.

## 4. Falsifiers + controls (binding, both-way)

- **F1 (KILL on divergence; all legs BEFORE any pricing)**: (a) the
  certified-box convention re-derived at source FIRST (the λ148
  false-kill lesson): rep["M"] from R.build + the frame's asserted
  str(Mc) == str(rep["M"]) + the box_cons(M) construction — the
  census-box convention, carried by the byte-copied λ176/λ182 frame;
  (b) THIS lane's NEW leg: the re-derived per-line site lists
  byte-compared vs results-l182.json ghost_coverage.lines (every
  field, all 79 lines, all 449 sites, 24/24 nets) BEFORE any atlas
  construction — divergence KILL; (c) the λ182-carried legs: the
  attribution byte-match vs results-l176.json (leg-3) + line_stats
  byte-match vs results-l173.json (leg-2) + the rebuilt columns vs
  results-run3.json (leg-1); (d) the λ176 census columns reproduced
  (0 dup / 58 combo / 312 residual); (e) THIS lane's NEW leg: the
  regenerated Q(net) (q_counts/n_query) + the regenerated S′
  per-query op column BYTE-MATCHED vs results-l173.json
  perq_totals['Sp'] (all entries, 24/24) — the frame-equivalence
  control at record grade.
- **F2**: the 2×2 diagonal (312 eq-term Δ∅ / 137 uneq-term Δ≠∅ / 0
  exceptions) reproduced from THIS lane's own site measurement BEFORE
  any pricing (byte-consistent with the λ182 record — implied by
  F1(b), stated separately as the diagonal check).
- **F3 (product identity on every atlas member — the λ185 kill-bar)**:
  the §3 pin 5 battery (a)–(g) on every net; ANY divergence = KILL,
  all bars moot, recorded per net with the witness.
- **MACHINE WRAPPER VERDICT REQUIRED** (the l178/l180/l182 idiom; the
  λ176 prose-only gap never repeats): snapshot the registered
  results-l192.json (sha256 recorded) → a fresh nice-19 subprocess
  re-runs the FULL registered 24-net stage into a SEPARATE path
  (results-l192-wrapper-rerun.json; the registered record NEVER
  overwritten; the sha equality IS the restore verification) →
  byte-compare TIMING-CLASS-ONLY (times, drift floats, per-stage
  seconds — the strip_timing convention) → the registered record
  re-hashed byte-unchanged → the machine verdict fields in
  l192-wrapper.json. **Cost-ledger isolation**: no persistent cost
  ledger is read anywhere in this pipeline (structural isolation, the
  λ182 idiom).
- **Exact Fractions only** (floats quarantined to the train/rationalize/
  drift step + timing records — the conversion quarantine carried
  VERBATIM; every decision path exact). **ENUM_GUARD** carried (no
  2^W enumeration inside any pipeline; cells_of in battery context
  only — the λ173 convention).

## 5. Machinery provenance (declared BEFORE the run)

- The executor = a BYTE-COPY of the pinned λ182 executor
  (l182_ghost_line_coverage.py — itself the pinned λ176 byte-copy +
  marked additions; the λ176 module sha ab0673d6…f06158 asserted at
  load, which itself pins census.py cdf43bcb…, the λ173 module
  279849a6…, and the λ157 instruments 41ba22c0…), carrying ONLY the
  declared λ192 additions, each marked "λ192 MARKED ADDITION"
  in-source. Everything unmarked is the λ182 executor line-for-line.
- The pricing machinery (make_queries, build_structure, eval_S,
  ops_reset/ops_snap, pieces_of_cells, eval counters) IMPORTED from
  the pinned λ173 module chain (importlib-direct, sha-pinned at load;
  import safety read first-hand — the λ185 §5 precedent).
- The restricted merge: the GA1–GA8 algorithm TRANSCRIBED from the
  pinned λ173 glue_cells_173 (verified against source this session)
  + the class restriction marked; the λ173 precedent for
  transcription-as-consumption (its own GA was transcribed from
  λ158, never imported).
- The census: prefix runs of the pinned walk_cells_173 + direct
  per-pair op measurement via the pinned module's own _edges_of /
  _shared_segment (importlib-direct, sha-pinned); NO re-implementation
  of any pinned arithmetic.
- `probe_pair87.py` / `l78-fg-p1-verify*.py` NEVER imported (no import
  path reaches them; asserted at run end). exp-045 and every other
  lane's files never opened; closed lanes read-only for substrate
  joins only, never written, never staged.

## 6. THE PLAN

- **L0 (seconds)**: the sha pins asserted at load; the frozen targets
  (results-run3.json, results-l173.json, results-l176.json,
  results-l182.json); the class definitions + denominator + encoding +
  census rule frozen HERE (this skeleton).
- **L1 smoke FIRST (2 nets, recorded honest)**: pwl3-a0-s0 (the
  merge-heavy cheap representative: 30 residual pairs, 24 glue
  merges, 7 lines / 15 kink sites) + fold-a0-s1 (the 1-line minimal
  representative). Bring-up fixes recorded, never silent.
- **F2 projection (fires pre-run)**: projected_total = the λ182
  measured precedent (189.5 s wall) + 24 × (smoke-measured per-net
  non-conversion addition). Fires iff projected > 540 CPU-s (90% of
  the 600-s ceiling) → the declared fallback = the a0 12-net class,
  recorded never silent, and the bars are NOT read on a descoped
  cohort (the λ176/λ182 convention).
- **L2 registered run**: the full 24-net pass (the λ182 frame + the
  λ192 additions) → results-l192.json (the registered record).
- **L3**: the rollup + the bars read VERBATIM both ways + the per-net
  table + the census tables + the honest summary (the report's dated
  results layer).
- **Wrapper at close** (§4). **det stage: SKIPPED, DECLARED**
  (subsumed by the wrapper's full-cohort byte-compare — the λ180/λ182
  precedent).

## 7. PRE-ANALYSIS (honest, recorded BEFORE any run; documentary
## machinery + record reading; the bars still read VERBATIM BOTH WAYS
## after measuring — never a prediction that binds)

1. **The byte axis (documentary, exact where known)**: each successful
   merge removes one stored cell → saves 16·3 = 48 B; each annotated
   line costs 16·(1 + 2·n_kink). Per line the eq-site count ≥ 1 by
   construction (every residual line hosts ≥ 1 pair) and the λ182
   table shows eq-sites ≥ kink-sites on 78/79 lines (the hist's tail
   line bump-a1-s1 wall 9: 4 eq / 5 kink is the one exception) — so
   the byte axis is expected to pay per-line on most nets, with
   heterogeneity from GA5 convexity blocks (λ173 measured 270 done /
   187 blocked cohort-wide over all classes). NOT a prediction — the
   measured table is the authority; a heavily-blocked net or the
   5-kink line could refuse.
2. **The op axis (documentary)**: merging removes cell edges on the
   extent-free segments → the residual lines drop out of the per-slab
   separator lists outside their extents → shorter binary searches.
   Per-query cost can rise on individual queries (binary-search path
   variance); the per-net MEAN is expected strictly smaller wherever
   ≥ 1 merge fires AND the affected slabs carry queries — Q(net)
   (V∪G∪P over the whole box) makes unaffected-slab-only outcomes
   unlikely but NOT impossible; measured, never assumed. The 5
   zero-line nets: price EXACTLY equal (no annotations, no merges) —
   not strictly smaller, per §2.1.
3. **The census (documentary)**: 312 of 449 residual-line sites (69.7%)
   and 312 of 652 total sites (47.9%) are extent-free crossings; the
   walk's ops concentrate on later walls (more cells to clip); the
   residual walls are 79 of 123 stored lines (64.2%). The
   subdivision-only share is expected substantial but the walk-layer
   proportional split and the merge-block rate make the exact share an
   open measurement. Never a prediction.
4. **The expected honest landing (both ways, never binding)**: the
   PAYS net-count clause cannot fire (§2.1's structural cap); the
   landing is expected in the REFUSED cost clause (per-net or
   aggregate, either direction) or the graded middle — the register's
   own anticipated outcome ("pays on the op axis, refuses on the byte
   axis, or per-net heterogeneity"). The decisive content either way:
   the priced per-net table (the batch's first per-line-scoped
   priceable atlas datum), the census shares, and the exactness
   certificate.

## 8. Novelty (the scan plan — the control probe runs FIRST; the full
## scan AFTER this skeleton is committed + pushed; scan-grade only,
## never load-bearing)

- **Control probe FIRST** (the standing control query; the websearch
  integration is UNRELIABLE — a dead integration is recorded, never
  silenced; failures retried, then the arXiv export API over HTTPS as
  fallback — the λ152/λ153/λ168/λ174/λ179 route).
- **The register's flags re-verified + deltas declared**: the
  Mumford–Shah spurious-segments classical credit (the standing genre
  home, first-hand-read by λ182 — the IPOL PALMS note "the piecewise
  constant model can produce extra (spurious) segments"; THIS lane
  re-verifies at source and carries the delta: spurious subdivision
  under a restricted representation class vs the programme's
  wall-STORAGE-driven full-line subdivision of an NN-derived exact
  atlas with per-site Δ_state measurement and per-line certified
  extents, PRICED at frozen byte/op conventions); **OpenBox (Chu et
  al. KDD 2018 — MANDATORY first-hand read**: exact region
  representation owns the region-merging claim; the atlas's delta:
  per-line certified kink extents with Δ_state measurement on an
  NN-derived exact partition, priced at frozen byte/op conventions
  with an exactness rebuild); **2611.07233** (parameter-gauge storage,
  different axis — the delta declared TWICE OVER, the register's own
  instruction); **2611.21599** (the enumeration-cost genre).
- **2–3 claim-phrased queries** (from the CLAIM, not the project):
  per-line extent annotation of stored exact partitions; certified
  kink-extent storage pricing; subdivision-overhead op-attribution
  censuses of stored partition structures.
- **§29 claim-phrased novelty re-audit owed**: the claim = a measured,
  priced, exactness-certified per-line kink-extent scoping of a stored
  exact wall atlas (the annotations' savings measured on frozen
  byte/op axes with a 0-holes rebuild certificate). Queries + verdicts
  recorded in the dated layer's provenance note; NO scan treated as
  exhaustive.

## 9. Hygiene (frozen)

Single process per stage, nice 19 (set by the pinned module import),
`__main__`-guarded; exact integers/Fractions in every decision path
(floats ONLY in the quarantined train/rationalize/drift step + timing
records); no 2^W enumeration inside any pipeline (ENUM_GUARD carried;
cells_of in battery context only); targeted git add ONLY (never `git
add -A`); push after every commit; on .git/index.lock wait+retry. The
never-touch list (binding): experiments/exp-045-h009-skeleton-timing/
(PID 55101, ALIVE — read-only process-table checks only) and all other
experiments/ directories; audits/lambda190-*/ + audits/lambda191-*/
(closed + adjudicated lanes — never opened by this lane, never
written, never staged); verify-output.txt (untracked — NEVER staged);
probe_pair87.py / l78-fg-p1-verify.py / l78-fg-p1-verify2.py NEVER
imported (asserted at run end).

## 10. The F-1 restatement bindings + the scope rule (BINDING on every
## restatement — this lane RESTATES gluing-line content)

The λ167 credit rule + F-1's MF bindings on every gluing-line
restatement (the register §2 item 4 falsifier): the FULL credit list —
the explicit-MPC classical home (Geyer–Torrisi–Morari 2008 — the
nearest classical MERGE-OPERATION cousin: exact same-affine merging,
minimal in polyhedra count, CONVEXITY-AWARE; Wen–Ma–Ydstie 2009; the
MATLAB `simplify 'exact'` mechanism-credit); Lee–Preparata 1977,
Kirkpatrick 1983, Aytekin 2022; Serra–Ramalingam 1810.03370 (the
equal-affine-adjacency conditioning acknowledgment) + Gamba et al.
2022 (the adjacency observation); the partition concept 1711.02114.
MF-1: misses read "≤ 0.90 ops/q", never "≤ 0.89". MF-3: "overturns AT
THE COHORT MEAN", never "cohort-wide". The f226537 correction binding:
NEVER claim structural identity — byte-distinct-under-a-convention is
the strongest claim anywhere. **This lane's outcomes are its own
cohort-scoped data — NEVER restated as F-1 scope claims (F-1's scope
stays frozen at the built 28); the λ173 scope rule binding; trained-
side outcomes never restated as corpus claims.** The site-class rider
(§4 pin 7(iii)) on every kink/combo restatement.

## 11. The ledger + STATE handling (frozen)

At close: re-read the ledger tail FIRST-HAND (the race guard — re-read
before EVERY commit this lane). The tail at this skeleton: **NEXT
FREE: λ192/unit 208 — this lane's OWN held label** (W14-A's cb8a9ee,
which pre-instructs this lane's single consumption). This lane
consumes **λ192/208 ONLY** → **NEXT FREE: λ193/unit 209** (192+16=208
✓, 193+16=209 ✓ — single consumption, never double, never backward,
appends only, never a retro-edit). The λ190/λ191/λ192 interleaving
reconciliation recorded in this lane's amendment: λ190/206 consumed by
cb8a9ee; λ191/207 consumed in place by 9aa5054 (skipped by the
marker); λ192/208 consumed by THIS lane's amendment (the marker at
this lane's own label at both open and close — the firing prompt's
first branch, executed cleanly). STATE.md: a dated tail entry at
close; commit messages carry the full result claims; everything
pushed. ALL RESULTS PROVISIONAL §28 — the orchestrator adjudicates
first-hand from the machine records.

## 12. RESULTS LAYER

[Lands as a dated layer below AFTER the run: the bars read VERBATIM
both ways (the §2.2 protocol); the measured per-net table (per-axis
verdicts, byte figures incl. annotation costs, op means + per-query
column census); the census tables (the walk layer per wall class, the
glue layer per pair class, the headline shares); the F1(a)–(e)/F2/F3
outcomes; the wrapper verdict; the scan record; the honest cost; the
surprises.]

### 12. RESULTS LAYER — dated 2026-11-22, 06:52:50 CET (the clock
### read verbatim at compose; registered run completed 06:48, wrapper
### 06:51; ALL PROVISIONAL §28)

The registered 24-net run (`results-l192.json`, sha256
42a0772b733c494e1efea1332a3adbfa99210cc200da6e17896e93a494eda0a7 —
byte-unchanged through the wrapper re-run, below) completed clean on
all 24 nets: 370 pairs measured, 312 residual / 58 combo / 0 dup / 0
exceptions, 79 lines, 449 sites, **137 kink sites, 0 exception sites**
— the λ182 diagonal reproduced per net before any atlas construction
(F1(b), below). The atlas stage: 24/24 clean, no F1 KILL anywhere
(`kill: null`), ENUM_GUARD total 0.

#### 12.1 The bars, read VERBATIM both ways (the §2.2 protocol)

> **BAR-ATLAS-PAYS** — "fires iff, at the frozen λ115/λ135 baseline
> conventions as the declared baseline, the extent-scoped atlas's
> price on the DECLARED axis (bytes_region AND/OR the (mul, add,
> cmp) per-query columns at record grade, the λ170 §11.7 rule) is
> strictly smaller on ≥ 20/28 nets AND exactness is retained: a
> full-cohort byte-exact rebuild reproducing the partition function
> with every one of the 137 kink sites covered by its own line's
> certified extent (0 holes)". **DOES NOT FIRE.** Net-count clause:
> the declared denominator 24 (§2.1; the literal /28 reading
> co-reported N/A-on-this-cohort — no exp-038 atlas exists in the
> frozen substrate), required numerator 20, measured strictly-smaller
> counts: **op axis 19/24, byte axis (all-in) 18/24, byte axis
> (structure-only, convention-data) 19/24**. The structural cap
> (§2.1, stated at L0 from λ182's adjudicated record) = **19** —
> only 19 nets host residual lines; a zero-line net carries no
> annotation and no merge candidate, its atlas price EQUALS the
> baseline price. The clause is arithmetically unreachable (19 <
> 20) — realized EXACTLY at the cap on the op axis and one net under
> it on the all-in byte axis (fold-a0-s1, §12.4). Exactness:
> **RETAINED** — 0 holes over all 137 kink sites (every site covered
> by its own line's certified extent, cov_bad 0, dual_bad 0,
> dual_val_bad 0, div_cf empty), 0 mismatches on the partition
> function (a) and on the S′ refinement consistency (d), pieces
> identity (c) exact on all 24 nets.
>
> **BAR-ATLAS-REFUSED** — "fires iff the extent annotations cost ≥
> what they save on the declared axis (the subdivision spuriousness
> is real but NOT priceable at line level) OR any exactness hole
> appears". **DOES NOT FIRE.** Exactness hole: none (0/137).
> Cost clause, read at BOTH declared levels (§2.2): **(b) cohort
> level: annotation bytes 5,648 < structure savings 12,288 — the
> clause is false** (the annotations cost LESS than they save at
> cohort grade). **(a) per-net level: 6/24 nets have ann_bytes ≥
> savings** — the 5 zero-line nets (0 ≥ 0, the degenerate equality:
> nothing annotated, nothing saved) + fold-a0-s1 (48 ≥ 48, the exact
> break-even: the single merge's saving is consumed by its own
> extent annotation). The declared REFUSED reading (the honest
> aggregate read at the declared axes) does not fire at either level
> as a COHORT verdict; the per-net break-even + degenerate ties are
> recorded in the table, never shopped into a cohort refusal.
>
> **The graded middle (the λ185 co-report idiom) is the deliverable**
> — the measured per-net table, §12.2. Both bars read both ways, no
> re-wording anywhere.

#### 12.2 The measured per-net table (24/24; op means exact
#### Fractions over the frozen Q(net); byte figures at the λ185
#### member convention; perq census = strict/equal/greater counts of
#### the per-query (mul,add,cmp) totals)

| net | lines | fitted→atlas | merges (done/blk) | kink sites | ann B | sav B (struct) | all-in B vs S′ | op mean S′ → atlas | perq s/e/g |
|---|---|---|---|---|---|---|---|---|---|
| bump-a0-s0 | 0 | 1→1 | 0/0 | 0 | 0 | 0 | 57 = 57 ✗ | 3892/649 = 3892/649 ✗ | 0/1298/0 |
| bump-a0-s1 | 4 | 18→8 | 10/4 | 6 | 256 | 480 | 1000 < 1224 ✓ | 3286/163 → 11087/652 ✓ | 1304/0/0 |
| bump-a0-s2 | 7 | 36→11 | 25/12 | 15 | 592 | 1200 | 2072 < 2680 ✓ | 31981/1308 → 11869/654 ✓ | 1308/0/0 |
| bump-a1-s0 | 8 | 58→17 | 41/20 | 21 | 800 | 1968 | 4200 < 5368 ✓ | 36497/1314 → 14053/657 ✓ | 1314/0/0 |
| bump-a1-s1 | 7 | 49→15 | 34/15 | 15 | 592 | 1632 | 2824 < 3864 ✓ | 34107/1312 → 27065/1312 ✓ | 1312/0/0 |
| bump-a1-s2 | 3 | 14→7 | 7/2 | 3 | 144 | 336 | 760 < 952 ✓ | 14262/653 → 22793/1306 ✓ | 1113/193/0 |
| fold-a0-s0 | 0 | 4→4 | 0/0 | 0 | 0 | 0 | 300 = 300 ✗ | 10678/649 = 10678/649 ✗ | 0/1298/0 |
| fold-a0-s1 | 1 | 6→5 | 1/0 | 1 | 48 | 48 | 448 = 448 ✗ | 7473/433 → 21775/1299 ✓ | 639/660/0 |
| fold-a0-s2 | 4 | 18→9 | 9/2 | 8 | 320 | 432 | 1112 < 1224 ✓ | 27187/1305 → 25394/1305 ✓ | 1055/250/0 |
| fold-a1-s0 | 3 | 14→7 | 7/2 | 3 | 144 | 336 | 760 < 952 ✓ | 14448/653 → 21831/1306 ✓ | 1275/1/30 |
| fold-a1-s1 | 0 | 1→1 | 0/0 | 0 | 0 | 0 | 57 = 57 ✗ | 3904/651 = 3904/651 ✗ | 0/1302/0 |
| fold-a1-s2 | 6 | 32→10 | 22/12 | 9 | 384 | 1056 | 1512 < 2184 ✓ | 6267/262 → 11689/655 ✓ | 1310/0/0 |
| pwl3-a0-s0 | 7 | 35→11 | 24/9 | 15 | 592 | 1152 | 2072 < 2632 ✓ | 5625/218 → 7426/327 ✓ | 1149/159/0 |
| pwl3-a0-s1 | 2 | 9→6 | 3/0 | 2 | 96 | 144 | 600 < 648 ✓ | 26120/1301 → 23033/1301 ✓ | 610/691/0 |
| pwl3-a0-s2 | 2 | 9→6 | 3/0 | 2 | 96 | 144 | 600 < 648 ✓ | 25644/1301 → 23485/1301 ✓ | 778/522/1 |
| pwl3-a1-s0 | 0 | 1→1 | 0/0 | 0 | 0 | 0 | 57 = 57 ✗ | 3904/651 = 3904/651 ✗ | 0/1302/0 |
| pwl3-a1-s1 | 3 | 14→7 | 7/2 | 3 | 144 | 336 | 760 < 952 ✓ | 13403/653 → 10937/653 ✓ | 716/590/0 |
| pwl3-a1-s2 | 0 | 1→1 | 0/0 | 0 | 0 | 0 | 57 = 57 ✗ | 2603/434 = 2603/434 ✗ | 0/1302/0 |
| xor4-a0-s0 | 2 | 9→6 | 3/0 | 2 | 96 | 144 | 600 < 648 ✓ | 25982/1301 → 22024/1301 ✓ | 809/492/0 |
| xor4-a0-s1 | 5 | 22→10 | 12/4 | 10 | 400 | 576 | 1352 < 1528 ✓ | 15014/653 → 25473/1306 ✓ | 1303/3/0 |
| xor4-a0-s2 | 4 | 17→8 | 9/2 | 6 | 256 | 432 | 1000 < 1176 ✓ | 29277/1304 → 11647/652 ✓ | 1304/0/0 |
| xor4-a1-s0 | 6 | 40→13 | 27/12 | 11 | 448 | 1296 | 2024 < 2872 ✓ | 17648/655 → 5415/262 ✓ | 1310/0/0 |
| xor4-a1-s1 | 3 | 14→7 | 7/2 | 3 | 144 | 336 | 760 < 952 ✓ | 27111/1306 → 11729/653 ✓ | 739/567/0 |
| xor4-a1-s2 | 2 | 14→9 | 5/0 | 2 | 96 | 240 | 808 < 952 ✓ | 9856/435 → 23413/1305 ✓ | 1234/71/0 |

Cohort roll: byte all-in strictly smaller **18/24**; byte
structure-only **19/24** (convention-data); op strictly smaller
**19/24** — the structural cap realized EXACTLY on the op axis (all
19 line-hosting nets strictly cheaper); annotation bytes 5,648 vs
structure savings 12,288 (packed-variant annotation total 4,542,
co-reported); op savings units total 97,729 exact (ops and bytes NOT
commensurable, declared at L0 — never traded). The λ115
record-column reading: savings exactly 0 by construction (pieces are
partition-function-determined; the pieces identity (c) is asserted
per net) — convention-data, co-reported, never primary.

#### 12.3 The SUBDIVISION-OVERHEAD op-attribution census (headline)

Walk+glue (mul,add,cmp) total: **258,596** (exact). **Headline: the
eq-term/Δ∅ (subdivision-only) share = 6848641430963/9125221865760 ≈
0.7505 (75.05%); the kink-extent share = 2726993/50127840 ≈ 0.0544
(5.44%)** — the exact Fractions are the record (the merge-record
count-share remainders carry the denominators); div co-reported,
never folded — total div 726 exact (residual_eq 7043/21,
residual_kink 3247/21, l1 236; glue div 0). Walk layer (count-shares over W+1 prefix runs of the pinned
walk_cells_173, SITE deltas): residual_eq mul 140323/15, add
8300203/504, cmp 256109/90; residual_kink mul 66497/15, add
3917261/504, cmp 121981/90; residual_exc 0 (no exception sites — the
0/0 column is empty by measurement, not by omission); l1 mul 7,700,
add 13,028, cmp 2,381; other 0. Glue layer (per-adjacent-pair
_shared_segment SITE-delta measurements + the λ173 merge-record class
count-share remainder): residual_eq mul 1261650792221/17643780, add
1404653103323/35287560, cmp 127268091347/2352504; residual_kink cmp
507, mul/add 0 (kink-extent pairs never reach the merge machinery's
mul/add — they are enumerated and refused); l1_eq/l1_kink as in the
record; the adjacency re-derivation cross-checked per net against
the λ173 census column (asserted, no divergence). Reading: **the
subdivision overhead is overwhelmingly an eq-term phenomenon** —
~75% of the walk+glue op total serves segments that the atlas
representation needs only as storage lines (Δ∅ sites), while the
kink extents — the annotations' own object — cost ~5.4% of the same
total; the l1 class carries the remainder (~19.5%).

#### 12.4 F1 / F2 / F3

- **F1(a)** — the λ182 attribution record's F1 control reproduced
  per net (W, cells, ops_net, dead_units, P, M_box all byte-clean).
  **PASS.**
- **F1(b)** — the per-line certified site lists byte-matched
  field-by-field vs the frozen results-l182.json (excluding
  site_stage_sec, the declared timing-only exclusion; json.dumps
  without default=str) on all 24 nets before any atlas
  construction. **PASS.**
- **F1(c)** — pieces identity: partition-function rebuild, per-net
  n_pieces and term multisets equal (e.g. pwl3-a0-s0: 11 = 11). The
  λ115 record-column zero-savings datum follows. **PASS.**
- **F1(d)** — atlas values == S′ values on every query of every net
  (mism_b = 0/31,314 total queries). **PASS.**
- **F1(e)** — Q(net) regenerated + meta byte-matched vs
  results-l173.json q_counts; the per-query S′ (mul,add,cmp) column
  regenerated and byte-matched vs perq_totals['Sp'] on all 24 nets.
  **PASS.**
- **F1 extra controls** — walk_site and glue_site byte-asserted vs
  the λ173 record per net (the census's own denominators pinned to
  the frozen record). **PASS.**
- **F2** — the 312/137/0 diagonal BEFORE pricing: eq-term Δ∅ 312 /
  eq-term Δ≠∅ 0 / uneq-term Δ∅ 0 / uneq-term Δ≠∅ 137 / exceptions 0,
  reproduced per net and aggregated (the two_by_two byte-matchable
  cohort table). **PASS.**
- **F3** — the per-net battery (a)–(g): partition-function equality
  (mism_a 0), refinement consistency (mism_b 0), pieces identity,
  the 0-holes kink-extent rebuild (holes 0 over 137/137 sites, every
  site covered by its own line's extent; cov_ties recorded),
  boundary/dual checks (dual_bad 0, dual_val_bad 0), div_cf empty,
  the redundancy predicate (red_fired) recorded never load-bearing.
  **PASS — 0 holes, exactness retained.**

#### 12.5 Machine wrapper verdict (the l178 idiom)

Separate re-run invocation (`run` → results-l192-wrapper-rerun.json,
the registered record never overwritten) then `wrapper`:
**l192-wrapper.json = PASS** — 215 leaf diffs, **all 215
timing-class** (drift_f, drift_frozen, site_stage_sec, times), **0
non-timing**; registered record sha256 42a0772b… byte-unchanged
before and after; cost ledger isolation STRUCTURAL (no persistent
cost ledger in this pipeline, the frozen conversion precedent).

#### 12.6 The scan record (§8's plan, discharged this date;
#### scan-grade only, never load-bearing; no scan treated as
#### exhaustive)

- **Control probe FIRST: LIVE** — the standing control query
  ("hyperplane arrangement point location preprocessing trade-off")
  returned the point-location literature (Chazelle–Friedman,
  point location among hyperplanes; Opler–Valtr–Vu arrangements).
- **Mumford–Shah classical credit re-verified at source**: Kiefer,
  Storath & Weinmann, "An Efficient Algorithm for the Piecewise
  Affine-Linear Mumford-Shah Model" — "applying the piecewise
  constant Mumford-Shah model might lead to oversegmentation since
  spurious segments are produced at steeper slopes" (the genre home
  confirmed first-hand). **Delta declared**: spurious subdivision
  under a restricted *representation class* in a variational
  segmentation functional vs this lane's wall-STORAGE-driven
  full-line subdivision of an NN-derived exact atlas, per-site
  Δ_state measurement, per-line certified extents, priced at frozen
  byte/op conventions.
- **OpenBox (Chu, Hu, Hu, Wang, Pei — KDD 2018) MANDATORY first-hand
  read DONE** (KDD '18 proceedings page + arXiv 1802.06259 + the
  paper text): exact region representation — a PLNN transformed
  into a mathematically equivalent set of linear classifiers per
  convex polytope; owns the exact-region-representation /
  region-merging claim. **Delta declared**: OpenBox builds the exact
  region representation for *interpretability of predictions*; the
  atlas's per-line certified kink extents with Δ_state measurement
  on an NN-derived exact partition, priced at frozen byte/op
  conventions with an exactness rebuild, are a storage-pricing
  object OpenBox does not touch.
- **2611.07233 first-hand read DONE** (abstract level): "Neural
  Compression over Equivalence Classes: Exact Gauges and Functional
  Rate-Distortion" (Koike-Akino) — **the delta declared TWICE OVER**
  (the register's own instruction): (i) it is PARAMETER-side —
  gauge-search over exact function-preserving parameterizations to
  compress checkpoints (23.4% Zstandard); this lane is
  FUNCTION-side, no search, a measured extent annotation of a
  stored subdivision; (ii) its price axis is physical-compressor
  bytes on parameter vectors; this lane's axes are the declared
  region-encoding bytes + per-query (mul,add,cmp) op columns at
  record grade. Object-disjoint.
- **2611.21599 first-hand read DONE** (abstract level): "Hyperlyve:
  Parallelized Enumeration and Exact Lyapunov Stability
  Certification for Deep ReLU Networks" — the enumeration-cost
  genre: hyperplane-arrangement enumeration parallelized for
  certification throughput. **Delta declared**: enumeration as a
  verification cost to be *parallelized away* vs this lane's census
  that *measures and attributes* the subdivision ops by segment
  class as the registrable datum. Object-disjoint.
- **2–3 claim-phrased queries RUN**: "per-line extent annotation of
  stored exact partitions piecewise linear" (nearest: Sim-Piece,
  VLDB — PLA *approximation* storage reduction of time series,
  object-disjoint); "certified kink-extent storage pricing piecewise
  linear partition byte cost" (nearest returns: commercial storage
  pricing + OpenBox itself — nothing on extent-annotation pricing
  of exact stored partitions); "subdivision overhead operation
  attribution census stored partition structure neural network
  exact" (nearest: PUNN partition-of-unity interpretability,
  GNN-partitioning experimental comparisons, quantized-network
  verification — all object-disjoint). **Nothing subsuming found.**
- **§29 claim-phrased novelty re-audit**: the claim = a measured,
  priced, exactness-certified per-line kink-extent scoping of a
  stored exact wall atlas (annotations' savings measured on frozen
  byte/op axes with a 0-holes rebuild certificate). Verdict:
  nothing in the scan contradicts the claim's novelty at scan
  grade; the classical credits (Mumford–Shah genre home, OpenBox
  exact-region representation, 2611.07233 parameter-side gauge
  compression, 2611.21599 enumeration-cost genre) remain the
  nearest objects, each with its declared delta.

#### 12.7 Honest cost (l192-cost.json; nice 19, single foreground
#### process per stage)

Registered run: wall 211.1 s total = frame 210.4 s (the frozen
conversion inside frame, the λ182 idiom) of which the λ192 atlas
stage 14.4 s and the site stage 0.6 s. Wrapper re-run: 214 s
(its own full invocation) + wrapper compare < 1 s. Smokes: ~32 s.
**All-in ≈ 458 s wall ≈ 7.6 CPU-min ≤ the ≤ 10 CPU-min ceiling.**
exp-045 (PID 55101) never touched; verify-output.txt and other
lanes' files never opened or staged.

#### 12.8 Surprises + honest bring-up record

1. **The op axis realizes the structural cap EXACTLY**: all 19
   line-hosting nets are strictly cheaper on the op axis (19/24) —
   the maximal reachable count; the byte all-in axis lands one net
   under (18/24) on a single exact break-even (fold-a0-s1: the one
   merge's 48-B saving consumed exactly by its own 48-B extent
   annotation — 448 = 448, all-in equality, the honest per-net
   refusal datum).
2. **Per-query variance is real but tiny**: 2 nets have individual
   queries where the atlas is MORE expensive (fold-a1-s0: 30 queries;
   pwl3-a0-s2: 1 query) while their means are strictly smaller — the
   §2.2-declared binary-search path-length variance, recorded never
   shopped; no net has a greater mean.
3. **The census's headline is lopsided**: ~75% of the walk+glue
   (mul,add,cmp) total serves eq-term/Δ∅ segments (the pure
   subdivision overhead), ~5.4% serves the kink extents themselves —
   the annotations' object costs a small fraction of the overhead
   they annotate.
4. **Bring-up defects (4, all corrected + recorded, never silent)**:
   (0) one f-string replacement field spanning two adjacent string
   literals at the pre-commit syntax gate — collapsed to one
   literal; (1) site_reset/site_snap referenced bare but not
   re-exported — added to the marked import block; (2) SITE
   referenced bare — bound as the shared λ157 dict alias
   (site_reset mutates in place, verified at source, no
   reassignment); (3) atlas_census_glue read the λ173 merge
   records' wall via mr['wall'] — the records carry 'walls' (the
   wall-INDEX list), fixed to the λ173 record idiom mr['walls'][0]
   with the len==1 assert (λ173's own erratum-3 precedent). All
   four recorded in the executor commit 207b877; none touched the
   measured path after the smokes.
5. **The firing-prompt race-guard discrepancy, recorded as a dated
   note never a retro-edit**: the firing prompt instructed this
   lane's close to advance the marker to λ195/211; the W14-F
   COMBO-EPILOGUE lane closed 06:35:22 CET (BEFORE this lane's
   close) and consumed λ195/211 IN PLACE, its ledger note explicitly
   pre-instructing THIS close to advance past all three in-place
   labels (λ193/209, λ194/210, λ195/211) to **NEXT FREE λ196/212**
   — the tail's pre-instruction governs; the firing prompt's
   destination is superseded (it named the then-free successor,
   since consumed by the parallel lane). This lane's ledger
   amendment advances to λ196/212 per the tail.

ALL RESULTS PROVISIONAL §28 — the orchestrator adjudicates
first-hand from the machine records.

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~07:0x CET — λ192 CLOSED)

**ADJUDICATED ACCEPT — THE GRADED MIDDLE (neither bar fires), with
the register's ≥ 20/28 net-count clause measured ARITHMETICALLY
UNREACHABLE on the declared cohort — and the substantive finding is
the strongest of the wave: the extent-scoped atlas PAYS ON EVERY NET
THAT STRUCTURALLY CAN PAY.** The C-2 GHOST-CIRCUIT consummation
lands its real content: a priced, exactness-certified per-line
scoping of the stored atlas, certified on the op axis at the
structural maximum.

### First-hand verification (independent of the lane — pre-staged
### before the report arrived)

- **The structural cap verified at the record**: max_strictly_smaller
  = 19 (the five zero-line nets — bump-a0-s0, fold-a0-s0, fold-a1-s1,
  pwl3-a1-s0, pwl3-a1-s2, exactly the W13-C host-none datum
  recurring as a price-axis cap — can never be strictly smaller);
  the frozen numerator 20 exceeds the structural maximum 19; the
  lane's L0 note (skeleton §2.1, never a bar re-word) is the
  honest read. The literal /28 reading co-reported
  N/A-on-this-cohort.
- **The op axis realizes the cap EXACTLY — verified**: 19/24
  strictly cheaper (ALL line-hosting nets); byte all-in 18/24; byte
  struct-only 19/24 (the op/byte convention split recorded as
  convention-data, never shopped); the one all-in shortfall is
  fold-a0-s1's EXACT BREAK-EVEN verified at the record (bytes_Sp 448
  = bytes_atlas_all_in 448: the single merge's 48-B saving consumed
  by its own 48-B extent annotation; merges_done 1).
- **BAR-ATLAS-REFUSED verified not firing**: no exactness hole (0/137
  kink sites; the 312/137/0 diagonal reproduced; partition function,
  S′ refinement, pieces identity exact on all 24); the cost clause
  false cohort-level (annotations 5,648 B < savings 12,288 B);
  per-net level (a) exactly the 6 honest refusers (5 zero-line
  degenerate ties + the break-even).
- **The census headline verified at the record's own headline
  fields**: walk+glue (mul,add,cmp) total 258,596 exact; eq-term/
  Δ∅ share 6848641430963/9125221865760 ≈ 75.05% vs kink-extent
  2726993/50127840 ≈ 5.44%; div 726 co-reported never folded —
  **the subdivision overhead is overwhelmingly an eq-term
  phenomenon; the annotations' own object costs a small fraction
  of it.** The glue-side kink class carries only 507 cmp ops (no
  mul/add).
- **F1(a)–(e) PASS verified**: the per-line site lists byte-matched
  vs results-l182.json on all 24 nets BEFORE any atlas construction;
  Q(net) + the per-query S′ column byte-matched vs the λ173 record;
  walk_site/glue_site byte-asserts. F2 PASS (the diagonal before
  pricing); F3 PASS (0 holes, dual checks).
- **Wrapper PASS verified** (pre-staged): 215 leaf diffs ALL
  timing-class, 0 non-timing; registered sha 42a0772b… byte-unchanged.
- **The race guard's superseded-instruction handling verified**: the
  firing prompt's "advance to λ195/211" was superseded by W14-F's
  in-place consumption (06:35:22) — the lane recorded the dated note,
  consumed λ192/208 ONLY, and advanced past all three in-place
  labels per the tail's pre-instruction to λ196/212 (verified at the
  tail: NEXT FREE λ196/212). The four bring-up defects corrected +
  recorded never silent; the λ173 merge-record idiom adopted per
  λ173's own erratum-3 precedent.
- **Cost honest**: ≈ 458 s wall ≈ 7.6 CPU-min of ≤ 10, nice 19.

### The adjudicated governing statement

The C-2 GHOST-CIRCUIT question is answered at the graded middle: the
ghost-wall phenomenon is subdivision-level (λ182) AND the
extent-scoped atlas is STRICTLY CHEAPER on the op axis on every net
that hosts residual lines (19/19 — the structural cap realized
exactly), with exactness certified end-to-end (0 holes; the partition
function byte-exact); the storage-spuriousness reading dies twice
over — the lines are not globally inert, and the priced per-line
scoping PAYS wherever it structurally can. The register's ≥ 20/28
threshold was drafted against the 28 primaries while the atlas cohort
is the 24 trained nets (5 line-free): the PAYS net-count clause was
arithmetically unreachable as frozen — the lane's L0 cap note +
this adjudication are the record; the frozen bar text stands (§27).
The subdivision-overhead census: 75.05% of walk+glue ops serve the
eq-term/Δ∅ subdivision segments; 5.44% serve the kink extents — the
subdivision overhead is an EQ-TERM phenomenon, and the extents
price it down wherever they can.

### Disposition

PORTFOLIO dated entry + the register's dated note + STATE window
landed by the orchestrator. Ledger: λ192/208 consumed singly
(df18003), the marker advanced past the three in-place labels
(λ193/209, λ194/210, λ195/211) to λ196/212 (W14-G's held label —
its close branch (a) now LIVE). Lane CLOSED.
