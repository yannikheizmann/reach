# λ184 (unit 200) — C-5 DECORATION-ANATOMY: the H007 residue decomposed
# into arrangement + per-line kink-extent + residual-coefficient parts
# under TWO declared codes

Status: WRITE-FIRST SKELETON (preregistration) — committed + pushed
BEFORE any implementation or measurement. Stamp rule: every dated layer
below carries a clock-read `date` output copied at compose time (the
timestamp-erratum binding rule).

Skeleton stamp (clock-read): **Sun Nov 22 05:00:30 CET 2026**

Lane: C-5 DECORATION-ANATOMY, fired per the wave-13 register §C-5
(audits/lambda179-wave13-register/report.md, table row l.165, ADJUDICATED
"then C-1, C-5") — this lane's held label **λ184 / unit 200**
(184+16=200 ✓). Minutes-class, write-first, ≤ 10 CPU-min, nice 19.
ALL PROVISIONAL §28 — the orchestrator adjudicates from the machine
records.

---

## §0 The binding inputs, re-verified first-hand BEFORE this freeze

1. **The register row (l.165, read IN FULL at the frozen record).**
   Object (VERBATIM): "H007's 0.747832-bit residue (6.4923%) decomposed
   into arrangement + per-line kink-extent (the λ134 sidecar) +
   residual-coefficient parts under TWO declared codes". Bars (VERBATIM,
   both-way, transcribed UNCHANGED in §2). Falsifier (VERBATIM): "F3
   splits identity reconciliation (535 = 6,399 − 5,864) BEFORE any
   entropy arithmetic. **Cost ceiling: ≤ 10 CPU-min.**"
2. **The grounding datum, re-verified at source this session
   (first-hand):** experiments/exp-043-h007-decoration-gap/results/
   exp043-results.json carries `gap_bits` **0.7478324559906504**,
   `gap_frac_of_H_func` **0.06492231756090583**, `H_func`
   **11.51888108875786**, `H_arr` **10.77104863276721**,
   `distinct_arr` **6,399**, `split_arr_classes` **535**,
   `distinct_func` **8,008**, `survivors` 10,000, `skips` {} (the full
   10k built clean), the recorded split-size distribution, and the five
   minimal-pair exhibits. The λ144 second-hand identity re-verified at
   audits/lambda144-exp043-second-hand/report.md §Duty 5: **8,008 −
   2,144 = 6,399 − 535 = 5,864** (Σ split-class size×count = 2,144 func
   classes live in split arr classes; non-split arr classes ==
   singleton-func arr classes = 5,864). The column
   (results/postrepair-func-column-exp043.json) re-verified file-side:
   10,000 rows, 8,008 distinct func keys, no nulls, n = 1..10000
   contiguous; H over its net-ordered counter reproduces the recorded
   H_func **bit-exact** (Δ 0.0); singleton frac func 0.9672827172827173
   reproduced; the exhibit-1 arr key reproduced byte-exact from the
   recorded walls by the H007 sha convention.
3. **The λ134 sidecar convention, pinned at its record** (read
   first-hand at audits/lambda134-wallkey-kv/report.md §L2 + the
   machinery kv_probe.py): per net, per wall, per subsegment — the exact
   subsegment range and the two-sided gradient jump (sidecar pieces
   `[[u, v, d0, d1], ...]`); **functional ⟺ ∃ subsegment with nonzero
   gradient difference**; the candidate inventory = L1 unit walls +
   per-L1-state live-reader mask lines, canonicalized, norm_line-deduped;
   subsegments = the box-clipped line segments split at inventory
   crossings. MACHINE-RECORD NOTE (declared, never silent): the machine
   convention pins the CENSUS box **[-4,4]² fixed** (kv_probe.py `M_BOX =
   F(4)`, the census's own box, base_rate_census.py l.87), not a per-net
   certified box; this lane follows the machine record. The committed
   sidecar file covers the 8,821-net clean denominator ONLY — a
   different sub-cohort — so this lane RECOMPUTES the per-net structure
   from the parameters via the λ134 machinery (kv_census) for ALL 10,000
   nets; the sidecar stands as the convention's frozen record, never as
   this lane's data source.
4. **The residue semantics.** gap = H_func − H_arr is the conditional
   decoration entropy H(F | A): func_key refines arr_key (same func ⟹
   same arr, the registered falsifier-B PASS over all 10k), so
   H(F,A) = H(F) and the chain rule gives H(F|A) = H(F) − H(A) = the
   registered 0.7478324559906504 bits. Every part below is a term of a
   chain-rule decomposition of exactly this quantity.
5. **Pre-freeze grounding smoke (recorded; the H007 prereg's own
   precondition class):** 60 nets rebuilt from LCG(20261120) via the
   REGISTERED route (machinery loaded through run_fd27 exactly as the
   executor pins; net_at/lcg/sha copied verbatim from run_exp043.py) —
   **60/60 sha(region) == the column func key** (the construction
   verified); per-net full build ≈ 0.100 s (6.02 s / 60); cProfile over
   40 nets: ≈ 98% of build time is `dim2d` calls; the tropical f_B
   cross-check inside reps.build ≈ 28% and the dense-table pass ≈ 40%
   are BOTH after the wall collection and skippable for a walls-only
   route. A full first-member economy of 8,008 full builds would be
   ≈ 800 CPU-s — OVER the ceiling; the walls-only route below is the
   declared cost-fitting design, with a hard abort gate.

---

## §1 THE OBJECT

Decompose H007's registered decoration residue
R := H(F) − H(A) = **0.7478324559906504 bits (6.4923% of H_func)** into
three named parts — **arrangement + per-line kink-extent (the λ134
sidecar convention) + residual-coefficient** — under TWO declared codes
frozen here at L0, BEFORE any decomposition arithmetic.

### §1.1 The per-net variables (shared by both codes; all exact)

- **F** — the registered func key: the frozen postrepair column's
  per-net key (the authoritative func identity; this lane re-verifies it
  per built first-member by sha(region) equality — §4 F1(iii)).
- **A** — the registered H007 arrangement key: sha256 of the sorted
  `[[str(a), str(b), str(c)]]` walls-only tuple over the region's
  canonical wall set (the run_exp043.py convention VERBATIM). Computed
  per FUNC CLASS by a first-member walls-only build (§3), propagated to
  every class member by the registered refinement invariant (same func
  ⟹ same arr; the registered run's falsifier-B PASS + this lane's spot
  re-verification §4 F1(iii)).
- **S** — the per-line kink-site arrangement (the λ134 sidecar's
  subsegment structure): per net, over the net's κ_v FUNCTIONAL lines
  in the κ_v census's canonical sorted order, the per-line ordered
  boundary sequence of the recorded subsegment segmentation (the
  sidecar's own pieces' [u, v] chain: [t_0, t_1, …, t_k], exact
  Fractions in the machinery's own parametrization) — the kink-site
  positions along each functional line, box-clipped at the census box.
- **X** — the per-line kink-extent (the λ134 sidecar convention
  VERBATIM): per net, over the same functional lines in the same order,
  the per-line ordered live/dead flag list over the same subsegments:
  flag_j = 1 iff the recorded two-sided gradient jump (d0, d1) ≠
  (0, 0), else 0. (S carries the subsegment STRUCTURE; X carries the
  live/dead CONTENT; the jump VALUES themselves are deliberately NOT in
  either — they belong to the coefficient residual.)

S and X are NET-level variables (functions of the net's parameters via
the λ134 machinery), NOT func-class-measurable: the register's object
names the λ134 sidecar, whose parametrization is box-relative; this is
declared, and it is exactly why the decomposition conditions on (A, S,
X) rather than refining F — the information arithmetic in §2 is valid
for arbitrary net-level variables.

### §1.2 Key conventions (exact)

S-key := sha256 of the canonical JSON of S's content; X-key likewise;
A-key and F-key as registered. All Fractions serialized via
`default=str` (the executor's own sha convention). S-key and X-key are
computed from content that includes the per-line canonical line triples
(the κ_v census's norm_line string form — a REPRESENTATION convention
distinct from A's raw canonical_line form; both are deterministic
per-net functions, which is all the arithmetic requires; the delta is
declared and never conflated).

---

## §2 THE TWO CODES (frozen at L0, BEFORE any decomposition)

Chain rule (valid for arbitrary net-level S, X; every part
information-theoretically non-negative; the parts telescope to H(F|A)
EXACTLY in real arithmetic):

H(F|A) = I(F; S|A) + I(F; X|A,S) + H(F|A,S,X)
       = I(F; X|A) + I(F; S|A,X) + H(F|A,S,X).

**CODE-AF (arrangement-first):**
- arrangement part := I(F; S | A) = H(S|A) − H(S|A,F)
- extent part := I(F; X | A, S) = H(X|A,S) − H(X|A,S,F)
- coefficient part := H(F | A, S, X) = H(A,S,X,F) − H(A,S,X)

**CODE-EF (extent-first):**
- extent part := I(F; X | A) = H(X|A) − H(X|A,F)
- arrangement part := I(F; S | A, X) = H(S|A,X) − H(S|A,X,F)
- coefficient part := H(F | A, S, X) — IDENTICAL to CODE-AF's (the
  shared terminus; a built-in cross-check on the machinery).

**Exact-entropy conventions (re-derived at source):** every H is
Shannon base-2 over exact integer class counts of the 10,000-net
distribution, computed by the executor's own H function VERBATIM
(run_exp043.py l.94-98: `-sum((c/tot) * math.log2(c/tot) for c in
counter.values())`); every counter is built in net order n = 1..10000
(insertion order = first-encounter, matching the registered run's
construction) so H(F) and H(A) reproduce the recorded values
BIT-EXACT. The parts are float differences of these entropies — the
declared float convention (the λ144 F3 class): reconciliation gates at
≤ 1e-9, expected ~1e-15; non-negativity asserted at ≥ −1e-9 with exact
values reported. Where the conventions admit exactness (all class
counts, support sizes, the splits identity, the reconciliation of
distinct counts) the arithmetic is integer/Fraction-exact.

**THE BARS (frozen VERBATIM from the register row l.165; read both
ways, never shopped):**

> **BAR-EXTENT-DOMINANT** iff the extent part ≥ 50% of the residue
> under BOTH codes; **BAR-COEFFICIENT-DOMINANT** iff < 20% under both;
> disagreement = convention-data (registered, headline dies honestly).

Both bars are read over the exact reported parts under each code; if
the two codes disagree on a dominance reading, the disagreement is
registered as convention-data and NO headline is claimed.

---

## §3 THE MACHINERY (declared before implementation)

1. **The registered route:** machinery loaded via run_fd27 (rp, reps —
   exactly as run_exp043.py and the λ144 second hand pin); lcg, net_at,
   sha, H copied VERBATIM from run_exp043.py; probe_pair87.py,
   l78-fg-p1-verify.py, l78-fg-p1-verify2.py NEVER imported (asserted
   at every stage end).
2. **The walls-only first-member pass (the A source):** per net n in
   order, look up F(n) in the column; if F(n)'s class is already built,
   SKIP (no build); else run the walls-only build: the
   cells/enumeration + adjacency + wall-collection passes of
   reps.build (reps.py l.249-448) COPIED VERBATIM into this lane's
   driver (the λ134 copy-verbatim idiom; every copied piece's line
   references declared in the driver's docstring), TRUNCATED BEFORE the
   pieces/terms/table passes and the tropical cross-check (the wall set
   is fully determined before them; the registered run's zero skips
   means the R3 completeness check passed on every net). The arr key =
   the H007 convention over the resulting wall set. 8,008 first-member
   builds expected. **Hard cost gate:** if the live projection of the
   pass exceeds 500 CPU-s, ABORT + record (never blow the ceiling
   silently); the pre-freeze projection from the profile fractions is
   ≈ 250-330 CPU-s.
3. **The κ_v pass (the S/X source):** kv_census (the λ134 machinery,
   copied VERBATIM from audits/lambda134-wallkey-kv/kv_probe.py with
   line refs declared; the census box M_BOX = F(4) pinned) run per net
   over ALL 10,000 nets from the LCG stream; S and X extracted from the
   functional lines' recorded pieces (§1.1). Continuity self-checks
   asserted per subsegment (the machinery's own F1-class assert).
4. **The spot verification battery (F1(iii)):** a stratified subsample
   (every 100th net, 100 nets, PLUS the five exhibit-pair nets 70, 125,
   306, 986, 705, 1209, 93, 167, 171, 922, PLUS members of the largest
   func class): FULL reps.build per spot net; assert (a) the walls-only
   route's wall set == region["walls"] byte-exact; (b) the derived arr
   key == the full build's arr key; (c) sha(region) == the column func
   key; (d) for the exhibit nets: the arr key == the recorded exhibit
   arr key and the walls == the recorded exhibit walls. Multi-member
   class spot-check: build ≥ 2 members of the largest func class and of
   two split classes; assert identical regions (the refinement
   invariant re-verified spot-wise).
5. **The decomposition pass:** counters for F, A, (A,S), (A,S,F),
   (A,S,X), (A,S,X,F), (A,X), (A,X,F), X, (X,F), S, (S,F) over the
   10,000 nets (all via the class maps + κ_v outputs); F3 FIRST (§5);
   then the entropies; then the parts under both codes; then the bar
   reads.

---

## §4 Falsifiers + controls (frozen)

- **F1 (the H007 grounding re-derivation):** gap_bits/gap_frac
  re-verified at exp043-results.json in-script BEFORE any arithmetic;
  H_func and H_arr reproduced BIT-EXACT (Δ 0.0 expected; tolerance 1e-9
  the λ144 F3 class); gap == 0.7478324559906504 bit-exact;
  distinct_arr == 6,399; the derived split census (535 classes, the
  full recorded size distribution, largest 24) reproduced EXACTLY from
  this lane's own arr keys + the column; singleton_frac_arr reproduced
  (0.913736521331458, arithmetic route per λ144 duty 4); the
  reconciliation of Σ parts to the gap under BOTH codes ≤ 1e-9 —
  **bookkeeping that loses or invents bits KILLS.**
- **F2 (the two-code independence discipline):** both codes' arithmetic
  chains from the frozen definitions to the reported parts, each part's
  formula hard-coded from §2 (never recomputed by a shared helper that
  could couple the codes beyond the shared definitions); each part
  non-negative (≥ −1e-9, exact values reported); parts summing to the
  residue EXACTLY under each code (the float convention declared);
  support-size monotonicity asserted (each conditioning refines);
  disagreement between codes = convention-data, registered, never
  adjudicated by preference.
- **F3 (splits identity, BEFORE any entropy arithmetic):** from THIS
  LANE's derived data — 535 == 6,399 − 5,864 AND 5,864 == 8,008 − 2,144
  (Σ size×count over the derived split distribution) — exact integers;
  any divergence: STOP before any H arithmetic, record, fail loud.
- **Machine wrapper verdict REQUIRED:** snapshot (sha256 of every
  registered record) → a fresh nice-19 re-run of the FULL registered
  stage into a temp path → byte-compare normalized on timing fields
  ONLY (every leaf diff must be timing-class; ZERO non-timing diffs)
  → the registered record re-hashed byte-unchanged (the sha equality IS
  the restore verification) → any persistent cost ledger ISOLATED on
  the re-run (snapshot + remove → fresh → restore byte-exact + sha, the
  λ172/λ178 pattern). Wrapper cost recorded as post-registration
  verification compute (the λ177/λ180 precedent), never inside the
  registered ceiling.

---

## §5 Cost plan (honesty vs the ≤ 10 CPU-min ceiling)

Registered-run budget: walls-only pass ≈ 250-330 s + κ_v pass ≈ 15-40 s
+ spot battery ≈ 15-25 s + decomposition/arithmetic ≈ 1-2 s ≈ **4-7
CPU-min total**, single process, nice 19. Hard abort gate at 500 CPU-s
live-projected. The wrapper re-run (comparable cost) recorded
separately as post-registration verification compute per the λ177/λ180
precedent, with the all-in figure ALSO reported honestly. Pre-freeze
grounding spend (the 60-net smoke 6.0 s + the 40-net profile 12.2 s +
file-side checks) ≈ 0.4 CPU-min, recorded. exp-045 (H009, PID 55101)
NEVER touched, never relaunched, never screened against as if free
(read-only process-table check only).

---

## §6 The mandatory scan (plan; the layer itself lands as a dated layer
## after this skeleton, BEFORE the registered run)

Control probe FIRST (the standing control query), then the register's
targeted query VERBATIM — "information decomposition entropy gap
arrangement versus coefficients piecewise linear model complexity
residual analysis 2026" — and the GID line 2607.02943 read first-hand
at abstract level with the delta declared (the register flags it a
DIFFERENT object; this lane verifies that reading). Websearch flaky:
failures recorded, never silent; everything scan-grade only, never
load-bearing.

---

## §7 The ledger plan + the race guard (binding)

The marker at this lane's opening reads **NEXT FREE λ182 / unit 198**,
held by the IN-FLIGHT W13-C GHOST LINE COVERAGE lane (λ183/199 was
consumed IN PLACE by the closed C-1 lane's note — the marker did not
move; both read first-hand at the ledger tail this session). At THIS
lane's close, ONE dated CRITIC-PROTOCOL amendment consuming **λ184 /
unit 200** (184+16=200 ✓): the tail is RE-READ IN FULL before EVERY
commit (the race-guard); if W13-C's amendment has landed (consuming
λ182/198 and advancing the marker), this lane consumes λ184/200
advancing the marker past it in correct order; if NOT, this lane
records its consumption as a held-label note WITHOUT moving the marker
backward (never double-consume; appends only; any discrepancy a dated
note reconciling the λ182/λ183/λ184 interleavings). audits/lambda182-*/
(the in-flight W13-C lane) is NEVER opened by this lane (status read at
the ledger tail + git log + the working tree only, never depended on,
never screened against as if free).

## §8 Hygiene (binding)

exp-045-*/ never touched; closed lanes read-only for substrate joins
only (λ134's kv_probe.py, λ144's report, exp-043's frozen results, the
column — all read-only, never modified, never staged); the untracked
verify-output.txt NEVER staged; targeted git adds only; push after
every commit; this lane's own files live in audits/lambda184-*/
exclusively. ALL PROVISIONAL §28.

---

*Sections §9 (the dated scan layer), §10 (the dated results layer),
§11 (the wrapper verdict), §12 (the honest close record) land as dated
layers below as the lane progresses; the bar read both ways with the
per-part decomposition under EACH code is delivered at §10/§12.*

---

## §9 DATED SCAN LAYER (stamp: clock-read "Sun Nov 22 05:01:07 CET
## 2026" at compose; the scan ran 05:00:40–05:01:07 CET; scan-grade only,
## never load-bearing)

**Provenance:** the websearch integration was LIVE this session. The
control probe ran FIRST (the standing control query "hyperplane
arrangement point location preprocessing trade-off"): LIVE, returned
the expected classical control class (Chazelle–Friedman point location;
Meiser; cuttings; the Ezra–Har-Peled–Kaplan–Sharir VC/combinatorial-
dimension decomposition of Meiser's algorithm; the linear-decision-tree
point-location line) — the search layer is functioning.

**The register's targeted query, re-run VERBATIM** — "information
decomposition entropy gap arrangement versus coefficients piecewise
linear model complexity residual analysis 2026" — the nothing-found
reading is **RE-VERIFIED with ONE genre-neighbour addition**:

- **arXiv:2610.36864 — "Intrinsic Information-Theoretic Analysis of
  ReLU Nets" (Oct 27 2026), READ FIRST-HAND at abstract + method level
  via the live search result.** The nearest genre neighbour found by
  this lane. Their object: a decomposition of the TASK mutual
  information I(Y;T) for CPWL networks over DATA samples into routing
  information I(Y;Π) (the input-space region partition) +
  within-region information I(Y;T|Π) − routing loss I(Y;Π|T), with a
  functional-equivalence quotient merging regions implementing the same
  linear operator. **Declared delta (first-hand):** their variables are
  (Y, X, Π, T) over data samples and their quantity is task
  information; this lane's variables are (F, A, S, X) over the frozen
  PARAMETER ENSEMBLE and its quantity is the function-identity
  decoration residue H(F|A) = 0.747832 bits; their partition Π is the
  activation-region partition over inputs; this lane's A is the
  functional-wall arrangement (a registered, distinct convention); their
  parts are routing/within-region/routing-loss; this lane's parts are
  arrangement (kink-site)/kink-extent (the λ134 sidecar
  convention)/residual-coefficient; no wall-arrangement key, no
  per-line kink-extent sidecar, no parameter-ensemble residue appears
  anywhere in their framework. SHARED: the chain-rule-decomposition
  idiom (they chain-rule I(Y;Π,T) two ways; this lane chain-rules
  H(F|A,S,X) two ways — the same mathematical culture, the reason this
  is a genre note and not a novelty threat at this lane's measurement
  level). Object-disjoint at every level; recorded as the genre credit.
- **arXiv:2607.02943 — the GID line, READ FIRST-HAND at abstract
  level** (webfetch of the arXiv abs page, verbatim above in the
  session record): "Geometric Information Decomposition for Weighted
  Empirical Measures on the Sphere" — nested maximum-entropy
  projections (vMF/Fisher-Bingham) for DIRECTIONAL data; the
  decomposition gaps are entropy reductions from successive spherical
  feature-moment fits. **The register's "a DIFFERENT object" reading is
  VERIFIED first-hand**: directional statistics on the sphere shares
  only the words "information decomposition" with this lane; zero
  overlap at object, variable, or mechanism level.
- The rest of the query's returns (the PID review 2603.06678; the
  mixture-entropy gap identities 2602.15303; the FID first-principles
  line 2509.18522; the CPWL difference-of-convex decomposition-polyhedra
  paper; the atomistic CPD residual line): all generic-PID or
  unrelated — nothing measures a NN decoration residue, and nothing
  decomposes an ensemble entropy gap into arrangement/extent/coefficient
  parts.
- **NO subsuming anticipation found on this surface**: nothing on
  NN-decoration entropy decompositions; nothing on function-identity
  residues beyond a wall arrangement over a parameter ensemble;
  nothing on per-line kink-extent conventions in an information
  decomposition. NO scan is treated as exhaustive (the standing rule).

---

## §10 DATED RESULTS LAYER (stamp: clock-read "Sun Nov 22 05:06:56 CET
## 2026" at compose; the registered run ran ~05:03:35–05:06:30 CET,
## nice 19, single process; machine record results-l184.json + the run
## log l184-run-log.txt, both in this directory)

**§10.0 The defect first invocation, recorded never silent (the
PRODUCTION-PATH spirit, display-class):** the driver's stage-0
exhibit-net assertion hand-wrote the expected net list in non-sorted
order; the very first invocation FAILED at stage 0 (exit 1) at
`exhibit_nets == [...]` — after the grounding file reads, BEFORE any
build, any κ_v call, or any entropy arithmetic (zero measurement
compute spent; the machinery import alone, ~0.1 s). Fixed (the
correctly sorted `[70, 93, 125, 167, 171, 306, 705, 922, 986, 1209]`),
relaunched, registered. A second stamp erratum, same class: the
cost-ledger backfill line first written with a FUTURE timestamp
(05:07:30 vs the clock's 05:06:53); corrected PRE-commit (clock-read
05:06:56 CET) and disclosed here. Both are recorded, never silent.

**§10.1 The registered run (the machine record IS the evidence).**
Driver `l184_driver.py` (copy-verbatim provenance in its docstring:
run_exp043.py l.82-106; reps.py l.252-448 truncated at l.448 — the
pieces/table passes and the tropical f_B cross-check skipped; kv_probe
l.62-341; machinery loaded through run_fd27; probe_pair87.py /
l78-fg-p1-verify*.py NEVER imported — asserted at every stage end,
held). exp-045 (PID 55101, alive at the read-only pre-launch ps check,
elapsed 06:36:41) NEVER touched. Stage 0 re-verified every frozen
grounding literal IN-SCRIPT before any arithmetic (all 13 grounding
checks true, incl. the recorded splits identity). Then:

- **Walls-only first-member pass:** 8,008 first-member walls-only
  builds (exactly the registered func-class census; the class map is
  complete), **144.37 CPU-s** — 18.0 ms/build, 5.4× UNDER the
  skeleton's 250-330 s projection; the 500-CPU-s hard abort gate never
  approached (live projection peaked early-build ≈ 121 s at the
  1,000-net mark from 15.2 s measured, monotone decreasing after).
  Refinement invariant holds by construction (one arr key per func
  class) AND spot-wise against FULL builds (§10.4).
- **κ_v pass (S/X source):** all 10,000 nets from the LCG stream,
  **8.36 CPU-s**; 26,220 functional lines, 79,944 subsegments; the
  per-subsegment continuity self-check (kv_census's own F1-class
  assert) held on every subsegment of every net (a failure would have
  raised). Functional-line count hist {0: 1,727, 1: 1,522, 2: 1,804,
  3: 1,647, 4: 1,305, 5: 1,294, 6: 475, 7: 199, 8: 27}.
- **F3 FIRST — the splits identity from THIS LANE's derived keys,
  BEFORE any entropy arithmetic (all exact integers):** derived
  distinct arr **6,399**; derived split classes **535 = 6,399 − 5,864**
  ✓; derived Σ size×count over the split distribution **2,144 =
  8,008 − 5,864** ✓; the derived split-size distribution EQUALS the
  recorded distribution entry-for-entry; largest split carries 24
  funcs ✓. F3 PASS — no divergence, entropy arithmetic proceeded.
- **The spot verification battery (F1(iii)):** 110 spot nets (every
  100th net + the 10 exhibit nets), FULL reps.build per spot net,
  **19.52 CPU-s**, every check passed on every net: (a) the
  walls-only route's wall set == region["walls"] byte-exact (110/110);
  (b) the derived arr key == the full build's arr key (110/110);
  (c) sha(region) == the column func key (110/110); (d) the 10 exhibit
  nets: arr key == the recorded exhibit arr key AND walls == the
  recorded exhibit walls (10/10). Multi-member refinement
  re-verification: the largest func class (1,543 members; nets 7, 14
  built fully) — regions IDENTICAL; two split arr classes (each
  hosting a 2-member func class; nets 1196/1481 and 306/1888) —
  regions IDENTICAL within each func class.
- **F1 (bit-exact grounding):** H_func lane 11.51888108875786,
  Δ vs recorded **0.0**; H_arr lane 10.77104863276721, Δ **0.0**;
  gap lane == 0.7478324559906504 **bit-exact**; distinct_arr 6,399,
  distinct_func 8,008; singleton_frac_func 0.9672827172827173 and
  singleton_frac_arr 0.913736521331458 both reproduced exactly.
- **F2 (two-code independence):** all support sizes monotone under
  every declared refinement chain (A 6,399 ≤ AS 7,437 ≤ ASX 7,441 ≤
  ASXF 8,257; A ≤ AX 6,929 ≤ AXF 8,174 ≤ ASXF; F 8,008 ≤ AF 8,008 ≤
  ASF 8,257 ≤ ASXF); every part non-negative under both codes; the
  parts sum to the residue with Δ **exactly 0.0** under BOTH codes;
  the shared terminus H(F|A,S,X) IDENTICAL under both codes
  (0.36231686905541416, the built-in machinery cross-check).

**§10.2 THE DECOMPOSITION — H007's 0.7478324559906504-bit decoration
residue, per part, under EACH frozen code (bits; shares of R):**

| part | CODE-AF (arrangement-first) | CODE-EF (extent-first) |
|---|---|---|
| arrangement | I(F;S\|A) = **0.38471558693523633** (51.444%) | I(F;S\|A,X) = **0.15646965095652554** (20.923%) |
| kink-extent | I(F;X\|A,S) = **0.0007999999999999119** (0.107%) | I(F;X\|A) = **0.2290459359787107** (30.628%) |
| residual-coefficient | H(F\|A,S,X) = **0.36231686905541416** (48.449%) | H(F\|A,S,X) = **0.36231686905541416** (48.449%) |
| **sum** | **0.7478324559906504** (Δ 0.0) | **0.7478324559906504** (Δ 0.0) |

**§10.3 THE BARS, read BOTH WAYS (frozen VERBATIM at §2, never
shopped):** **BAR-EXTENT-DOMINANT does NOT fire** — the extent part is
0.107% of the residue under CODE-AF and 30.628% under CODE-EF, both
< 50%. **BAR-COEFFICIENT-DOMINANT does NOT fire** — the coefficient
part is 48.449% ≥ 20% under both codes (the terminus is shared, so the
reading is automatically consistent). The two codes AGREE on the
extent-dominance reading (both below 50%) — no convention-data
disagreement ON THE BAR READ; **the verdict is the graded middle:
NEITHER BAR, no headline claimed.** Two honest observations,
registered as convention-data (non-blocking, both-way):

1. The arrangement↔extent SPLIT is strongly convention-dependent
   (extent 0.0008 bits under CODE-AF vs 0.2290 bits under CODE-EF —
   the live/dead kink flags X are nearly determined once the kink-site
   chain S is known given A, but carry real information given A alone).
   The BAR READ survives this: neither code brings the extent part to
   50%, so the graded middle is robust to the convention.
2. Under CODE-AF the ARRANGEMENT part alone crosses 50% (51.444%) —
   but the register carries NO arrangement bar, and the reading would
   be convention-data anyway (CODE-EF reads arrangement at 20.923%);
   no arrangement-dominance headline is claimed. The one
   convention-INVARIANT part is the residual-coefficient terminus:
   0.3623 bits = 48.4% of the residue under BOTH codes — nearly half
   the decoration residue is NOT arrangement and NOT kink-extent
   under either code; it is the coefficient residual.

**§10.4 COST HONESTY.** Registered run **174.79 CPU-s = 2.91 CPU-min
of the ≤ 10 CPU-min ceiling** (walls 144.37 + κ_v 8.36 + battery 19.52
+ decomposition 2.53; wall 175.1 s; the ledger cost-ledger-l184.jsonl
carries the registered line + the dated pre-freeze backfill ≈ 0.4
CPU-min from the skeleton §5). The wrapper re-run (§11) lands as
post-registration verification compute per the λ177/λ180 precedent and
is reported separately, never inside the ceiling.

**Race-guard state at this layer (re-read in full immediately before
this commit):** W13-C (λ182/198) closed IN FLIGHT of this lane — its
amendment 2c502c8 (05:02:01 CET) consumed λ182/198 singly, advanced
PAST the consumed-in-place λ183/199 and landed **NEXT FREE: λ184/200
at THIS lane's own held label** ("it consumes at its own close → NEXT
FREE λ185/201"). This is exactly the skeleton §7 branch ("if W13-C's
amendment has landed, this lane consumes λ184/200 advancing the
marker past it in correct order"); no discrepancy note required. This
lane's single dated amendment at close consumes λ184/200 → NEXT FREE
λ185/201 (185+16=201 ✓). audits/lambda182-*/ was NEVER opened by this
lane (status read at the ledger tail + git log only; its outcome —
BAR-GHOSTS-LOCAL-ONLY, ghost walls subdivision-level — read at the
ledger tail, never depended on, never screened against as if free).

---

## §11 DATED WRAPPER VERDICT LAYER (stamp: clock-read "2026-11-22
## 05:13:30 CET" at compose; the second re-run ended 05:13:27 CET per
## its isolated ledger line)

**MACHINE WRAPPER VERDICT: PASS** (l184-wrapper.json, the machine
record; the λ172/λ178 pattern, skeleton §4 executed in full):

1. **SNAPSHOT:** registered record results-l184.json sha256
   **7fcf7f46304bfb46cc5148cf4fe1f2453c6ae10b7ae4bfe30bf43492a413273a**.
2. **LEDGER ISOLATION:** the persistent cost ledger
   (cost-ledger-l184.jsonl, sha ac24af61…) snapshotted + REMOVED before
   the re-run; the re-run produced a FRESH isolated ledger (its own
   line preserved inside the verdict record — cost honesty, never
   lost); the original restored BYTE-EXACT + sha-verified after.
3. **FRESH RE-RUN of the FULL registered stage** (nice 19, temp path
   results-l184-rerun.json inside the lane directory): completed clean,
   **173.92 CPU-s (first re-run) and 176.11 CPU-s (second re-run — see
   the defect note)** — the registered 174.79 CPU-s reproduced within
   timing-class noise both times; every entropy, part, share, bar,
   F1/F2/F3 datum and battery outcome IDENTICAL.
4. **BYTE-COMPARE normalized on timing fields ONLY:** 7 leaf diffs,
   **ALL timing-class** (walls_cpu_s 144.37→145.53 / kv_cpu_s
   8.36→8.41 / battery_cpu_s 19.52→19.64 / decomp 2.53→2.54 /
   total_cpu_s 174.79→176.11 / wall_s / within_ceiling), **0 non-timing
   diffs** among measurement leaves. ONE declared normalization,
   disclosed never silent: the driver stamps a run-IDENTITY "stage"
   label into the record ("registered-run" vs "wrapper-rerun") — a
   wrapper bookkeeping field, never measurement content; its diff is
   declared-and-normalized in the verdict record (the raw
   label-included comparison is preserved there as evidence).
5. **RESTORE VERIFICATION:** the registered record re-hashed AFTER the
   re-runs — byte-UNCHANGED (sha equality IS the restore verification;
   the re-runs wrote only to the temp path); the ledger restored
   byte-exact both times (sha ac24af61… verified).

**§11.1 Wrapper defect, recorded never silent (the λ182 wrapper-defect
precedent class):** the FIRST wrapper invocation computed verdict FAIL
**from passing evidence** — its conjunction wrongly required the RAW
label-included normalized equality (false by design because of the
stage label) alongside the substantive checks that had all passed
(0 non-timing measurement diffs; registered unchanged; ledger
restored). The conjunction was repaired (verdict keys on the DECLARED
normalization) and the wrapper re-run IN FULL — a second fresh re-run
of the registered stage, both re-runs' costs recorded here: first
173.92 CPU-s (wall 174.22 s), second 176.11 CPU-s (wall 176.41 s).
The first invocation's evidence is preserved in the session record
and its verdict file was superseded by the re-run's PASS record
(atomic tmp+rename). Wrapper compute class: POST-REGISTRATION
VERIFICATION COMPUTE (the λ177/λ180 precedent) — total wrapper spend
≈ 350.7 CPU-s ≈ 5.85 CPU-min, OUTSIDE the registered ceiling, reported
honestly alongside it: all-in lane compute ≈ 2.91 (registered) + 0.4
(prefreeze) + 5.85 (wrapper) ≈ 9.2 CPU-min.

---

## §12 DATED CLOSE RECORD (stamp: clock-read "2026-11-22 05:13:56 CET"
## at compose; the lane CLOSES at this layer — ALL PROVISIONAL §28, the
## orchestrator adjudicates from the machine records)

**λ184 (unit 200) — the C-5 DECORATION-ANATOMY lane is COMPLETE. THE
VERDICT, delivered both ways as the register row l.165 demands:**

> **NEITHER BAR fires. BAR-EXTENT-DOMINANT: NO — the kink-extent part
> is 0.107% of the 0.7478324559906504-bit residue under CODE-AF and
> 30.628% under CODE-EF, both < 50%. BAR-COEFFICIENT-DOMINANT: NO —
> the residual-coefficient part is 48.449% ≥ 20% under both codes
> (the terminus is shared, the reading automatically consistent).
> The two codes AGREE on both bar readings (no convention-data
> disagreement on the reads) — the verdict is the graded middle, and
> NO headline is claimed.**

The per-part decomposition under EACH frozen code (§10.2): CODE-AF —
arrangement 0.38471558693523633 (51.444%) / kink-extent
0.0007999999999999119 (0.107%) / residual-coefficient
0.36231686905541416 (48.449%); CODE-EF — kink-extent
0.2290459359787107 (30.628%) / arrangement 0.15646965095652554
(20.923%) / residual-coefficient identical; both codes' parts sum to
the residue with Δ exactly 0.0. **The one convention-invariant part
is the residual-coefficient terminus: 48.4% of the decoration residue
is neither arrangement nor kink-extent under EITHER code.** The
registered convention-data observations (non-blocking, §10.3): the
arrangement↔extent split is strongly convention-dependent (extent
0.0008 vs 0.2290 bits across the two codes — the largest such spread
measured in the programme's decomposition lanes to date), yet the
graded-middle read is robust to it; and CODE-AF's arrangement part
alone crosses 50% (51.444%) — the register carries NO arrangement bar,
so no arrangement-dominance headline is claimed (it would be
convention-data anyway: CODE-EF reads arrangement at 20.923%).

**Falsifiers:** F1 PASS (bit-exact: H_func/H_arr Δ 0.0, gap
bit-exact, singleton fractions reproduced, distinct counts reproduced,
the derived split census == the recorded census, and the 110-net +
10-exhibit + multi-member spot battery ALL green — the walls-only
route is byte-exact against FULL builds). F2 PASS (both codes'
arithmetic chains hard-coded independently from the frozen §2
definitions; supports monotone under every declared refinement chain;
every part non-negative; sums Δ 0.0 under both codes; the shared
terminus cross-check identical). F3 PASS FIRST (the splits identity
re-derived from THIS lane's own keys as exact integers BEFORE any
entropy arithmetic: 535 = 6,399 − 5,864 and 2,144 = 8,008 − 5,864;
derived distribution == recorded; largest 24). **MACHINE WRAPPER
VERDICT: PASS** (§11; two full re-runs — the first invocation's
verdict-conjunction defect recorded never silent — 7 leaf diffs all
timing-class, 0 non-timing among measurement leaves, registered sha
byte-unchanged, cost ledger isolated + restored byte-exact).

**Scan (§9, scan-grade only):** control probe LIVE first; the
register's targeted query re-run VERBATIM — nothing-found re-verified
with ONE genre-neighbour addition (2610.36864, chain-rule MI
decomposition over CPWL partitions — shared idiom, object-disjoint at
every level, delta declared first-hand); the GID line 2607.02943
verified a DIFFERENT object first-hand. NO subsuming anticipation
found; no scan treated as exhaustive.

**Cost honesty:** registered run **174.79 CPU-s = 2.91 CPU-min of the
≤ 10 CPU-min ceiling** (walls 144.37 + κ_v 8.36 + battery 19.52 +
decomposition 2.53; nice 19; the 500-CPU-s abort gate never
approached); prefreeze grounding ≈ 0.4 CPU-min (backfilled dated in
the lane cost ledger); wrapper ≈ 350.7 CPU-s ≈ 5.85 CPU-min
post-registration verification compute (λ177/λ180 precedent, outside
the ceiling); all-in ≈ 9.2 CPU-min. The registered stage reproduced at
173.92 and 176.11 CPU-s on the two wrapper re-runs.

**Defects + surprises, recorded never silent (§10.0 + §11.1 +
measured surprises):** (i) the driver's stage-0 exhibit-net assertion
hand-wrote an unsorted expected list — the first invocation FAILED
pre-measurement, fixed, zero measurement compute affected; (ii) a
cost-ledger backfill stamp erratum (future timestamp) corrected
pre-commit; (iii) the wrapper's first verdict-conjunction defect
(FAIL from passing evidence) repaired + the wrapper re-run in full;
(iv) MEASURED SURPRISE: the walls-only first-member economy ran at
18.0 ms/build — 5.4× UNDER the skeleton's own 250-330 s projection
(the pre-freeze profile over-estimated the retained fraction); (v)
MEASURED SURPRISE (the substantive one): the kink-extent part is
nearly ZERO under CODE-AF (0.0008 bits) yet 30.6% under CODE-EF —
the live/dead kink flags are almost fully determined by the kink-site
chain given the arrangement, but carry real information given the
arrangement alone; recorded as the lane's headline convention-datum;
(vi) the ledger tail moved TWICE in flight (λ183/199 consumed IN
PLACE by the C-1 lane's 3f8c9f2; W13-C closed 2c502c8 mid-run,
landing the marker at THIS lane's own held label λ184/200) — the
skeleton §7 pre-declared exactly this branch, no discrepancy note
required.

**Hygiene, held end-to-end:** exp-045 (H009, PID 55101, read-only
process-table checks only — alive 06:36:41 at launch, 06:47:15 /
406:34 CPU-min at close) NEVER touched, never relaunched, never
screened against as if free; audits/lambda182-*/ NEVER opened by this
lane (status at the ledger tail + git log only); audits/lambda185-*/
(the in-flight C-3 COST-MINIMAL PLURALITY lane, skeleton 521d840)
NEVER opened (status at git status + the ledger tail only, never
depended on); closed lanes read-only for substrate joins only
(λ134's kv_probe.py, λ144's report, exp-043's frozen results + the
column); probe_pair87.py / l78-fg-p1-verify.py / l78-fg-p1-verify2.py
NEVER imported (asserted at every stage end); the untracked
verify-output.txt NEVER staged; targeted git adds only; push after
every commit (chain 3ca76ac → a1d22d8 → 58d31d4 → 3c3dd94 → this
close → the ledger amendment below).

**THE LEDGER STATE AT CLOSE (first-hand, race-guarded — the tail
re-read in full before EVERY commit):** the tail marker was NEXT FREE
λ182/198 at this lane's opening, held by the then-in-flight W13-C
lane; W13-C's amendment 2c502c8 then consumed λ182/198 singly,
advanced PAST the already-consumed-in-place λ183/199 and landed the
marker at **NEXT FREE λ184/200 — THIS lane's own held label**,
explicitly instructing "it consumes at its own close per its own
declared plan → NEXT FREE λ185/201". This lane COMPLIES: its ONE
dated CRITIC-PROTOCOL amendment at this close consumes ONLY
**λ184 / unit 200** (unit = λ+16: 184+16=200 ✓; first and only
appearance as a consumed label) → **NEXT FREE: λ185 / unit 201**
(185+16=201 ✓), which is the IN-FLIGHT C-3 COST-MINIMAL PLURALITY
lane's held label (skeleton 521d840 on the wall; it consumes λ185/201
at its own close per its own declared plan; appends only, never a
retro-edit, never a double-consume; any discrepancy is a NEW dated
note).

ALL PROVISIONAL §28 — the bar read both ways, the per-part
decomposition under each code, the F1/F2/F3 outcomes, the wrapper
verdict, the scan, and every number above await the orchestrator's
first-hand adjudication against results-l184.json,
results-l184-rerun.json, l184-wrapper.json, cost-ledger-l184.jsonl
and this report's §9-§11; census implications fire only on
adjudication. **The λ184 lane is CLOSED at this record.**

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~05:2x CET — λ184 CLOSED)

**ADJUDICATED ACCEPT — NEITHER BAR FIRES: the honest graded middle,
reported as the measured per-code decomposition. The arrangement-vs-
extent attribution of H007's residue is CONVENTION-DEPENDENT (the
headline dies honestly per the frozen bar); the coefficient part is
CONVENTION-INVARIANT and registrable.**

### First-hand verification (independent of the lane)

- **The grounding re-verified byte-equal**: H_func and H_arr delta
  0.0 vs the frozen records; gap_lane == gap_recorded ==
  0.7478324559906504; distinct_arr 6,399; split classes 535 — all
  λ176/exp043 anchor values reproduced exactly.
- **F3 verified BEFORE any entropy arithmetic** (as frozen): both
  identities hold — 535 = 6,399 − 5,864 and 5,864 = 8,008 − 2,144;
  the derived distributions match the recorded.
- **The two codes' arithmetic verified end-to-end**: under BOTH codes
  the three parts sum to the frozen residue EXACTLY (sum_minus_gap
  0.0; nonneg OK). The codes are the two chain-rule orderings of the
  same mutual information — **the total-MI equality across codes
  verified exactly** (I(F;S|A) + I(F;X|AS) == I(F;X|A) + I(F;S|AX)
  = 0.38551558693523624).
- **The convention-invariant datum**: the coefficient part
  H(F|A,S,X) = 0.3623168690554141 = **48.449% of the residue under
  BOTH codes** (byte-identical across codes — conditioning on the
  same triple). The convention-dependent split: arrangement 51.44% /
  extent 0.11% (CODE-AF) vs arrangement 20.92% / extent 30.63%
  (CODE-EF).
- **The bar read verified both ways**: extent < 50% under both codes
  (no EXTENT-DOMINANT); CODE-AF extent < 20% but CODE-EF 30.63%
  (no COEFFICIENT-DOMINANT); codes agree on non-dominance — the
  graded middle is the registered outcome, never adjudicated by
  preference.
- **The wrapper PASS verified with its defect history**: registered
  record sha 7fcf7f46… byte-unchanged through the re-run
  (registered_unchanged_after_rerun true); 7 leaf diffs all
  timing-class, 0 non-timing; the ONE declared non-timing
  normalization = the run-identity 'stage' label (declared in the
  verdict record, never measurement content); the cost ledger
  ISOLATED and restored byte-exact. The first wrapper invocation
  computed FAIL from PASSING evidence (a conjunction bug in the
  wrapper's own verdict logic) — caught, fixed, recorded never
  silent.
- **Cost honest**: per the lane's cost ledger and the wrapper's
  isolated re-run accounting (the wrapper leg readable as
  post-registration verification compute, the λ177/λ180 precedent).

### The adjudicated governing statement

H007's 0.747832-bit decoration residue decomposes EXACTLY (zero
bookkeeping residue under both codes) into three named parts, of
which the coefficient residual H(F|A,S,X) ≈ 0.362 bits is a
convention-invariant 48.4% — the single strongest anatomy datum —
while the arrangement/extent attribution is chain-rule-order
dependent (0.11% vs 30.63% extent). The residue is REAL (sums to
the frozen gap) and about half of it is coefficient-carried
regardless of convention.

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator.
Ledger: λ184/200 consumed singly (9da0143), the marker advanced to
λ185/201 mid-C-3-run and the race guard's landed-C-5 branch executed
exactly. Lane CLOSED.
