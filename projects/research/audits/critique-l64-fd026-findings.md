# Critique (λ64) — FD-026 / exp-027-reduced-wall-dags, findings F-27.1..F-27.5

Second-hand adversarial audit, unit NINETY-FIVE remit (CRITIC-PROTOCOL.md
lines 4388–4421), executed 2026-11-20 under the §28 regime. Independence:
all machinery re-implemented from the PREREGISTRATION definitions
(`audits/scratch-l64/rebuild_check.py` — my own hash-cons, my own four
constructions A/C/C2/B, my own R2v-strict scan, my own canonical and
geometric serializations); no code copied from run_fd27.py. Method:
compute-first, exact integer/Fraction arithmetic throughout. All scripts
and verbatim outputs preserved in `audits/scratch-l64/` (census_check.py,
rebuild_check.py, adversarial.py, x5_meanpath.py, residual_checks.py,
outputs.txt).

Scope audited: the full 419-record census (results.json), the frozen
PREREGISTRATION §3 byte models, run_fd27.py (read as the frozen machinery),
the E-FD026-a post-hoc layer, and the exp-018 §4 frozen tables.

---

## (i) F-27.1 successor law: bytes_DAG − bytes_REGION = 12(N+L) − 2^W − 48(P−T)

**Re-derivation from the pinned models (PREREGISTRATION §3).**
bytes_REGION = 16·(d+1)·(P+W) + 2^W + 8 with d = 2 → 48(P+W) + 2^W + 8.
bytes_DAG(piece) = 48(P+W) + 12(N+L) + 8. Subtracting: the 48(P+W) and
the +8 cancel identically, leaving **12(N+L) − 2^W**. Term mode replaces
P by T in the storage header: bytes_DAG(term) = 48(T+W) + 12(N′+L′) + 8,
and bytes_REGION keeps P, so the difference gains **−48(P−T)**. The
crossover condition 2^W > 12(N+L) − 48(P−T) follows by sign inspection.
The identity is thus an algebraic consequence of the two pinned models —
no empirical content in the formula itself; the empirical content is the
per-net (N, L, P, T, W) values.

**Machine verification.**
(a) Full census, both modes, from the recorded per-net fields
(census_check.py): bytes_REGION model reproduces region_bytes on 419/419;
bytes_DAG model reproduces bytes_dag on 419/419 × 2 modes; delta reproduces
the recorded delta on all 838 mode-records; G-3 identity bD − region_bytes
== delta holds on all 838. (b) Independent rebuild (rebuild_check.py): my
own constructions recomputed (N, L) for all 419 nets × 2 modes and they
match results.json exactly; the byte identity re-verified from MY counts,
not the recorded ones — 0 failures. (c) Spot claims: X5 W=8 ✓, piece
delta = −52 ✓ (bytes_DAG 1028 < bytes_REGION 1080 — the demonstrated
crossover), delta8 = −120 ✓ (crossover robust under the 8-byte-node
model). Designed universe: 0/414 storage wins ✓; family Δ = +34 uniformly
(408/408) ✓; D-class Δ = +80 (D1,D1p,D2,D3,D4) ✓; D5 Δ = +11 ✓. Term-mode
deltas cited in the README (+124→+64 for X2, +92→+32 for X4) match the
recorded term deltas exactly (my recomputation: X2 64, X4 32).

**Defect found (recording, not claim).** The recorded term-mode
`delta8` field is computed by run_fd27.py line 374 as 8(N+L) − 2^W
WITHOUT the −48(P−T) term correction that `delta` gets (lines 325–327),
while `bytes_dag8` (line 375) correctly uses T. Consequence, machine-checked:
recorded delta8[X2/term] = 72 but bytes_dag8 − region_bytes = 24; recorded
delta8[X4/term] = 48 but the true value is 0. Exactly 2 of 838 mode-records
corrupted; no README or PREREGISTRATION claim cites a term-mode delta8 (the
X5 sensitivity claim is piece mode, T = P there, correct at −120). Minor.

VERDICT: **VERIFIED** (identity re-derived and re-verified per net on the
full census from independently recomputed counts; all cited spot values
reproduced; one minor uncited recording defect: term-mode delta8, 2 records).

---

## (ii) F-27.3 canonicity: four constructions byte-identical; R2v-strict hunt

**Independent re-run.** My own A/C/C2/B (written from PREREGISTRATION §2
definitions) on ALL 419 nets, both leaf modes (rebuild_check.py, 77.5 s):
canonical-serialization sha1 equality A = C = C2 = B on 419/419 × 2 modes,
0 failures; my digests and counts are byte-identical to the recorded ones
(so the run1 digests are not artifacts of run_fd27's code). Sample required
by the remit (X5, D1..D5, family members, triangles X1/X2) is included in
the full re-run.

**Adversarial R2v-strict hunt.** My own scan (reach-set content equality
of structurally distinct children, with a full per-pattern routing
assertion inside) over all 419 nets × 2 modes: **0 firings** — matches the
record. Out-of-universe probe: net N* (the E-FD-027-c degenerate
counterexample, 9 patterns → 4 terms): R1 sharing fires (my rebuild:
N = 6, L = 4, canon True — reproducing the recorded C5), but R2v-strict
still does not fire. Synthetic brute force (adversarial.py): 50,000 random
tables (W ∈ 2..5, arbitrary dead patterns, repeated values) — 0 firings;
30 targeted value-symmetric tables (root children content-equal BY
CONSTRUCTION) — 0 firings; in every targeted case the isomorphic halves
merge via R1 and the root collapses via R2s instead.

**Sharpening (proof, recorded for the follow-up programme).** The
non-firing is not contingent on this universe — it is a theorem of the
construction family. Claim: for construction A (full ordered table trie +
R1/R2-forced/R2s, hash-cons keyed by ("N", level, lo, hi)), the reduced
subtrie rooted at a level-i prefix p is a pure function of (i, content(p)),
where content is the partial function {suffix → value} over table patterns
under p. Induction on W−i: at level W the content is empty (→ DEAD) or a
single pair (→ leaf); inductively both children's reduced ids are
determined by their contents (equal contents → isomorphic reduced tries →
equal hash-cons ids), and the combine cases (dead/one-dead/equal/distinct)
are each determined by the two contents. Corollaries: (1) two children of
any node with equal table-restricted content have equal ids — so lo ≠ hi
with content equality (R2v-strict) is IMPOSSIBLE on A's output, for ANY
table, any universe; (2) A = B = C = C2 is a theorem of this construction
family (B's content-keyed hash-cons computes the same content-determined
object; C differs only when R2v-strict fires, which cannot happen; C2's
pre-reduction full trie is the same tree). Machine-checked on 50k+30
synthetic tables and all 838 census mode-records.

Consequence for the finding's framing: F-27.3's recorded facts are all
TRUE, but the R2v-strict scan has zero discriminating power for this
builder (it is structurally vacuous, not just un-fired on this universe),
and README §4's follow-up (a) — "the canonicity THEOREM attempt … explain
WHY R2v-strict never fires" — is already answered by the argument above.
The canonicity TEST still has value as an implementation cross-check
(four independent code paths agreeing byte-for-byte), which is how
"non-vacuously" should be read; the README's "the feared unrealizable-
prefix obstruction does not materialize" is correct but could not have
materialized for construction A. This weakens no recorded number; it
reclassifies part of P3's empirical content as theorem. (A Bryant-break
could still be sought with DAGs built by other means, not from the table
trie.)

VERDICT: **VERIFIED** (419/419 × 2 modes, independent code, plus
out-of-universe and synthetic hunts) — with the sharpening above: the
R2v-strict non-firing is a construction theorem (short proof given,
machine-checked), so that sub-claim carries no empirical risk and the
planned theorem attempt is essentially complete.

---

## (iii) F-27.2 inequalities on the FULL census

Full-census re-derivation from results.json (census_check.py), both modes:
- bytes_DAG ≤ bytes_CELLS: 419/419 piece mode AND 419/419 term mode
  (README states the piece-mode clause; term holds too).
- N ≥ W: 419/419. Composition verified: N = W on 408 family + D5 + X3, X4,
  X5 (417 records, matching "family/slab/staircase/ladder"); N > W on
  exactly 7 records = D1, D1p, D2, D3, D4, X1, X2 (matching "the D1-class
  and the triangles").
- L = P exactly, piece mode: 419/419. L = T, term mode: 419/419.

All clauses hold on the full census with zero violations; the README's
qualifying examples are exactly the record classes my count found.

VERDICT: **VERIFIED** (all clauses, full 419-record census, exact integer
arithmetic, zero violations).

---

## (iv) Negative control: permuted wall orders on X4; child-order-insensitivity adjudication

**Independent recomputation** (rebuild_check.py, my own geometric
canonicalization): X4 (W = 4), all 24 permutations — I count exactly
**14 distinct geometric digests**, reproducing E-FD026-a's "≥14 distinct
geometric shapes" (as a lower bound, see below). Full reproduction of the
permutation table: X1: 6 shapes / 6 perms; X2: 6/6; X3: 2/2; X4: 14/24;
X5: 8/8 — matching analysis-E-FD026-a.txt line for line. I also
recomputed every recorded perm N, L and canonical digest for X1–X5
(residual_checks.py): all match results.json; run1's digest-diff counts
(5/5/1/23/7 non-identity) confirmed.

**Adjudication of the argument.** The geometric canonicalization labels
internal nodes by the intrinsic wall LINE (not the level index) and sorts
the two child strings, i.e. it is an invariant of the unordered
edge-label-free geometric tree — strictly coarser than the ordered
diagram. Therefore: equal diagrams ⟹ equal canonical strings (the
canonical form is well-defined: sorted children is canonical for
unordered trees; labels are intrinsic), so **distinct geometric digests
certify genuinely distinct diagrams** — detected differences are certain,
not relabeling artifacts. The claim is correctly phrased as "≥14": the
coarse invariant can only undercount (two diagrams differing solely by a
child swap at some node would collide), so 14 is a certified lower bound.
The README's use of this argument is sound.

**Defect found in the underlying permuted-cost data** (does not touch the
negative control, but was surfaced by adjudicating X5's recorded perm
fields — full analysis under (vii)): run_fd27.py's route_grid evaluates a
permuted DAG against `region["walls"][level]`, which is the correct wall
only for the identity order; for a permuted trie level i tests wall
perm[i]. Machine proof (x5_meanpath.py): X5 reversed order — correct
mapping gives mean path exactly 4 = 68/17 with 0/289 grid-eval failures;
the wrong mapping reproduces the recorded 52/17 AND fails 51/289 grid
evaluations (the perm route_grid return discards its own fail list).
Exactly 92 non-identity perm records carry corrupted mean_path fields
(family/D5 have none: identity-only or W = 0). None of these fields is
cited by any finding — F-27.4's cited reversed-order value (68/17) comes
from the hand pin and E-FD026-a's correct recomputation, and my
independent correct recomputation confirms it.

VERDICT: **VERIFIED** (negative control reproduced exactly; the
child-order-insensitivity argument adjudicated sound; ≥14 correctly a
certified lower bound) — with the adjacent permuted-mean-path data defect
recorded under (vii).

---

## (v) The (N, L) order-invariance observation

**Recorded data, both leaf modes** (census_check.py): every perm record
in results.json (all 92 non-identity perms, both modes) has same_NL = True
— recomputed, not just trusted: my residual_checks.py independently
rebuilt every permuted trie for X1–X5 and the N, L values match the
records; family/D5 contribute no non-identity perms. No violation exists
in the data.

**Census-observed or mechanism-pinned?** Mechanism-pinned — and the pin
is IN the README itself (§5, the dated E-FD026-b layer), which my
census check verifies quantitatively on all 419 records: |table| = P
(419/419), piece mode N = P−1 and L = P (419/419), term mode N = |S|−1
and L = T (419/419). Given injective g, no R1/R2s can fire at piece
granularity (distinct subtrees sit over disjoint pattern sets, hence
distinct leaf labels), dead-pruning leaves a full binary tree, and
N = |S|−1, L = |S| are order-free quantities; |S| and T are properties
of the region, not of any wall order. The F-27.3 headline text still
carries "NEW OBSERVATION (unpinned, recorded)", which the later E-FD026-b
layer supersedes — the README is internally consistent only if read
chronologically. Residual scope is honestly recorded in the same README:
injectivity is generator-forced (E-FD-027-c/d counterexamples, in-class),
so invariance is a theorem CONDITIONAL on injectivity, and the
value-symmetric-realizability question is constructively closed in-class
(N*: R1 fires, N = 6 ≠ |S|−1 = 8 — my rebuild reproduces this). So: not a
small-W artifact, but also not an unconditional theorem for the
architecture; the conditional mechanism is pinned and verified.

VERDICT: **VERIFIED** (data: all perms, both modes; mechanism: E-FD026-b's
derivation verified clause-by-clause on the full census; scope caveats
correctly recorded — invariance is injectivity-conditional, and
injectivity is a generator property, both stated in the README's own dated
layers).

---

## (vi) F-27.5 (P5 PASS; alignment without interchangeability)

Full re-derivation from results.json (census_check.py): 25 struct_key
groups over the universe (no SKIP records — every net including X5 got a
12-hex key); groups with >1 DAG digest (the falsifier): **0**. Family
cross-tab: 408 nets → exactly 1 DAG digest across 15 struct_keys
(the pre-registered E-n5 asymmetry, measured). D1/D1p share both key and
DAG digest ✓. No interchangeability: 7 distinct DAG digests vs 25 keys
overall; 3 DAG digests are shared by nets in several key classes —
key-equal ⟹ DAG-equal holds everywhere tested, DAG-equal ⇏ key-equal.
struct_key is strictly finer than the functional canonical object, as
claimed.

VERDICT: **VERIFIED** (all recorded cases reproduced from the census
data; the no-falsifier and the asymmetry both check out exactly).

---

## (vii) Claim-text defect search (README + PREREGISTRATION)

Checked: E-n1 (the pre-registration catch of the scout's premise —
PREREGISTRATION §5 P1 CALIBRATION genuinely records, pre-run, that the
scout's "2^W dense routing term" premise is inconsistent with the frozen
exp-018 §4 tables (W = 1 family, W ≤ 2 six) and predicts P1 FAIL 414/414
— the run then confirmed exactly this; the catch is real and its dating is
coherent with the chain of record); every storage-scope statement
(F-27.1's "survives only from W ≈ 6–8 upward" and §4(c)'s "W ≳ 6" are
loose but point the right way — for the ladder family the crossover is
exactly at W = 8 (2^W > 24W+12 first holds at W = 8), demonstrated, not
merely asserted); the §4.1 hand-prediction table (all X1–X5 rows match
results.json exactly: N, L, bytes, Δ, dead counts, walls, terms).

**Defects found:**

1. **FLAW (run machinery + frozen record; no cited claim affected).**
   run_fd27.py route_grid (line 246: `region["walls"][il]`) evaluates
   permuted-order DAGs against the WRONG wall for every non-identity
   permutation (level i of a permuted trie tests wall perm[i]). Runnable
   counterexample (x5_meanpath.py, exact Fractions): X5 reversed order —
   correct mapping → mean path 4 = 68/17, 0/289 eval failures; wrong
   mapping → 52/17 (the recorded value), 51/289 eval failures. 92
   corrupted `mean_path` fields sit in the frozen results.json (X1–X5 and
   the D-class perm records); the fields are uncited by F-27.1..F-27.5 —
   F-27.4's cited reversed-order value 68/17 is hand-pinned in the
   PREREGISTRATION and independently confirmed by E-FD026-a's correct
   mapping and by my recomputation. The perm N, L and digest fields are
   NOT affected (they do not depend on wall assignment) — recomputed and
   matched. Required action on landing: a dated correction layer marking
   the 92 perm mean_path fields invalid, plus the run_fd27 fix note; no
   finding text needs changing.

2. **FLAW (minor, frozen record).** The term-mode `delta8` field omits the
   −48(P−T) correction (run_fd27.py line 374 vs 325–327): recorded 72/48
   vs true 24/0 for X2/X4 term mode (see item (i)); `bytes_dag8` is
   correct. 2 corrupted fields, uncited.

3. **FLAW (minor, claim text).** README §4 line 111: "PREREGISTRATION.md
   (with the E-n1..n7 calibration layer)" — the E-n2, E-n3, E-n4, E-n6,
   E-n7 calibration notes DO NOT EXIST anywhere in the repo (grep across
   all *.md: only E-n1 and E-n5 occur, both in the PREREGISTRATION).
   The range "E-n1..n7" is unsubstantiated; the true calibration layer
   is {E-n1, E-n5}.

4. **QUESTION (wording, no numeric error).** README F-27.1: "Term-dedup
   leaf mode shaves 48·(P−T)" — the actual shave also includes the
   12-byte leaf reduction (X2: 124→64 is a shave of 60 = 48 + 12); the
   cited end-point deltas (64, 32) are exact. README F-27.4: "vs the
   forward pass, ops_DAG > ops_NET only at micro scale as pre-registered
   (family 9 vs 31)" — as written the inequality is backwards (family
   ops_DAG = 9 < ops_NET = 31, as its own parenthetical shows, and
   ops_DAG < ops_NET everywhere in the census); the PREREGISTRATION's
   version of the sentence is the correct one. Both are compression
   defects, not data defects.

VERDICT: **FLAW** (three concrete defects: the 92-field permuted
mean_path corruption with the route_grid permutation bug — runnable
counterexample; the 2-field delta8 term-mode omission; the unsubstantiated
"E-n1..n7" range) — none overturns any stated finding; plus two wording
notes. F-27.1..F-27.5 claim texts are otherwise accurate against the data.

---

## (viii) Gate G-1 cross-check vs the frozen exp-018 §4 tables

Full-census verification (census_check.py): every family record has
(P, W, bytes_REGION, ops_REGION) = (2, 1, 154, 10), 408/408, and g1 flag
true; D1, D1p, D2, D3, D4 = (4, 2, 300, 15); D5 = (1, 0, 57, 5) — all
matching exp-018 README §4.1/§4.2/§4.4 verbatim (154 = 16·3·3+2+8;
300 = 16·3·6+4+8; 57 = 16·3·1+1+8). Additionally cross-checked beyond the
gate's letter, all matching exp-018 §4.3/§4.4: net bytes/ops (family
320/31; D1-class 256/24; D3 320/31; D5 256/24), and cells bytes classes
(family {501, 551, 599} exactly the three §4.3 classes; six 451×5, D5
500). My independent rebuild also re-derived the region objects from the
nets themselves (reps machinery) and the (W, P, T, |table|) values match
results.json on all 419 — so G-1 is not merely self-consistent flags but
reproduces against the frozen upstream tables.

VERDICT: **VERIFIED** (G-1 matches exp-018 §4 exactly, 419/419, plus the
extended byte/ops classes).

---

## Summary for adjudication

- F-27.1 (successor law, P1 refuted, X5 crossover): all recorded facts
  re-derived and independently recomputed — sound.
- F-27.2: holds on the full census, all clauses — sound.
- F-27.3: byte-identical four-construction canonicity reproduced with
  independent code on all 419 × 2 modes; R2v-strict non-firing confirmed
  and proven to be a construction theorem (sharpening recorded).
- F-27.4: cited means (722/289, 722/289, 27/17, 47/17, 89/17, 68/17)
  all reproduced exactly; the designed-universe refutation (mean = W,
  414/414) verified.
- F-27.5: verified exactly.
- Defects to fix in a dated layer on landing (none overturns a finding):
  the 92 corrupted permuted mean_path fields + route_grid permutation
  bug; the 2 term-mode delta8 fields; the "E-n1..n7" text range; two
  wording compressions.
