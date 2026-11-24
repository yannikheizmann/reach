# λ78 / UNIT NINETY-SEVEN — adversarial second-hand audit of exp-039 FG-P1 (the H005 storage-leg obituary)

**Date**: 2026-11-21. **Auditor**: λ78 (UNIT NINETY-SEVEN), independent
second hand. **Binding remit**: knowledge/CRITIC-PROTOCOL.md:4843–4871
(re-verified first-hand against the current tree; the block sits at
exactly those lines). **Staged launch prompt**:
audits/lambda78-launch-prompt-STAGED.md (read in full; gate was
satisfied — FG-P1b landed 2026-11-20 per commit 822bd8d; λ83's FG-P1b
remit was NOT touched). **Target artifacts**:
experiments/exp-039-fg1-entropy-headroom/ (fg_p1_entropy.py,
results-fg-p1.json, run-output.txt, README.md) — the FG-P1 run only.
**Auditor compute**: ~31 min total, serial, single-threaded, exact
Fractions, `nice -n 20` (within the ~50-min sanction). Evidence scripts
+ raw outputs preserved under audits/ (list at the end).

---

## VERDICT SUMMARY (catches first)

**P-A's refutation VERDICT (ratio ≥ 0.5 ⇒ no storage headroom at this
scope) is ROBUST and survives this audit — but TWO MAJOR CATCHES
require a dated correction layer on the README and the FRONTIERS.md
obituary clause before PROVISIONAL → REGISTERED-negative promotion:**

- **CATCH C1 (MAJOR — the P-B diagnosis is FALSE).** The README claims
  the type machinery "assumes the ν-family [2,2,3,1] structure; it
  does not transfer to these generic [2,2,2,1] nets"
  (experiments/exp-039-fg1-entropy-headroom/README.md:39–42) and that
  P-B is therefore UNTESTED (README.md:34–38; the same claim in the
  FRONTIERS.md obituary clause, knowledge/FRONTIERS.md:706–707: "P-B
  UNTESTED — the fb type machinery does not apply to [2,2,2,1]").
  First-hand refutation: **fb.type_key itself SUCCEEDS on all 1,968
  prefix survivors (1,968/1,968, zero machinery failures)**. The
  TypeError the frozen run recorded is thrown by the executor's OWN
  hash step — `json.dumps(..., sort_keys=True, default=str)`
  (fg_p1_entropy.py:39–41) — because the raw type key is a dict keyed
  by state TUPLES (run_fb1b.py:91–103, `per[s]`), and json.dumps
  rejects tuple keys unconditionally:
  `TypeError: keys must be str, int, float, bool or None, not tuple`.
  The failure is **architecture-independent**: the executor's sha
  raises the identical TypeError on a genuine ν-family [2,2,3,1] net
  (run_exp013.py:37–43, net_wnu(1,1,1)) on which fb.type_key succeeds.
  It is also a **deviation from the prereg**: PREREGISTRATION-FG-P1.md:19–20
  defines H(type) as "run_fb1b's canonical pruned type" — i.e.
  run_fb1b.canonical(type_key(net)) (run_fb1b.py:112–118) — which
  serializes fine (1,968/1,968 in my re-run); the executor hashed the
  RAW key instead (fg_p1_entropy.py:72–73). **P-B was measurable all
  along.** Corrected prefix measurement (mine, same 1,968 survivors,
  prereg's canonical type): **H(type) = 9.9752 bits (1,386 distinct
  canonical types) vs H(func) = 9.6159 bits on the same cohort** — the
  type key is FINER than the function by 0.359 bits, so the P-B
  ordering claim H(type) < H(func) FAILS on the prefix (though within
  the prereg's 1-bit investigation bar, PREREGISTRATION-FG-P1.md:49–53).
- **CATCH C2 (MAJOR — the func_key is NOT function-canonical; H(func)
  is INFLATED).** The prereg hedges ("equal keys iff same f on the
  box, up to the machinery's canonicity", PREREGISTRATION-FG-P1.md:16–18);
  the machinery's canonicity FAILS, in the dangerous direction (equal
  functions, different keys ⇒ measured H(func) overstates the true
  function-class entropy ⇒ the floor "≈ 11.53 bits" and the "at most
  ~13.2% saving" are overstated):
  1. *Mechanism-level proof*: 600 guaranteed-function-preserving
     reparametrizations of ensemble nets (layer-1 unit permutation,
     layer-2 permutation, positive gauge ×2 — exact symmetries of
     ReLU nets, function equality asserted and checked on a 33×33
     exact grid): **239/600 produced a DIFFERENT func_key**
     (86/200, 29/200, 124/200 respectively).
  2. *Ensemble-level proof*: on a pool of 4,434 nets (the 1,968 frozen
     prefix survivors + 2,466 fresh-seed survivors, seed 20261122),
     93 fingerprint groups (exact-eval fingerprints on [-2,2]², step
     1/8) contain nets with **equal fingerprints but multiple
     func_keys** — including frozen-ensemble members (e.g. frozen nets
     #1 and #389), and one group of 779 pool nets carrying 103
     distinct func_keys. I verified a 91-pair sample across the 12
     largest split groups with an **EXACT equality decision**
     (arrangement-vertex test on [-2,2]²; see §(vi)): **91/91 pairs
     are provably the same function on the box with different
     func_keys**. Zero false positives. Structural exhibit (frozen
     #1 vs #389): same function, but 4 pieces/4 walls vs 3 pieces/3
     walls — the region JSON is a construction-dependent decomposition
     (built on the net-specific certified big box,
     reps.py:151/tropics.py:277ff; 153 distinct M values on the prefix),
     not a canonical form of the on-box function.
  3. *Quantified impact* (frozen-subsample, 1,968 survivors): measured
     H(func_key) = 9.6159 bits; fingerprint-class entropy H(fp) =
     9.3232 bits. Since same-fk ⇒ same function (region soundness,
     G-2-validated) and same-function ⇒ same-fp, these are rigorous
     bounds: **true on-box function entropy ∈ [9.323, 9.616] bits;
     true ratio ∈ [0.850, 0.877]** (vs the measured 0.877). The
     canonicity failure costs ≈ 0.29 bits (≈ 3%) on the subsample.
     **Extrapolated to the full ensemble, the frozen 0.8677 is an
     UPPER bound on the true ratio; the true saving bound is ≈ 15%,
     not ~13.2% — but 0.85 ≫ 0.5, so P-A's REFUTED verdict is
     unaffected.** Likewise "7,930 distinct functions" (README.md:17,
     31) is an overcount of true function classes (they are distinct
     func_key classes), and P-C is STRENGTHENED: the true top-class
     share is ≥ the measured 15.24% (subsample: fp top class 17.89%
     vs measured fk top class 15.45%).

**Recommendation to the main agent**: ACCEPT the P-A refutation with a
dated correction layer covering C1 (P-B was measurable; corrected
prefix numbers above; the FG-P1b rationale sentence README.md:42–46 is
misattributed) and C2 (re-annotate H(func)/distinct_func/top-share as
func_key-class quantities = upper bounds on the true function-side
quantities; corrected bounds above). Only then promote the obituary
PROVISIONAL → REGISTERED-negative.

Everything else the README claims — every quoted number against
results-fg-p1.json, the floor lemma as mathematics, the accounting,
the P-C bar, the subsample consistency of the entropy measurement —
reproduces or checks out. Details follow, remit points (i)–(vii).

---

## (i) Floor-lemma re-derivation + scope honesty

Re-derived from scratch (elementary, Shannon), against
README.md:48–58 and PREREGISTRATION-FG-P1.md:31–41:

1. The ensemble is a fixed finite list of 10,000 nets with uniform
   measure; P := parameter tuple. Frozen distinct_par = 10,000 =
   nets ⇒ P uniform on 10,000 values ⇒ **H(P) = log2 10000 =
   13.287712379549449 bits — this equals the frozen H_par to ALL
   printed digits** (results-fg-p1.json:8) — an exact first-hand
   arithmetic cross-check of the par side.
2. F := φ(P), the net's function class — a deterministic image of P.
   H(F|P) = 0 ⇒ **H(F) ≤ H(P)** (entropy cannot increase under
   deterministic maps). Sound as stated (README.md:55–56).
3. Any exactly-correct function-side representation must assign
   distinct codewords to distinct function classes (injectivity on
   classes is necessary for exact recovery); by Shannon's source-coding
   theorem any uniquely-decodable such code has expected length ≥ H(F).
   Sound as stated (README.md:51–54), with one precision note: the
   bound presumes the classical concatenatable/UD codeword model.
   One-shot length-delimited records can shave ~1 bit — but on BOTH
   sides (par and func) simultaneously, so the RATIO and the verdict
   are unaffected; not a catch, recorded for scope honesty.
4. Saving bound: max relative saving = 1 − H(F)/H(P) = 13.23% from
   the frozen numbers — matches README.md:22 "~13.2%" ✓ (as an
   upper-bound-side number; see CATCH C2 for the correction to ≈15%).
5. Scope honesty: "on this ensemble" is stated repeatedly
   (README.md:20–26, 58) ✓; the rational-quanta caveat lives in the
   prereg ("rational quanta are a modeling choice",
   PREREGISTRATION-FG-P1.md:40–41; out-of-scope: float nets and
   ≥3 transfer, lines 75–81) and the README scopes to "[2,2,2,1]
   small-integer scale" (README.md:26) ✓. The lemma itself is
   correct mathematics. **The application is where CATCH C2 bites**:
   the measured 11.53 bits is the entropy of the func_KEY partition,
   which (proven in (vi)) is strictly finer than the true function
   partition on the box — the true floor is lower.

## (ii) ENTROPY subsample re-run (first 2,000 nets, same LCG discipline)

Re-ran the frozen executor's measurement exactly (same seed 20261120,
same net construction, same par/func serializations —
fg_p1_entropy.py:36–68) on the first 2,000 nets, plus a fingerprint
per net. Evidence: audits/l78-fg-p1-audit.py →
audits/l78-fg-p1-audit-results.json ("stage1"),
audits/l78-fg-p1-audit-run.log; re-derived a second time in
audits/l78-fg-p1-followup.py → audits/l78-fg-p1-followup-results.json.

- Deterministic reproduction: prefix skips **AssertionError = 32**
  (frozen total 140 at 1.4% ⇒ 32/2000 = 1.6% prefix rate, consistent);
  prefix survivors **1,968**; distinct_par = **2,000/2,000** (zero
  parameter collisions — parameter-injectivity holds on the
  subsample, remit (iii)); H_par = log2 2000 exactly.
- **H_func(sub) = 9.615861097035271 bits over 1,621 distinct func_keys
  — reproduced bit-for-bit across two independent re-runs.**
- **Ratio(sub) = 0.87690 vs frozen full 0.86765** — a +1.06% relative
  difference, fully consistent (consistency, not identity, per the
  remit): the plug-in on a 20% prefix sees fewer classes (1,621 vs
  7,930 full), and both sit far above the 0.5 bar.
- Corrected bounds (CATCH C2): true sub-ensemble ratio ∈ [0.850,
  0.877]; see (vi).

## (iii) Ensemble accounting

- survivors 9,860 + skips 140 = 10,000 ✓ (results-fg-p1.json:2–6);
  distinct_func 7,930 ≤ 9,860 ✓; distinct_par 10,000 = nets ✓ and
  H_par = log2 10,000 exactly ⇒ all par weights are 1 (zero parameter
  collisions) — the "parameter-injective in practice" claim
  (README.md:18–19) is arithmetically certified by the frozen file
  itself, and verified first-hand on the subsample (2,000/2,000).
- Skip classification (remit: "classify a sample — degenerate
  inputs?"): all 32 prefix AssertionErrors are the SAME gate — the
  `f_B == pieces` internal cross-check assertion in reps.py:268–269
  (message form "f_B k != pieces m"; 25/32 off by exactly 1). The
  skip nets show structural degeneracy (duplicate or anti-parallel W1
  rows, output-canceling outw columns — e.g. n=285: W1 rows [2,1] /
  [−2,−1]; n=175: identical W1 rows with cancelling outw [−2,2]),
  though not all are "dead" in the trivial zero sense (several have
  no zero weights). The README's "degenerate inputs" label
  (README.md:65–66) is defensible; the precise mechanism is the
  machinery's own two-count disagreement on such nets. Deterministic
  and recorded.

## (iv) P-B measurement-failure diagnosis → **CATCH C1**

Reproduced first-hand, with the failure site isolated (evidence:
audits/l78-fg-p1-audit-results.json "stage1" + the smoke test in the
run log; audits/l78-fg-p1-audit.py):

- `fb.type_key(net)` (run_fb1b.py:80–109): **succeeds 1,968/1,968**
  on prefix survivors. Zero exceptions of any kind.
- The executor's hash `sha(tk)` (fg_p1_entropy.py:72–73 calling
  39–41): raises `TypeError: keys must be str, int, float, bool or
  None, not tuple` on **1,968/1,968** attempts (json.dumps cannot
  serialize the `per` dict keyed by state tuples — run_fb1b.py:91–92).
  This reproduces the frozen skips count "TYPEKEY:TypeError: 1968"
  (results-fg-p1.json:5) exactly.
- Positive control on a ν-family [2,2,3,1] net (net_wnu(1,1,1)):
  type_key succeeds; the executor's sha raises the SAME TypeError ⇒
  **the failure is architecture-independent — the "[2,2,2,1] vs
  [2,2,3,1] machinery mismatch" explanation (README.md:39–42) is
  refuted.**
- The prereg's intended key — run_fb1b's canonical PRUNED type
  (PREREGISTRATION-FG-P1.md:19–20 → run_fb1b.py:112–118) — serializes
  fine (1,968/1,968). Measured on the prefix survivors:
  **H(type_canonical) = 9.9752 bits, 1,386 distinct** (vs H(func) =
  9.6159 on the same cohort): the canonical type key is finer than
  the function by 0.359 bits — within the prereg's 1-bit bar
  (PREREGISTRATION-FG-P1.md:49–53), but the P-B ordering
  H(type) < H(func) itself FAILS on the prefix. (For completeness:
  the raw key with fixed serialization gives 10.7686 bits / 1,828
  distinct.)
- Consequences: the README P-B block (34–46), the FRONTIERS.md
  obituary's P-B clause (706–707), and the FG-P1b motivation sentence
  (README.md:42–46, "requires its own frozen prereg" — FG-P1b has
  since landed and stands on its own results; that is λ83's remit,
  not touched here) all rest on the false mismatch premise and need
  the dated correction. Minor wording note in the same block:
  "throws TypeError on 1,968 of the 2,000-net prefix attempts"
  (README.md:36) — there were 1,968 attempts (the prefix survivors;
  32 prefix nets skipped at reps.build first), all of which threw;
  the parenthetical "(0 usable keys; distinct_type = 0)" is accurate.

## (v) P-C top-share recompute

- Frozen: top_func_share = 0.1524340770791075 = **exactly 1503/9860**
  (verified to all digits) ≥ 5% bar (PREREGISTRATION-FG-P1.md:54–57)
  ✓; README.md:27–28 quotes 15.24% ✓.
- Subsample recompute: **304/1,968 = 15.45% ≥ 5%** ✓ — consistent.
- Corrected (CATCH C2): the measured top share is a LOWER bound on
  the true top-function-class share (same fk ⇒ same function, so the
  1,503-net class is contained in one true class; on the subsample
  the fingerprint top class is 352/1,968 = **17.89%**). P-C is
  CONFIRMED and STRENGTHENED.

## (vi) ADVERSARIAL CANONICITY HUNT → **CATCH C2**

Hunted exactly as remitted ("equal function, different func_key — a
hit would INFLATE H(func) and weaken the refutation"), on fresh seeds
AND on the frozen prefix, at three levels (evidence:
audits/l78-fg-p1-audit-results.json "stage3"/"hunt",
audits/l78-fg-p1-followup-results.json "stats",
audits/l78-fg-p1-verify-results.json):

1. **Symmetry probes (mechanism level, equality by mathematical
   construction)**: 200 layer-1 permutations, 200 layer-2
   permutations, 200 gauge-×2 rescalings of ensemble nets — all
   provably function-preserving (ReLU(2z)=2·ReLU(z); permutation
   commutes; asserted via exact 33×33 grid equality, 600/600 passed):
   **86 + 29 + 124 = 239/600 got a DIFFERENT func_key.**
2. **Ensemble level**: pool = 1,968 frozen prefix survivors + 2,466
   fresh-seed (20261122) survivors. Exact-eval fingerprints ([-2,2]²,
   step 1/8): 146 multi-member fingerprint groups; **93 groups split
   across multiple func_keys** — including frozen-vs-frozen pairs
   (nets #1/#389), frozen-vs-fresh, fresh-vs-fresh, and a 779-net
   group carrying 103 distinct func_keys. Top-10 groups re-checked at
   step 1/128: still one fingerprint each (no grid-coincidence
   confound in the sample).
3. **Exact verification**: an exact on-box equality decision
   (f1 − f2 evaluated by exact forward passes at EVERY vertex of the
   combined wall arrangement inside the closed box; f1−f2 is affine
   on each full-dim cell and each 2D cell has ≥3 non-collinear
   vertices among those intersections, so zero-at-all-vertices ⇔
   f1 = f2 on [-2,2]²): **91/91 sampled split-group pairs are
   provably the SAME function with DIFFERENT func_keys.** Exhibit
   (frozen #1 vs #389): 4 pieces/4 walls vs 3 pieces/3 walls for the
   identical on-box function — the region is a construction-dependent
   decomposition on the net-specific certified big box (reps.py:151;
   tropics.py:277ff; 153 distinct M values on the prefix), NOT a
   canonical form. (The finer structural cause inside reps.build is
   the construction-order dependence of the cells/pieces enumeration
   — reps.py:158–253 — plus big-box-scope differences.)
4. **Quantified inflation** (bounds are rigorous given region
   soundness — same-fk ⇒ same function, G-2-validated in exp-027 —
   and the trivial same-function ⇒ same-fingerprint):
   H_fp ≤ H_true-functions ≤ H_fk.
   - frozen subsample: 9.3232 ≤ H_true ≤ 9.6159 bits ⇒ ratio ∈
     [0.8502, 0.8769];
   - fresh cohort: 9.6309 ≤ H_true ≤ 9.8975 ⇒ ratio ∈ [0.8532, 0.8768]
     (independently consistent);
   - full ensemble: the frozen 11.529 bits / 0.8677 are upper bounds
     on the true values; subsample-scale correction (≈ −0.29 bits,
     ≈ −3% relative) puts the true full-ensemble floor at ≈ 11.2 bits
     and the true saving bound at ≈ 15% (vs the README's "≈ 11.53" /
     "~13.2%", README.md:20–23).
   **The refutation survives with a wide margin: even the lower-bound
   ratio 0.850 is far above the 0.5 REFUTED bar (and above the 0.35
   strong bar). The obituary's conclusion stands; its numbers need the
   correction layer.**

## (vii) Claim-text number audit (README vs frozen results-fg-p1.json)

Every quoted number checked against results-fg-p1.json (and
run-output.txt, which I verified is field-identical to the JSON):

| README claim (line) | Frozen value | Audit |
|---|---|---|
| 0.8677 ratio (15) | 0.8676512956287613 | ✓ (4dp) |
| H(func) 11.529 bits (16) | 11.52910086205841 | ✓ |
| 9,860 survivors (16) | 9860 | ✓ |
| 7,930 distinct (17) | 7930 | ✓ number; wording "distinct functions" is an overcount (CATCH C2) |
| H(par) 13.288 (17) | 13.287712379549449 = log2 10⁴ exactly | ✓ |
| 10,000 distinct par, zero collisions (18) | 10000 | ✓ |
| floor ≈ 11.53 vs 13.29 (21–23) | arithmetic ✓ | upper-bound-side only (CATCH C2) |
| "~13.2% saving" (22) | 1 − ratio = 13.235% | ✓ as stated; corrected ≈ 15% |
| bars ≤0.35 / 0.35–0.5 / ≥0.5 (16) | PREREGISTRATION-FG-P1.md:45–48 | ✓ verbatim |
| P-C 15.24% ≥ 5% (28) | 1503/9860 = 0.152434… | ✓ exactly |
| P-B 1,968, distinct_type 0 (36–37) | 1968, 0 | ✓ numbers; diagnosis REFUTED (CATCH C1) |
| 2,878 s, ~48 min (62) | 2877.86 s | ✓ |
| "prereg 25–35 min — ~38% over" (62–63) | 2877.86 vs 2100 s = +37.0% | ✓ (~38% ≈ 37%; overage attribution "cache-clear + exception cost" is mis-stated under C1 — the cost was 1,968 successful type_key computations, not exception handling) |
| skips 140 AssertionError (65) + 1,968 TYPEKEY:TypeError (67) | 140 + 1968 | ✓ |
| ensemble spec: seed 20261120, [2,2,2,1], F(next(g)%5−2) (8) | fg_p1_entropy.py:36–58 | ✓ |
| Provenance: prereg BEFORE run (4–5) | commit de80737 (2026-11-20 09:58 CET) precedes results commit b713ba3; executor's one pre-computation syntax fix honestly recorded (b4adba7) | ✓ |

Provenance, prereg discipline, cost accounting: clean.

---

## Reproduction notes for the main agent's first-hand re-verification

- All my compute is deterministic; two independent regenerations of
  the frozen-sub measurement agree bit-for-bit (H_func 9.615861097035271).
- Fastest re-verification path for CATCH C1 (seconds):
  load the machinery as fg_p1_entropy.py:26–29 does, build ensemble
  net #1, call `fb.type_key(net)` (succeeds), then
  `json.dumps(tk, sort_keys=True, default=str)` (raises the
  TypeError); repeat both on `fd27.e13.net_wnu(1,1,1)` (same
  TypeError from dumps, type_key fine).
- Fastest re-verification path for CATCH C2 (seconds): take ensemble
  net #1, swap the two layer-1 hidden units (rows of W1/b1, columns
  of W2), `reps.build` both, compare the two region JSONs — same
  function, different JSON, different key. Exact pair exhibits:
  frozen nets #1 vs #389 (and the 91 verified pairs listed in
  audits/l78-fg-p1-verify-results.json).

## Evidence files (all new; no frozen files touched)

- audits/l78-fg-p1-audit.py / -results.json / -run.log — stage-1
  re-run (remit ii–v), type-key isolation + positive control (iv),
  symmetry probes (vi), fingerprint hunt (vi), skip classification
  (iii). 1,141 s.
- audits/l78-fg-p1-followup.py / -results.json / -run.log —
  per-net (fk, fp) regeneration, corrected entropy bounds (vi).
  ~700 s.
- audits/l78-fg-p1-verify2.py / audits/l78-fg-p1-verify-results.json /
  -run.log — exact arrangement-vertex equality decisions + structural
  exhibit (vi).

**Bottom line for adjudication**: P-A REFUTED-at-scope stands (robust
under the corrected lower-bound ratio 0.850); P-C stands, stronger;
P-B's recorded status ("UNTESTED, machinery mismatch") is WRONG and
the corrected P-B measurement (H(type_canonical) = 9.975 > H(func) =
9.616 on the prefix) plus the H(func) canonicity correction must
enter a dated correction layer on experiments/exp-039-fg1-entropy-headroom/README.md
and the knowledge/FRONTIERS.md:700–708 obituary clause before
promotion to REGISTERED-negative.

— UNIT NINETY-SEVEN (λ78), 2026-11-21.

---

## DATED CORRECTION LAYER (per the λ109 CATCH-λ78, adjudicated 2026-11-21 afternoon): the "91/91 pairs … with different func_keys" sentence OVERSTATES the per-pair fk difference — the correct split is 54/91

The λ109 gauge-orbit census (audits/lambda109-gauge-orbit-atlas/,
adjudicated ACCEPT) recomputed the func_key per endpoint for all
91 arrangement-vertex-proven f-equal pairs (fk = sha(region),
this audit's own convention, byte-verified 144/144 against the
frozen keys-fg-p1b.json "func" field) and found: **37/91 pairs
share the SAME func_key between endpoints; only 54/91 differ.**
The orchestrator verified the split independently from the frozen
keys file (21 same / 32 different on the 53 frozen-frozen pairs,
zero per-pair mismatches vs the lane's flags).

The source of the overstatement: the hunt's 93 groups were
classified as SPLIT groups (multiple distinct func_keys per
group), but the 91 sampled rep-vs-member pairs WITHIN those
groups may share the func_key. The f-equality claim (91/91,
arrangement-vertex-proven) is UNAFFECTED and was re-verified
(two engines, 91/91). The corrected statement: "91/91 sampled
pairs are f-equal on [−2,2]²; 54/91 additionally have different
func_keys; 37/91 share one (mostly gauge twins — 27/37 connected
by the λ109 declared atlas at every tier)." No other claim in
this record depends on the per-pair fk difference. The frozen
91-pair LIST stands as the census sample; downstream lanes
using the pairs should cite the strict-54 split where the fk
difference is load-bearing.
