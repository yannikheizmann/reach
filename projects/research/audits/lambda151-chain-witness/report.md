# λ151 (unit 167) — C-5 CHAIN-WITNESS: the functional junction certificate — the measured cost/blindness trade-off of cross-move f-equality witnesses on the stored gauge-chain atlas

**Fired**: 2026-11-22 (early hours), minutes lane (nice 19, ≤ 5 CPU-min hard
ceiling), per the λ143 wave-8 register §C-5 (audits/lambda143-creative-candidates/report.md
l.101–108) with the orchestrator's dated scope-ruling layer (register tail,
"ORCHESTRATOR DATED SCOPE-RULING LAYER (2026-11-22, ~02:10 CET)", commit 7b40e95)
CLEARING the named gate. **PROVISIONAL §28** — every result below is provisional
until the orchestrator's first-hand adjudication; nothing here is a FINDING.

**Provenance flags carried (binding):**
- **λ142 is UNADJUDICATED-FLAGGED** — everything taken from λ142 (the chain-byte
  table, the pair-16/fs-891 registrations, the CH-MIN/CH-TAG conventions) is
  carried as substrate PROVISIONAL §28 landscape, never presented as adjudicated.
  (Note: λ150's adjudication layer confirms the λ150 object only; λ142's own
  adjudication state is unchanged by anything in this lane.)
- The first-hand mandatory reads (the ruling's binding condition 1) were
  discharged BEFORE this skeleton's novelty-bearing prose: see §7.

---

## 1. THE OBJECT (frozen; transcribed from register §C-5 item 1, l.103)

> "The stored-atlas chain format augmented with **per-junction FUNCTIONAL
> witnesses**: for each chain step (a gauge move between DIFFERENT parameter
> states), store k exact (point, value) pairs from the CERTIFIED box such that
> load-time verification = recompute f at the witnesses from BOTH endpoint nets
> and compare exactly. … **gauge chains connect different parameter states BY
> DESIGN, so param-hashing is impossible** — the only cross-move invariant is f
> on a declared box; the certificate must be functional, and the certified-box
> scope is exactly where the registered pair-16 defect lives (f-equal on the
> ground-truth box [−2,2]²: 0/289 mismatches, but 217 mismatches on the
> certified box M = 15/4 — a junction that passes a [−2,2]² witness set and
> fails a certified-box one)."

Claims to measure (register l.103): (i) the OVERHEAD datum vs the λ142 chain-byte
table (CH-MIN mean 119.80 B/chain, 1.51 B/changed-entry); (ii) the DETECTION
datum (the frozen defect battery — pair-16 junction, fs-891 stale-fk end-point,
declared planted-defect class — caught at load); (iii) the COMPLETENESS/BLINDNESS
question: what witness placement (arrangement vertices + edge interiors + cell
interiors, the λ136 region-aware lesson) suffices at this architecture, and what
finite k can and cannot certify. SCOPE: the frozen 70 λ109 chains + the 3
registered defects; exact Fractions; bytes under the λ142 CH-MIN/CH-TAG
conventions.

## 2. THE BARS, VERBATIM (frozen; register §C-5 item 3, l.105 — never paraphrased)

> "**Bars (frozen)**: **BAR-CERT-CHEAP**: mean witness overhead ≤ 10% of mean
> chain bytes AND the frozen battery detected 3/3 at load — the hardened format
> is affordable; the chain storage gains a load-time functional certificate.
> **BAR-CERT-PRICEY**: certified-box-covering witness sets cost > 50% of chain
> bytes (or no declared k bounds them at this architecture) — the measured price
> of verification-hardening; the honest negative (chains stay cheap and
> certificate-free; defects remain battery-audit findings). **BAR-CERT-BLIND**:
> a planted-defect class evades the declared scheme with the evasion region
> recorded — functional witnesses at finite k do NOT certify junctions (an
> impossibility-flavored datum: finite quantifiers vs box-relative f-equality;
> the λ136 sliver mathematics made into a storage-format boundary). Falsifiers:
> F1 a witness set flags a CLEAN junction (false positive — placement defect,
> descope); F2 detection depending on defect knowledge in advance (the scheme is
> not a scheme — reported honestly as such)."

**Bar-reading discipline (pre-committed, before any run):**
- The overhead ratio = mean witness bytes per chain ÷ mean CH-MIN chain bytes
  (both exact Fractions of integer byte sums; λ142's mean 599/5 is re-derived
  first-hand, never trusted as prose). CHEAP requires ratio ≤ 1/10 AND battery
  3/3 at load. PRICEY requires the certified-box-covering family's ratio > 1/2
  (or the parenthetical: no declared k bounds the covering family at this
  architecture — a measured k-distribution + the analytic direction-count bound).
- BLIND fires iff a planted-defect class member evades a DECLARED scheme variant
  (a declared placement family) with the evasion region recorded exactly. The
  three declared families are in §3; the planted class is in §5. Evasion of a
  bounded-k family by a class member = BLIND firing for that family; the
  completeness boundary of the net-relative family is reported as the trade-off's
  positive edge, never as a bar-shopping escape.
- F1: any witness set flagging a junction that IS f-preservation-clean at its
  λ109 admission box (the ground truth) — a placement defect, descope.
- F2: any detection that requires knowing a defect's location/geometry in
  advance rather than a public placement rule computable from the stored nets
  alone — the scheme is not a scheme; reported honestly as such.
- F3 (the programme-wide kill-bar): floats in any verdict path — KILL. Floats
  display-only for byte means is fine iff the underlying bytes are integers.

## 3. THE WITNESS-PLACEMENT FAMILY (declared, per register l.105: "declared k
## per junction: arrangement vertices of the endpoint nets + box corners +
## declared interiors; the λ136 region-aware rule")

The λ109 chains claim, per step, f-preservation of a gauge move (before-net b →
after-net a) on the step's ADMISSION BOX; per internal junction, state
continuity (a_i = b_{i+1} as parameters — byte-checkable); per endpoint, member
identity (the fk). The certificate families, all functions of the stored nets
ONLY (F2 discipline):

- **W-CORNER** (k = 4): the box corners. Grid-naive lower bound; the family the
  λ136 lesson predicts is blind to slivers.
- **W-INT** (k = 289; the "declared interiors"): the λ142 G-grid convention
  scaled to the certificate box — 17×17 exact rational points on [−M,M]², step
  2M/16 (the λ109 tier admission-grid convention, report l.455–458). The
  interior-sampling family; grid-naive by construction.
- **W-VERT** (k = the in-box arrangement vertex count; the PRIMARY, the
  region-aware family): ALL in-box vertices of the arrangement of
  kink_lines(b) ∪ kink_lines(a) ∪ box edges at the certificate box — the λ109
  E3 engine (atlas_census.py l.179–231, copied verbatim with provenance)
  generalized from L = 2 to the declared box M. Includes the box corners by
  construction (corners are box-edge line intersections). Completeness note
  (the λ78/E3 argument, pinned): f_b − f_a is affine on every cell of that
  arrangement, every cell has ≥ 3 non-collinear in-box vertices among the
  pairwise intersections, so f_b = f_a on the closed box ⟺ equal at ALL W-VERT
  points — a decision procedure, not a sampling; its k is finite per junction
  but NOT bounded a priori across junctions.

**Certificate-box conventions (pinned to the frozen sources):**
- Per STEP, the box is the λ109 per-step ADMISSION BOX (report l.454–458
  verbatim semantics): tier 2 → [−2,2]²; tier 4 → [−4,4]²; tier C → the
  pre-move net's certified box [−M_c, M_c]² with M_c = certified_M(b) per step
  (tropics.certified_box, the atlas_census.py l.285–292 machinery, loaded
  read-only importlib-direct per the λ142 l.392–402 pattern).
- Per ENDPOINT (the fk witness), the box is the endpoint net's OWN certified
  box (the sweep/exp-039 convention; for fs-891: M = 13/2).
- Sensitivity column (declared, reported not gated): a uniform M = M_rep box
  for all steps of a chain (the λ142 pair-16 registration's convention);
  over-box mismatches there are scope signal (data), never F1.
- The pair-16 junction battery reproduces the REGISTERED asymmetry at the
  REGISTERED boxes: catch at M = 15/4 (M_rep, the λ142 §9.7 convention), miss
  at [−2,2]².

## 4. BYTE-ACCOUNTING CONVENTIONS (pinned to the λ142 definitions, l.228–242)

CH-MIN (λ142 l.228–235, quoted for pinning): "parameters flattened in the
canonical order (W1 row-major 4, b1 2, W2 row-major 4, b2 2, outw 2 = 14
slots, addresses 0..13). Per step: the diff of the before/after tuples; each
changed entry = 1 address byte … + len(str(Fraction(new_value))) + 1 separator
byte (','); steps joined by ';' (1 byte each, #steps − 1 per chain). NO move
tag, NO header, NO desc". The lane re-derives the 70-chain CH-MIN table
first-hand with the λ142 code copied verbatim (byte-identity by construction).

**WIT-MIN (declared, mirroring CH-MIN's separator logic exactly):** a witness
set W = {(x_p, y_p, v_p)} serializes as, per witness, str(Fraction(x)) + ',' +
str(Fraction(y)) + ',' + str(Fraction(v)) (2 comma bytes per witness), witnesses
joined by ';' ((k−1) bytes):
`WIT-MIN(W) = Σ_p [len(str(x_p)) + len(str(y_p)) + len(str(v_p))] + 2k + (k−1)`.
`WIT-COORD(W) = Σ_p [len(str(x_p)) + len(str(y_p))] + k + (k−1)` — the
value-free relational sensitivity column. str(Fraction) is the same serializer
λ142's len(str(v)) used on Fractions. The overhead table reports, per chain: Σ
per-step witness bytes under each family, k per junction (min/mean/max), and
the exact-Fraction ratio to the chain's CH-MIN bytes. The endpoint fk-witness
sets are reported steps-only AND steps+endpoints (the full-format sensitivity).

## 5. THE PLANTED-DEFECT CLASS (declared construction spec; register l.105:
## "adversarial junctions constructed f-equal at a declared witness set but
## unequal elsewhere, by the λ136 sliver construction")

**P-SLIVER (the λ136 sliver construction, the class):** junctions (A, B) that
are f-equal at every point of a declared bounded placement's witness set but
f-unequal on a nonempty OPEN region of the certificate box, with the divergence
region recorded exactly (its defining inequalities). Class members:

1. **The registered instance**: pair-87's nets (frozen-sub #223 rep, #1705 vs;
   params byte-matched to the λ105 census records AND the λ136 F2 record
   (results-l136.json) before any use — the λ136 frozen-params gate pattern).
   Registered mathematics (λ136 §9.5, adjudicated): f-equal exactly on [−3,3]²;
   divergence region {x > 1, y < −2x−1} (open, monotone in M; meets the box iff
   M > 3); corners f-equal out to ±6 (the λ136 adjudication's own datum).
   Planted as a junction at the box ladder M ∈ {13/4, 15/4, 4, 9/2, 6} against
   every declared family; the evasion map (family × box → caught/evaded +
   region) is the BLIND certificate.
2. **Constructed siblings (the symmetry orbit, exact parameter derivations):**
   the input-relabeling sibling (x,y) → (y,x) of both nets (W1 column swap —
   an architecture-preserving exact transformation, f_{N'}(x,y) = f_N(y,x)),
   giving a second class member with the reflected divergence region
   {y > 1, x < −2y−1}. Declared to show a CLASS (≥ 2 distinct evasion
   geometries), not a lone instance.
3. **Mechanism note (never elevated beyond the measured instances):** every
   declared bounded placement is a fixed finite point set; a PL divergence can
   be confined to an open region avoiding it. The measured evasion map is the
   certificate; the general fixed-set statement is recorded as mechanism prose
   scoped to this architecture's kink-line span structure (≤ 3 distinct line
   directions per net, ≤ 16 kink lines + 4 box lines per junction), never as a
   claimed theorem.

**The fs-891 stale-fk end-point (an fk witness; the second registered defect):**
the λ109 pre-sweep fk column carries the STALE stored key c094495d… at fs-891
(pair 44 vs side; one of the 247 sweep-corrupt nets); the authoritative key is
the λ97-repaired 9daeede3…. Executable first-hand (smoke-verified pre-skeleton):
the PRE-REPAIR machinery (experiments/exp-018-exact-rep-efficiency/reps.py at
commit 3721a37, retrieved via `git show` into a session-temp tree, never
committed into the lane; the repair commit is 8d91804) rebuilds fs-891's region
with sha256 == c094495d… (byte-match gate, first-hand ✓) and its route_eval
misroutes at the registered failing points (first: (−13/2,−5/2), routed −1 vs
true 0 — the sweep record's own triple ✓). The witness test: the endpoint
fk-witness set W(end) = in-box arrangement vertices of the TRUE fs-891 net at
its own certified box M = 13/2, values from the true net; the STALE artifact's
route_eval at W(end) vs those values — mismatch count recorded (caught or
blind, either honest). The registered 27-fail grid (step ½ on [−13/2,13/2]²)
is reproduced first-hand with a copied grid_check. The [−2,2]² sub-variant is
reported (the ground-box scope question for endpoint certificates).

**The pair-16 junction (the first registered defect):** A = stored step-7
after-net (the all-zero constant-2 net), B = stored step-8 before-net
(pair 16's chain, λ109 results.json; junction 7→8 the ONLY param-discontinuous
junction, re-derived first-hand). Battery: (a) W-VERT(A, B; 15/4) mismatch
count (the catch) — and the finer placement datum of WHICH witnesses catch;
(b) W-VERT(A, B; 2) and the 17×17 [−2,2]² grid — 0 mismatches (the MISS, the
registered 0/289 asymmetry reproduced); (c) the registered 217 reproduced
under the step-¼ grid on [−15/4,15/4]² (7 x-columns × 31 y-rows; first-hand
derivation, verified in the run; any discrepancy recorded honestly);
(d) the byte layer: the param-continuity check flags the junction (the
Modelstamp-complement layer — the registered defect is ALSO byte-visible;
the functional witness measures the semantic content the bytes cannot see).

## 6. THE L1/L2/L3 SEED PROBE (frozen; register l.105)

- **L1 (seconds)**: the placement family frozen (§3); the overhead table per
  chain (§4 conventions): per family, per chain: k totals, WIT bytes, the exact
  ratio vs CH-MIN; the k-distribution (per-junction min/mean/max; the analytic
  direction-count bound recorded). F1 battery: W-VERT at the λ109 admission
  boxes on ALL 826 steps — 0 mismatches expected on clean steps (an exact
  re-verification of every stored step's f-preservation claim at its admission
  box, stronger than λ109's sampled grids; any mismatch investigated as a
  potential stored-chain defect or placement defect, never silently passed).
- **L2 (seconds)**: the detection battery — pair-16 (both ways, §5), fs-891
  (the fk witness, §5), the planted class's first evasion-map column.
- **L3 (seconds)**: the blindness certificate — the full evasion map (families
  × boxes × class members), evasion regions recorded exactly; the W-VERT
  completeness boundary stated and machine-checked on every planted member.
- **The three-way bar read** against the VERBATIM bars (§2), no bar-shopping;
  both outcomes of the cost bar equally registrable (the negative-results bar:
  λ142's chain-lose datum — chains are interpretability-only at 4× the form
  bytes — BAR-CERT-PRICEY is its natural extension).

## 7. CREDITS + DECLARED DELTAS (the mandatory first-hand reads, discharged
## BEFORE any novelty-bearing prose; the ruling's binding condition 1)

- **VerIDeep (arXiv:1808.03277, He–Zhang–Lee 2018)** — read first-hand
  (abstract page + metadata, 2026-11-22): black-box model-integrity
  verification via **Sensitive-Sample fingerprints** — a small set of
  transformed inputs making ONE model's outputs sensitive to its parameters;
  detects tampering of a single deployed model (>99% accuracy, <10 accesses).
  MANDATORY CREDIT as the classical functional-fingerprint anchor. **Declared
  delta**: VerIDeep fingerprints ONE model against tampering —
  same-parameter-state sensitivity, approximate/empirical detection thresholds;
  CHAIN-WITNESS certifies f-equality ACROSS gauge moves — different parameter
  states by design — with exact box-scope semantics on exact-rational chains,
  and measures the cost/blindness trade-off of every bounded placement.
- **Modelstamp (arXiv:2609.01781, Sep 2026, fresh < 6 months, FLAGGED)** —
  read first-hand (abstract page full text-state: the arXiv HTML render 404s
  and ar5iv carries abstract-only; the PDF (18 pp., v0.1.4) was downloaded;
  read-state recorded honestly): pre-deserialization artifact verification via
  SHA-256 sidecar manifests + runtime-environment state; the paper's own scope
  statement — "a complementary pre-deserialization reference-state verification
  control rather than as a replacement for … malicious-model detection" —
  declares byte-level + environment reference verification. **Declared delta /
  the complement whose limits this object measures**: Modelstamp verifies
  BYTES-AND-ENVIRONMENT before deserialization; the pair-16 bytes were "valid"
  (the defect was semantic — two stored states f-equal only on the ground box),
  which is exactly the class Modelstamp's own scope excludes; CHAIN-WITNESS
  measures the functional, box-relative complement on a registered semantic
  defect, with the byte layer (param-continuity) carried as the free Modelstamp
  tier of the format.
- **A2-DIDM (arXiv:2405.04108, Xie–Gai–Yu–Zhu; v2 Apr 2026)** — scan level
  (abstract): blockchain/ZK accumulator auditing of model weight-checkpoint
  SEQUENCES — param-state lineage via cryptographic hashes and ZK predicates.
  **Declared delta**: param/hash-based lineage of training checkpoints; no
  functional cross-state certificate (param-hashing is precisely what gauge
  structure forbids here), no box-scope semantics, no placement mathematics.

Scan-grade standing inherited from the register (l.106): SCOPED-NOVEL at the
cross-move functional-certificate level; trap risk MEDIUM (the integrity genre
is occupied; the gauge-chain cross-state relation is the delta). This lane makes
NO external novelty claim beyond the register's scan grade; the MEASUREMENTS
are the carriers (the λ116/λ119/λ133 lesson).

## 8. SUBSTRATES + PROVENANCE (locate-first-hand duty, discharged pre-skeleton)

- **The 70 λ109 chains**: audits/lambda109-gauge-orbit-atlas/results.json
  (`pairs[*].chain`, 70 pairs with chains; tiers 38@2 / 31@C / 1@4 — λ142's
  prose "1@C′" labels the single tier-4 chain; machine record `chain_tier`='4',
  pair 9); Σ 826 steps; step fields t/desc/b/a (exact-rational JSON strings).
  Endpoint member ids rep/vs (frozen-sub stream, LCG seed 20261120, 1-based).
- **The λ142 byte conventions + integrity findings**: audits/lambda142-cca-dedup/
  cca_dedup.py (code copied verbatim with provenance: _load/fd27 pattern l.392–402,
  lcg/make_net/net_n l.406–425, deser l.439–444, flatten_params l.501–507,
  chain_bytes_min l.509–522, chain_bytes_tag l.524–535); report §9.4 (CH-MIN
  599/5 ≈ 119.80 B; per-rational 1/1.509/4), §9.7 (the two registrations).
  UNADJUDICATED-FLAGGED (§ header).
- **The λ136 sliver construction**: audits/lambda136-pair87-anatomy/report.md
  §9.5 + the adjudication (l.494–521); pair-87 params pinned in
  audits/lambda105-census-base-rate/census-records.jsonl (net 223/1705 `params`
  fields) byte-matched against results-l136.json F2 (census_params_rep/_vs).
- **The pair-16 junction defect**: λ109 results.json pair i=16 chain steps
  7→8 (0-based indices; λ142's "step 7→8"); the λ109 dated cross-instrument
  note (report l.764–777): f-equal only on [−2,2]² (0/289) vs 217 on M=15/4;
  stored chain 11 steps vs registered chain_len 12.
- **The fs-891 stale-fk end-point**: λ109 report l.754–763; the sweep record
  audits/scratch-l92/integrity-sweep-results.json (n=891: M 13/2, 27 fails,
  first (−13/2,−5/2) −1 vs 0); the gcorrupt battery record
  (func=9daeede3…, stored=c094495d…); the pre-repair machinery at 3721a37
  (repair commit 8d91804). Smoke-verified pre-skeleton: pre-repair rebuild
  sha == c094495d… ✓; misroute −1 vs 0 at (−13/2,−5/2) ✓.
- **The λ142 chain-lose datum (the negative-results bar)**: report §9.4 —
  CH-MIN 119.80 vs SC1-form 30.11 mean; chains leaner 1/70. BAR-CERT-PRICEY
  extends it; both outcomes registrable.

## 9. EXECUTION MANDATE (decomposed, the λ147 lesson — small committed increments)

1. [x] this skeleton (write-first; bars VERBATIM; family/planted-class/bytes
   declared; credits + read-states; λ142 flag) — commit + push.
2. [ ] substrate assembly: the 70 chains loaded + CH-MIN table re-derived
   first-hand (assert 599/5), the 3 defects located + anchor-asserted, the
   machinery loaded (sha-pinned importlib-direct per the λ150/λ147-C pattern);
   provenance flags — commit + push.
3. [ ] L1: the overhead table per chain (all families; exact ratios; k
   distribution; the F1 battery over all 826 steps) — commit + push.
4. [ ] L2: the detection battery (pair-16 both ways incl. the 217
   reproduction; fs-891 fk witness + the 27-fail grid + both key byte-matches)
   — commit + push.
5. [ ] L3: the planted-defect class + the full evasion map + the blindness
   certificate — commit + push.
6. [ ] the three-way bar read against the VERBATIM bars — commit + push.
7. [ ] dated results layer in this report — commit + push.
8. [ ] STATE.md tail registration (own labels λ151/unit 167; the stale NEXT
   FREE marker NOT consumed) — commit + push.
9. [ ] report to the orchestrator.

PARTIAL markers with explicit progress ACCEPTABLE; silence NOT. Discipline:
exact Fractions in every verdict path (F3 kill-bar); floats display-only for
byte means over integer byte sums; results PROVISIONAL §28; targeted git add
only (never `git add -A`); the untracked verify-output.txt at repo root is NOT
this lane's; exp-045 (H009) RUNNING on the heavy slot — do not touch
experiments/exp-045-h009-skeleton-timing/; on push rejection or .git/index.lock:
wait and retry, never force. If the execution threatens to collapse into
artifact-verification without placement mathematics or a planted-defect class,
STOP and report (the ruling's downgrade clause).

---

## DATED RESULTS LAYER (2026-11-22, built incrementally per the decomposed
## mandate; every number first-hand from probe_l151.py; ALL PROVISIONAL §28)

### L1 — the overhead table + the F1 battery (step 3; machine record results-l151.json)

- **F1 DOES NOT FIRE**: W-VERT at the λ109 per-step admission boxes over ALL
  826 steps — **0 step mismatches**. (An exact re-verification of every stored
  step's f-preservation claim at its admission box — stronger than λ109's
  sampled 17×17/33×33 grids; the stored chains are exactly f-preservation-clean
  at their declared boxes, junction 7→8 of pair 16 excepted as a param-level,
  not step-level, defect.)
- **W-VERT k per junction: min 4 / mean 7331/783 ≈ 9.36 / max 18** (Σ k = 7,730
  over 826 steps). The analytic direction-count bound at this architecture:
  ≤ 16 kink lines + 4 box lines per junction → ≤ 190 in-box vertices possible;
  the measured max (18) sits far below it — k IS bounded at this architecture,
  so the PRICEY parenthetical ("no declared k bounds them") does NOT fire; the
  price branch itself is measured below.
- **The overhead table (means per chain, exact Fractions; CH-MIN mean re-derived
  first-hand as 599/5 ≈ 119.80 B — the λ142 table, UNADJUDICATED-FLAGGED,
  reproduced byte-exactly: Σ 8,386 B; CH-TAG 12,869 B; changed-entry bytes
  n=2410, min/mean/max = 1/1.509/4):**

| family | mean witness bytes/chain | ratio vs CH-MIN | CHEAP bar (≤ 1/10)? |
|---|---|---|---|
| W-CORNER (k=4/junction) | 3703/10 ≈ 370.30 B | 3703/1198 ≈ **3.09×** | NO (30.9× over) |
| W-INT (k=289/junction) | 1276463/35 ≈ 36,470.37 B | 1276463/4193 ≈ **304.43×** | NO |
| **W-VERT (the covering family, PRIMARY)** | 33319/35 ≈ 951.97 B | 33319/4193 ≈ **7.95×** | NO |
| W-VERT + endpoint fk-witnesses (full format) | 43396/35 ≈ 1,239.89 B | 43396/4193 ≈ **10.35×** | NO |

- **BAR-CERT-CHEAP CANNOT FIRE** — already at the minimal 4-corner placement
  the witness bytes are 3.09× the chain bytes, 30.9× the 10% bar; the
  cheapest conceivable functional certificate costs more than the chain it
  certifies. (The floor is structural: one witness (point, value) triple of
  exact rationals costs ~10–90 B against a chain whose per-changed-entry mean
  is 1.51 B.)
- **BAR-CERT-PRICEY's price branch FIRES by 15.9×**: the certified-box-covering
  W-VERT family costs 33319/4193 ≈ 7.95× the chain bytes ≫ the 50% (0.5×) bar.
  The honest valuation extends λ142's chain-lose datum one rung further: the
  chains lose to forms ~4×, and certificate-hardening costs ~8× the chains
  themselves (~30× the member forms).

### L2 — the detection battery (step 4; machine record results-l151.json `l2`)

**Item 1 — the pair-16 junction, BOTH ways (the registered asymmetry reproduced):**
- **CATCH at the certified box M = 15/4**: W-VERT k = 8, **2/8 mismatching
  witnesses** — exactly the two left box corners (−15/4, ∓15/4): f_A = 2 vs
  f_B = 11/2 (A = the all-zero constant-2 net; B = the step-8 start state;
  the divergence region is the open sliver {x < −2} ∩ box — outside the
  ground box, inside the certified box, meeting the box at its left edge).
  Corners 2/4; W-INT 68/289.
- **MISS at [−2,2]²**: W-VERT 0/6, corners 0/4, the 17×17 grid **0/289**
  (the registered 0/289 reproduced).
- **The registered 217 reproduced EXACTLY**: step-¼ grid on [−15/4, 15/4]² →
  **217** mismatches (7 x-columns below −2 × 31 y-rows; the λ142 grid
  convention pinned first-hand).
- **The byte layer**: the junction is ALSO flagged by param-continuity
  (params differ — the Modelstamp-complement tier catches it for free); the
  witness layer measures what the bytes cannot see: the two stored states
  are f-equal ONLY on the ground box — a [−2,2]²-scoped certificate would
  pass this defect, a certified-box one fails it.

**Item 2 — the fs-891 stale-fk end-point (an fk witness; both keys + the
registered grid reproduced in the substrate phase):**
- The endpoint fk-witness set W(end) = in-box arrangement vertices of the
  TRUE fs-891 net at its certified box M = 13/2: **k = 10**.
- **The STALE artifact (the pre-repair region, sha-byte-matched to the
  registered stale key c094495d…) is CAUGHT at load: mismatches at 2/10
  witnesses** — (−13/2, −5/2) and (13/2, −5/2), stale-routed −1 vs true 0.
  The registered sweep's first failing point (−13/2, −5/2) is ITSELF one of
  the witness points: the region-aware placement lands on the defect without
  any defect knowledge (F2 discipline — the placement is a public function
  of the stored net).
- **The certified-box scope is load-bearing**: W(end) contains **0** points
  of [−2,2]² (all 10 vertices lie outside the ground box) — a ground-box
  consumer of this endpoint certificate has NO functional pin at all, let
  alone one that sees the stale artifact.

**Item 3 — the planted class, first column (full map in L3)**: P-SLIVER
mismatches per family per box (both members): corners 0/4 at EVERY box;
W-INT 0/289 at 13/4, 15/4, 4 (first contact 9/2); ¼-grid 0 at 13/4 (first
contact 15/4 — the λ136 adjudication's own probe lesson, "first mismatch at
max-coord 15/4", reproduced exactly); W-VERT 1/29 at EVERY box.

**Battery detection score at load under the W-VERT scheme: 3/3** (pair-16
caught at the certified box; fs-891 stale artifact caught; the planted class
caught at every declared box) — with the honest caveat that the CHEAP bar's
price clause still fails it (L1), and the bounded families are blind (L3).

### L3 — the blindness certificate (step 5; machine record `l3`)

**The planted-defect class P-SLIVER** (2 members × 5 boxes, all
first-hand): the registered instance (pair-87's nets, census-byte-matched)
with divergence region **{x > 1, y < −2x−1}**, and the input-relabel sibling
with **{y > 1, x < −2y−1}** — an exact architecture-preserving construction
(f-identity probe-verified), giving a CLASS with two distinct evasion
geometries, not a lone instance.

**The recorded divergence-region interior witnesses (exact values, e.g. at
M = 15/4: point (33/32, −15/4), f_rep = 5/4 vs f_vs = 11/8; full table in
the machine record)** — the evasion regions are recorded exactly at every
box, with nonemptiness of region ∩ box witnessed by exact rational points
and exact f-values.

**The equality-box anchor**: W-VERT equal at M = 2 and M = 3, not at 13/4
(the registered equality box exactly [−3,3]² reproduced); corners f-equal at
M = 6 (the registered "corners equal out to ±6" reproduced, both members).

**THE EVASION MAP** (a family is EVADED iff f diverges on the box but all
its witnesses agree):

| member @ box | corners | W-INT (17×17) | ¼-grid | W-VERT |
|---|---|---|---|---|
| p87 @ 13/4 | **EVADED** | **EVADED** | **EVADED** | caught (1/29) |
| p87 @ 15/4 | **EVADED** | **EVADED** | caught (1) | caught (1/29) |
| p87 @ 4 | **EVADED** | **EVADED** | caught (2) | caught (1/29) |
| p87 @ 9/2 | **EVADED** | caught (4) | caught (6) | caught (1/29) |
| p87 @ 6 | **EVADED** | caught (4) | caught (30) | caught (1/29) |
| p87_swap @ 13/4 | **EVADED** | **EVADED** | **EVADED** | caught (1/29) |
| p87_swap @ 15/4 | **EVADED** | **EVADED** | caught (1) | caught (1/29) |
| p87_swap @ 4 | **EVADED** | **EVADED** | caught (2) | caught (1/29) |
| p87_swap @ 9/2 | **EVADED** | caught (4) | caught (6) | caught (1/29) |
| p87_swap @ 6 | **EVADED** | caught (4) | caught (30) | caught (1/29) |

- **Corners: evaded at ALL 10 member×box cells** — the corner placement can
  NEVER catch the sliver class (the divergence region is an open wedge that
  never contains a box corner, at any box).
- **W-INT: evaded at 6/10 cells** (all boxes < 9/2) — grid-naive interiors
  are blind across most of the box ladder.
- **¼-grid: evaded at 2/10** (13/4 only) — first contact exactly at 15/4.
- **W-VERT: NEVER evaded (0/10)**; completeness machine-checked both ways
  (clean on the equality boxes; catches on ALL divergent boxes) — the
  λ78/E3 argument verified on the planted class. The catching witness is a
  single arrangement vertex per box (e.g. (17/16, −13/4)-class points —
  the intersection of the divergence wedge's bounding kink lines with the
  box edge), while corners and whole grids miss.

**The measured blindness boundary**: every FIXED-placement family declared
here (corners, interior grids at any declared resolution) is evadable by the
P-SLIVER class at some declared box, with the evasion region recorded
exactly; the net-relative arrangement-vertex family is NOT evadable (it is a
decision procedure), and its price is the L1 datum (7.95× the chain bytes;
k bounded ≤ 190 in theory, ≤ 29 measured on the class, ≤ 18 on the corpus).
### THE THREE-WAY BAR READ (step 6) — against the bars as frozen (§2, VERBATIM; no bar-shopping)

- **BAR-CERT-CHEAP: DOES NOT FIRE.** Verbatim: "mean witness overhead ≤ 10%
  of mean chain bytes AND the frozen battery detected 3/3 at load". The
  conjunction FAILS on the price clause: the *minimal conceivable* placement
  (W-CORNER, k = 4) already costs 3703/1198 ≈ 3.09× the chain bytes — 30.9×
  over the 10% bar — and the covering family costs 33319/4193 ≈ 7.95×. The
  battery clause alone PASSES (3/3 at load under W-VERT: pair-16 caught at
  M = 15/4, the fs-891 stale artifact caught at 2/10 witnesses, the planted
  class caught at every declared box) — reported as the passing clause, never
  as a bar rescue. The floor is structural (L1): one exact (point, value)
  witness triple costs ~10–90 B against a chain whose per-changed-entry mean
  is 1.51 B.
- **BAR-CERT-PRICEY: FIRES (the price branch).** Verbatim: "certified-box-
  covering witness sets cost > 50% of chain bytes (or no declared k bounds
  them at this architecture)". W-VERT costs 7.95× ≫ 0.5× — the branch fires
  by 15.9×. The parenthetical k-branch does NOT fire (k is bounded at this
  architecture: measured max 18 on the corpus, 29 on the planted class;
  analytic bound 190 from the ≤ 16-kink-line + 4-box-line structure) —
  recorded as the non-firing branch, honestly. THE HONEST NEGATIVE: chains
  stay cheap and certificate-free; defects remain battery-audit findings —
  exactly what λ142's load-audit battery already is.
- **BAR-CERT-BLIND: FIRES (for every declared bounded placement).** Verbatim:
  "a planted-defect class evades the declared scheme with the evasion region
  recorded — functional witnesses at finite k do NOT certify junctions".
  The declared P-SLIVER class evades: W-CORNER at **ALL 10** member×box
  cells; W-INT at **6/10**; the ¼-grid at **2/10** — with both evasion
  regions recorded exactly ({x > 1, y < −2x−1}; the reflected sibling
  {y > 1, x < −2y−1}) and interior witnesses with exact f-values at every
  box. The measured impossibility boundary: every FIXED finite placement is
  a finite quantifier that an open sliver dodges; the one non-evadable
  placement (W-VERT, the λ78/E3 arrangement-vertex decision procedure,
  machine-checked complete both ways on the class) is net-relative — its k
  is bounded only by the stored nets' own arrangement, and its byte price
  is the PRICEY datum. **Affordable-and-correct does not exist at this
  architecture: cheap is blind, correct is 8× the chain.**

**Falsifier status: F1 does NOT fire** (W-VERT exact-clean on all 826 steps
at their λ109 admission boxes, and on the pair-87 equality boxes M ∈ {2, 3});
**F2 does NOT fire** (every placement is a public function of the stored nets
or the declared box — the fs-891 catch landed on the registered failing point
(−13/2, −5/2) as a by-product of the true net's own arrangement, with the
sweep record used only as an after-the-fact anchor assert, never to place a
witness); **F3 clean** (exact Fractions in every verdict path; the ratio
comparisons are exact Fraction inequalities; floats display-only over
integer byte sums).

---

## DATED RESULTS LAYER — CONSOLIDATED (step 7; 2026-11-22; ALL PROVISIONAL §28)

**HEADLINE (PROVISIONAL): BAR-CERT-PRICEY and BAR-CERT-BLIND both FIRE;
BAR-CERT-CHEAP does not.** The gauge-chain representation admits NO
affordable load-time functional certificate at this architecture: the
certified-box-covering witness family (the λ78/E3 arrangement-vertex
placement, complete by construction and machine-verified non-evadable) costs
33319/4193 ≈ 7.95× the chain bytes (~30× the member forms), while EVERY
affordable bounded placement (corners; interior grids at any declared
resolution) is measurably blind — the declared P-SLIVER planted class evades
corners at all 10 member×box cells and the 17×17 interior family at 6/10,
with the evasion regions recorded exactly. λ142's chain-lose honest valuation
extends one rung: chains are interpretability-only at 4× the form bytes, and
the certificate that would harden them costs 8× the chains again — the
stored-chain format's honest state is: byte layer (param-continuity, free)
+ offline battery audits (λ142), nothing more, at any bounded k.

**The ruling's three representational stakes, weighed by the measurements:**
(a) the certificate is FUNCTIONAL, not parametric — forced by gauge
structure and now measured both ways: the pair-16 junction's semantic defect
(f-equal only on the ground box) is invisible to the byte layer (the bytes
were "valid", the Modelstamp tier flags only the param discontinuity) and is
decided only by f on a declared box; (b) the certified-box scope semantics
is the λ136 boundary mathematics made operational — the pair-16 catch/miss
asymmetry (2/8 at M = 15/4 vs 0/289 at [−2,2]², the registered 217
reproduced exactly) and the fs-891 fk witness (caught at the registered
failing point, with ZERO functional pins inside the ground box) are the
registered defect pair, measured; the blindness map's sliver geometry (open
wedges at kink-line intersections, never containing corners, dodging whole
grids until a resolution-dependent first contact — ¼-grid exactly at 15/4,
W-INT exactly at 9/2) is the λ136 region-aware lesson as a storage-format
boundary; (c) the cost/blindness trade-off is the three-way bar read above —
an impossibility-flavored datum (finite quantifiers vs box-relative
f-equality) PLUS a measured price, neither a repair nor a bug fix.

**The downgrade-clause check (self-audit against the ruling's binding
condition 3):** the execution did NOT collapse into artifact-verification —
the placement mathematics is load-bearing (three families declared; the
completeness argument pinned and machine-checked; the k-structure bounded
analytically at ≤ 190 and measured at ≤ 29 on the class, ≤ 18 on the corpus;
the byte floor argument), and the planted-defect class is declared,
constructed (registered instance + exact input-relabel sibling), and its
evasion map is the BLIND certificate. Executed as representational.

**Cost accounting**: 10.3 s CPU (nice 19) of the ≤ 5 CPU-min hard ceiling
(≈ 3.4%); one clean run, exit 0; machine record results-l151.json (written
incrementally per phase), full log run-output-l151.txt. Coexisting lanes
untouched (exp-045's directory never read; the untracked verify-output.txt
never staged).

**What this lane does NOT claim:** no external novelty claim beyond the
register's scan-grade SCOPED-NOVEL (the measurements are the carriers); no
adjudication of λ142 (its flag stands — this lane REPRODUCED its table and
registrations first-hand, which is substrate verification, not adjudication);
no change to the λ109 records (the pair-16/fs-891 registrations were
re-confirmed, not re-registered); the CH-MIN/W-VERT byte comparison is one
declared convention pair (WIT-MIN/WIT-COORD mirroring CH-MIN's separator
logic) — a different serialization would move constants, not the 30×–300×
orders of magnitude that decide the bars.

*Status: PROVISIONAL (§28) — lane execution complete through step 7; the
orchestrator adjudicates.*

---

## ORCHESTRATOR DATED ADJUDICATION LAYER (2026-11-22, ~02:45 CET) —
## λ151 ADJUDICATED ACCEPT: **BAR-CERT-PRICEY and BAR-CERT-BLIND FIRE;
## BAR-CERT-CHEAP does not** — every load-bearing number re-verified on
## the orchestrator's own independent route

**VERDICT: ADJUDICATED ACCEPT (CANDIDATE-grade).** The orchestrator
reproduced the battery first-hand before accepting:

1. **Byte arithmetic.** All four witness-byte sums recompute exactly
   from the per-chain rows (corner 25,921; vert 66,638; full 86,792;
   int 2,552,926 against chain bytes 8,386 = λ142's frozen CH-MIN
   total, mean 599/5 = 119.8 B ✓); the ratios reproduce to the exact
   Fraction (corner 3703/1198 ≈ 3.09×; vert 33319/4193 ≈ 7.95×; full
   43396/4193 ≈ 10.35×); steps 826 and Σk_vert 7,730 (mean 3865/413,
   max 18) confirmed from the rows. The CHEAP bar fails structurally
   exactly as read: the MINIMAL conceivable placement (4 box corners)
   already costs 3.09× the chain bytes — 30.9× over the 10% bar.
2. **The pair-16 junction battery — reproduced to the digit.** From
   the λ109 chain record (junction 7→8: the stored after-state ≠ the
   stored before-state, first-hand confirmed): 0/289 mismatches on the
   [−2,2]² ¼-grid (the registered MISS); 217/961 on the [−15/4,15/4]²
   ¼-grid (the registered 217, exact); the two left box corners
   (−15/4, ∓15/4) catch with f 2 vs 11/2 — exactly as recorded.
3. **The P-SLIVER planted battery — reproduced to the digit.** Via the
   λ136 machinery (sha pin 249e5179… asserted; results-l136.json
   restored byte-identical): the ¼-grid catch ladder at
   M ∈ {13/4, 15/4, 4, 9/2, 6} is **0, 1, 2, 6, 30** — first contact
   EXACTLY at 15/4, the λ136 lesson reproduced; corners 0/4 at every
   box (and f-equal at ±6); the scaled 17×17 family 0, 0, 0, 4, 4; all
   five interior witnesses carry the exact recorded f-values (e.g.
   (33/32, −13/4): 1/4 vs 3/8 — a point INSIDE the sliver region
   {x > 1, y < −2x−1} yet invisible to every affordable grid, which the
   orchestrator's own equality-box check confirms: 0 grid divergences
   at 13/4 while the off-grid witness diverges); the input-relabel
   sibling verified (construction sanity + witness values + the 13/4
   evasion). The evasion regions are exactly the registered λ136
   region and its relabel.
4. **The fs-891 battery — reproduced to the digit on the orchestrator's
   own retrieval.** git-show of reps.py@3721a37 sha-matches the lane's
   substrate pin (e42a5e56…); the pre-repair rebuild gives the
   registered STALE key c094495d…, the current build the REPAIRED key
   9daeede3…; the pre-repair step-½ grid on [−13/2,13/2]² fails
   EXACTLY 27 points, first at (−13/2, −5/2) with route −1 vs true 0;
   the current machinery fails 0. The catch is F2-clean as claimed
   (the placement is public; the sweep record is an after-the-fact
   anchor).
5. **Integrity.** F1 not fired (all-row mism 0; the pair-16 junction
   excepted as the registered defect, properly); F2 not fired; F3
   clean; 10.3 CPU-s ≪ the 5 CPU-min ceiling; the mandatory reads
   discharged with the Modelstamp read-state recorded honestly (HTML
   404, PDF route); λ142's UNADJUDICATED-FLAGGED provenance carried
   honestly throughout — nothing in this lane presents λ142 as
   adjudicated.

**One adjudication note on the BLIND scope (recorded, not a defect):**
the frozen bar's strong unscoped reading ("functional witnesses at
finite k do NOT certify junctions") is FALSE at this architecture —
W-VERT at finite k DOES certify (the λ78/E3 completeness argument is
mathematically sound: a PWA difference nonzero on any cell is nonzero
at some arrangement vertex, box corners included by construction). The
lane read the bar correctly and honestly: BLIND is scoped "for every
declared bounded placement" with the W-VERT non-evasion stated in the
same breath and priced by the PRICEY bar. The JOINT registered datum
is the true content and stands: **no placement is both affordable and
correct — cheap is blind (corners 10/10 evaded, interior grids 6/10,
¼-grids 2/10), correct is 7.95× the chain bytes.** Any restatement must
carry the joint form, never the unscoped BLIND reading.

**Registered (adjudicated):** the gauge-chain representation admits NO
affordable load-time functional certificate at this architecture. The
chain format's honest valuation extends one rung past λ142's
chain-lose: interpretability-only at 4× the form bytes, with a
hardening certificate at 8× the chains again — defects remain offline
battery-audit findings plus the free byte layer (param-continuity, the
Modelstamp tier: catches pair-16's param discontinuity, cannot see its
semantics). **Grade: CANDIDATE** (λ142's unadjudicated provenance noted;
the negative results are self-contained and fully re-verified here).
PORTFOLIO entry to follow. λ151 closes as a lane — **the wave-8
register is now fully resolved: every candidate fired or ruled, every
fired lane adjudicated.**
