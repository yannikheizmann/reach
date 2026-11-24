# exp-027 — reduced ordered wall-DAGs (probe FD-026): size, canonicity, query cost

Status: **RUN COMPLETE + FROZEN** (2026-11-19 evening). First-hand
execution (the subagent executor path is environment-blocked — 8
documented session deaths; designer ≠ executor separation preserved via
the frozen scout design + pre-registration-first). ALL findings below
are **CANDIDATE pending a second hand** (two-hands rule; the audit is
designated (λ64) and blocked-on-environment; recovery protocol in
STATE.md). Chain of record: PREREGISTRATION.md (precedes the run) →
run_fd27.py → run1-output.txt (verbatim) + results.json →
analyze_perm_relabel.py + analysis-E-FD026-a.txt (the dated POST-HOC
analysis layer E-FD026-a, run after run1 and labeled as such).

Design: knowledge/frontiers/FD/scout-FD-report-2026-11-19.md §4
(P1–P5 quoted verbatim in PREREGISTRATION §5). Machinery reused
VERBATIM (importlib, never reimplemented): exp-018 reps.py (build /
route_eval / grid_check / wall tables), exp-015 structure() (via
exp-022 probe.py key_of/struct_key), exp-013 net_wnu + WS/DS/NUS,
exp-016 NETS, exp-007 rp. Universe: 408 ν-family nets + 6 designed
nets + the pre-registered E-cohort X1–X5 (PREREGISTRATION §4; five
engineered nets where the DAG machinery — dead patterns, term sharing,
the storage crossover — actually fires).

## §1 Findings (CANDIDATE pending second hand)

- **F-27.1 (P1 REFUTED at census scale; successor law).**
  `bytes_DAG < bytes_REGION` on **0/414** designed-universe nets
  (family Δ = +34; D1-class Δ = +80; D5 Δ = +11; exact byte models
  pinned in PREREGISTRATION §3). The scout's premise — "the 2^W dense
  routing term is what the DAG removes" — is inconsistent with the
  frozen exp-018 §4 tables (W = 1 on all 408 family nets; W ≤ 2 on the
  six): caught at PRE-registration (E-n1), not post-hoc. SUCCESSOR LAW
  (exact, machine-verified per net as gate G-3):
  `bytes_DAG − bytes_REGION = 12(N+L) − 2^W − 48(P−T)`;
  the DAG wins storage ⟺ `2^W > 12(N+L) − 48(P−T)`. The crossover is
  real and demonstrated: X5 (W = 8 parallel walls, [2,8,8,1]) wins by
  **52 bytes** (piece mode; T = P there; the 8-byte-node sensitivity
  model keeps the win at Δ8 = −120). At census scale the dense routing
  table is STRICTLY optimal; the storage claim survives only from
  W ≈ 6–8 upward. (Term-dedup leaf mode shaves 48·(P−T) — +64→X2's
  piece Δ 124, X4's +92→+32 — but flips nothing except via 2^W.)
- **F-27.2 (P2 PASS, all clauses).** bytes_DAG ≤ bytes_CELLS on
  419/419; N ≥ W on 419/419 (N = W on family/slab/staircase/ladder,
  N > W on the D1-class and the triangles); L = P exactly on 419/419
  in piece mode (term mode: L = T).
- **F-27.3 (P3 CANONICITY CONFIRMED, non-vacuously — the load-bearing
  hypothesis).** Four independent constructions — A (full ordered tree
  + structural reduction), C (A with the opposite R2v-strict
  tie-break), C2 (incremental trie assembly in a pre-registered
  scrambled order, independent code path), B (semantic content
  hash-cons) — yield **byte-identical reduced DAGs** (canonical
  serialization sha1) on 419/419 nets, both leaf modes. The
  R2v-strict scan (children semantically equal but structurally
  distinct) **never fires**: structural reduction is complete w.r.t.
  covector semantics on this universe — Bryant's uniqueness proof
  does NOT break here (the feared unrealizable-prefix obstruction does
  not materialize: dead branches are pruned, and nothing else is
  collapsible). NEGATIVE CONTROL: permuted wall orders give GENUINELY
  different diagrams — E-FD026-a (post-hoc): the run1 digest changes
  are geometric shape changes, not level-relabelings (e.g. X4's 24
  orders realize ≥14 distinct geometric shapes; the canonicalization
  used is a coarser child-order-insensitive invariant, so detected
  differences are certain) — the scout's order-sensitivity
  expectation is confirmed in the strong sense. NEW OBSERVATION
  (unpinned, recorded): **(N, L) are invariant under EVERY tested
  permutation on EVERY net** — contrasting Boolean ROBDDs, where node
  counts famously vary with variable order. Open: is (N,L)-invariance
  a theorem for wall-DAGs of ReLU arrangements, or an artifact of
  small W? (Follow-up, see §4.)
- **F-27.4 (P4 split).** Designed universe: REFUTED — mean path = W
  exactly on 414/414 (no elimination can fire: family 1 = W, D1-class
  2 = W, D5 0 = W; recorded honestly). E-cohort: PASS 5/5, exact means
  722/289 (X1), 722/289 (X2), 27/17 (X3), 47/17 (X4), 89/17 (X5) —
  all five hand-pinned pre-run and confirmed exactly. Query cost is
  ORDER-dependent though size is not: X5's reversed wall order gives
  mean path exactly 4 (= 68/17; hand-pinned) vs 89/17 in the
  registered order. ops_DAG = 5·mean_tests + 4 < ops_REGION = 5W+5
  wherever elimination fires; vs the forward pass, ops_DAG > ops_NET
  only at micro scale as pre-registered (family 9 vs 31).
- **F-27.5 (P5 PASS; alignment without interchangeability).** 25
  struct_key groups over the universe; **zero** groups with >1 DAG
  digest (no falsifier: struct_key-equal ⟹ DAG-equal holds
  everywhere tested). Cross-tab: the 408 family nets collapse to ONE
  DAG digest while their struct_keys span 15 classes — the structural
  key is strictly FINER than the functional canonical object (the
  pre-registered E-n5 asymmetry, now measured). D1/D1p share both key
  and DAG. The DAG is the functional canonical invariant;
  struct_key is a strictly-finer structural one.

## §2 Gates (all PASS; any failure would have halted the run)

- **G-1** regression vs exp-018 §4 frozen tables: family
  (P,W,bytes,ops) = (2,1,154,10) on 408/408; D1,D1p,D2,D3,D4 =
  (4,2,300,15); D5 = (1,0,57,5).
- **G-2** correctness: DAG eval == reps.route_eval == net_eval at all
  289 grid points × 419 nets × 2 modes, zero routing failures; PLUS
  the per-pattern full check (every realizable pattern routes to its
  table piece) inside the R2v scan.
- **G-3** the exact byte identity, asserted per net per mode.

## §3 Cost accounting

41 s wall-clock total (419 nets including the full struct_key census
via exp-15 structure(); X5 the slowest at 8.7 s), pure CPU Python +
exact Fractions, no new dependencies, no randomness. dim2d-call counts
and per-net seconds in results.json.

## §4 Records and next steps

- Frozen verbatim: run1-output.txt (full transcript), results.json
  (419 records), PREREGISTRATION.md (with the E-n1..n7 calibration
  layer), the E-FD026-a post-hoc layer.
- Registration of F-27.1..F-27.5 as findings 113+ is DEFERRED pending
  the second hand ((λ64), blocked-on-environment).
- Next F-D steps, in expense order: (a) the canonicity THEOREM attempt
  (prove structural reduction is semantically complete for
  arrangement-ordered diagrams — explain WHY R2v-strict never fires);
  (b) the (N,L) order-invariance question (theorem or small-W
  artifact?); (c) re-scope: at census scale the DAG's value is
  INTERPRETABILITY (paths = explicit wall tests; a query certificate),
  not storage — the storage crossover needs W ≳ 6, reachable only by
  engineered nets at [2,·,·,1] scale; (d) canonicity + order-invariance
  together would upgrade the wall-DAG to the canonical FUNCTIONAL
  invariant of the census universe (a strictly finer functional
  invariant than anything in the current portfolio).

## §5 E-FD026-b — dated POST-HOC analysis layer (2026-11-19, late;
run AFTER run1 + E-FD026-a; a data read-out + hand derivation, no new
machine run)

**Observation (read out of results.json, 419/419):** in piece mode,
|table| = P (g is piece-INJECTIVE), N = P − 1, and L = P on every
net; in term mode N = |S| − 1 (|S| = #realizable patterns) and L = T.

**Hand derivation — the F-27.3 order-invariance EXPLAINED.** For
injective g no reduction beyond dead-branch pruning can ever fire:
any two distinct subtrees sit over disjoint pattern sets, hence
disjoint value sets, hence different leaf labels — R1 (isomorphism)
and R2s (equal children) are impossible. Dead-pruning then leaves
every internal node with exactly two live children, so the reduced
diagram is a FULL BINARY TREE (the compressed pattern trie, a
Meiser-style point-location structure): L = |S|, N = |S| − 1 — both
order-independent quantities. The F-27.3 "(N,L) invariant under every
permutation" is a COROLLARY, not a mystery. Term mode adds only
LEAF-node sharing (equal terms across pieces merge leaves: L = T)
while the internal structure stays the pattern trie (N = |S| − 1).

**Honest scope consequence (recorded against the F-D narrative):** at
census scale the "reduced ordered DAG" never actually shares at piece
granularity — the object is a tree. Genuine DAG content (internal R1
sharing) exists only when the routing function is value-degenerate.
This WEAKENS the F-D novelty claim at [2,·,·,1] census scale (vs
Meiser 1993 point-location tries) and re-aims the frontier at the
degenerate regime, exactly where F-B's degeneracy pocket lives.

**Sharpened open questions (the F-D theorem programme):**
(i) N = |S| − 1 is NOT a theorem for general g: hand counterexample
S = {000→a, 001→b, 100→a, 101→b} — under any order the two subtrees
are value-isomorphic, R1+R2s collapse the root, N = 1 ≠ 3. Whether
such value-symmetric realizable sets are ARRANGEMENT-realizable
(given exp-018 wall minimality: every wall separates terms SOMEWHERE
along its line) is OPEN.
(ii) Piece-injectivity (|table| = P: one piece never spans two
wall-pattern regions) held 419/419 but is unproved — a piece can in
principle cross a wall line along a segment where terms do not
change. A piece-repetition instance would be the first genuine
piece-granularity sharing candidate.
(iii) Hunting ground for both: larger-W nets — exp-024's trained
nets first, then engineered degenerate families (cross-pollination:
F-B's degeneracy pocket = the value-degenerate regime here).

## E-FD-027-c — dated post-hoc analysis layer (2026-11-20, window 8
second half; script pre-registered in its docstring BEFORE its run:
`e_fd027c_counterexample.py`; output verbatim
`e-fd027c-output.txt` + `e-fd027c-output.json`)

**The piece-injectivity open question — CLOSED BY COUNTEREXAMPLE,
in-class ([2,2,2,1]).** The hand-constructed net N* (W1 = I,
W2 rows (1,0) and (1,−1), b2 = (0,−1), outw = (1,1) — all
integer parameters) REFUTES pattern→term injectivity:
**9 realizable patterns → 4 distinct terms** (the constant 0
shared by 3 patterns; the term x shared by 4). Direct
per-pattern term verification: 3 non-collinear rational witnesses
per pattern cell, 0 mismatches.

**The mechanism is STRUCTURAL, not coincidental (C2):** an outer
unit reading exactly ONE inner unit (w_j = (α, 0)) contributes
the SAME affine function of x in every parent where that inner
unit is active — cells in different parents with the same outer
active set share terms FORCEDLY. Piece-injectivity therefore
fails on the **codim-1 stratum** {some outer unit reads a single
inner unit}; verified robust on a 6-point one-parameter family
(b2_2 ∈ {−5, −3, −2, −1, −1/2, −1/4}: 6/6 non-injective).
A second mechanism (zero-jump wall segments: walls are full
lines with a genuine kink somewhere; kinkless segments split
cells that share terms) is visible in the 4-way x-sharing.

**C4 — the 419/419 census observation is EXPLAINED:** the frozen
generators force every W2/outw entry nonzero (the LCG
random_net nonzero rule) — the codim-1 Mechanism-A stratum is
excluded BY CONSTRUCTION of the census universe; the family nets
(W=1, P=2) are trivially pattern-injective. The observation was
a property of the generator, not a law of the architecture.

**C5 — the DAG consequence (frozen exp-027 builder):** with
repeated term labels, R1 subtree sharing FIRES in piece mode:
**N = 6 ≠ |S| − 1 = 8, L = 4** (canon still True; r2v 0). The
E-FD026-b corollary (injective g ⟹ N = |S|−1, full tree) is NOT
a law; **genuine in-class DAG content exists** — the F-D
sharing regime is arrangement-realizable inside [2,2,2,1], and
(question (i) of the sharpened open list) value-symmetric
realizable pattern sets ARE arrangement-realizable
constructively. F-D's DAG-content target regime does not
require leaving the architecture class.

### E-FD-027-c addendum (same window, dated): the semantics
boundary sharpened (pre-empting second-hand remit item vi)

The frozen `region["pieces"]` is the number of UNION-FIND
COMPONENTS of equal-term arrangement cells (reps.py §pieces: cells
merged by connectivity, one term per comp asserted) — the
MAXIMAL-PIECE semantics. Precise statement of the counterexample:

- PATTERN→TERM injectivity (|table| = P in the E-FD026-b notation):
  REFUTED — N* has 9 realizable patterns mapping to 4 terms/comps.
- MAXIMAL-PIECE→TERM injectivity: N* itself still SATISFIES it (4
  connected comps, 4 distinct terms); the 9→4 collapse is entirely
  the arrangement-cells-finer-than-kink-structure phenomenon
  (Mechanism A cross-parent identity + Mechanism B zero-jump wall
  segments), which merging absorbs.
- The DAG consequence is UNAFFECTED: the exp-027 trie operates on
  the PATTERN space with table labels; multi-pattern comps are
  exactly what lets R1 fire (N = 6 ≠ |S|−1 = 8, measured).

**New open question (registered for the next window): can
MAXIMAL-PIECE injectivity fail in-class — two DISCONNECTED
equal-term comps in a [2,2,2,1] net?** Hand analysis: Mechanisms
A/B cannot produce it (each u_j is continuous across parent
boundaries, so the unit-inactive sets along a shared parent line
are common rays — the equal-term cells always have a connected
zero-jump bridge, hence merge); the remaining route is a
parameter-coincidence (equal terms on non-adjacent cells = codim-3;
realizability open — construct or prove). If it cannot fail, the
genuine-DAG-content regime is exactly the pattern-level one
already measured.

## E-FD-027-d — dated post-hoc analysis layer (2026-11-20, window 8
late; script registered in its docstring BEFORE its run:
`e_fd027d_maxpiece.py`; output verbatim `e-fd027d-output.txt` +
`e-fd027d-output.json`)

**The maximal-piece injectivity open question (registered earlier
the SAME window, in the E-FD-027-c addendum) — CLOSED BY
COUNTEREXAMPLE, in-class.** A deterministic LCG ensemble of 10,000
small-integer [2,2,2,1] nets (parameters in {−2..2}, zeros ALLOWED
— the frozen random_net nonzero rule excludes exactly these
strata; 140 skips recorded, never dropped) contains **86 nets with
len(pieces) > len(set(terms))** — disconnected equal-term piece
components. Pattern-level sharing in the same ensemble: 4,632
(≈46%). The frozen generators' nonzero rule explains why 419/419
looked injective at BOTH levels.

**Canonical find #80 (fully machine-verified):** 7 comps, 6
distinct terms; the constant-0 term shared by comp 0 (single
pattern) and comp 4 (patterns {52, 53, 61, 63} — itself a
multi-pattern comp, so this net shares at BOTH levels). Direct
3-point witness verification of the shared term on both comps: 0
mismatches. Midpath separation evidence: the straight segment
between the comps' witnesses crosses a genuine kink (f non-affine
at interior points). The net sits on the Mechanism-A codim-1
stratum (W2[0][1] = 0: outer unit 1 reads only z₁).

**M3 — the E-FD-027-c bridge argument is CORRECTED:** the
unit-2-inactive bridge ray along a shared parent line is
connected, but unit-1's OWN kink can cross it — the term CHANGES
along the bridge — so Mechanism A CAN produce disconnected
equal-term comps after all. The remaining sub-question (are any of
the 86 finds NOT on a W2/outw zero stratum, i.e. genuine codim-3
coincidences?) is recorded OPEN (the probe printed the first five
finds' parameters; all shown have W2 zeros — #80, #354, #656, #729,
#775 — classification of all 86 deferred).

**Consequence:** the E-FD026-b trie corollary has NO in-class
injectivity hypothesis left at EITHER the pattern level (E-FD-027-c)
or the comp level (this layer). Genuine representation-level
sharing — the REGION's own piece objects sharing one term — exists
in-class. The F-D sharing regime is real, common in degenerate
parameter strata, and fully within [2,2,2,1].

## Dated layer 2026-11-20 (E-FD-027-e): the deferred classification
## EXECUTED (UNIT 94 addendum item (x)) — the "19 no-zero" figure
## corrected to 11; 10/11 on OTHER degenerate strata; ONE genuine
## candidate, #7820, with an additional same-row structure noted

Executor: `maxpiece_analyze19.py` (scratch, preserved verbatim with
its output `analyze19_output.txt` and the full find dump
`finds86.json` — 86 finds × full parameters). Deterministic
regeneration of the E-FD-027-d ensemble (seed 20261120, values
F(next(g)%5−2), zeros allowed), same find predicate
(len(set(region["terms"])) < region["pieces"]): **86 finds —
reproduced exactly.**

Classification per find (machine-checked, exact Fractions):
- **zeros anywhere** (W1, W2, outw, b1, b2): 75/86.
- **no-zero finds: 11/86** — this CORRECTS the earlier "19/86"
  recorded in the classification follow-up note (that count used a
  narrower probe; the machine-recorded count with the full zero
  definition — all five parameter groups — is 11).
- Of the 11 no-zero finds, **10 sit on OTHER degenerate strata**
  (no zeros needed): proportional W1 rows (duplicate inner units,
  the duplicate-mask stratum; w1prop, 6 finds: #729, #775, #1109,
  #1559, #2957, #7397), proportional W2 rows (w2prop: #1109,
  #8608), and inner-hinge-through-origin (b1 origin-proportional;
  b1origin: #1074, #2054, #6066). One find can sit on several.
- **ONE candidate with none of the recorded strata: find #7820**
  (W1 = [[2,2],[−1,−2]], b1 = (1,−1), W2 = [[−1,−2],[1,−1]],
  b2 = (1,2), outw = (−2,1); 8 pieces, 7 terms; no zeros; W1 rows
  and W2 rows non-proportional; no origin-hinge).

Honest caveat, recorded at the same time: hand inspection of #7820
shows an ADDITIONAL structure outside the three recorded strata:
**W2[0] = W1[1] = (−1,−2) exactly** (outer unit 0's readout weights
equal inner unit 1's input row — a codim-2 same-row coincidence).
Whether this same-row structure CAUSES the disconnected sharing
(hand analysis pending; assigned to the λ76 second hand as part of
addendum item (x)) or is incidental to it determines whether #7820
is a genuine codim-3 coincidence or a new (third) degeneracy
stratum for the classification list. No claim is made beyond
"CANDIDATE" until that lands.

Status: the addendum item (x) question is SHARPENED, not closed:
the zero-stratum Mechanism-A explanation covers 75/86 outright;
10/11 of the rest are on other named degeneracy strata; the
residue is ONE candidate net (#7820) pending hand/second-hand
adjudication of its same-row structure.

---

## ERRATUM E-FD-027-c1 (dated 2026-11-20, second-hand λ76-chunk-A
## FLAWs/PARTIALs, all verified first-hand before this erratum was
## written; the E-FD-027-c and -d layers above are preserved verbatim)

Three corrections to the E-FD-027-c/-d explanation layers. The
COUNTEREXAMPLES themselves are NOT affected (λ76 chunk A verified
them independently: N*'s 9 patterns → 4 terms with 0 witness
mismatches; Mechanism A as an identity incl. the constant part;
N=6, L=4 byte-identical under all four constructions; the R1
sharing = three content-identical cherries over pattern pairs
{0,1}, {4,5}, {8,9}).

**C1 — the C4 "generator-exclusion" explanation is WRONG.** The
E-FD-027-c layer states the 419/419 census pattern-injectivity is
explained because "the frozen LCG generator forces every W2/outw
entry nonzero, excluding the stratum by construction." Two errors:
(a) the 419-net census is the exp-018/013 universe (408 ν-family +
6 designed + 5 X-nets) — random_net (the exp-028 generator with
the nonzero rule) contributes ZERO nets to it; (b) in fact
**413/419 census nets are ON the Mechanism-A stratum** (the 408
family via W2 row (0,1); the X-nets X1/X2/X3/... via W2 = I) and
are pattern-injective anyway. First-hand verification: the
on-stratum recomputation with the frozen machinery (fam(1,−7,−2),
fam(−1,0,0), X1: on-stratum, pattern-injective).

**C2 — the stratum is NECESSARY in N*'s mechanism, NOT SUFFICIENT.**
X1 (W2 = identity, squarely on-stratum) is pattern-injective — a
runnable counterexample to any "on-stratum ⟹ non-injective"
reading. The honest statement: N*'s pattern-injectivity failure
requires the full mechanism (an outer unit reading exactly one
inner unit AND the specific parent geometry that makes the
resulting affine function agree across two different parents),
not the stratum alone.

**C3 — the E-FD-027-d "new open question" was already answered by
the frozen census itself.** The addendum asked whether disconnected
equal-term comps are realizable in-class; the census's own
results.json already contains two instances: **X2** ([2,3,3,1]:
6 comps, 5 distinct terms — the constant-0 term on comps 0 and 5,
witnesses (1,1) and (−1,1)→(−1,−1), the comps meeting only at the
origin) and **X4** ([2,4,4,1]: 5 comps, 4 terms, the same
constant-0 structure). T == P fails on exactly 2/419 (X2, X4) —
recorded in the frozen data BEFORE the addendum declared the
question open. This was a record-reading failure by the first
hand, not missing data. Consequences: (i) the E-FD-027-d ensemble's
contribution is the systematic RATE (86/10,000 maximal-piece-sharing
finds) and the mechanism hunt, NOT the in-class existence proof;
(ii) at the maximal-piece level the census is 417/419, not 419/419;
(iii) the shared term in X2, X4, canonical find #80, AND candidate
#7820 is in every inspected case the CONSTANT-ZERO function —
a THIRD mechanism ("Mechanism B": disconnected both-outer-dead
regions sharing the f ≡ 0 term), distinct from Mechanism A; the
dead-0 census over all 86 finds (in flight, maxpiece_dead0.py)
will quantify its share, and λ76 chunk B's remit already covers
the adjudication.

Registration consequences: E-FD-027-c's pattern-level counterexample
REGISTERED (second-hand-verified); E-FD-027-d's maximal-piece
refutation REGISTERED with corrected priority (X2/X4 predate it in
the frozen record for EXISTENCE; the ensemble result stands as the
quantification); the C4 explanation RETRACTED and replaced by
C1+C2 above.

---

## ERRATUM E-FD-027-f (dated 2026-11-20, second-hand λ64, claim-text
## and permuted-data defects, all verified first-hand before this
## erratum; findings F-27.1..F-27.5 themselves VERIFIED and registered
## on ACCEPT — no registered number is wrong; body above preserved
## verbatim)

1. **(α) run_fd27.py `route_grid` permuted-order bug + 92 corrupted
   results.json fields.** For PERMUTED wall orders the frozen
   `route_grid` maps trie level i to `walls[level]` — the correct
   mapping only for the identity order; a permuted trie level i
   tests wall perm[i]. Machine proof (first-hand re-run of the
   auditor's x5_meanpath.py): X5 reversed order — correct mean
   path 4 with 0/289 eval failures; the frozen results.json
   records 52/17 (51/289 routing failures). All 92 non-identity
   perm records' `mean_path` fields in results.json were computed
   with the wrong wall mapping. **No claim cited them**: F-27.4's
   designed-universe mean-path figure (68/17 = 4 on X5 identity)
   was hand-pinned at E-FD026-a and is independently CONFIRMED
   correct; the perm records were used only for the (N,L)-
   invariance and negative-control analyses, which recompute
   N/L/digests from the tries and do not route (the auditor
   recomputed every recorded perm N, L and digest — all
   reproduce). The frozen run_fd27.py and results.json stay
   frozen; this layer + audits/critique-l64-fd026-findings.md are
   the correction of record.
2. **(β) Two corrupted term-mode delta8 fields** (the same
   omission class: term-mode `delta8` was recorded without the
   −48(P−T) term): X2 72→24, X4 48→0. No README/prereg claim
   cites a term-mode delta8 (F-27.1's successor law was verified
   per net by the auditor with independently recomputed counts on
   all 419 nets × 2 modes — the law itself holds everywhere).
3. **(γ) Provenance overstatement:** the README's "E-n1..n7
   calibration layer" — only E-n1 and E-n5 exist in the repo.
   Plus two wording compressions (the "shaves 48(P−T)" leaf-mode
   description; a backwards "ops_DAG > ops_NET" sentence whose
   own parenthetical shows 9 < 31).
4. **STRENGTHENING recorded (second-hand, empirical part
   first-hand re-verified):** the auditor's four independent
   A/C/C2/B constructions agree byte-identically on 419/419 × 2
   modes; the R2v-strict hunt found 0 firings across all nets,
   the out-of-universe N* net, 50,000 random tables and 30
   targeted value-symmetric tables (first-hand re-run:
   adversarial.py reproduced 0/0/0) — and the auditor gives a
   construction-theorem PROOF SKETCH (a hash-consed reduced
   subtrie is a pure function of level-indexed content, so
   content-equal children always receive equal ids — the R2v-strict
   scan is structurally vacuous for builder A). Follow-up (a)'s
   theorem attempt is thereby essentially closed by the sketch +
   overwhelming empirical check; the full write-up remains open
   if pursued.

## Dated layer 2026-11-20 (E-FD-027-e addendum): the dead-0 census
## EXECUTED — Mechanism B dominates: 79/86 finds share the
## CONSTANT-ZERO term; 7/86 nonzero-term sharing; 0 both

Executor: maxpiece_dead0.py (preserved IN-REPO at
experiments/exp-027-reduced-wall-dags/dead0/ — script + output +
dead0_rows.json: per-find shared-term classification,
full-parameter recording, deterministic regeneration). RESULTS
(machine, exact Fractions):

- 86 maximal-piece-sharing finds reproduced (the E-FD-027-d count);
- **79/86 have ZERO-term sharing** (the shared term is the
  constant-zero function — Mechanism B: disconnected regions where
  f ≡ 0, per the #7820 falsification family: both-outer-dead
  regions, robust/open in the same-row directions, controlled by
  b₂/outw);
- **7/86 have NONZERO-term sharing only** (the genuine Mechanism-A
  residue: equal nonzero affine terms across parents — these are
  the zero-reading stratum instances proper);
- 0 finds have both kinds.

Consequences: (i) the ensemble's maximal-piece sharing is
~92% Mechanism B (dead-value bookkeeping), NOT Mechanism A —
the E-FD-027-d layer's zero-stratum attribution must be read
through this lens (the zero-parameter finds mostly realize their
sharing as dead-0, not as nonzero equal terms); (ii) the
Mechanism-A proper count is 7/10,000; (iii) item (x) of the UNIT 94
addendum now has its quantified answer pending only the λ76
chunk-B adjudication (which audits this census + the #7820
same-row analysis + the X2/X4 priority correction).

---

## DATED ERRATUM LAYER 2026-11-20 (E-027-audit): the λ76-B
## second hand (UNIT 94 chunk B) — ACCEPT WITH ERRATUM; the
## census NUMBERS stand, the mechanism GLOSSES corrected; the
## codim-3 question CLOSED (no genuine instance)

Second hand: λ76-B (session ses_e07a00e96ffeKduQP44gDQ6hx9;
report audits/critique-l76b-fd027-dead0-classification.md; scratch
audits/scratch-l76b/ — s1–s6 incl. a FULL fresh 10,000-net
ensemble re-run, independent code, 1311 s). Main-agent FIRST-HAND
re-verification before this erratum: s1 (#80 family), s4 (#7820
56-probe family: 0 violations), s5 (census rebuild: 79/7/0, 48/86
outw·b2=0), s6 (b1origin trio + #8608 causality + label checks)
ALL re-run under the main agent's own execution, outputs matching
the report verbatim; the s3 skip classification spot-checked
against its JSON outputs (both exhibited adjacency-gap skips
classified connected). All corrections below are SECOND-HAND
DISCOVERED + FIRST-HAND VERIFIED.

**What STANDS (all machine-verified twice):** the ensemble counts
(10,000 / 86 / 140; skip exception distribution), the dead-0
census 79/7/0, all analyze19 flags (0 mismatches), the 75/11
counts and the 19→11 correction, the bridge-blocked disconnection
on #80 (separating band + nonzero-jump wall segments), the
genuine-band midpath evidence (ix), the w1prop stratum (CAUSAL,
6/6 finds).

**CORRECTION 1 — #80's mechanism (supersedes the M2/M3
attribution and the E-FD-027-c re-gloss).** #80's sharing is NOT
Mechanism-A and NOT caused by the W2[0][1] = 0 stratum: the
falsification family keeps the sharing under every W2[0][1]
perturbation (±1, ±1/2) and kills it under every perturbation
breaking outw·b2 = 0 (b2/outw ± 1/2, 8/8). No wall/kink crosses
#80's open bridge ray; the blocking is a positive-width f>0 band
bounded by sign lines PARALLEL to the parent line. True cause:
comp 0 is the ALL-INNER-DEAD live-cancellation cell (u ≡ b2, term
= outw·b2 = 0 — the codim-1 stratum below) + comp 4 the open
both-outer-dead configuration.

**CORRECTION 2 — the dead-0 census gloss (E-FD-027-e addendum).**
"Mechanism B: disconnected both-outer-dead regions" is accurate
for only 27/79. The verified decomposition: 27/79 dead-dead; 37/79
(both-dead region) + (all-inner-dead live-cancellation comp with
outw·b2 = 0); 15/79 zero-outw/cancellation structures (live
comps). The dominant cause of zero-term sharing at 37+ is the
codim-1 stratum {outw·b2 = 0}, not an open-condition-only
mechanism.

**CORRECTION 3 — the analyze19 stratum list (E-FD-027-e).**
(a) ADD the third named stratum: **{outw·b2 = 0}** (codim 1; 48/86
finds; the actual cause for ≥5 of the 11 no-zero finds). (b) The
b1origin label is geometrically FALSE as "inner hinge through
origin" (no b1 zero entry on any of its 3 finds — no such hinge
line exists; the coded predicate is "b1 vector parallel to a W1
row") and INCIDENTAL for #1074/#2054/#6066 (off-stratum
perturbations preserve sharing 8/8; outw-breaking kills it). (c)
w2prop is INCIDENTAL for #8608 (off-stratum preserves; outw
-breaking kills).

**CORRECTION 4 — #7820 (closes addendum item (x)).** The
same-row structure is REFUTED as cause (incidental — it lives on
the W2[0] read; comp 0's term outw·b2 does not involve W2). #7820
is NOT a genuine codim-3 coincidence: it sits on the codim-1
stratum {outw·b2 = 0} (56-probe all-parameter family: 0
violations; b2[1]/outw[1] kill the sharing just as b2[0]/outw[0]
do — the stratum equation, not the entry-specific reading).
Gloss corrected: (all-inner-dead live-cancellation comp) +
(both-outer-dead comp). **Consequence: NO find in this ensemble
is a genuine codim-3 coincidence — all 86 degenerate (75
zero-parameter + 6 w1prop-causal + 5 on {outw·b2=0}).** The
E-FD-027-d codim-3 residue is CLOSED.

**QUESTION RESOLUTION — the 4,632 pattern-sharing figure.** Its
cited transcript (maxpiece_output.txt, named in the e_fd027d
docstring) does not exist anywhere in the repo (verified by
find). A fresh independent pass gives 4,684 (term-level) /
4,637 (comp-level) under the two natural definitions; the
qualitative claim (~46%) stands. The exact figure 4,632 is
henceforth UNVERIFIED-AS-RECORDED; cite the range 4,637–4,684
with definitions, or re-derive from a re-run with a recorded
definition.

**STRENGTHENINGS (second hand, recorded with the machinery):**
(i) the 140 skips fully classified — 140/140 are the frozen
f_B == pieces cross-check refusing union-find OVERCOUNTS
(adjacency-rule gaps: same-parent two-bit combo diffs; Hamming-2
cross-parent pairs — exhibits #774, #618); 152/152 sharing pairs
facet-connected with equal terms along whole witness midpaths;
NO skip hides a genuine find; the 86 reported finds unaffected.
(ii) The adjacency gaps should be recorded with the frozen
reps.build documentation. (iii) Process: this chunk's audit
survived a session death; the orphaned first-turn ensemble
process was killed pre-clobber by the main agent (see STATE.md
§28 amendment).
