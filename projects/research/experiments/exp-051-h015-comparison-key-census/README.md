# exp-051 — H015 comparison-key census (REGISTERED, NOT LAUNCHED)

Executor for the FROZEN prereg
`knowledge/frontiers/FH/PREREGISTRATION-H015-EXP051.md` (§1–§13,
incl. the §13 freeze layer: the corrected §7.3 control table, the
CLOSED-W kink-escape convention, the item-6 executor mandates) AND
the binding §14 ERRATUM + ADJUDICATION LAYER (the exp-039 join
re-registered as a negative control with expected 0/28; the
corroboration role transferred to an exhaustive per-cell `net_eval`
content check; the serialization-canonicality self-check; P* verified,
fresh computation ground truth).

**Status: REGISTERED NOT LAUNCHED.** `LAUNCHED = False` in
`run_exp051.py`; the census is the orchestrator's separate launch act
(a one-line queue edit after executor review), and `--launch` refuses
until then. The only sanctioned execution at registration is
`--selftest` (the battery; seconds-scale single-net smokes only — no
census, no cohort pair scan, no results files). No results were
produced by this registration.

## Files

- `run_exp051.py` — the executor (`--selftest` / `--launch` CLI;
  launch mode runs the battery FIRST and gates all output; census
  writes `run-output.txt` + `results-e051.json` into this directory).
- `selftest-output.txt` — the verbatim 72/72 battery transcript
  produced at registration (the only compute sanctioned).
- `README.md` — this file.

## The battery (72/72 PASS, verbatim transcript in selftest-output.txt)

- §7.3 known-answer controls with the CORRECTED (§13 item 1) values:
  C1/C2/C3 constructed IN-FORMAT in the frozen [2,2,2,1] architecture,
  confirmed by construction AND exact spot evaluation; C1 values
  0,0,1,0,0,1,1,1,2 / ranks 0,0,4,0,0,4,4,4,8 / mults 4,4,1; P-key 35
  bytes, V-key 41 bytes verbatim; C2 ranks/mults identical (the
  registered FALSE-TIE control: P content-equal, V 41 bytes not
  content-equal); C3 values 0,0,−1,0,0,−1,1,1,0 / ranks
  2,2,0,2,2,0,7,7,2 / mults 2,5,2, V-key 42 bytes verbatim (the
  registered SEPARATION control), with the registered witness
  predicate ((0,1),(1,0)): c ties 1 vs 1, e strict −1 vs 1. C1
  structural: 4 cells, exactly walls x1=0, x2=0, M=2.
- BOTH outcomes exercised END-TO-END in the PRODUCTION calling paths
  (the twice-learned crash lesson): the real `pair_scan` on
  C1/C2/C3 (false tie AND separation, ft counts, witnesses with exact
  values), the real key/byte assembly (`make_key_record` → pinned
  strings + byte lengths), the real `byte_accountings` on real frozen
  columns (bytes_V(C1)=41 < bytes_region(C1)=300 win path; per-anchor
  normalization 41/9), and the full §5 adjudication partition (S/T/F/
  K/D/M + boundary numbers ft_P ∈ {0, 37, 38, 189}, b ∈ {9/28,
  14/28, 19/28} + b=18/26 with 2 kink-escape exclusions + all forced
  rules).
- §7.4 trap reproduction (provenance-flagged): rand02 25
  distinct/81, max mult 25, smoke-encoding 520 bytes; rand11 9 / 59 /
  284; rand25 21 / 30 / 460 — all exact, verified first-hand at
  registration under the registered A_1 grid rule and the smoke
  encoding (`R:…|T:…`, no netid).
- §14: the join NEGATIVE control correctly reports NO MATCH against
  the real exp-039 file (and a positive control proves it CAN report
  a match); the exhaustive §14(ii) content check (every full-dim
  cell, term == net_eval at centroid) runs in-stage for every smoke;
  the §14(iii) serialization-canonicality check runs in-stage; P*
  verified not assumed; the func_key-collision contingency detected
  in a synthetic case.
- L1/L2/L3: content-keyed solve cache (value-equal walls hit one
  entry, no id()); every degenerate branch flagged with a case
  (parallel, coincident, wall-on-∂W, parallel-to-boundary, vertex
  outside W, vertex on ∂W); exact Fractions everywhere (floats only
  as clearly marked renderings — entropy, timings, b_approx).
- Seconds-scale single-net smokes: full per-net stages on rand02,
  rand11, rand25 (all gates; total battery ~1.4 s).

## Registered design decisions (the D-pattern; for orchestrator review)

All dispositions of frozen-text ambiguity; none widens any claim:

- **D1 — key equality is CONTENT equality.** The §2.2 encodings embed
  the netid label; string equality across two nets would be vacuously
  false (ft_P ≡ 0, killing the census). The §13 freeze's own
  "CONTENT-EQUAL" wording pins equality to the R/M/T layers after
  the netid label. Byte lengths measured on the FULL pinned string
  (the §7.3 hand counts include the netid).
- **D2 — A_1 anchor order lex ascending.** The registered A_1 targets
  (distinct counts, max multiplicity, smoke-encoding bytes) are
  order-invariant (rank multisets, digit lengths, value-sorted T-list
  do not depend on anchor order); the smoke's row-major order is not
  registered anywhere. Verified first-hand: 520/284/460 reproduce
  under lex order. Primary sets (A_K, A_2) use lex order per §2.2.
- **D3 — witness policy.** The registered order witness exists
  whenever the P-key separates (rank vectors determine the preorder on
  the indexed anchor set; battery-asserted). When only the V-key
  separates (P content equal — the rescaling blind spot), no order
  witness can exist; the difference certificate is then a VALUE
  witness (lex-first anchor with f(x) ≠ g(x), exact values,
  witness_type = "value"). A rigorous difference certificate in both
  cases, as §3.5 demands.
- **D4 — degenerate dispositions.** Coincident wall pairs contribute
  no vertex (kink content still collected via other intersections);
  a wall coincident with a ∂W line contributes nothing beyond the W
  corners (already in A_K; segment intersection, its point content is
  covered by other pairs); both flagged with counts, never silent.
- **D5 — cost-cap scope.** The 60 s cap covers analyze + the A_K key
  assembly (the full per-net §2+§3 computation); cohort-level stages
  (A_K union, pair scan, accounting, join, adjudication) are
  meta-timed and reported, not per-net capped (exp-050 D9 precedent;
  a cohort stage > 60 s is recorded and forced-MIXED).
- **D6 — entropy** is the exp-039 log2 convention: a clearly marked
  float rendering of exact value-class counts (counts reported
  exactly alongside).
- **D7 — kink-escape consistency assert.** The flag's rigorous ground
  is the wall geometry (no region wall meets closed W ⟹ f affine on
  W); as a consistency assert, the corner-fitted affine form must
  agree with net_eval on all 81 A_2 anchors (exact). Closed-W
  convention per §13 item 5 (no cross-experiment comparability
  claimed).
- **D8 — join readings.** Both recorded (value-set membership and
  netid-row equality), both expected 0/28; nonzero = investigation
  gate, reported, never a gate failure, never a silent pass.
- **D9 — bad nets.** VOID/INFEASIBLE recorded, never patched; pairs
  involving them recorded and excluded from denominators; any bad net
  forces MIXED (exclusions can never silently adjudicate a branch).
- **D10 — A_K stored once per cohort**; per-net records carry the
  marginal (§2.3(ii)).
- **D11 — §14(iii) re-read semantics.** JSON has no integer object
  keys; the re-serialization pass restores int keys of the pattern
  table after the json.loads round trip (the re-read structure) and
  requires byte-identical dump + sha. Without the restoration the
  json artifact ("10" < "2" lexicographic) would fake a breach on
  every net with ≥ 16 pattern-table keys. Flagged as a disposition of
  "re-read region structure"; if the orchestrator reads §14(iii) more
  strictly, this is the one line to re-register.

## Epistemic scoping (binding, carried in every results layer)

The order key on ANY finite anchor set is a FINITE/SAMPLING
instrument for the function — lossless BY CONSTRUCTION only for
threshold/comparison queries ON A; NOT lossless for the function; no
finite-anchor key can EVER certify functional equality (strictly
increasing transforms and differences outside the anchor set are
structural blind spots); func_key remains the only equality
certificate.

## W-scope bias (§4, registered, carried verbatim)

The key side is W-scoped (A_K ⊂ W) while bytes_region covers the
whole certified box — the comparison favors the key on scope. A byte
win is a win against the incumbent WHOLE-BOX region form, nothing
stronger. bytes_dag = N/A (no such column in the frozen reps.py — §13
item 4 / D7).

## Cost honesty / projected census cost

Battery smokes (rand02/11/25 full per-net stages): ~0.45 s/net;
§8's projection (well under 1 s/net, whole census < 60 s serial) is
confirmed by the smokes. The census adds: per-net A_K key assembly
(|A_K| exact net_eval calls, |A_K| = the reported first output),
the 378-pair scan (string content equality + O(n log n) witness
searches), byte/entropy/join/adjudication (exact string/Fraction
operations). Projected total: **seconds-scale, < 60 s single-CPU
serial** — two orders of margin under the 60 s/net cap. Any net
within 2× of the cap is flagged; per-stage and per-net timings are
registered outputs.

## Launch

The orchestrator flips `LAUNCHED = True` (one-line queue edit) after
executor review, then runs `python3 run_exp051.py --launch`: the
battery re-runs first and gates ALL output; the census writes
`run-output.txt` + `results-e051.json` here.

## LAUNCH REVIEW (orchestrator, 2026-11-21 — the launch act's prerequisite)

Registration reviewed first-hand: self-test battery REPRODUCED by
the orchestrator (72/72 PASS, 1.36 s smoke). Both substantive
catches RATIFIED as dated pre-launch clarifications (before any
census data exists — the exp-050 §5-gap-fill precedent):

**D1 RATIFIED (the primary-metric semantics):** key equality is
CONTENT equality on the R/M/T layers after the netid label —
literal full-string equality would differ on the netid for every
pair, making ft_P ≡ 0 vacuously and the S branch unfalsifiable.
The §13 freeze's own "CONTENT-EQUAL" wording pins exactly this
reading. Byte lengths remain on the FULL pinned strings (the
storable object, per §2.2). The second hand adjudicates against
this pinned rule.

**D11 RATIFIED (the §14(iii) implementation):** the
canonicality check restores int keys after the json.loads round
trip before re-dumping — a raw round trip would fake a breach on
every net with ≥16 pattern-table keys (JSON string-sorts "10" < "2").
The restored-key check verifies exactly what §14(iii) intends:
byte-stability of the serialization.

The writer's two battery-side arithmetic slips (bytes_net 256; the
18/26 escape-exclusion case) were caught by the battery itself
against the frozen columns and fixed — the known-answer discipline
working as designed.

LAUNCH DECISION: GO. Census projected seconds-scale (< 60 s,
two orders of margin); the orchestrator flips LAUNCHED=True and
invokes --launch.

## RESULTS LAYER (2026-11-21 — PROVISIONAL until the λ87 second hand)

**Attempt 1 CRASHED at the FINAL WRITE** — the census computed to
completion (all per-net stages, the pair scan, the adjudication) and
then `json.dump(results, f, indent=1)` raised TypeError on a raw
Fraction in the results dict: the module's own serialization
convention (`default=str`, Fraction -> "n/d") was applied everywhere
else but omitted at this one call. The partial results-e051.json was
corrupt and is superseded. Transcript preserved:
run-output-attempt1-CRASHED.txt. THIRD OCCURRENCE of the
production-path lesson (exp-049: stale merged intervals;
exp-050: caller/convention mismatch; exp-051: the results-file
WRITE path — a production path the battery never exercised).

**Orchestrator strengthening at landing review:** the writer's
repair battery case called `json.dumps` with its OWN explicit
`default=str` — a CONVENTION test that would NOT have caught the
reverted bug (the call site could regress while the case stayed
green). Fixed by factoring `write_results_file(path, results)` and
routing both the census write and the battery case through it; the
case now writes a real probe file through the PRODUCTION helper.
RED/GREEN verified first-hand by the orchestrator: a reverted helper
(default=None) raises TypeError on a raw Fraction, so the case fails
on reverted code. 73/73. The fresh census was re-run from HEAD
(15.0 s) so the registered artifacts are produced by the registered
code; outcomes identical to the first repaired run.

**Registered outcomes** (verified first-hand against
results-e051.json + run-output.txt):
- 28/28 nets OK; 0 kink-escapes; 0 VOID/INFEASIBLE; battery-first
  73/73; |A_K| = 368 (cohort-canonical; contingency 20 far away).
- **P\* = 378 verified not assumed; no func_key collisions.**
- **ft_P = 0** — the pure comparison key on A_K separates ALL 378
  certified-distinct pairs; **ft_V = 0** (V-layer too); and
  **ft_P(A_2) = 0 with Δ = 0** — the plain 81-point integer grid
  ALSO separates all 378 pairs. **The kink-tied anchor design buys
  NOTHING cross-net at this scope.** The within-net tie phenomenon
  is real (max multiplicity 71 on A_2; 59 on A_1 — the trap exhibit
  reproduces) but irrelevant to cross-net separation.
- **b = 0/28** — bytes_V(A_K) 909–3865 vs bytes_region 304–904:
  the key is 1.86×–7.55× BIGGER for every net (P-layer 830–1891).
  The storage leg is DEAD at scope.
- Join negative control: 0/28 under BOTH readings, as registered
  (expected; the investigation gate did not fire).
- **BRANCH: M — MIXED** per the frozen partition: the record's
  K-branch prediction ("lossier AND bigger") HALF-fired — bigger
  yes, lossier NO (ft_P = 0), so the both-conditions K cannot
  fire and the catch-all M is the honest landing. MIXED stays
  MIXED; no post-hoc refinement without a fresh-cohort prereg.

**Honest reading (registered):** at cohort scope the comparison-key
paradigm is a VALID but VERBOSE cross-net distinction instrument:
sharp on every layer, but 1.9×–7.6× more expensive than the frozen
region representation, and its anchor-set sophistication (368
kink-tied anchors) is unjustified — the plain integer grid separates
the same 378 pairs. Registered cross-instrument note (legitimate:
the SAME frozen cohort): H014's moment fingerprint separated the
same 378 pairs with ONE rational per net at 25–33 bytes (11×–36×
CHEAPER than bytes_region); H015's key achieves the same separating
power at 909–3865 bytes. At this scope the moment fingerprint
DOMINATES the comparison key on both legs. This is a scoped negative
for the anchor-order-type representation candidate.

Status: PROVISIONAL until λ87 (the NEW second hand) lands and is
adjudicated per §28.

## ADJUDICATION LAYER (orchestrator, 2026-11-21 — λ87 ACCEPT, D019)

The landing is FINAL (no longer PROVISIONAL). λ87's verdict ACCEPT
was verified first-hand at adjudication: its CATCH-1 counterexample
(f = (0,1,2), g = (0,1,1): P-keys separate, no order witness)
machine-verified by the orchestrator — the D3 lemma is false in
general, latent and fail-loud, non-firing on this cohort; pinned
in the prereg §16 erratum layer for successors. NOTE-1 (K∩D
resolved D-first) pinned likewise. Its independent engine
reproduced everything (28/28 nets, the 368-anchor list, all keys
and byte lengths, ft_P = ft_V = ft_P(A_2) = 0, the 605-byte
minimum gap, trap numbers, the 220-cell centroid check, both
wall-on-∂W degenerate cases lossless). The landing's MIXED
structure and the H014 cross-note stand.
