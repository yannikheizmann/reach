# λ87 — INDEPENDENT ADVERSARIAL SECOND-HAND REPORT
## exp-051 / H015 comparison-key census (unit ONE HUNDRED-SEVEN)

Fired 2026-11-21. Scratch: `audits/scratch-l87/` (my own code:
`l87_redev.py`, `l87_battery2.py`, `l87_battery3.py`, `compare_replay.py`,
`replaytree/` — a full replay tree with symlinked frozen machinery so the
registered artifacts were never touched). All arithmetic in my checks is
exact Fractions; floats only where the registered object is itself a marked
float rendering (entropy, b_approx, timings).

---

## VERDICT

| Item | Verdict |
|---|---|
| **Overall** | **ACCEPT** |
| Registered outcome (BRANCH M — MIXED; ft_P = ft_V = ft_P(A_2) = 0, Δ = 0, P\* = 378, b = 0/28, join 0/28 both readings, 0 kink-escapes, \|A_K\| = 368) | **CONFIRMED** — independently re-derived, not merely reproduced |
| Deterministic replay | **CONFIRMED** — results JSON identical modulo timing meta; run-output identical modulo timing lines |
| Crash-repair audit (all three layers) | **CONFIRMED** — diagnosis, minimality, and BOTH halves of the orchestrator's strengthening critique verified first-hand |
| Catches | **1 latent, NON-FIRING** (CATCH-1: the D3 order-witness existence lemma is false in general — fail-loud, did not fire at this cohort); **1 latent note** (K∩D partition precedence) |
| Mandatory edits to landing artifacts | **NONE** |

---

## 1. DETERMINISTIC REPLAY (duty 1)

Re-ran the census fresh from HEAD in a copied tree
(`audits/scratch-l87/replaytree/…/run_exp051.py --launch`, `nice -n 20`,
15.2 s, exit 0; battery-first 73/73 held and gated all output).

- **results-e051.json: IDENTICAL to the registered artifact modulo
  timing-meta fields** (`seconds_*`, `near_cap_flag`,
  `total_seconds_wallclock_meta`, `cohort_level_seconds_meta`,
  `b_approx_meta`) — every non-timing field of all 28 cohort records, the
  368-anchor A_K list, all 378 pair rows, the join block, and the
  adjudication compared equal (`compare_replay.py`).
- **run-output.txt: identical modulo per-net seconds in the OK lines and
  the trailing path/total lines.**
- Headline outputs re-printed identically: |A_K| = 368; ft_P = 0, ft_V = 0,
  ft_P(A_2) = 0, Δ = 0; P\* = 378; join 0/28; BRANCH M.

**No divergence. Determinism claim holds.**

## 2. CRASH-REPAIR AUDIT — all three layers (duty 2)

**Layer 0 (attempt-1 diagnosis), first-hand from the transcript:**
`run-output-attempt1-CRASHED.txt` shows the full battery (72/72, line 73),
all 28 per-net stages, the A_K assembly, pair scan, P\* verification, join,
and the BRANCH M adjudication line (line 305) — and then ENDS: no
`results -> …` line, which the successful run prints after the write
(`run-output.txt` line 307). Consistent with a crash at the final write
after all computation, exactly as registered. The crashing dict contained
raw Fractions (e.g. `bytes_per_anchor_AK` — `run_exp051.py` line 846), and
`json.dump` without `default=str` raises `TypeError: Object of type Fraction
is not JSON serializable` — **which I reproduced first-hand** (battery 2,
§1: the reverted inline write raises on the Fraction-bearing probe dict).

**Layer 1 (writer's repair, minimality):** `git diff 67ae60c HEAD` on
`run_exp051.py` shows ONLY: (a) the LAUNCHED=True one-line launch act, (b)
`write_results_file(path, results)` (lines 232–240) with
`default=str` — the module's own serialization convention used everywhere
else, (c) routing the census write through it (line 1728), (d) the battery
case, (e) comments. **No registered quantity computed before the write is
touched.** The attempt-1 transcript's per-net lines match the landed run
line-for-line modulo timing, confirming the re-run was fresh and equivalent.

**Layer 2 (orchestrator's strengthening critique) — BOTH halves verified
first-hand, in a copy:**
- *First half (the writer's original case would NOT have caught the
  reverted bug):* CONFIRMED by direct demonstration. The writer's case as
  described called `json.dumps(probe, default=str)` — its OWN explicit
  `default`. I re-ran that exact call with the production write path
  reverted (bug present): the convention-only case **passes** (renders
  `"1/3"` correctly) while the reverted production path raises. The case
  tested the convention, not the call site.
- *Second half (the strengthened production-path case DOES catch it):*
  CONFIRMED by red/green in a copy. With `write_results_file` reverted to
  `default=None`, the strengthened case (which routes a real probe file
  through the helper, lines 1493–1509) **fails with TypeError**; with the
  shipped helper it passes and round-trips `1/3`, `-2/7`, `(1/2, 3/4)`
  verbatim. Registered battery transcript: 73/73 (up from 72 — the added
  case), consistent.

**The strengthening critique is correct in both halves.**

## 3. INDEPENDENT RE-DERIVATION (duty 3) — my own engine, no
`run_exp051` import (`l87_redev.py`)

My own code: naive exact Cramer solves for wall-wall and wall-∂W
intersections (no cache, no id()), closed-W filter, set-dedup, cohort
union + corners + origin; naive O(n²) rank counts; my own P/V key strings
per the §2.2 pinned encodings; my own sha256 func_key; my own pair scan on
content equality (D1 semantics).

- **(a) Wall enumeration / A_K:** my |A_K| = **368**, and my anchor list
  is **element-wise identical** to the registered `A_K.anchors`
  (Fractions compared by value). Per-net `n_walls`/`M` agree 28/28. The
  registered degenerate flags reproduce under my independent
  classification: **0 coincident wall pairs; 2 wall-on-∂W events** —
  `rand06` wall (0, 1/2, −2) on x2 = 4 and `rand09` wall (1/2, 0, −2) on
  x1 = 4. I attacked the D4 disposition on both: for each wob wall, its
  on-edge kink points inside W are exactly its intersections with the
  OTHER walls, and **none are missing from the net's contribution** (3/3
  and 3/3 present); the segment-intersection with ∂W adds only the W
  corners, already in A_K. No anchor is lost.
- **(b) Keys:** for ALL 28 nets (stronger than the rand02/rand25 minimum)
  my own value enumeration on the full A_K reproduces byte-for-byte: the
  registered `AK_P_key`, `AK_V_key`, `AK_values` (all 368 exact values),
  `AK_P_bytes`, `AK_V_bytes`, and the A_2 counterparts (81 values + keys +
  byte lengths) — **28/28 nets fully agree**. My own full-cohort pair scan
  on MY keys: **ft_P = 0, ft_V = 0, ft_P(A_2) = 0** — the registered 0/0/0
  and Δ = 0 confirmed by independent computation, not by trusting the
  engine.
- **(c) A_2 claim:** my own evaluation of all 28 nets on the 81-point
  integer grid matches the registered per-anchor values exactly, and my
  all-pairs comparison on my own A_2 keys separates **all 378 pairs**
  (superset of the demanded 10-pair spot-check). The plain grid is indeed
  as sharp as A_K at this cohort: the kink-tied design buys nothing
  cross-net.
- **(d) Byte counts:** re-derived by hand from the registered key strings:
  e.g. `AK_V_key(rand02)` = 2053 UTF-8 bytes = stored `AK_V_bytes` (and
  rand11 → 909, rand25 → 2781; likewise the P-layers). `bytes_region`
  hand-checked against the frozen formula 16·3·(#pieces+#walls) +
  2^{#walls} + 8 on rand02 (7+7 walls → 808), rand11 (3/3 → 304), rand25
  (5/4 → 456), and each equals the frozen `region["bytes"]` column and the
  registered `bytes_region` — the frozen columns are what is stored.
  My own byte scan: **0/28 wins**, bytes_V 909–3865 vs region 304–904;
  per-net ratio min 1.8551 (rand06) / max 7.5536 (rand01) — the README's
  "1.86×–7.55×" confirmed; P-layer range 830–1891 confirmed.
- **Witnesses:** 12 sampled registered pair witnesses validated exactly —
  coordinates are A_K anchors, the predicate f(x) ≤ f(y) ∧ g(x) > g(y)
  holds, and all four quoted values re-evaluate identically under my own
  `net_eval` calls. All 378 rows carry order witnesses (consistent with
  ft_P = 0 and no crash — see CATCH-1 for why this matters).
- **func_key / §14(ii) / §14(iii):** my own sha over
  `json.dumps(region, sort_keys=True, default=str)` matches the registered
  `func_key` 28/28; **28 distinct** (P\* = 378 pairs verified, no
  collisions). My own independent §14(ii) content check (my own glue over
  the frozen tropics calls + my own polygon-vertex enumeration, centroid of
  every full-dim cell): **220 cells over 28 nets, 0 failures** — the
  transferred corroboration role holds under my independent construction.
  My own §14(iii)-equivalent canonicality check passes 28/28.

## 4. THE §14 JOIN NEGATIVE CONTROL (duty 4)

Re-ran the join myself against
`experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json` with my own
func_keys: **value-set membership 0/28; netid-row equality 0/28**
(value-set size 7930 non-empty func rows; netid rows exist for ids 1–28,
so the row reading is a genuine test, not vacuous). A nonzero count would
have required a cross-family function-level collision (exp-039 is the
10,000-net random-W1 ensemble vs the exp-038 W1 = I cohort) — I could not
construct one, and the orchestrator's pre-adjudication verification stands.
Expected 0/28 under both readings: honest.

## 5. ADVERSARIAL BAR/GATE REVIEW (duty 5)

- **D1 semantics:** implemented exactly as ratified — content equality via
  `key.split("|", 1)[1]` (R/M/T layers after the netid; line 377), byte
  lengths on the FULL pinned strings (`utf8_len(P)`, lines 358–372, 558–
  559; hand counts include the netid). Pair-scan outcomes are consistent
  with this pinned rule (my own content-scan agrees, §3b).
- **D11:** the int-key restoration is necessary (raw re-dump of the
  json.loads round trip of rand02's region — |table| = 22 ≥ 16 — DOES
  differ from canonical, i.e. would fake a breach), sufficient (restored
  re-dump byte-identical, 28/28), and **non-vacuous** (a region with
  string-keyed table entries fires the check — demonstrated). The §14(iii)
  check verifies exactly what it claims: byte-stability.
- **CLOSED-W kink-escape (freeze item 5):** my own closed-box
  min ≤ 0 ≤ max check over each net's walls finds **0 escapes**, matching
  the registered count and the battery's tangent/straddle controls.
- **§7.4 trap reproduction:** my independent A_1 grid (−M + k(2M)/8) +
  smoke encoding recomputes **25/25/520, 9/59/284, 21/30/460** exactly.
- **Adjudication code vs the frozen §5 + §13 item 3 partition**
  (`adjudicate`, lines 881–941): forced-MIXED rules ordered as registered
  (VOID/INFEASIBLE → func_key collision → ≥5 escapes → |A_K| < 20 → bars);
  bars S/T/F/K/D/M with the boundary numbers battery-probed (incl.
  ft_P ∈ {0, 37, 38, 189}, b ∈ {9/28, 14/28, 19/28}, 18/26 escape
  exclusion). For the registered values: D (ft_P ≥ 189) no; K (ft_P ≥ 38)
  no; S (b ≥ 19/28) no; T (1 ≤ ft_P) no; F (9/28 < b) no → **M — MIXED**,
  the honest catch-all. `b = F(0,28)` = 0 with denominator 28 (0
  escapes), byte wins 0. No other branch condition can misfire on these
  values.
- **Encoding attack (§10 item 5):** the encodings are fixed-format
  (`KEYP:%s|R:…|M:…`, `KEYV:%s|R:…|T:…` — no per-net slack). Any
  single-char → single-char delimiter substitution leaves every byte
  length unchanged, so adjudication cannot flip under delimiter
  perturbation. Robustness margin quantified: the SMALLEST per-net gap
  bytes_V − bytes_region is **605 bytes (rand11)**, larger than even the
  total count of all 367 R-layer commas — no plausible encoding
  compaction flips a single net, let alone the 19 the S branch needs.

## 6. THE PREREG §10 SECOND-HAND ITEMS (duty 6)

1. **Soundness lemma:** differing preorders on a shared anchor set ⟹
   distinct functions — PROVEN trivially by contrapositive (f = g ⟹
   identical preorders); no counterexample possible. **Converse-failure
   attack:** the strongest false-tie mechanism inside the prereg's scope —
   a pair agreeing on ALL of W — is RULED OUT for this cohort by the data
   itself: ft_V = 0 means no two nets' value vectors on A_K ⊂ W coincide,
   so no pair agrees on all of W (my own ft_V = 0, §3b). The rescaling
   blind spot did not fire either (ft_P = 0, my own scan).
2. **Anchor-set rule:** determinism verified (my independent enumeration
   reproduces A_K exactly from the frozen cohort + frozen walls);
   degenerate handling attacked (§3a: wob walls lose no anchors;
   coincident pairs: none in cohort; battery L2 cases verified in the
   transcript); anchors on walls well-defined (net_eval exact — control
   case confirmed). No pair A_K provably cannot separate was found — my
   own 378-pair scan separates everything.
3. **Hand recomputation of the corrected §7.3 table:** all entries
   confirmed by my own construction + exact evaluation: C1 values
   0,0,1,0,0,1,1,1,2 / ranks 0,0,4,0,0,4,4,4,8 / mults 4,4,1; C2
   values 0,0,2,0,0,2,2,2,4 with ranks AND mults identical to C1
   (transform-invariance), P content-equal (false tie), V 41 bytes
   not content-equal; C3 values 0,0,−1,0,0,−1,1,1,0 / ranks
   2,2,0,2,2,0,7,7,2 / mults 2,5,2; byte counts **35/41/42** by string
   length; witness ((0,1),(1,0)): c ties 1 vs 1, e strict −1 vs 1. **No
   disagreement with the frozen table.**
4. **Reproduction:** all 28 nets re-run end-to-end by my own engine
   (superset of the ≥3-net minimum) — keys, byte counts, tie statistics,
   func_keys, entropies (spot: rand02 H = 2.970708290482, rand25 H =
   4.757366082683, both matching to < 1e-12), and the §7.4 smoke numbers
   all reproduce exactly.
5. **Encoding attack:** done (§5 above).
6. **Adjudication:** re-adjudicated — M is correct under the frozen bars;
   the W-scope bias wording is carried verbatim in the results layer;
   MIXED stays MIXED.

## 7. COUNTEREXAMPLE SEARCH (duty 7) — I tried; the landing held

- **Two nets with content-coinciding A_K keys (refuting ft_P = 0):** none
  exist — my own full-cohort key construction + all-pairs scan found 378/378
  P-content separations (and V-content, and A_2).
- **A missed wall-wall vertex:** my independent enumeration (different
  code path, no cache) produced the identical 368-anchor set; the only
  degenerate branches live in the cohort (2 wob, 218
  wall-parallel-to-boundary flags) were re-derived and shown lossless.
- **A rank-vector collision func_key would catch:** none (ft_P = 0 mine).
- **Byte-accounting asymmetry:** the one asymmetry — the key strings carry
  the netid, the region column does not — is exactly the D1-pinned rule
  (byte lengths on FULL pinned strings; the §7.3 hand counts include the
  netid) and is a ~12-byte constant per net, nowhere near the 605-byte
  minimum gap. No flip possible.
- **Δ = 0 reading error:** my own ft_P(A_2) = my own ft_P = 0.
- **The H014 cross-note** (same-cohort legitimacy check): exp-050's
  registered `bytes_mom_W` runs 25–33 bytes (rand03/rand16 → 25, rand29 →
  33) with 28/28 byte wins against the same frozen bytes_region column —
  the "moment fingerprint dominates at scope" note is consistent with the
  frozen exp-050 results.

---

## CATCHES AND NOTES

### CATCH-1 (LATENT, NON-FIRING — no effect on the registered outcome;
### no edit to landing artifacts demanded)

**The D3 order-witness existence lemma is FALSE in general.**
`run_exp051.py` D3 (lines 83–92) and the frozen prereg §3.5 output 5
(PREREGISTRATION-H015-EXP051.md lines 227–231) claim that whenever the
P-key separates, an order witness (x, y) with f(x) ≤ f(y) but g(x) > g(y)
exists ("rank vectors determine the preorder on the indexed anchor set;
battery-asserted"). Counterexample (exact, demonstrated in
`l87_battery2.py` §9): f-values (0, 1, 2), g-values (0, 1, 1) on any
3-anchor set. Rank vectors differ ([0,1,2] vs [0,2,2] — the P-keys
SEPARATE: g merely coarsens f's strict order into a tie), but NO pair
satisfies the witness predicate — a coarsening has no strict inversion.
The code's reaction would be the assert at lines 779–781 ("P-key
separation without an order witness (engine bug)") — an AssertionError
raised in `pair_scan` OUTSIDE `safe_analyze`, i.e. a whole-census crash,
not a VOID. Severity assessment:

- It is **fail-loud, not fail-wrong** — it can never silently misreport.
- It **did not fire** at this cohort: all 378 separations carry order
  witnesses (verified in the registered JSON; 12 re-validated exactly),
  so every registered quantity is unaffected.
- It is **reachable in principle**: ties on A_K are massive in this cohort
  (max multiplicity 71 on A_2), so a coarsening-mode P-separation between
  two cohort-like nets is plausible in a successor cohort.
- Battery coverage gap: the witness battery cases (lines 1265–1285) test
  inversions and f-ties, but never the coarsening mode — consistent with
  the false lemma never being exercised.

**Disposition recommendation for the orchestrator (future preregs /
successor experiments only; this landing needs no edit):** the rigorous
general difference certificate for a P-separation is "the lex-first anchor
where the rank vectors differ, with both exact value vectors" (a
rank-difference witness; the registered order witness remains valid
whenever an inversion exists). Any successor experiment using this
witness policy must re-register that form; the §3.5 registered witness
sentence and D3's lemma line should not be copied forward as-is.

### NOTE-1 (LATENT, NON-FIRING): K∩D partition precedence

The frozen §5 bars overlap in exactly one region of outcome space:
ft_P ≥ 189 ∧ b ≤ 9/28 satisfies both K and D. The code resolves D first
(line 911 before line 914); a strict textual order of §5's list (K
preceding D) would give K. §13 item 3's "verified as a PARTITION" claim
implicitly required this precedence call, which is nowhere pinned in the
frozen text. Non-firing here (ft_P = 0), and the two branches have
identical kill semantics (both park H015 as a scoped negative), so no
outcome could have been affected materially. Recording for completeness.

### My own probe defects (disclosed, per the programme's auditor-audit norm)

- `l87_battery2.py` §3 printed "C3 ranks … mults 2,5,2: False" — MY
  assertion bug (`sorted(set(v3)).count(-1) == 0` — nonsense clause); the
  corrected check in `l87_battery3.py` confirms mults [2,5,2] ✓.
- `l87_battery2.py` §2's "genuine-breach" probe (unsorted first dump) was
  mis-designed — json.loads + sort_keys re-canonicalizes it, so it is not
  a region-structure breach; the correct non-vacuity demonstration
  (string-keyed table fires the check) is in `l87_battery3.py` §2.

## STRENGTHENINGS

None demanded. (For successors: adopt the rank-difference witness of
CATCH-1; pin the K/D precedence if the §5 bar text is ever reused.)

## SUMMARY FOR THE ORCHESTRATOR

I attacked the exp-051 landing from every angle in my remit and failed to
break it. The fresh replay is deterministic (results identical modulo
timing meta). The three-layer crash-repair story checks out first-hand:
the attempt-1 transcript is consistent with a crash at the final write
after complete computation; the registered→landed diff touches nothing
computational; and BOTH halves of the orchestrator's strengthening
critique are correct — I demonstrated the writer's convention-only
json.dumps case passing over a reverted production write, and the
strengthened production-path case failing red/green. My fully independent
engine (own wall solves, own ranks, own keys, own pair scan, own func_keys,
own byte and join accounting, own §14(ii) centroid check over all 220
cells) reproduces every registered quantity: |A_K| = 368 identical,
28/28 nets' A_K and A_2 keys/values/bytes identical, ft_P = ft_V =
ft_P(A_2) = 0 by my own scan (so Δ = 0 is real: the 368-anchor kink-tied
design buys nothing over the plain 81-point grid), P\* = 378 with 28
distinct func_keys, b = 0/28 with a 605-byte minimum per-net gap (robust
to any encoding perturbation), join 0/28 under both readings, 0
kink-escapes, trap numbers exact, corrected §7.3 table exact, witnesses
valid. The one genuine defect I found is latent and fail-loud: the D3
order-witness existence lemma is false in general (a P-separation by
coarsening has no inversion witness; the code would crash on it), it did
not and could not silently affect this landing, and it demands only a
future-facing re-registration note. **Verdict: ACCEPT.**
