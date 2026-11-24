# M005 Claim-A v3 — working note (the design-draft seed)

Status: ACTIVE WORKING DOCUMENT (companion to
M005-claimA-v3-scoping.md, the unit's scoping note). Everything here
is either (i) machine-verified (probe-level, exact Fractions, this
window), (ii) hand-proved with the proof written here, or (iii)
explicitly flagged conjecture/untested. Dated: 2026-11-19.
Verification state: the E-4 erratum is ADJUDICATED (λ58, unit 79);
the CC-X cross-cutter is PROVISIONAL pending the (λ59) second hand
(unit 80). Probes ran in temp scratch; the machine numbers below are
the record of those runs (to be frozen with the unit's registration).

## 1. The pinned convention table (load-bearing; I tripped on it)

For a [2,2,2,1] net with W1 = I, level-1 biases b1 = (β₁, β₂), box
[−2,2]², level-2 rows (w_j, c_j) and output (v, 0):

- Parent region R_s (s ∈ {0,1}², CLOSED): coordinate k ranges over
  [−β_k, 2] if s_k = 1, [−2, −β_k] if s_k = 0. Fully-cutting class
  ⟺ every R_s full-dim ⟺ dims1 ≡ 2.
- masked_form(net, j, s) = (cs, c_abs): the row's value on R_s is
  cs·x + c_abs in ABSOLUTE coordinates. Inactive coordinates:
  coefficient 0 AND no constant contribution. Relation to the
  shifted form: value = Σ_{k active} w_{jk}(x_k + β_k) + c_j, so
  c_abs = c_j + Σ_{k active} w_{jk}β_k (c_j = the raw bias b2[j]).
- Near endpoint of the active interval (x_k = −β_k): value = c_j
  (the RAW bias — NOT c_abs). Far endpoint (x_k = 2): value
  F = c_abs + cs_k·2 = w_{jk}(2 + β_k) + c_j.
- Root of the masked affine function in the active coordinate:
  r = −c_abs/cs_k  (absolute)  =  −β_k − c_j/w_{jk}  (shifted).
  [THE WRONG FORMULA, used by two of my probe scripts (both censuses
  invalid, see §3): r = −β_k − c_abs/w — it mixes the absolute-form
  constant into the shifted-form formula.]
- Joint (s,t): bit t_k = 1 ⟺ {m_k ≥ 0}, t_k = 0 ⟺ {m_k ≤ 0},
  CLOSED. dims ∈ {0,1,2,None}; the paths table records exactly the
  feasible joints; fd = the (s,t) with dims1[s] = paths[(s,t)] = 2.
- Terminal key: state_key of the OUTPUT's masked affine form
  (matrix + bias) at the joint. transports() SEMANTICS (pinned
  from the exp-015 source this window, line 123): level "full" =
  T1 on all parents + T2 on the FULL paths table (all joints,
  including dim-0/dim-1 entries) + T3 on FD TERMS ONLY; level
  "fd" = T1/T2 as image-set equalities on the FD parents/joints +
  the SAME FD-terms T3. T3 never sees dim-1 joints; the level
  split lives entirely in T1/T2. [My T-probe hand model got this
  wrong twice before reading the source — see §9.]
- Permutation tuples for n = 2: (0,1) = id, (1,0) = swap. The flip
  tuple format: (ε₁, ε₂, π₁, π₂) with σ(s) = π₁(ε₁⊕s),
  τ(t) = π₂(ε₂⊕t). [RECURRING SLIP: swap∘translation-(1,1) is NOT
  the identity — for n=2 it fixes the MIXED points and swaps
  (0,0)↔(1,1); the identity-realization with π₁=swap is
  (ε₁,π₁)=((1,1),swap) ONLY as maps on... in fact NO: swap(s⊕(1,1))
  = s fails already at s=(0,0). σ = id ⟺ (ε₁,π₁) ∈ {((0,0),id)};
  the pure swap ((0,0),swap) fixes (0,0),(1,1) and exchanges the
  mixed parents.]

## 2. Lemma A (corner point; hand-proof)

For every parent s and row j: let x* have x_k = −β_k for k active
(s_k = 1) and x_k = any point of the k-th interval for k inactive.
Then x* ∈ R_s (closed convention load-bearing) and the row's value
at x* is c_j (both shifted terms vanish). ∎

Corollary (sign inheritance): if row j is strictly one-signed on
R_s then its sign is the sign of its value at x* — for mixed s that
is the raw bias c_j; for s = (1,1) also c_j; for s = (0,0) the row
is the constant c_j.

## 3. Lemma E (mixed-cut / (1,1)-forced exclusion; TRUE, and the saga)

Statement: if row j strictly cuts a mixed parent s (zero root
strictly interior in the active interval; equivalently near value
c_j and far value F strictly opposite-signed, both nonzero), then
row j is NOT strictly one-signed on R₁₁.

Proof: the R₁₁ corners (−β_other, −β_k) carry the value c_j and
(−β₁, b) / (−β_other, b_k) carries F (the x_other-active term
vanishes at x_other = −β_other; the active term is the mixed
parent's). Strictly one-signed on R₁₁ would force sign(c_j) =
sign(F), contradicting the cut. ∎

Machine corroboration (corrected census, 400 seeded nets): 286
in-class, 334 true mixed-cut events, 0 violations; root-formula
sanity cross-check (absolute vs shifted): 0 mismatches.

THE SAGA (honest process record, unit 80): my first census used
the wrong root formula (§1) and "refuted" the true lemma with 44
apparent violations; my "corrected" Lemma E′ (masked/global
sign-disagreement diagnosis) was ALSO wrong (3 more apparent
violations) — the diagnosis conflated c_abs with the anchoring
value (the anchor is c_j at the near endpoint, not c_abs at x=0).
The clean re-derivation restored the ORIGINAL lemma. Two failed
probes of a TRUE hand lemma — the recurring class: pin the
coordinate convention of every derived formula against the
machinery's return semantics BEFORE running.

## 4. Lemma D (the (0,0)-block; hand-proof)

B₀₀(t) = 2 iff t ∈ T₀ = {t : t_k = 1 ⟹ c_k ≥ 0; t_k = 0 ⟹
c_k ≤ 0}; else None (empty region). T₀ = t₀ ⊕ V with
t₀,k = [c_k > 0] and V = span{e_k : c_k = 0}. Both c ≠ 0 ⟹ T₀ =
{t₀} (point); exactly one c_k = 0 ⟹ an edge; both c = 0 ⟹ all-4.
Proof: the constraints at (0,0) are the constant-sign constraints
on the c_k; the region is R₀₀ (full-dim) or ∅ per slot. ∎

## 5. The τ-stabilizer facts (hand; small but load-bearing)

Affine bit-maps τ(t) = π₂(ε₂ ⊕ t), π₂ ∈ {id, swap}:
- Translations (π₂ = id) fix NO point: a point-valued 2-set
  {t₀} forces ε₂ = 0.
- τ = swap∘(1,1) is the involution fixing both mixed points (0,1),
  (1,0) and swapping (0,0) ↔ (1,1).
- A mixed-t₀ point-match with ε₂ ≠ 0 forces π₂ = swap and ε₂ =
  (1,1) (τ(t₀) = t₀ with t₀ mixed has the unique nonzero solution).
- Edge-shaped 2-sets are never τ-invariant for τ = swap∘(1,1)
  (edges map to perpendicular edges).
- 3-point 2-sets are τ-invariant exactly when the missing slot is
  mixed ((0,1) or (1,0)).
- Same-signed t₀ (c₁c₂ > 0): the T₀ point-match forces τ to fix a
  non-mixed point ⟹ ε₂ = 0 (the same-sign control's mechanism).

## 6. The anti-signed genus (the escape families; c₁c₂ < 0)

Genus: anti-signed constants + every block τ-invariant for
τ = swap∘(1,1) (the unique ε₂ ≠ 0 τ, §5). Per-block menus:

- B₀₀: point at t₀ (mixed; τ-fixed) — automatic.
- Mixed blocks: POINT (both rows strictly forced there; sign(c_j)
  per Lemma A) or DIAGONAL ({(0,1),(1,0)} 2-set with dim-1 slots at
  (0,0),(1,1): both rows cutting at the SAME interior root). The
  diagonal item is KILLED at (1,1) by the WEDGE argument: same-root
  mixed cutters force both (1,1)-zero-lines through the shared
  near-edge point (−β₁, r) (identity: m_{j,(1,1)}(−β₁, x₂) =
  m_{j,(0,1)}(x₂)); two transversal lines through a boundary point
  give a full-dim wedge + a point-sized anti-wedge at ANTI-DIAGONAL
  slots ⟹ B₁₁(0,0) ≠ B₁₁(1,1). Coincident lines ⟹ the rows are
  proportional (λ = −1: duplicates, B16-exempt). [Wedge argument:
  hand, written here; flagged for (λ59) machine corroboration.]
  [CORRECTED 2026-11-19 per (λ60): "λ = −1" is too narrow — ANY
  λ<0 gives proportional rows = duplicates (machine case λ=−2:
  duplicate_group=True). See §11.]
  3-point mixed blocks (both rows cutting at DIFFERENT roots) are
  never τ-invariant (the 2-set contains both mixed points + one
  anti-diagonal; τ moves the anti-diagonal).
- B₁₁: both rows forced (point at t₀: the E-4 species) or both
  cutting with B₁₁(0,0) = B₁₁(1,1): crossing inside ⟹ all-2 (the
  CC-X species); crossing outside ⟹ 3-point with mixed missing
  slot τ-invariant — UNTESTED (flagged); missing slot
  anti-diagonal ⟹ dead. One-cut-one-forced dies on edge-vs-point
  2-set cardinality. [CORRECTED 2026-11-19 per (λ60): the
  one-cut/one-forced kill is valid ONLY under the genus-pinned
  τ = swap∘(1,1) — the edge supports {(1,0),(1,1)} and {(0,0),(0,1)}
  ARE invariant under the translation bit-maps (machine-enumerated);
  the anti-signed B₀₀ point-slot pins τ uniquely. Stated with the
  premise from now on. See §11.]

Species so far: (S1) the strictly-forced pair (E-4/finding 107,
ADJUDICATED): both rows strictly forced at ALL four parents;
transports generically with NON-CONSTANT terminal (Variant A/B; the
integer witness b1=(0,0), rows ((1,0);−3),((0,1);3), outw=(0,1):
full=fd=4 incl. the flip, f ∈ [3,5]; also with both rows live,
outw=(1,1); strictness load-bearing — touching pairs escape only
partially at the FD level).
(S2) the cross-cutter (CC-X, finding 108, second-hand-accepted):
  both rows strictly forced at (0,0),(1,0),(0,1), BOTH cutting at
  (1,1) with the lines crossing inside R₁₁; T2-escape only — ε₂ ≠ 0
  transports ONLY at terminal-constancy (all four outw variants
  machine-checked).
(S3) the far-edge-toucher (the T species, finding 109 candidate,
  PROVISIONAL pending the (λ60) second hand): both rows
  far-edge-TOUCHING at opposite mixed parents (forced-with-segment
  profiles), anti-signed; T2-escape only, transports only at
  terminal-constancy — see §7.5.

DATED CORRECTION (2026-11-19, post-(λ59) + the configT probes):
the mixed-block DICHOTOMY above ("POINT ... or DIAGONAL") is
REFUTED as stated. The (λ59) second hand flagged exactly this gap
("configuration T" — far-edge-touching mixed blocks, τ-conjugate
under p1 = swap); the first-hand machine probe then CONFIRMED the
third species with the second hand's own parameterization
(claimA_configT.py / claimA_configT2.py, this window). The
CORRECTED mixed-block menu: point / diagonal (wedge-killed at
(1,1)) / FAR-EDGE-TOUCHING PAIR (τ-conjugate under σ = pure swap;
both rows' (1,1)-zero sets sit on R₁₁ corners or cut as
crossing chords — Lemma-E-flavored corner facts do NOT kill the
τ-conjugacy because σ FIXES (0,0),(1,1)). The wedge kill and the
one-cut/one-forced kill STAND (both hand-confirmed by the second
hand; untouched by S3). Menu completeness remains
CONJECTURE-GRADE with three known species.

D1/D2 sub-case map (σ(00) = 00 vs not):
- D2 (σ(00) ≠ 00): the point-match B_{σ(00)} = B₀₀∘τ forces the
  target block point-valued with 2-set {t₀} (mixed) — via §5 and
  Lemma E (a mixed-cutter is never (1,1)-forced), the analysis
  closes every profile into the all-forced family (S1). Hand
  argument; to be re-derived carefully in the design draft.
- D1 (σ(00) = 00): the bloom/duplicate factories (ε₂ ∈ V:
  E-i/E-iii) and the anti-signed genus (ε₂ = (1,1)⊕V). The CC-X
  instance is D1 with σ ∈ {id, pure-swap} (both fix (00)).

## 7. CC-X — the instance and machine results (PROVISIONAL, (λ59))

Instance: b1 = (1,1); row 1: w = (3/10, 1/5), c = −1; row 2:
w = (−1/5, −3/10), c = +1. Zero lines at (1,1): 3x₁+2x₂ = 5 and
2x₁+3x₂ = 5, crossing at (1,1) ∈ int R₁₁ = [−1,2]². Non-proportional
— machine-checked ratios row2/row1 = (−2/3, −3/2, −1), three
distinct [CORRECTED 2026-11-19 per (λ59): the original text here
said "λ = −1 fits w, not c" — FALSE; λ = −1 fits NO w component
(−w₁ = (−3/10,−1/5) ≠ w₂); the true relation is w₂ = −swap(w₁),
c₂ = −c₁, and the non-duplicate verdict rests on the inconsistent
ratios, not on any single-λ failure]. f = outw-weighted; outw
varied.

Machine (structure()/transports() verbatim; E-4 Variant A control
reproduced its frozen 8 hits exactly):
- dims1 ≡ 2 (in-class).
- Blocks: B₀₀, B₁₀, B₀₁ = single dim-2 slot at t = (0,1); B₁₁ =
  all four slots dim 2; no dim-1/dim-0 slots (strict margins at the
  forced parents: row 1 max 3w-sums −1/10, −2/5 < 0; row 2 mins
  +2/5, +1/10 > 0; cuts at (1,1): corner values −1 and +1/2 resp.
  +1 and −1/2).
- ε₂ ≠ 0 T1+T2 hits: exactly 2 — ((0,0),(1,1),id,swap) and
  ((0,0),(1,1),swap,swap) [my pre-registered P4 membership was
  WRONG: I claimed ((1,1),(1,1),swap,swap) as the second σ=id
  realization — that map sends (00)↦(11) and fails; the machine
  caught it; the pure parent-swap fixes (00),(11) and matches the
  three point-blocks].
- Exemptions (B16 functions verbatim): both rows form-vanishing =
  False, duplicate = False, strictly-forced-everywhere = False.
  Per the B16 REFUTATION criterion: REFUTES the T2-level list.
- f non-constant for outw=(1,0) (33×33 exact grid).
- transports: outw=(0,0): 4 at both levels incl. both flip tuples
  (terminal-constant); outw=(1,0): 2 (the ε₂=0 tuples) at both
  levels — the flip dies at T3 via the (11,(0,0))↔(11,(1,1))
  joint pair (zero form vs m₁ on a full-dim region);
  outw=(0,1): identity only; outw=(1,1): identity only.
  ⟹ CC-X's ε₂ ≠ 0 escapes are TRANSPORT-LEVEL-ONLY-THROUGH-
  TERMINAL-CONSTANCY (the compound's clause is not touched).

Also this window (machine): the COLLAPSED cross-cutter — my first
paper construction (b1=(1,1), rows ((−1,1);−1), ((−3/10,−3/10);+1))
— dies: B₁₁ = all-4 (row 1 cuts at (1,1): m₁ = x₂−x₁−1, value +2 at
the corner (−1,2); my original "forced−" check evaluated the WRONG
corner (2,2)) vs B₀₁ edge ⟹ 0 ε₂ ≠ 0 hits (dies at T2, confirmed).

## 7.5 S3 — the far-edge-toucher (T species; finding 109 candidate)

DISCOVERY CREDIT: flagged as the open "configuration T" risk by
the (λ59) second hand (hand analysis, its own parameterization);
machine-CONFIRMED first-hand this window. Instances (both b1=(1,1),
outw varied; exact Fractions):

- T-CROSS: rows ((1/3, 1/6); −1), ((−1/6, −1/3); +1). Row 1
  ≥-touches at parent (1,0) (root x₁=2, the far edge); row 2
  ≤-touches at (0,1); both (1,1)-lines CUT (2x₁+x₂=3, x₁+2x₂=3
  crossing at (1,1) interior — the "opposite-corner chords always
  cross inside" sub-case).
- T-CORNER: rows ((1/3, −1/6); −1), ((1/6, −1/3); +1). Same touch
  profile; the (1,1)-lines pass only through the corners (2,−1)
  resp. (−1,2) — B₁₁ carries dim-0 slots at the DIAGONAL positions
  (0,0) and (1,1), τ-conjugate to each other.

Machine results (claimA_configT.py + claimA_configT2.py, both
pre-registered; the E-4/CC-X controls reproduced exactly):
- Both instances: dims1 ≡ 2 (in-class); exactly ONE ε₂≠0 T1+T2
  hit at BOTH certificate levels: ((0,0),(1,1),swap,swap) —
  σ = PURE parent swap (fixes (0,0),(1,1); exchanges the mixed
  parents), τ = swap∘(1,1). The mixed blocks are the
  forced-with-segment tables B₁₀ = {(0,1):2,(1,1):1} and
  B₀₁ = {(0,1):2,(0,0):1} — τ-conjugate under σ; B₀₀/B₁₁ are
  σ-fixed and τ-invariant (T-CORNER's dim-0 diagonal slots
  exchange under τ — the recorded dim-0 semantics does NOT kill
  the conjugacy). [CORRECTED 2026-11-19 per (λ60), first-hand
  re-verified: "exactly one at both levels" is TRUE at the FULL
  level and in the both-levels-intersection sense, but the FD
  level admits 2 (T-CROSS: σ=id and σ=swap) resp. 8 (T-CORNER:
  parent map free) ε₂≠0 hits — both instances have
  parent-degenerate / parent-independent FD tables. See §11.]
- Both rows non-exempt per B16's own functions (not fv, not
  duplicate — T-CROSS ratios (−1/2, −2, −1) three distinct; not
  strict-forced: each row touches at a mixed parent and carries a
  zero at an R₁₁ corner — the corner lemma: a far-edge touch at
  (1,0) forces value exactly 0 at the R₁₁ corner (2,−β₂)).
- TRANSPORTS (all four outw, both levels, machine): the flip
  transports ONLY at terminal-constancy — T-CROSS: only outw=(0,0)
  (f≡0); T-CORNER: only (0,0) and the output-dead (1,0) (f≡0,
  since z₁ ≤ 0 on the whole box). For every live outw the flip
  dies at T3 via the FD pairs (e.g. T-CROSS outw=(1,0): FD joints
  (11,(0,0)) ↦ (11,(1,1)), zero form vs z₁'s masked form). f
  NON-constant for T-CROSS at every live outw (grid {0, 1/6, 1/3,
  1/2} at outw=(1,0)). [CORRECTED 2026-11-19 per (λ60), first-hand
  re-verified: "ONLY at terminal-constancy" is TRUE for the
  σ=swap flip, but at the FD level T-CORNER ALSO transports the
  σ=id tuple ((0,0),(1,1),id,swap) at the LIVE outw=(0,1),(1,1)
  with f NON-CONSTANT (73 distinct grid values, max 3/2) — the
  fd-level T3 is trivial because the FD table is parent-independent
  (single slot (0,1) at every parent: every FD joint maps to
  itself under σ=id). Already visible in configT2's own output
  (|fd|=2 at outw=(0,1)); unrecorded because the first hand's
  check only tested the σ=swap tuple. T-CROSS is clean at live
  outw. See §11.]
- Same-sign control (c₂ = −1): ZERO ε₂≠0 hits — the escape is
  exactly the anti-signed configuration, as for S1/S2.

FAMILY CONJECTURE (sharpened, conjecture-grade): within the
anti-signed genus, ONLY the strictly-forced species (S1/E-4)
transports with NON-CONSTANT terminal; the cross-cutter (S2) and
the far-edge-toucher (S3) escape at the T2 level and reach
transport level ONLY through terminal-constancy.
[REFUTED 2026-11-19 per (λ60), first-hand re-verified — see §11:
FALSE in two independent ways: (1) the new species S4 (finding
110, the same-parent double-toucher) transports an ε₂≠0 flip with
NON-CONSTANT terminal at BOTH levels; (2) the T-CORNER S3 variant
itself transports the σ=id flip with non-constant f at the FD
level. The corrected statement: within the anti-signed genus the
transport-with-non-constant-terminal property is S1 AND S4 (both
levels), plus the corner-S3 fd-level σ=id exception; S2 and the
σ=swap S3 flips reach transport only through terminal-constancy.]

## 8. The E-5 layer and the adjudicated escape list

(λ58) ACCEPTED (units 78/79): E-4's escape-list incompleteness
REAL; the B16 search evidence invalid as recorded (t12
argument-order bug; corrected 630-grid: 568 no-flip / 68 exempt
(anti-parallel duplicates) / 47 refutations = 15 D1 + 24
anti-signed IN-GRID (candidate b1=(−3/2,1/2), rows ((1,−1);−1),
((1,1);1): flip transports at both levels, 4 distinct terminal
keys, non-constant f for outw=(0,1),(1,1)) + 8 C1-compound
(T3-killed for live outputs)). The adjudicated T2-level escape
list: census mechanisms (form-vanishing, duplicates) + D1-pattern
compound + the anti-signed GENUS (S1 established; S2 provisional;
completeness CONJECTURE-GRADE). The transport-level statement
("compound reaches transport only through terminal-constancy")
stands; S1 transports generically with non-constant terminal, S2
only through terminal-constancy.

## 9. Next (the formal unit's remaining artifacts)

1. ~~(λ59) adjudication~~ DONE 2026-11-19: ACCEPTED (see §10); the
   E-6 dated layer in exp-016 README recorded; finding 108
   second-hand-accepted; finding 109 (S3) registered PROVISIONAL,
   (λ60) second hand pending.
2. The design draft proper: Lemmas A–E full proofs + the D1/D2
   sub-case map + the CORRECTED genus menu (point / diagonal /
   far-edge-touching) as the classification theorem's skeleton;
   the crossing-outside 3-point (1,1)-case machine-tested.
3. The census plan: a genus-level search (anti-signed c's ×
   per-parent profiles) to enumerate species beyond S1/S2/S3.
4. The wedge argument written as a lemma with proof (§6) and
   machine-corroborated.

## 10. (λ59) adjudication + this window's process lessons

(λ59) VERDICT: ACCEPTED (X7, provisional hand grade) — X1–X6
hand-reproduced by the second hand (machine-verified first-hand
earlier the same window); exemption audit PASS; claim-text audit
CC-X NOT covered by the recorded list (T2-level completeness
refuted); Lemma E verified; scope PASS. Two required corrections
BOTH first-hand-verified and applied (§7 ratio text; §6 menu
dichotomy). The second hand's ONE OPEN RISK (configuration T)
RESOLVED AS REAL by the first-hand machine probes — the third
species S3/finding 109. The (λ59) session was itself interrupted
by transport timeouts (recovered via the file-dump short-reply
strategy on attempt 3; the report lives at
lambda59-report.md in the opencode temp dir, quoted in E-6).

PROCESS LESSONS (the machinery caught the first hand twice more):
- The PURE-SWAP-vs-(1,1)-TRANSLATION σ confusion RECURRED in my
  T-probe pre-registration: I "killed" configuration T by
  evaluating the block match under the translation σ(0,0)=(1,1)
  while the actual hit tuple carries pure swap (σ(0,0)=(0,0)). The
  n=2 trap from the ledger struck a THIRD time — always expand
  σ(s) = π₁(ε₁⊕s) on the tuple's OWN bits before any block-match
  hand analysis.
- The T3 hand model was wrong at the dim-1 joints (I predicted a
  full-level kill via ((1,0),(1,1))↦((0,1),(0,0)) terminal
  mismatch): the source pins T3 to FD TERMS at both levels; dim-1
  joints matter for T2-full only. Prediction F-fails recorded
  verbatim in the probe outputs.
- The dim-0 slots did NOT kill T2 (my branch (a)): both diagonal
  dim-0 entries are τ-conjugate — geometry beats local
  cardinality intuition; the branches were honestly
  pre-registered and the machinery adjudicated.

## 11. (λ60) adjudication — finding 109 ACCEPTED; S4/finding 110;
## the E-6 sharpening conjecture REFUTED

(λ60) VERDICT: finding 109 (S3, the far-edge-toucher) **ACCEPT-
WITH-CORRECTIONS.** The second hand (report: lambda60-report.md;
scratch l60/ with PREREGISTRATION.md written before any run)
independently reproduced claims (a)–(h) exactly (all substantive
data agree with the first-hand outputs; no data discrepancy
anywhere), PROVED the corner lemma (a (1,0)-far-edge-touching
row's (1,1)-masked form vanishes at the R₁₁ corner (2,−β₂), mirror
(−β₁,2) — an identity under the pinned masked-form semantics,
machine-corroborated 100 seeded + 4 exact by the second hand),
ran the pre-registered seeded counter-search (seed 20261119,
N=300: 121 S1, 5 T3-killed asymmetric cross-cutters, 0 random
S3/S4; targeted: F2b = a third independent S3 instance;
wedge-at-corner and duplicate kills machine-confirmed), verified
the standing kills (wedge kill + its CORNER extension;
one-cut/one-forced under the genus-pinned τ), and audited the
claim text. FIRST-HAND RE-VERIFICATION (lambda60-verify.py, this
window, pre-registered literals from the report): **45/45 PASS** —
fd-counts 2/8 (X2), the σ=id fd-level T3-triviality mechanism,
the T-CORNER σ=id transport at live outw=(0,1),(1,1) with the
exact grid statistics (73 distinct, max 3/2), the S4a and F1e
instances end-to-end (blocks, non-exemption, the σ=id full-level
hit, fd 8-set, transports at both levels at all four outw, f
non-constant max 2 / 49 distinct), the corner lemma (8 audited
rows + 40 seeded, 0 violations), and the fd-hit-count method
(at outw=(0,0) the zero output layer makes every FD terminal the
zero form ⟹ fd-T3 passes for all tuples ⟹ transports_fd = the
fd-level T1+T2 passers).

Corrections applied (this file, dated markers inline): §6 λ<0 for
proportional coincident rows; §6 one-cut kill genus-pinning
premise; §7.5 fd-counts; §7.5 σ=id fd transport; §7.5 family
conjecture REFUTED annotation.

**FINDING 110 (S4, the SAME-PARENT DOUBLE-TOUCHER) — second-hand
discovery, first-hand-verified at birth (the two-hands
requirement met).** Canonical instance S4a: b1=(1,1), rows
((1/3,−1/6);−1), ((−1/3,1/3);+1); second instance F1e: rows
((1/2,−1/3);−3/2), ((−1/2,2/3);3/2) (both machine-verified
45/45-window; the second hand verified five instances total).
Structure: both rows far-edge-touch at the SAME mixed parent
(1,0) and (corner lemma) both (1,1)-zero lines corner-touch R₁₁
at the SAME corner (2,−1) ⟹ B₁₁ = {(0,1):2,(0,0):0,(1,1):0,
(1,0):0} is τ-invariant under swap∘(1,1), and so is every other
block (B₁₀ = {(0,1):2,(0,0):1,(1,1):1,(1,0):1}; B₀₀ = B₀₁ =
{(0,1):2}) ⟹ σ = id passes FULL-level T1+T2. Exactly ONE ε₂≠0
full-level hit: ((0,0),(1,1),id,swap) — σ = id, NOT pure swap.
Non-exempt (ratios (−1,−2,−1) inconsistent; not fv; not
strict-forced — the touches). TRANSPORTS at BOTH levels at ALL
FOUR outw; f NON-CONSTANT at live (0,1),(1,1) (max 2); f ≡ 0 at
(0,0),(1,0) (output-dead flag applied per the scope check).
F1e transports at both levels at all four outw too. The
mixed-block menu is EXTENDED (fourth shape): point / diagonal
(wedge-killed) / far-edge-touching pair / SAME-PARENT
SAME-CORNER DOUBLE-TOUCHER.

The corrected transport statement (replacing the refuted
sharpening): within the anti-signed genus, transport-with-
non-constant-terminal holds for S1 (generically) and S4 (both
levels), plus the corner-S3 σ=id fd-level exception; the S2 and
σ=swap-S3 flips transport only through terminal-constancy.
Design-draft impact: any lemma claiming S1-exclusivity of
non-constant-terminal transport must be re-derived against the
four-species list; the D1/D2 sub-case map's "all-forced closure"
(D2) and the D1 menu both need the S4 shape added.

PROCESS LESSONS (λ60):
- The σ-encoding trap struck in the OPPOSITE direction: S4's hit
  carries σ = id (the mixed blocks are point-vs-4-slot asymmetric,
  so nothing swaps) — after three pure-swap strikes, the lesson
  generalizes: NEVER pre-pin σ by genus intuition; enumerate the
  (ε₁,π₁) freedom and let the block tables vote.
- The first hand's own recorded data already contained the σ=id
  fd transport (|fd|=2 at outw=(0,1)) — a check written too
  narrowly (testing only the predicted tuple) missed a live
  counterexample to its own sibling conjecture. Lesson: when a
  transports() set is computed, ALWAYS diff it against the FULL
  ε₂≠0 hit list, not just the predicted tuple.
- fd-level T3 can be TRIVIALLY satisfied by parent-independent
  FD tables (every FD joint fixed by σ=id) — the fd level is
  strictly weaker than full whenever the FD table collapses;
  per-level counts must be reported per level, never pooled.
- The fd-hit-count method (zero output layer ⟹ fd-T3 vacuous)
  is now a registered instrument trick: transports_fd at
  outw=(0,0) IS the fd-level T1+T2 pass set.

## 12. (λ61) adjudication — the exp-025 registration's R-1 all-ν
## text REFUTED (scoped); corrected law first-hand machine-verified

(λ61) landed (33rd λ-unit; CRITIC 83 closed ACCEPT-WITH-
CORRECTIONS; full record in exp-025 REGISTRATION.md ERRATUM
E-R1 + the README dated addendum + lambda61/ artifacts):

- R-1's "closed form for all ν" was hand-derived exercising only
  ν ≥ 1/2 on the 2ν−4 branch. On 0 < ν < 1/2 (never probed by
  the grid): the wall at δ₁ = 2ν−4 is REAL (t-pocket birth, W1;
  machine: ν ∈ {1/4, 1/3, 1/5}, both hands), the claimed 6ν wall
  is ABSENT (moving-vertex shadow m₁ = 2ν(δ₁−3) < 0), and the
  +3 mirror component lives on (0, 1/2]. CORRECTED LAW:
  WALLS(ν) = L1 ∪ {min(−3, 2ν−4) : ν>0} ∪ {max(3, 6ν) : ν>0}.
- First-hand verification 16/16 (lambda61-verify.py: 8 test ν
  incl. fresh discriminators ν = 2/3 — no wall at −8/3 — and
  7/12; the ν=1/5 step-1/2 miss = on-wall-key grid artifact,
  fine re-scan PASS). The second hand's own formula literal
  (max for the first term) was itself refuted at first hand —
  both directions of the protocol earned their keep.
- PROCESS LESSON (seventh recurring-error class): interval-blind
  case analyses — a law derived on a grid must have every
  continuous interval between and beyond grid points explicitly
  probed before any all-parameter claim. The out-of-grid remit
  was designed for exactly this failure and worked.
- Knock-on for the Claim-A unit: NONE (Claim A is boxed to its
  own registered instances; the exp-025 law correction does not
  touch the escape-census machinery). The scoping doc's Step-1
  corroboration claim is corrected via the E-R1 layer (the
  L1∪L2 law stands; only the ν-visibility detail changed).

## 13. S5 (finding 111 candidate) — the CONJUGATE-CUTTER: the
## flagged crossing-outside branch is REAL (first-hand,
## pre-registered 20/20; PROVISIONAL pending (λ62) AT BIRTH)

The §6 flagged branch ("crossing outside ⟹ 3-point with mixed
missing slot τ-invariant — UNTESTED") is REAL. Probe:
exp-016 claimA_X3P.py + output (frozen; CC-X calibration PASS).

- INSTANCE X3P: b1=(1,1), rows ((0, 2/3); −3/2), ((−1, 1); +1).
  Row 1: horizontal chord x₂ = 5/4 at R₁₁ (top cap); strictly
  cuts (0,1) (root 5/4), forced at (1,0). Row 2: chord x₂ = x₁−1
  from (0,−1) to (2,1) (bottom-right cap); strictly cuts (1,0)
  (root 0), forced at (0,1). Caps DISJOINT; boundary endpoints
  non-interleaved ⟹ chords do not cross inside R₁₁.
- BLOCKS (machine == hand): B₀₀ = {(0,1):2}; B₁₀ = {(0,1):2,
  (0,0):2}; B₀₁ = {(0,1):2,(1,1):2}; B₁₁ = {(0,1):2,(0,0):2,
  (1,1):2} — 3-point, missing the MIXED slot (1,0), τ-invariant
  under swap∘(1,1) (§5's exactly-when-mixed fact, live).
- EXACTLY ONE ε₂≠0 T1+T2 hit at BOTH levels: ((0,0),(1,1),
  swap,swap) — σ = PURE parent swap (fixes (0,0),(1,1);
  exchanges the mixed parents). The one-cut/one-forced kill
  binds only under σ = id: under σ = swap the mixed blocks are
  τ-CONJUGATES (B₁₀'s {(0,1),(0,0)} ↦ B₀₁'s {(0,1),(1,1)} ✓).
  D2 dead (no point-valued target block); the B₀₀ point-match
  pins τ = swap∘(1,1) uniquely.
- NON-EXEMPT per B16's own functions ⟹ the T2-level escape list
  is incomplete without S5 (same grade as the S2/S3/S4 misses).
- TRANSPORTS: flip only at terminal-constancy (outw=(0,0), f≡0;
  fd-level hit set confirmed via the fd-hit-count trick); at
  every live outw the flip dies at T3 (identity only). The
  transport class: S2/S3-σ=swap (terminal-constancy only).
- CONTROLS: same-sign (c₂=−1): ZERO hits (B₀₀ point at (0,0) —
  §5's same-sign mechanism). NESTED-CAPS (row 2 ((−1/2,−1/2);+1),
  cap₁ ⊂ cap₂): B₁₁ 3-point missing ANTI-DIAGONAL (1,1) —
  machine prints 2-set {(0,0),(0,1),(1,0)} — NOT τ-invariant,
  ZERO hits: the §6 dead branch machine-confirmed.
- HONEST DEFECT (first-hand, caught pre-launch): the docstring's
  row-1-at-(1,0) narrative ("values −3/2, −13/6") wrongly
  includes the INACTIVE coordinate's term — at a mixed parent
  only the s_k=1 coordinate contributes (the §1 convention);
  correct: m₁|₍₁,₀₎ ≡ −3/2 constant. Verdict + tables
  unaffected (20/20). (Convention-class error, the §1 table's
  own warning; recorded because the docstring is frozen.)
- GENUS MENU NOW (all PROVISIONAL-pending-(λ62) where marked):
  mixed blocks: point / diagonal (wedge-killed at (1,1)) /
  far-edge-touching / same-parent double-toucher / CROSS-
  CONJUGATE ONE-CUT-ONE-FORCED (S5, new). B₁₁: point (S1) /
  all-4 (S2) / corner-dim-0-diagonal (S3-corner) / 3-point-
  mixed-missing (S5, new). OPEN RISK handed to (λ62): BOTH rows
  cutting BOTH mixed parents (the next unexamined configuration
  under σ = swap — the configuration-T pattern that produced
  S3 and S4).
- RECORDS: exp-016 README §5 E-8 discovery layer; CRITIC unit 84
  opened ((λ62) = the 34th λ-unit, at birth). Design-draft
  impact: the D1 menu gains the S5 mixed-block shape and the
  3-point B₁₁; the classification case map must treat σ = swap
  as a FIRST-CLASS escape route for one-cut/one-forced and
  (pending (λ62)) both-cutting mixed blocks.
