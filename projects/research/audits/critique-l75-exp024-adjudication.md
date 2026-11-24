# Critique λ75 — exp-024 trained-net census adjudication audit (UNIT NINETY-THREE)

Second-hand adversarial audit, 2026-11-20. Remit: CRITIC-PROTOCOL.md
lines 4236–4261 (six items). Sources read: exp-024 README.md (registered
§5 hypotheses + run-3 dated layer), census.py (frozen registration
artifact), results/results-run3.json, results/run-output-run3.txt.
Note: the remit mentions a "PREREGISTRATION.md"; no such file exists —
the preregistration lives in README §0/§5 + census.py's registered
literals (README §0 declares census.py the frozen registration artifact);
audited as such.

Method: compute-first. Scratch scripts in `audits/scratch-l75/`
(`recompute_json.py` — exact integer/Fraction recomputation from the raw
per-net records; `rebuild_sample.py` — independent rebuild of 10
survivors with my own |Q_H|/k_s derivation; `cosmetic_plus1.py` — the +1
mechanism). All JSON-derived numbers are EXACT (integers and Fractions;
the only floats printed are display roundings).

## Item (i) — H-A per-architecture falsifier thresholds and counts

Registered falsifier (README §5 H-A): any surviving net with W ≥ 6
([2,2,3,1], [2,3,2,1]) or W ≥ 8 ([2,4,2,1]). Recomputed per-net from the
36 raw records (`recompute_json.py`): falsifiers by the W thresholds =
{a0: 6, a1: 4, a2: 6}; falsifiers by `ops_REGION ≥ ops_NET` = the same
{a0: 6, a1: 4, a2: 6}; direct ops wins = 20/36. Equivalence of the two
readings is data-verified, not assumed: for all 36 trained nets the
stored ops_region equals 5W+5 and the win flag equals (5W+5 < ops_net)
(a0: 5W+5<31 ⇔ W≤5; a1: <33 ⇔ W≤5; a2: <42 ⇔ W≤7 — the W thresholds
6/6/8 are exactly the negations). H-A's FALSIFIED-on-all-three verdict
is correct.

Script output:
```
(i) falsifiers by registered W thresholds (W>=6/6/8): {'a0': 6, 'a1': 4, 'a2': 6}
(i) falsifiers by ops_REGION >= ops_NET:             {'a0': 6, 'a1': 4, 'a2': 6}
(i) ops_REGION < ops_NET wins: 20/36
(i) ops_region==5W+5 and win-flag consistent for all 36 trained: True
```

Non-blocking observation: README's H-A paragraph says "(Max W observed:
17)". 17 is the RANDOM control net rnd-a2-s2's W; the max over TRAINED
nets is 15 (bump-a2-s1). The frontier paragraph ("W up to 17 on
[2,h,2,1]-class nets") is fine; the H-A placement is a slightly
misleading gloss, not a wrong number.

**VERIFIED** — counts {6,4,6}, 20/36, and the per-arch threshold logic
all reproduce exactly from the raw per-net records.

## Item (ii) — H-B win-fraction 0.278 over the full survivor set

Registered: ≥ 50% of trained G-2 survivors on the REGION-bytes win side;
denominator = survivors, answered iff ≥ 24 (second-hand rule). Survivors
36/36 ≥ 24, attrition 0 (raw output: 45 `ok` lines, 0 `ATTRIT`). Exact
recomputation of the registered boundary `16·3·(P+W) + 2^W + 8 <
16·#p + 16` from raw P, W, params: trained wins 10/36 = 5/18 =
0.2777… (README's 0.278 ✓, < 0.50 → honestly FALSIFIED); random control
0/9 on the win side (as predicted). The stored per-net
`region_wins_bytes` flags match my recomputation for all 45 survivors.

```
(ii) trained win-fraction (exact): 10/36 = 5/18 ≈ 0.2778
(ii) random control wins: 0/9
(ii) stored region_wins_bytes flags match boundary recomputation: True
```

**VERIFIED** — 0.278 over 36/36 survivors, random 0/9, honest
falsification.

## Item (iii) — H-C medians and the sub-census MISSES

Medians recomputed EXACTLY from raw R and m (not the stored floats):
trained 1/4 = 0.25, random 25/64 = 0.390625; trained < random → main
H-C CONFIRMED, answerable (36 ≥ 24, 9 ≥ 6). Sub-censuses (exact
fractions of 36): always-on/off 27/36 = 0.750 ≥ 0.30 ✓; duplicate-mask
11/36 = 0.3056 < 0.50 ✗ MISSED; dead unit 31/36 = 0.8611 ≥ 0.30 ✓.
Random controls: always-on/off 3/9, duplicate 0/9, dead 5/9. All five
numbers match the README.

Adjudication of the two honest-miss questions:

1. **Duplicate-mask 0.306 < 0.50.** The ≥ 50% bar IS a registered
   prediction with a numeric threshold (README §5 H-C: "≥ 50% carry a
   duplicate-mask subpattern"). The registered falsification clause of
   H-C covers only the medians, so this is a failed *prediction*, not a
   falsified *hypothesis* — and the README records it exactly so
   ("✗ MISSED (registered prediction failed)"). Honest.

2. **"(vs ~0% random)" on dead units.** Textually, the parenthetical is
   attached to the ≥ 30% trained bar as color commentary; it has no
   threshold, no falsifier clause, and no random-side denominator rule.
   The registered test structure ("Falsified if medians are equal or
   ordered the other way") never makes the random side a test. Verdict:
   **gloss, not a registered test** — so no registered test was
   falsified by dead 5/9 — but the gloss was empirically WRONG, and the
   README says exactly that ("the 'vs ~0% random' contrast … is WRONG
   for dead units (untrained random nets carry them too)"). The random
   rule (weights ±k/64/fan-in, biases ±k/64 on a certified box around
   the origin) plausibly produces zeroed-out units often, so 5/9 is
   credible. The honest-record requirement is met: the failure is
   recorded in the dated layer, not hidden.

```
(iii) median R/2^m trained (exact): 1/4 0.25
(iii) median R/2^m random  (exact): 25/64 0.390625
(iii) trained < random: True
(iii) trained sub-censuses: always-on/off 3/4=0.7500 (bar>=0.30: True);
      duplicate 11/36=0.3056 (bar>=0.50: False); dead 31/36=0.8611 (bar>=0.30: True)
(iii) random sub-censuses: always-on/off 3/9, duplicate 0/9, dead 5/9
```

**VERIFIED** — medians and all sub-census fractions reproduce exactly;
the duplicate-mask miss is a registered prediction that failed and is
honestly recorded; the "~0% random" dead-unit contrast was a gloss (not a
registered test) whose empirical wrongness is honestly recorded.

## Item (iv) — H-D inequalities recomputed independently on a sample

`rebuild_sample.py` regenerates 10 survivors deterministically from the
registered seeds (7 trained across all 4 tasks and all 3 architectures,
3 random across 3 architectures), rebuilds the reps with the frozen
machinery, and recomputes the three H-D inequalities with MY OWN
|Q_H| (an independent masked-form loop over all 2^h1 parent states —
not census.py's `q_h_count`) and MY OWN k_s (distinct nonzero live
masked forms per full-dim parent). Results on 10/10: (i) W ≤ |Q_H|
holds (e.g. W=8 ≤ |Q_H|=17); (ii) cells_s ≤ 1 + k_s + C(k_s,2) holds at
every full-dim parent (including the k=3 parent with cells=7 on
rnd-a0-s0 — the exp-14 tight case); (iii) P ≤ Σ_s cells_s holds.
Additionally, the rebuilt W, P and Σcells reproduce the stored run-3
values EXACTLY for all 10 (repro-match=True) and grid_check is clean on
all 10 (the finding-100 bias correction replicated), so the sample also
regression-confirms the stored records. Data-level, P ≤ sum_c holds for
all 45 survivors from the JSON alone. H-D CONFIRMED stands.

```
pwl3-a0-s1: W=4 |Q_H|=11 (True); H-D-ii ok=True; P=6 sum_cells=6 (True); repro-match=True
rnd-a0-s0:  W=7 |Q_H|=11 (True); H-D-ii ok=True [(0,1),(3,1),(3,4),(3,7)]; P=10 sum_cells=13; repro-match=True
... (10/10)
ALL SAMPLE CHECKS PASS: True
```

**VERIFIED** — 10/10 sample (both populations, all archs), independent
|Q_H|/k_s derivation, exact reproduction of stored W/P/Σcells.

## Item (v) — what drift measures; does any exactness claim depend on it

Drift = max |f_rat − f_float| over the 64×64 probe grid, where f_rat is
the EXACT evaluation of the rationalized (k/256) net and f_float the
float64 trained net. It measures the RATIONALIZATION APPROXIMATION ERROR
— how far the exact census object sits from the float-trained net — i.e.
the external validity of calling these "trained nets". It is NOT part of
any census computation: every census object (walls, pieces, patterns,
ops/bytes, all three H-D inequalities, the dead-unit and sharing
censuses) is computed on the rationalized net in exact Fraction
arithmetic, and the per-net equivalence face (grid_check, one of the 9
checks) proves the converted rep ≡ the rationalized net EXACTLY on the
grid. So NO exactness claim depends on drift; drift only gates (G-2, ≤
1/16) whether the rationalized net is an acceptable stand-in for the
trained one. Recomputed: max trained drift 0.029419 (exact stored
Fraction 132489887141657/4503599627370496, pwl3-a0-s1) ≤ 1/16 ✓; random
drifts are ~1e-16 float-display noise. All 45 ≤ 1/16.

Non-blocking: README's "all ≤ 0.029" is a 3-dp rounding gloss — the
true max is 0.029419, which is NOT ≤ 0.029 strictly (it is ≤ 0.0295 and
≤ 1/16 with big margin). Cosmetic only.

```
(v) max drift trained: 0.029419; max drift random: 2.220e-16
(v) all drifts <= 1/16 = True
(v) README gloss 'all <= 0.029': strictly true? False (rounding)
```

**VERIFIED** — drift is the rationalization gap only; no exactness
claim depends on it; the ≤ 1/16 gate holds on all 45.

## Item (vi) — the cosmetic +1: 436 vs 435

The mechanism, demonstrated by faithful replication
(`cosmetic_plus1.py`): `check(cond, msg)` evaluates `cond` at the CALL
SITE, i.e. BEFORE its own increment. At the contract check, N_CHECKS =
434 (28 G-1 + 405 per-net + 1 attrition), so the call-site expression
`N_CHECKS[0] + 1 == expected_total` compares 435 == 435 → PASSES (this
is the check's own invocation, #435). The FINAL PRINT re-evaluates the
same `N_CHECKS[0] + 1` AFTER the increment → prints 436. Exactly 435
real `check()` invocations ran, 0 failed; nothing skipped, nothing
duplicated. Call-site enumeration from the code: `census_net` contains
exactly 9 `check()` calls (3 §2-model cross-asserts, H-D i/iiiii,
equivalence, drift, R ≤ n_cells) — matching the registered 9/net;
`g1_regression` executes 3×8 + 2×2 = 28; `main` executes 2 (attrition,
contract). 28 + 9·45 + 2 = 435. Raw output corroborates: "G-1 done: 28
checks so far, 0 fails", 45 `ok` lines, 0 `ATTRIT`, "TOTAL checks 436
(expected 435), FAILS 0", "ALL PASS". The stored JSON's
`counts.checks: 436` carries the same print-side +1 (same expression),
equally benign; `counts.fails: 0` is the substantive field. The
README's adjudication ("contract check PASSED at assert time; final
print double-counts the contract check") is exactly right.

```
assert-time (call-site) comparison: 435 == 435 -> PASSED (N was 434)
final print expression: N+1 = 436 (expected 435)
FAILS: 0 | real check() invocations: 435
check() call sites: census_net = 9, g1 -> 28 executed, main -> 2 executed
run-3: "G-1 done: 28 checks so far, 0 fails" | 45 'ok' lines, 0 ATTRIT
```

**VERIFIED** — benign print-side double-count; all 435 real checks ran,
0 failed; no skipped or duplicated check.

## Non-blocking observations (adjacent, per rule 4)

- No `PREREGISTRATION.md` file exists; the registration is README §0/§5
  + census.py registered literals. Consistent with README §0's own
  declaration, but the remit's file list is slightly off.
- "(Max W observed: 17)" in the trained-net H-A paragraph is the random
  control's W; trained max is 15.
- "all ≤ 0.029" drift gloss is 0.029419 strictly (3-dp rounding).
- All three are cosmetic wording issues in the dated commentary layer;
  no registered number is wrong.

## Verdict summary

- (i) H-A falsifier counts {a0:6, a1:4, a2:6}, 20/36 ops wins — **VERIFIED**
- (ii) H-B win-fraction 10/36 = 0.278 over 36/36 survivors, random 0/9 — **VERIFIED**
- (iii) H-C medians 0.25 vs 0.390625; duplicate-mask 11/36 < 0.50 honestly
  recorded as a failed registered prediction; "(vs ~0% random)" was a
  gloss, not a registered test, and its wrongness (dead 5/9) is honestly
  recorded — **VERIFIED**
- (iv) H-D (i)/(ii)/(iii) recomputed independently on 10 survivors with
  exact reproduction of stored W/P/Σcells — **VERIFIED**
- (v) drift = rationalization gap only; no exactness claim depends on it;
  gate ≤ 1/16 holds on all 45 — **VERIFIED**
- (vi) 436 vs 435 is a benign print-side +1; 435 real checks, 0 fails — **VERIFIED**

No FLAWs found. The exp-024 run-3 adjudication layer is faithful to the
registered hypotheses and thresholds on every audited item; the
registered-literal discipline (including the honest recording of the
duplicate-mask miss and the wrong dead-unit gloss) held under adversarial
recomputation.
