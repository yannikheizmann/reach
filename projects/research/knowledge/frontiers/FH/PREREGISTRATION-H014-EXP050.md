# PREREGISTRATION — H014 / exp-050: the exact moment-fingerprint census

**Status: FROZEN 2026-11-21 — the orchestrator's freeze act; the
first-hand review layer is §13 (one control-table arithmetic error
corrected pre-freeze; D1–D8 approved; bars confirmed at the drafted
numbers).** Drafted 2026-11-21 by the H014 prereg-drafter lane
(NON-compute: reading + drafting + seconds-scale design self-checks only;
NO census run). Executor: TO BE WRITTEN only after freezing, as
`experiments/exp-050-h014-moment-fingerprint/run_exp050.py`, registered
NOT LAUNCHED and appended to the frozen serial queue tail (house
pattern). Results PROVISIONAL until a NEW λ-numbered second hand
(rule 13). Sources read first-hand for this draft:
hypotheses/H014-exact-moment-fingerprint.md (all dated layers, incl.
the SCAN-AMEND and the W2 smoke note),
audits/scratch-w2-smoke/W2-SMOKE-REPORT-2026-11-21.md + w2_smoke.py
(provenance only — see the hard re-derivation requirement, §2),
PREREGISTRATION-H016-EXP049.md (the house prereg format; frozen layer
included), PREREGISTRATION-H004-EXP048.md incl. the λ82 correction
layer (vacuity/denominator lessons), GOAL.md §26–§27 (rule 8: both-way
falsifiable bars, pre-committed), the frozen exp-018 byte columns
(`reps.py::bytes_region`, read first-hand).

## §1 The object

The exact moment-fingerprint census on the 28-net exp-038 cohort.
For a PWL net f on its certified box B = [−M, M]², the **moment
fingerprint** is the exact rational vector

  **M_f(α) := ∫_B x₁^{α₁} x₂^{α₂} f(x) dx,  all multi-indices
  α = (α₁, α₂) with |α| ≤ M_cap,**

with **M_cap = 8 pre-committed** (45 moments per net; see D1, §11).
Per net the vector is computed exactly (pure `Fraction`s), and the
cohort-wide objects are:

- **(a) the minimal separating bidegree M\***: the least m such that
  EVERY one of the 276 net pairs has some differing moment at total
  degree ≤ m — i.e. M\* := max over pairs of the per-pair minimal
  separating bidegree (§2.4). If some pair has NO differing moment
  up to M_cap, that pair is **UNSEPARATED** and M\* := ∞ (dead
  branch, §5).
- **(b) per-pair minimal separating multi-index** α_p at M_cap: the
  FIRST α in the canonical order (§2.3) with M_f(α) ≠ M_g(α).
- **(c) BYTE COST**: the canonical encoding of the per-net minimal
  distinguishing moment set S_f (§4) against the frozen exp-018
  `bytes_region` column, in BOTH a raw and a normalized accounting,
  with the normalized accounting PINNED as the bar quantity (D2, D5).

Cohort: the full 28-net exp-038 cohort (NETS list verbatim: [2, 3, 5,
6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20,
21, 24, 26, 29, 1, 4, 25], loaded via the frozen
`exp-028 run_fc1.py::random_net` LCG loader, imported unmodified).
No trained-cohort differential, no degenerate-family stratum at
exp-050 — those are follow-up prereg objects if a branch fires that
motivates them (the H024/exp-049 pattern: design-only mention here,
bars never pre-committed for unrun strata).

NO COMPUTE LEG (the H014 record's own honesty line, stated up front):
moments do not evaluate f. The measurable-benefit legs are exactly
two: (i) a canonical identity/distinction instrument (any single
moment inequality is a CELL-FREE certificate of functional
difference); (ii) storage, IF the minimal separating moment set costs
fewer bytes than bytes_region.

## §2 The registered computation (per net, exact throughout)

### 2.1 Machinery ground truth

The frozen census machinery is used VERBATIM as ground truth:
`reps.build`, `certified_box`, `net_eval`, the exp-018/exp-017
namespace, imported unmodified (the exp-049 pattern). Cell/wall
extraction is NOT replicated (the smoke's light-weight replication
was a smoke-only economy). ONLY the moment integrator (§2.2) and the
exact convex clipping to the working box (§4.2) are new code.

### 2.2 The per-cell moment integral

On each arrangement cell C (f affine on C: f|_C(x) = c₀ + c₁x₁ +
c₂x₂, the `reps.build` affine terms), and each α with |α| ≤ M_cap:

  ∫_C x₁^{α₁} x₂^{α₂} (c₀ + c₁x₁ + c₂x₂) dx
    = c₀ · G(C; α₁, α₂) + c₁ · G(C; α₁+1, α₂) + c₂ · G(C; α₁, α₂+1),

where G(C; p, q) := ∫_C x₁^p x₂^q dx is the exact polygon monomial
integral over the convex cell polygon, computed by Green's theorem
(Green form: with M(x,y) := x^{p+1} y^q/(p+1), ∫_C g dA =
∮_∂C M dy, expanded per edge by the binomial theorem in the exact
rational edge parametrization; degree ≤ M_cap+1 integrals, pure
Fractions). M_f(α) := Σ_C (per-cell integral). Every arithmetic step
exact; NO floats anywhere in a reported value (floats permitted ONLY
as clearly-marked decimal renderings OF exact values — the E-028-d
discipline).

### 2.3 The canonical multi-index order (pre-committed, deterministic)

α's are totally ordered: by total degree |α| ascending, then within
each level by α₁ DESCENDING (so level 1 reads (1,0), (0,1); level 2
reads (2,0), (1,1), (0,2); …). This order fixes: the per-pair
reported minimal separating multi-index (§1b), the greedy
construction of S_f (§4.1), and every "first" in the search. No
other ordering is consulted anywhere; ties cannot occur (the order is
total, and moment inequality is an exact trichotomy).

### 2.4 The minimal-separating-order search (pre-committed procedure)

For each of the 276 unordered pairs (f, g): scan α in the canonical
order over ALL |α| ≤ M_cap; the FIRST α with M_f(α) ≠ M_g(α) (exact
Fraction comparison) is the pair's minimal separating multi-index
α_p; m_p := |α_p|; if none, the pair is UNSEPARATED (recorded, never
silently dropped). Then **M\* := max_p m_p** (∞ if any pair
UNSEPARATED). The scan is exhaustive over the registered α-set —
there is no sampled variant of this question anywhere in exp-050
(all separations exact, no float hashing).

### 2.5 HARD REQUIREMENT — independent re-derivation (binding)

The executor must RE-DERIVE the moment integration engine (the Green
polygon-monomial integral, the binomial edge expansion, the exact
convex clipping) INDEPENDENTLY, with its own self-tests, and must NOT
import or copy `audits/scratch-w2-smoke/w2_smoke.py`. Recorded
reasons (the smoke's own report, first-hand): (i) the scratch
geometry had TWO bugs found and fixed DURING the smoke — a
**Green's-formula orientation slip** (directly the same sign
convention the moment integrals live on) and a Python `id()`-based
cache collision; (ii) the scratch engine's correctness evidence is
smoke-grade only. Consequences registered as laws (the exp-049
laws, carried over): **(L1)** no `id()`-keyed caches anywhere
(content-keyed only); **(L2)** every polygon area/line-integral
computation carries an orientation sign check or an
orientation-free formulation; **(L3)** the self-test battery must
include known polygons AND the known-answer controls of §7
(unit-square and unit-triangle monomial integrals with hand values;
the control net of §7.3 end-to-end).

## §3 Registered outputs (per net, all exact Fractions)

1. the full 45-moment vector M_f(α) on the certified box B, values
   verbatim (no rounding; float renderings clearly marked as such);
2. the full 45-moment vector on the working box W = [−4, 4]²
   (§4.2), likewise;
3. n_cells, n_walls, M, n_walls_clip_W (walls intersecting W), the
   kink-escape flag (§4.3), cell count after clipping to W;
4. wall-clock seconds per net and per stage;
5. pair-level (276 rows): α_p, m_p, the exact differing moment pair
   of values, or UNSEPARATED;
6. M\* and the identity of the hardest pair(s);
7. the byte accountings of §4 (both raw and normalized, plus
   bytes_region per net from the frozen column).

## §4 The byte accounting — and the normalization problem solved up front

### 4.1 The per-net minimal distinguishing moment set S_f

S_f := the canonical greedy distinguishing set for f: process α in
the canonical order over |α| ≤ m_max := M\* if finite, else M_cap;
add α to S_f iff α separates f from at least one cohort net not yet
separated from f by S_f's accumulated moments. S_f is thereby the
minimal (under the canonical order) moment set that distinguishes f
from all 27 others. (Pairs UNSEPARATED at M_cap force the dead branch
of §5 regardless; S_f is then reported with the honest caveat.)

### 4.2 The two accountings; the normalized one is PINNED

Recorded problem (the smoke's observation, first-hand): the certified
boxes are HUGE relative to the kink structure (M = 81, 595/2, 521/66
on the subsample); raw certified-box moments carry ~20-digit
numerators at degree 4, so raw byte cost is box-scale-dominated — a
raw-vs-bytes_region comparison measures the box, not the net.

- **Raw accounting (secondary, reported):** bytes_mom_B(f) := UTF-8
  length of the canonical encoding of {M_f(α)}_{α∈S_f} — encoding
  `FING:<netid>|<α-list "a,b;a,b;…">|<values "n/d;n/d;…">`, each
  value the canonical lowest-terms Fraction string.
- **Normalized accounting (PRIMARY — the bars read this):**
  bytes_mom_W(f) := the same encoding with the moments of f
  RESTRICTED to the frozen working box **W = [−4, 4]²** (exp-038's
  frozen cross-net comparability box, BOXLO/BOXHI convention; the
  same α-sets S_f). Computed by exact clipping of the cells to W
  (Sutherland–Hodgman, Fractions) and the same per-cell integrals.
  The recorded index set remains the B-derived S_f; the W-VALUES may
  coincide for pairs that B separates (a caveat REGISTERED here: the
  W accounting is a byte-scale comparability device, not itself a
  separation certificate; whether the W-fingerprints alone separate
  the cohort is itself a reported output).
- Comparison column: bytes_region(f) from the frozen exp-018 machinery
  (read first-hand: `bytes_region(pieces, walls) = 16·3·(#pieces +
  #walls) + 2^W + 8`), reproduced verbatim per net and REPORTED
  ALONGSIDE, never recomputed by a new formula.

### 4.3 Kink-escape flag (denominator discipline, the exp-049 law)

A net whose wall structure does not intersect W is a **kink-escape**:
on W, f is a single affine piece, the W-fingerprint is
affine-dominated and its byte comparison is flagged weak-content.
Kink-escapes are reported with both accountings but EXCLUDED from
the byte-win-fraction denominator (§5). If ≥ 5 of the 28 nets are
kink-escapes, the byte sub-adjudication is un-adjudicable → MIXED
(no denominator games; the λ82 lesson).

## §5 Registered predictions and bars (both ways; DRAFT numbers,
## pre-committed at freeze, no post-hoc refinement without a fresh
## prereg — §27 rule 8)

Let b := #{f not kink-escape : bytes_mom_W(f) < bytes_region(f)} /
(28 − #kink-escapes) — the normalized byte-win fraction. Let M\* be
as in §2.4.

- **SEPARATES-EARLY (E) branch:** M\* ≤ 1 AND b ≥ 19/28. The
  fingerprint separates at first order cohort-wide AND is cheap: the
  representation leg is LIVE (canonical identity instrument + storage
  candidate); the finding is the per-net storage table and the
  hardest-pair structure.
- **SEPARATES-LATE (L) branch:** M\* ≥ 4 (including M\* = ∞). The
  fingerprint needs genuine higher-order structure to separate the
  cohort. If M\* = ∞ (any pair UNSEPARATED at M_cap = 8): the hard
  KILL of the H014 record fires — moments at this cap are not even a
  complete distinction instrument; park as a negative. If 4 ≤ M\* ≤ 8:
  separation works but is high-order; the storage leg is then
  adjudicated by the byte-win fraction as in the M branch.
- **MID (M) branch:** 2 ≤ M\* ≤ 3 — OR M\* ≤ 1 with b < 19/28 (early
  but not cheap). Adjudication within M, pre-committed: **STORAGE-KILL
  sub-flag:** if b ≤ 9/28, the storage leg is KILLED (the record's
  honesty line: a fingerprint that needs ~full-parameter bytes has no
  standalone value); the object survives at most as a cheaper
  distinction filter, and the filter-only reading goes to the
  orchestrator. If 9/28 < b < 19/28: MIXED, full tables, orchestrator
  decides; no post-hoc refinement without a fresh-cohort prereg.
- **MIXED (forced):** any §7 gate breach, any kink-escape count ≥ 5,
  or any cost-cap breach — recorded with the full per-net and
  per-pair tables; MIXED stays MIXED.

Each branch can genuinely fire: the smoke's 3-net subsample separated
at order 0 (points toward E on the M\*-side), while the box-domination
observation keeps the byte-side honest in either direction — the
census decides. Exploratory expectation (honesty, no claim): E on the
separation side; the byte side genuinely open.

## §6 Kill and fold rules (pre-committed)

- UNSEPARATED pair at M_cap → the record's hard kill (no complete
  distinction instrument at this cap); exp-050 parks as a negative,
  no frontier.
- b ≤ 9/28 → storage dead regardless of M\*; at most a filter
  (filter-only demotion, recorded).
- No fold rule into an incumbent frontier is pre-committed here
  (H014 is its own family); a negative landing is PARKED with the
  full census tables frozen (§13-style park, findings preserved).

## §7 Gates (pre-committed; the λ82 + exp-049 lessons applied)

1. **Certification gate:** every reported value (moments, α_p, m_p,
   M\*, byte counts) must be EXACT-ARITHMETIC certified per §2. Any
   sampling-based or float-derived value in the results layer is a
   breach. Separations are exact Fraction inequalities; byte counts
   are UTF-8 lengths of canonical strings of exact values (string
   operations, exact by construction).
2. **Coverage/consistency gate per net, both domains:** (i) the exact
   sum of (unclipped) cell areas must equal (2M)² EXACTLY; (ii) the
   exact sum of clipped-to-W cell areas must equal 64 EXACTLY; (iii)
   the zeroth-moment identity: the engine applied to the constant-1
   function must give ∫_B 1 dx = (2M)² and ∫_W 1 dx = 64 exactly.
   Any mismatch → the run is VOID for that net and re-registered,
   never patched.
3. **Known-answer controls (scope gates to what can actually fail —
   the λ82 lesson that a cross-validation exercising only easy cases
   validates nothing):**
   - (i) **Closed-form identity control:** the engine applied to the
     constant-1 function must reproduce the closed-form box monomial
     moments for ALL 45 α's: on [−L, L]², ∫ x₁^p x₂^q dx = J_p(L)
     J_q(L) with J_k(L) = 0 (k odd), 2L^{k+1}/(k+1) (k even) — for
     L = M (per net) and L = 4 (W).
   - (ii) **Hand-computed control net (the registered expected
     values, computed BY HAND in this draft):** c(x) := relu(x₁) +
     relu(x₂) on the control box [−1, 1]² (registered control
     domain). Since c = u + v with u = relu(x₁), v = relu(x₂), the
     moments factor exactly:
     **M_c(a,b) = I_a J_b + J_a I_b, I_k := ∫_{−1}^1 t^k relu(t) dt
     = 1/(k+2), J_k := ∫_{−1}^1 t^k dt = 0 (k odd), 2/(k+1)
     (k even).** Expected values, all 15 bidegree-≤4 moments (the
     executor checks these AND the remaining 30 α's via the closed
     form):

     | α | M_c(α) | α | M_c(α) |
     |---|--------|---|--------|
     | (0,0) | 2 | (3,0) | 2/5 |
     | (1,0) | 2/3 | (2,1) | 2/9 |
     | (0,1) | 2/3 | (1,2) | 2/9 |
     | (2,0) | 5/6 | (0,3) | 2/5 |
     | (1,1) | 0 | (4,0) | 8/15 |
     | (0,2) | 5/6 | (3,1) | 0 |
     | (2,2) | 1/3 | (1,3) | 0 |
     | | | (0,4) | 8/15 |

     Derivation (two lines, in the draft so the second hand can
     attack it): ∫∫ x₁^a x₂^b (u+v) = (∫ x₁^a u)(∫ x₂^b dt) +
     (∫ x₁^a dt)(∫ x₂^b v) = I_a J_b + J_a I_b; I_k = ∫_0^1
     t^{k+1} dt = 1/(k+2). Spot checks: M_c(0,0) = (1/2)(2) +
     (2)(1/2) = 2; M_c(4,2) = (1/6)(2/3) + (2/5)(1/4) = 1/9 +
     1/10 = 19/90; M_c(4,4) = 2·(1/6)(2/5) = 2/15.
     The control net is constructed explicitly in the frozen
     architecture [2,2,2,1]: W1 = [[1,0],[0,1]], b1 = (0,0);
     W2 = [[1,0],[0,1]], b2 = (0,0); out-weights (1,1) — so f =
     relu(relu(x)₁) + relu(relu(x)₂) = relu(x₁)+relu(x₂) exactly
     (executor confirms by construction AND by exact spot
     evaluation). Structural known-answer included: on [−1,1]² the
     engine must produce exactly 4 cells and exactly 2 walls
     (x₁ = 0, x₂ = 0). General-box closed form registered for the
     second hand: on [−M, M]², I_k(M) = M^{k+2}/(k+2), J_k(M) = 0
     (odd), 2M^{k+1}/(k+1) (even).
4. **Cost gate:** any single net whose full §2+§4 computation exceeds
   **60 s** (single CPU, nice 20) is recorded INFEASIBLE with the
   stage reached; ≥ 1 such net FORCES the MIXED branch.
5. **Void rule:** any assert-class divergence from the frozen
   conventions, or any gate 1–4 breach, voids the affected output;
   re-registration, never silent patching.

## §8 Cost honesty (registered; first-hand sizing where stated)

- Smoke subsample (provenance, scratch engine, bidegree 4): 0.02–0.03
  s/net including the area cross-check (report §3 of the smoke).
- Scaling to the registered design: 45 moments vs 15 (3×), plus the
  W-clipping pass and the 276-pair scans (trivial; exact Fraction
  comparisons). Projected ≤ ~0.5–2 s/net first-hand-equivalent, i.e.
  the 28-net census ≈ well under 2 minutes single-CPU serial at nice
  20 — LIGHT compute under the CPU policy's seconds-to-minutes
  clause. The 60 s/net cap leaves two orders of margin. The executor
  reports per-net and per-stage actuals; any net within 2× of the cap
  is flagged regardless of the gate outcome.
- Byte accounting is string-length arithmetic; no cost concern.

## §9 Scope and novelty boundary (from the H014 record's verified
## anchors — binding on any claim layer)

- **Occupied territory (cited as such, never claimed):** the
  exact-moments-of-PL-nets GENRE — **Network Moments (Alfadly, Bibi,
  Botero, Al-Subaihi, Ghanem, arXiv:2006.11776)**: exact closed-form
  first/second moments of small PL nets, verified first-hand from
  the abstract by the orchestrator (SCAN-AMEND, folded in the
  record). Their object is the OUTPUT distribution's moments under
  Gaussian INPUT NOISE (E[f(X)], Var[f(X)]) for attack construction
  — NOT the deterministic box-integral sequence as a canonical
  function fingerprint. Also occupied: moment matching for training
  (Li, Swersky & Zemel, arXiv:1502.02761 — approximate, loss-side);
  moment varieties of measures on polytopes (arXiv:1807.10258);
  moment ambiguity in robust optimization (arXiv:2609.31090); the
  continuation line arXiv:2601.22307 and the ReLU-net identity
  neighbor arXiv:2602.00266 (stood on at claim time, per the record).
- **The delta (all novelty is scoped to this):** the deterministic
  box-integral moment SEQUENCE ∫_B x^α f dx as a per-net canonical,
  parameterization-free fingerprint; the minimal-separating-order
  question (M\*, per-pair α_p); the byte accounting vs the frozen
  representation columns; the census itself.
- **Classical-math status (stated, both directions):** polynomials
  are dense and f is continuous ⇒ the FULL infinite sequence
  determines f on B (the Hausdorff moment problem's function-side
  analogue). FINITE M_cap licenses NONE of that: at any finite
  order the fingerprint is a ONE-SIDED filter — a differing moment
  certifies functional difference; EQUAL moments up to M_cap
  certify nothing (infinitely many functions share them). No
  results layer may state or imply otherwise.

## §10 Second hand

A NEW λ-number (assigned at launch from the free sequence — NOT any
staged designation; rule 13). Mandated adversarial items:

1. **The moment arithmetic:** independently re-derive the Green
   polygon-monomial integral (orientation/sign convention included —
   the recorded smoke slip is exactly here), the binomial edge
   expansion, and the affine-term reduction; attempt a counterexample
   polygon where the naive orientation convention fails.
2. **Search determinism:** verify the canonical order is total and
   that M\*, α_p, and S_f are order-independent-in-content (S_f
   minimal for the registered order; attempt to exhibit an
   order-sensitivity or a tie the order does not break).
3. **The byte normalization choice:** attack the W-primary decision
   (D2) — recompute the raw accounting and check whether the branch
   adjudication would FLIP under raw bytes; scrutinize the encoding
   definition for hidden slack (e.g. netid length, delimiter choice
   — must be identical across nets, which the registered fixed
   format guarantees).
4. **Hand-recomputation of the control moments:** recompute the §7.3
   table BY HAND from the closed form, independently of this draft's
   arithmetic; any disagreement is a drafting bug to be corrected
   BEFORE freezing.
5. Re-run ≥ 3 cohort nets end-to-end; confirm the 45-moment vectors,
   α_p, m_p, and both byte accountings to the exact rational; confirm
   the gates fire as registered.
6. Adjudicate the branch outcome against the §5 bars as frozen (no
   post-hoc refinement; a MIXED stays MIXED).

## §11 Design decisions flagged for orchestrator review (the exp-049
## D-pattern; every call the drafting lane made on the orchestrator's
## mandates)

- **D1 — M_cap = 8.** The H014 record's own probe spec ("bidegree
  M=8"); 45 moments/net ((8+1)(8+2)/2); the smoke's 4 was the brief's
  light version only. Headroom to 8 lets the LATE branch fire
  meaningfully; cost stays trivial (§8).
- **D2 — the normalization split, W-primary.** Separation questions
  (M\*, α_p, S_f) live on the certified box B (the record's literal
  identity domain); byte bars read the W = [−4,4]² accounting (the
  programme's frozen comparability box; exp-038/exp-049 precedent);
  raw B-bytes reported as secondary with the box-domination caveat.
  The registered caveat: W-values may coincide for B-separated
  pairs (the W accounting is a comparability device, not a
  certificate).
- **D3 — canonical α order:** graded by |α|, then α₁ descending.
  Fixes every "first"/"minimal" deterministically.
- **D4 — M\* defined as the MAX over per-pair minimal bidegrees**
  (cohort-wide separation level); UNSEPARATED → M\* = ∞ → dead
  branch.
- **D5 — byte encoding:** `FING:<netid>|<α-list>|<Fraction-list>`
  UTF-8; S_f greedy-distinguishing set (canonical-minimal);
  bytes_region reproduced verbatim from the frozen column, never
  recomputed.
- **D6 — bar numbers:** b ≥ 19/28 (the exp-048 house threshold) for
  the byte leg; M\* ≤ 1 early / ≥ 4 late / 2–3 mid; byte-kill at
  b ≤ 9/28; kink-escape count ≥ 5 forces MIXED.
- **D7 — control net domain [−1,1]² with the closed form +
  full bidegree-4 hand table in §7.3**, control constructed
  explicitly in the frozen [2,2,2,1] architecture (4 cells / 2 walls
  structural known-answer included).
- **D8 — frozen machinery verbatim for cells/walls** (no replication
  of `reps.build`'s loops; the smoke's light-weight extraction is NOT
  carried over); only the integrator + W-clipping are new code,
  under the §2.5 re-derivation mandate.

## §12 Draft status

This file is a DRAFT for orchestrator review. Nothing is frozen; the
bars and numbers above are DRAFT pre-commitments; freezing (with any
orchestrator edits folded as the frozen text) is an orchestrator act.
Exploratory observations cited (the smoke's order-0 separation on 3
nets; box-dominated raw bytes) carry NO claim status (GOAL.md §18)
and inform expectation only — the census decides. No STATE.md,
hypothesis file, or other knowledge file was touched by this
drafting lane.

## §13 FREEZE LAYER (orchestrator, 2026-11-21 — supersedes the §12
## draft status)

**FROZEN.** Orchestrator review complete, first-hand:

1. **The §7.3(ii) control table: ONE arithmetic error corrected
   pre-freeze.** M_c(0,0) = I_0 J_0 + J_0 I_0 = (1/2)(2) + (2)(1/2)
   = 1 + 1 = **2**, not the drafted 3/2 (the summands were right;
   the sum was miswritten — caught by the orchestrator's hand
   re-derivation, the exact check the drafter's own §10.4 mandates).
   The other 14 bidegree-≤4 entries were ALL independently
   re-derived by the orchestrator by hand from the closed form and
   verified exactly: (1,0) = (0,1) = 2/3, (2,0) = (0,2) = 5/6,
   (1,1) = 0, (2,2) = 1/3, (3,0) = (0,3) = 2/5, (2,1) = (1,2) =
   2/9, (4,0) = (0,4) = 8/15, (3,1) = (1,3) = 0, (4,2) = 19/90,
   (4,4) = 2/15. The CORRECTED table is the registered expected
   value set; the second hand's §10.4 recomputation runs against it.
2. **D1–D8 ALL APPROVED as drafted**: M_cap = 8; the W-primary
   normalization with the in-text caveat (the W accounting is a
   comparability device, not a certificate — and whether the
   W-fingerprints alone separate the cohort is itself a reported
   output); the canonical α order; M\* as the max over per-pair
   minimal bidegrees; the pinned encoding + verbatim bytes_region;
   the control design; frozen machinery verbatim.
3. **Bars CONFIRMED at the drafted numbers** (no changes at
   freeze): E = M\* ≤ 1 ∧ b ≥ 19/28; L = M\* ≥ 4 (∞ = the hard
   kill); M = 2–3 or (M\* ≤ 1 with b < 19/28); STORAGE-KILL at
   b ≤ 9/28; MIXED at 9/28 < b < 19/28 within M; forced MIXED on
   any gate breach / kink-escape count ≥ 5 / cost-cap breach. No
   post-hoc refinement without a fresh-cohort prereg (§27 rule 8);
   MIXED stays MIXED.
4. **Executor-writer clarification (binding):** the §7.3(ii) control
   runs the INTEGRATOR on the fixed registered control domain
   [−1, 1]² — via the same exact clipping path as the §4.2
   W-clipping, applied to the control net's arrangement cells —
   independent of the control net's own certified box. The control
   net is constructed IN-FORMAT (the frozen loader's net data
   structure) with the §7.3(ii) parameters (W1 = I, b1 = 0,
   W2 = I, b2 = 0, out-weights (1,1)), confirmed by construction AND
   by exact spot evaluation, with the structural 4-cells/2-walls
   known-answer on the control domain.
5. **Second hand**: NEW λ-number assigned at launch; the §10 items
   stand unchanged.

Executor: to be written per the house pattern — registered
LAUNCHED = False, --selftest battery first, the launch a separate
orchestrator act after writer review (the exp-049 pattern, crash
lessons included).

## §14 ERRATUM LAYER (orchestrator, 2026-11-21 — dated layer; NO
## retro-edit; supersedes nothing else)

**The pair count is 378, not 276.** C(28,2) = 28·27/2 = 378;
276 = C(24,2). The error entered this prereg's prose at §1, §2.4,
§3 item 5 and §8, propagated from the H014 record's probe spec
(dated erratum appended there too), and survived the orchestrator's
freeze review — which hand-verified the control-table arithmetic but
never checked the pair count. Caught downstream by the H015
prereg-drafter lane (its D10; caught AGAINST its own brief, which
also said 276).

**No registered outcome is affected:** the executor enumerated pairs
via itertools.combinations over the full 28-net cohort — all 378
pairs were scanned. Verified first-hand at landing: 378 pair rows,
all 28 nets covered (results-e050.json). The "276" strings inside
the executor (the log label, the JSON keys
pair_scan_276_B_PRIMARY / pair_scan_276x2) are cosmetic misnomers
for the 378-row scan; the artifacts are NOT retro-edited — this
layer is their pinned interpretation. Every bar quantity is
pair-count-independent: M* is a max over the (correct) pair set and
b is per-net.
