# P-N2 — near-duplicate clusters + exact deltas: can the per-net
# scheme beat the entropy floor when slices only NEARLY repeat?
# PREREGISTRATION (write-first, frozen BEFORE any run)

Probe lane for `hypotheses/H037-pernet-joint-optimization.md`
(USER ADDENDUM-2 binding; P-N1 LANDED K-N1: ZERO exact whole-slice
repeats, k = n on every net — P-N2 is the addendum's next rung).
All results PROVISIONAL (§18/§28) until adjudicated. **Both-way
bars frozen below; either direction is a clean finding.**

**Plain-language question (rule 22):** when a single trained net's
slices only NEARLY repeat (small exact rational deltas), can
templates + labels + exact residual deltas store the tensor in
fewer bits than the entropy floor at the exact gate? **Goal
property: STORAGE. Scale: the frozen exp-024 trained cohort (36
nets; bars on the 22 certified-nonconstant fight set, the 14
const nets = degenerate context).**

## 1. BINDING imports (never re-derived)

1. `audits/wp-harness-protocol/executor.py` (sha-pinned at load):
   rebuild_corpus, quantize_layers, certified_error, build_ipnet;
   `results-wph.json` row zero (`ent_bytes_b8` = the b=8 entropy
   floor, err = 0 on all 36 — the matched exact boundary; the b=8
   raw_bytes; `bytes_star_1_16`).
2. `results-wpp7.json` const_tags (14; P-CONST trained-only, the
   §4-clarified convention).
3. The P-N1 executor's census machinery (this lane's own
   predecessor, committed ecb3eb2): transmitted slices per
   axis-combo, exact product-form surprisal arithmetic, P-RECON
   byte-equality rebuild.
4. Prior art (from the H037 registration scan, cited not re-run):
   Deep Compression's k-means codebook + indices (Han–Mao–Dally
   1510.00149) is the nearest relative — lossy trained quantization
   with accuracy-heuristic acceptance; P-N2's deltas: EXACT
   residuals, surprisal-priced, at the CERTIFIED function-error
   boundary, exact arithmetic, the scheme's own best-choice floor.

## 2. The scheme's floor (frozen)

Per net, per axis-combo (the 8 combinations, P-N1 convention):

- **Transmitted structure:** a CLUSTERING of the transmitted
  slices (the scheme's optimizer picks ANY partition — enumerated
  EXACTLY: all partitions of n ≤ 10 slices); per cluster ONE
  template (any member — enumerated, min-bits choice) + per-slice
  label + per-slice exact residual = the delta tuple
  (slice − template), exact rationals on the b=8 lattice.
- **g:** address → (cluster template, label, residual) → slice
  lookup; bits(g) = templates + the axis choice.
  **Templates are TRANSMITTED VALUES, never member pointers**
  (design correction at executor-authoring verification, pre-run:
  the skeleton's earlier "⌈log₂ #partitions⌉ + ⌈log₂ #members⌉
  choice bits" was wrong — the labels themselves encode the
  partition, and a transmitted template value needs no pointer;
  with this the P-N2 space nests P-N1's EXACTLY: an
  equality-clustering costs precisely P-N1's floor, so
  floor(P-N2) ≤ floor(P-N1) on every net). **Choice cost = 3
  axis bits**, nothing else; template candidates per cluster =
  member values ∪ {coordinate-wise rounded mean} ∪ {coordinate-wise
  medians} (a declared generous candidate set covering the standard
  VQ choices; full-lattice template optimization is out of scope
  and a K verdict is reported with this scope declared).
- **Prices (all exact, all consistent with P-N1):**
  - templates: raw at b=8 (8 bits/value — the imported raw
    convention);
  - labels: empirical surprisal under the cluster-multiplicity
    distribution (the P-N1 label_bits_exact product form);
  - residuals: empirical surprisal under the whole net's exact
    delta-value distribution (per-coordinate signed deltas; the
    same product form — the user's bits(residualᵢ) surprisal
    frame; **declared generous-to-the-scheme**: the delta
    distribution's own description is NOT charged — recorded as
    the standing caveat; if this floor loses, the scheme loses a
    fortiori).
- **L_bits** = template_bits + label_bits + residual_bits +
  choice_bits + 8 (header); **L = ceil(L_bits/8)**.
- **The floor** = min over (axis-combos × partitions × template
  choices). n ≤ 10 ⇒ Bell(10) = 115975 worst case; feasible
  exactly.

## 3. Baseline + bars (frozen)

- **Baseline:** `ent_bytes_b8` (matched certified error 0).
  Contexts: b=8 raw_bytes; the minimal-exact-budget entropy floor;
  headerless; bytes_star_1_16.
- **W-N2 fires iff the floor L < ent_bytes_b8 on ≥ 8 of the 22**
  fight nets.
- **K-N2 fires iff the floor L ≥ ent_bytes_b8 on ≥ 15 of the 22.**
- Between: MIXED. A K here does NOT close the lane (P-N3/P-N4
  remain); a null across ALL FOUR closes the per-net scheme per the
  addendum. Degenerate attribution as in P-N1 (all-zero or k=1
  clusterings marked).

## 4. Controls (all must fire; silence = FAIL)

- **P-RECON:** per net, templates + labels + residuals rebuild the
  b=8 tensor byte-equal (the exactness certificate).
- **P-B8EXACT / P-RAWCONV / P-CONST / P-DET:** as P-N1 (imported
  conventions re-verified first-hand).
- **RED-cluster:** a corrupted residual must break P-RECON.
- **RED-float:** any float on the value path raises.
- **P-PN1-CONSISTENCY:** at the all-singletons partition (every
  slice its own cluster, zero residuals), P-N2's L must equal
  P-N1's L_ent per net (the machinery nests).
- **P-ENUM:** on a hand case (3 slices with a known best
  clustering), the partition enumeration finds the hand-derived
  optimum.

## 5. Smoke battery (hand pins, frozen)

- **HC-N2-A (two identical + one distinct):** [2,2,1,1] with W1
  rows (1/2,1/2),(1/2,1/2) — the best partition clusters the
  identical rows (0 residual bits), giving exactly P-N1's A-rows
  numbers; the all-singletons partition gives the P-N1-B-style
  no-cluster cost; both asserted by hand.
- **HC-N2-B (near-duplicate pin):** slices (1,0),(1,1),(4,5):
  clustering {(1,0),(1,1)} with template (1,0) has residual delta
  (0,1) — hand-computed residual surprisal vs the singleton cost;
  the better of the two asserted by hand.
- **HC-N2-C (choice-cost pin):** the choice cost is exactly the 3
  axis bits (labels encode the partition; templates are
  transmitted values) — asserted on HC-N2-B's optimum; and at the
  all-singletons AND all-equality partitions P-N2's L must equal
  P-N1's L_ent exactly on HC-N2-A (the nesting pin).
- REDs + the P-PN1-CONSISTENCY spot on two named imported nets.

## 6. Cost

Exact enumeration, minutes-class at nice 19 (Bell(9) = 21147 × ≤8
combos × 36 nets, µs-scale evaluations); coexists with the heavy
slot per policy.

## 7. Output

`results-pn2.json` + `report.md`; combined wc -l ≤ 150 verified
before commit.
