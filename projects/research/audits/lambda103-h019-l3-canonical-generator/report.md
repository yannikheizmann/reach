# λ103 (unit 119) — H019's L3: the canonical flat-generator question — 2026-11-22 (worker lane; PROVISIONAL per §28 two-hands)

Worker prompt: audits/lambda103-h019-l3-canonical-generator-PROMPT.md
(fired by the orchestrator 2026-11-22 early hours). Object: the ONE
open mathematical item of the wave-3 repositioned candidate H019 —
L3, the canonical flat-generator choice. Read-only on the repo
except this directory. Results PROVISIONAL; the orchestrator
adjudicates on landing.

## Status: COMPLETE — verdict BAR-MIXED; 24/24 machine bars PASS; PROVISIONAL (§28; orchestrator adjudicates)

---

## The question, sharpened (from the prompt; answered in order)

**Q1 (the decisive anticipation check, FIRST):** does Kahlert–Chua's
own §4–5 construction ALREADY constitute a canonical flat-generator
basis — i.e., given the arrangement (concurrent lines' normalized
coefficients) and the function's jump data, are their
nested-absolute-value g_{j,k} terms a FIXED, canonically-indexed basis
with UNIQUELY determined coefficients (Theorem 1's
no-redundant-parameters + §4 unique-solvability)? To be read at full
depth from the primary PDF (ERL M89/32), checking Eqs. (21)–(29) and
Def. 8's index map CAREFULLY for choice points:
  - their c vs c′ sign conventions;
  - the two g-branches;
  - the (a_{j1}, a_{j2}) basis choice at each node.
If YES with no residual choice → L3-in-the-nested-abs-parametrization
is ANTICIPATED (record locators); the honest residue is at most the
max-family parametrization (Q2). If a residual choice exists →
characterize exactly: what data must be fixed, by what criterion, to
make the basis unique.

**Q2 (the max-family version — the actual L3):** H019's census object
uses MAX-family flat generators (φ = max of k affine forms, or
differences of such). Given the classical nested-abs basis (Q1),
derive — or prove impossible — a CANONICAL choice within the max
family for a k-fold concurrence in the 2D box setting:
  (a) EXISTENCE: for every k-line concurrence in the box and every
      continuous PWL f in the arrangement's spline space, a
      max-family representation with coefficients uniquely
      determined by f's in-box jump data;
  (b) CANONICITY: the construction is equivariant under the
      arrangement's symmetries and independent of arbitrary choices
      (ordering of the k lines; which two are the "base pair"; sign
      conventions);
  (c) the declared-convention data point: witness #2's
      φ = max(0, x₁, x₁+2x₂) for the l₃ = l₁ + 2l₂ flat — does a
      general canonical rule reproduce it, or was it one of many
      equally valid choices (genuinely conventional)?
Anchors to position against: Ovchinnikov [C-22] (max-min
representations NON-canonical in general); Fu arXiv:2509.05894 §7
(non-canonical, "after choosing a complementary subspace"; worked
example = the same concurrent triple with a max-difference
generator); Kahlert–Chua's nested-abs parametrization as the
classical alternative that may already be canonical.

**Q3 (machine verification, exact arithmetic):** whatever is derived,
verify on the small cases exactly (Fractions, never floats — int
line coefficients divided in Python produce silent floats; coerce at
load):
  - the concurrent triple {x = 0, y = 0, x + y = 0} with seed witness
    g = max(0, x, −y);
  - witness #2's arrangement (l₃ = l₁ + 2l₂, φ = max(0, x₁, x₁+2x₂));
  - at least one k = 4 concurrence ({x = 0, y = 0, x+y = 0, x−y = 0}
    — the 4-line pencil) and one PARTIAL-extent concurrence (a flat
    where some lines cross outside the box);
  - checks: uniqueness (two independent applications of the rule give
    the same generator), spanning (the generator's span equals the
    classical δ = k−2 increment on the case), non-canonicity
    reproduction (show explicitly WHERE Ovchinnikov/Fu-type
    non-canonicity would enter if the rule failed).
Scripts seconds-scale, under this directory, provenance notes; never
import probe_l92.py; copy functions with dated notes.

## Definitions (fixed up front, so the verdicts are unambiguous)

- **Arrangement A:** a finite set of lines in R² given as
  normalized coefficient tuples l = (a, b, c), the line being
  ax + by + c = 0. Box B = [−M, M]² with M rational.
- **S(A, B):** continuous PWL functions on B, affine on each cell of
  A's induced partition.
- **Flat F:** a point where k_F ≥ 3 lines of A concur (in-box flats
  only contribute generators — the C-BOX-LOCALITY scoping).
- **δ_F = k_F − 2** (Kahlert–Chua Def. 8): the flat's degeneracy; the
  dimension added to hinge span by F.
- **Hinge span:** span{1, x, y} ⊕ span{|l_i|}.
- **Flat complement at F:** S(A,B) modulo (hinge span ⊕ span of other
  flats' generators) — δ_F-dimensional (classical; battery-verified
  at seed).
- **Max family at F:** functions built as max of subsets of
  {0, ±l_i : l_i ∋ F} and their differences — H019's generator family.
- **Nested-abs family at F:** Kahlert–Chua's g_{j,k}: nested
  absolute values ||l_{j1}| + l_{j2}|-type terms (their Eqs. 21–23),
  vanishing on two sectors, kink support on the node's boundaries.
- **Canonical basis:** a basis of the flat complement, indexed only by
  the arrangement data (A, F) — no arbitrary ordering, base-pair, or
  sign choices; coefficients of every f then uniquely determined by
  f's jump data (Q2(a)), and the assignment equivariant under the
  arrangement's symmetries (Q2(b)).

## PRE-COMMITTED BARS (declared BEFORE any work; frozen)

- **BAR-ANTICIPATED:** fires if Q1 yields a canonical basis with no
  residual choice in the nested-abs parametrization (locators
  recorded against ERL M89/32).
- **BAR-DERIVE:** fires if Q2(a)+(b) hold, with machine verification
  on all Q3 cases.
- **BAR-HAZARD:** fires if I exhibit a concrete arrangement where
  EVERY max-family basis choice leaves a residual f-dependent freedom
  (a Fu-type complementary-subspace choice) — i.e., prove the max
  family admits NO canonical basis there.
- **BAR-MIXED:** a legitimate mixed outcome (e.g., canonical for
  k = 3, choice-laden for k ≥ 4, or box-extent-dependent) — state
  exactly which strata are canonical and which are not.

Honesty pre-commitments (before any computation): exact Fractions
only, coerced at load; no float contamination anywhere; every FAIL
recorded, never retro-fitted; the bars are evaluated only from
scripts whose positive/negative controls behave; no edits outside
this directory; exp-042 untouched.

## Plan

1. Fetch ERL M89/32 (pdftotext), read §§3–5 at full depth with the
   Q1 choice-point checklist (c/c′ signs; two g-branches; the
   (a_{j1}, a_{j2}) node basis; Def. 8's index map; Eqs. 21–29).
2. Answer Q1 with verbatim locators; characterize any residual
   choice exactly.
3. Derive Q2 by hand: the max-family canonical rule (or the
   impossibility), positioned against Ovchinnikov and Fu §7.
4. Machine-verify (Q3) under this directory, exact arithmetic:
   l103_canon_rule.py (+ per-case scripts as needed), covering the
   concurrent triple, witness #2's arrangement, a k = 4 pencil, and a
   partial-extent concurrence; uniqueness + spanning + explicit
   non-canonicity-reproduction checks.
5. Verdict: which bar fired, with machine-verification counts;
   commit each stage; push.

## Verdict: **BAR-MIXED fires** — canonical at k = 3, choice-laden at k ≥ 4; PROVISIONAL (§28 two-hands)

**Q1 — BAR-ANTICIPATED does NOT fire at full strength.**
Kahlert–Chua (ERL M89/32 §§3–5, read first-hand at full depth)
supply, per node, a canonical COEFFICIENT MAP WITH A FINITE,
DISCRETE, PER-NODE GAUGE — NOT a choice-free canonical basis. The
residual choice points (their own text): the node-local index map
I(j,·) (Eq. 19, l.603 — which two boundaries form the basis pair,
their order, the local ordering), the basis-pair sign WLOG
(l.786–788: "−a₁ and/or −a₂ may equally be used as basis vectors"),
the two principal types mod overall sign (Table 2 lead-in,
l.949–958), and at δ ≥ 2 the forced sign-sharing with its "free
one" pick (l.789–791). Given any gauge: unique, minimal
coefficients (no redundant parameters l.661; unique 2×2 solves
l.1066, l.1135–1139). Machine-confirmed at δ = 1: ALL gauges
parametrize the SAME flat-complement line (C1-B4, C2-B4) — the
classical gauge is class-irrelevant at 3-flats.

**Q2/Q3 — the stratified answer (all 24 machine bars PASS):**

- **k = 3 stratum: CANONICAL — BAR-DERIVE-quality, fully
  machine-verified.** Q2(a) YES: every valid 3-term max generator
  (and every K-C gauge) realizes the single canonical det-class
  d = (det(a₂,a₃), det(a₃,a₁), det(a₁,a₂)); the SC1 normalization
  (s(φ) = d exactly) is itself a max generator; coefficients are
  uniquely determined by f's jump data and REPRESENTATIVE-
  INDEPENDENT (C1-B6: β_SC1 identical across all 6 generators).
  Q2(b) YES at the class level: the class line is stable under ALL
  arrangement symmetries (C1-B7: rotations +1, reflections −1 —
  only the forced representative sign moves); the rule is
  invariant under input orderings and rep-sign flips (C1-B5).
  Q2(c): witness #2's φ was a genuine but class-irrelevant choice
  of representative — at its flat the strict max family offers
  exactly {φ, φ∘(−I)}; the canonical class and SC1 coefficient
  (β_SC1 = κ·β_φ = −1/2, with β_φ = 1 re-derived first-hand) are
  canonical and reproduced by the rule (C2-B3/B8).

- **k ≥ 4 stratum: EXISTENCE + UNIQUE COEFFICIENTS YES; EQUIVARIANT
  CANONICITY PROVABLY NO.** The C(k,3) zero-padded sub-triple
  det-classes span the (k−2)-dim switching space and are realized
  by explicit 3-term maxes (C3-B2/B3); a deterministic convention
  (the star basis = the K-C construction plus one ordering rule)
  yields unique, f-independent coefficients and identical class
  data (C3-B4/B6). BUT at symmetric arrangements no basis of the
  flat complement — in the max family or ANY family — can be
  equivariant: at the D4 pencil the 90° rotation acts on the
  switching space by a map squaring to −I (machine-proven,
  C3-B5), so it has no real invariant line. **BAR-HAZARD does not
  fire as written** (no f-dependent, Fu-type complementary-subspace
  freedom arises — the canonical switching-data complement
  eliminates it); but its second clause ("the max family admits
  NO canonical basis there") is PROVEN at the D4 pencil, and
  strengthened: NO family at all admits an equivariant basis
  there. The residual at k ≥ 4 is a finite, f-independent,
  per-flat basis gauge that no rule can close equivariantly;
  class-level data s(f) remains canonical for every f.

**Machine-verification counts (exact Fractions; seconds-scale;
log retained):** 24/24 bars PASS across 4 case families:
C1 triple (7), C2 witness-2 (5), C3 k=4 pencil (6), C4 partial
extent + box-locality (4). Enumerations verified: 6 strict valid
maxes at each generic triple, 2 strict (+4 rescaled) at
witness-2's flat, 16 strict at the k=4 pencil — every one
exactly in its canonical class; 12 K-C gauge×sign setups per
triple, all in-class; rule determinism under 48 input
relabelings; 6/6 triple symmetries class-stable; dim counts
7/7/9/8/6 exactly matching n+3+Σδ; fresh-point reproduction on
every expansion.

**Consequence for H019 (for the orchestrator's adjudication):**
L3 resolves as MIXED. The census's flat-generator machinery is
canonical at 3-flats — the dominant census stratum — with the
scale fixed canonically by SC1 (making k=3 flat coefficients
comparable across nets); at k ≥ 4 flats the census must DECLARE a
basis convention (any declared convention gives unique,
f-independent coefficients, and the class data is
convention-independent, so flat/nonflat census verdicts and
β-nonzero-ness are unaffected). The Ovchinnikov/Fu non-canonicity
anchors land precisely: non-canonicity is REAL but localized to
the k ≥ 4 basis gauge (f-independent, symmetry-unclosable), NOT
to an f-dependent complementary-subspace choice. The seed
witnesses' verdicts are unaffected by the L3 resolution.

---

## Q1 — the anticipation check: Kahlert–Chua's nested-abs g's are a
## canonical COEFFICIENT MAP per local gauge, NOT a choice-free basis

[VERIFIED-TEXT] Primary PDF fetched first-hand this session (same URL
as λ100; 2.3 MB; pdftotext; full §§1–5 read; extraction retained at
session temp). NOTE ON EXTRACTION: Eq. (22) itself (the typeset
g-formula in Theorem 1) is lost in OCR, but the formula is recoverable
EXACTLY from Lemma 2 / Eq. (25) (report p. 18, extracted l.1032–1038),
which prints the degeneracy-one form in-line, and is confirmed by
three independent structural statements in their own text (below).
This model variant cannot render page images, so Eq. (22) was NOT
seen typeset; every load-bearing claim below cites the clean text.

### What their construction actually is (locators = extraction lines)

1. **Def. 8** (l.589): δⱼ = #boundaries containing P, minus two —
   the k − 2 count.
2. **The node-local index map I(j,·)** (Eq. 19, l.603): "T:
   [1...δⱼ+2] → [1...σ]; (i;j) ↦ I(j,i) which connects the
   intersection Pⱼ and the boundaries involved there, being labeled
   by 1...δⱼ+2, to the original labeling of the boundaries Sₗ."
   I.e., at each node the k involved boundaries get LOCAL labels:
   1, 2 (the basis pair a_{j1}, a_{j2}) and 3..δⱼ+2 (the rest). **The
   choice of which two boundaries are the local basis pair, their
   order, and the local ordering of the rest is a free choice —
   NO selection criterion is stated anywhere in §§3–5.** This is the
   first residual choice.
3. **The g-formula** (Eq. 22, recovered from Eq. 25 at l.1032–1038;
   node at origin, δ = 1, boundaries with covectors a₁, a₂, basis
   pair, third boundary aⱼ = a_{j1}·a₁ + a_{j2}·a₂ by linear
   dependence — the coordinates are geometric, not chosen):
   gⱼ(x) = cⱼ′·( ||a_{j1}(a₁,x)| + a_{j2}(a₂,x)|
                  − |a_{j1}(a₁,x) + |a_{j2}(a₂,x)|| )
   — a difference of two one-level-nested absolute-value terms,
   X = a_{j1}ℓ₁, Y = a_{j2}ℓ₂. Structure confirmed by their own
   three statements: (i) "Without the 'inner' |•|'s, every single
   g*(x) would vanish" (l.738–740) — stripping the inner abses makes
   the two terms identical; (ii) "g'(x) vanishes if both (a₁,x) and
   (a₂,x) have the same sign" (l.741–742) — g ≡ 0 on the two
   opposite same-sign sectors; (iii) gⱼ is odd: "gJ(-x) = -g'(x)"
   (l.928–929). The kink lines are exactly L₁, L₂, L₃ (the third via
   X+Y = ℓⱼ); the fourth candidate line X−Y = 0 carries no kink
   (Lemma 1, l.760–781: it lies inside the vanishing sectors).
4. **The sign WLOG** (l.786–788): "let us assume a_{j1}, a_{j2} > 0.
   This can be done without loss of generality, since −a₁ and/or −a₂
   may equally be used as basis vectors." **The sign convention of
   the basis pair is the second residual choice** — their own text
   declares it free.
5. **The two principal types** (Table 2 lead-in, l.949–958): the 8
   setups (2 orderings × 2² signs) collapse to "only two principal
   types" (mod overall sign: the g's differ by sign, absorbed into
   cⱼ′).
6. **Higher degeneracy** (l.789–791): "In the case of a higher
   degeneracy the signs of a_{j1} and a_{j2} are no longer free for
   all but one of the a''_k's" — at δ ≥ 2 the basis-pair signs are
   shared by ALL δ g-terms at the node, and the coordinates of all
   but one of the remaining boundaries then come with FORCED
   geometric signs. The gauge shrinks but does not vanish; and a NEW
   choice appears: which of the δ non-basis boundaries is "the free
   one".
7. **Unique coefficients GIVEN the gauge** (§4 Steps 1–4,
   l.1047–1140): Step 2's 2×2 per-component systems "can be solved
   uniquely" (l.1066); Step 3's 1D equations give c₁, c₂ uniquely;
   "Since all associated equations have unique solutions, we have
   not only shown the completeness of (25) but also that the vectors
   c ... correspond one-to-one" (l.1135–1139). With Theorem 1's
   "Moreover, (20) contains no redundant parameters" (l.661): the
   coefficient map is INJECTIVE and MINIMAL within each gauge.
8. **Several nodes** (§5, l.1193–1212): "all the g's from other
   degenerate intersections are constant at the 'new' intersection"
   — per-node locality; the gauges at different nodes are
   independent, compounding the global gauge count.

### The Q1 verdict

**Kahlert–Chua's §4–5 construction does NOT constitute a canonical
flat-generator basis with no residual choice.** What it constitutes:
for EACH choice of local gauge at a node — (ordered) basis pair,
basis-pair signs, local ordering of the remaining δ boundaries — a
fixed parametrization in which every continuous PWL function has
UNIQUE, minimally-many coefficients (no-redundant-parameters +
§4's unique 2×2 solves). The residual choice is exactly:
- which two of the k node boundaries form the basis pair, and their
  order (k(k−1) options at each node);
- the sign convention of the basis pair (2² options, collapsing to
  2 principal types mod overall sign at δ = 1);
- at δ ≥ 2, additionally, which non-basis boundary carries the "free"
  sign normalization.

**BAR-ANTICIPATED does NOT fire at full strength.** The honest
statement: L3-in-the-nested-abs-parametrization is ANTICIPATED AS A
UNIQUE-COEFFICIENT MACHINE WITH A FINITE, DISCRETE, PER-NODE GAUGE
— the classical text supplies no criterion that selects among the
gauges. What the classical construction DOES force (and what
survives as the invariant core, machine-checked in Q3): all gauges
at a δ = 1 node parametrize the SAME flat-complement line — the
g-functions for different "which is third" choices and sign types
differ only by hinge-span elements and overall sign/scale. So at
δ = 1 the classical gauge is CLASS-irrelevant (the complement is a
line; every gauge's g spans it), and the non-canonicity reduces to
scale/representative choice. At δ ≥ 2 the gauge becomes substantive
(basis choice within a ≥ 2-dim complement) — the K-C answer to the
max-family question is silent.

**Consequence for H019's L3:** the nested-abs parametrization does
not by itself kill L3; it DOWNGRADES L3's hazard structure: the
freedom left by the classical construction is a per-node discrete
gauge, NOT a continuum. The remaining L3 content is exactly Q2: (a)
does the max family admit generators realizing the (gauge-invariant)
flat-complement classes, (b) is the basis choice canonical /
equivariant, (c) the witness-#2 convention question.

---

## Q2 — the max-family derivation (hand-derived BEFORE any machine run;
## every claim below is machine-verified in the Q3 stage)

### The canonical invariant: switching data (the class level — no choices)

Fix a flat F where k ≥ 3 arrangement lines concur (2D, in-box);
translate F to the origin; let a₁..a_k be the lines' covector reps
(H019's λ92-normalized forms fix these globally up to the declared
normalization). A continuous PWL germ at F with kink support in the
k lines is a cyclic sequence of per-sector gradients G₀..G_{2k−1}
with jumps J_s = G_{s+1} − G_s = μ_s·a_{i(s)} (rank-one forced by
continuity along each ray). Per line i, its two rays carry jump
coefficients μᵢ⁽¹⁾, μᵢ⁽²⁾; decompose:

  hinge part  hᵢ = (μ⁽¹⁾ − μ⁽²⁾)/2,   switching part  sᵢ = (μ⁽¹⁾ + μ⁽²⁾)/2.

Global continuity around F (the classical closed-path condition) is
exactly  Σᵢ sᵢaᵢ = 0  — the hinge parts cancel pairwise. Hence:

**The flat complement V_F is canonically Σ_s := {s ∈ R^k : Σᵢ sᵢaᵢ = 0},
a (k−2)-dimensional space defined from f's jump data with NO choices.**
A function is hinge-class iff s = 0; s(f) is the complete
gauge-invariant flat content of f at F. Hand-count: germ params
(c, G₀, h ∈ R^k, s ∈ Σ_s) = 1 + 2 + k + (k−2) = 2k+1 ✓ = the
classical germ dimension; dim Σ_s = k − 2 = δ_F ✓ (Def. 8).
This ELIMINATES the Fu-type f-dependent complementary-subspace
freedom: once the arrangement and jump data are fixed, the complement
subspace is canonical — what can remain non-canonical is only a
BASIS of Σ_s.

### k = 3: the canonical class and the max realization theorem

Σ_s is 1-dimensional, spanned by the det-class

  d = (det(a₂,a₃), det(a₃,a₁), det(a₁,a₂)),  Σdᵢaᵢ = 0 (exact identity),

canonical given the covector reps. THEOREM (max realization,
hand-derived): a 3-term max φ = max(0, u, v), u = εᵢλᵢℓᵢ, v = εⱼλⱼℓⱼ
(λ > 0), is a valid flat generator (kink support exactly on the
triple's lines: u=0, v=0, u=v) iff εᵢλᵢaᵢ − εⱼλⱼaⱼ ∝ aₘ (the third
line); when valid, s(φ) is EXACTLY proportional to d (derived: the
general identity s(max(0,u,v)) ∝ det-class of (du, dv, du−dv), plus
the covector-rescaling transformation). Consequences:

- per ordered pair (i,j) of the triple's lines, the shape constraint
  forces (ε, λ) up to one global scale t: per pair exactly TWO valid
  strict-or-rescaled generators, the second = the 180°-rotation
  translate max(0,−u,−v) of the first;
- ALL valid generators (all pairs, all sign types — and Kahlert–Chua's
  nested-abs g's for all their gauges, see Q1) realize the SAME class
  d: **the generator choice at a 3-flat is class-canonical; the
  residue is representative (hinge redistribution) + scale only**;
- scale convention SC1 (canonical): normalize the generator by
  s(φ) = d exactly (φ ↦ φ/κ; a positive rescaling of a max of affine
  forms is again a max of affine forms, so SC1 stays in the max
  family). Then the flat coefficient β_SC1(f) is uniquely determined
  and REPRESENTATIVE-INDEPENDENT (two different SC1 generators differ
  by hinge+affine terms only). This answers Q2(a)+(b) at k = 3 and
  (c): witness #2's φ = max(0, x₁, x₁+2x₂) is one of the valid
  class-canonical generators of its flat — at that flat the STRICT
  max family offers exactly {φ, max(0,−x₁,−x₁−2x₂)} (the other two
  pairs need rescaled forms) — so the declaration was a genuine
  choice of REPRESENTATIVE, but the class, and the SC1-normalized
  coefficient, are canonical and reproduce it.

### k ≥ 4: existence yes; canonicity (equivariance) PROVABLY impossible
### at symmetric arrangements

EXISTENCE + UNIQUE COEFFICIENTS: for every sub-triple T ⊂ {1..k} of
flat lines, the zero-padded det-class d^T lies in Σ_s and is realized
by a valid 3-term max on T's lines (Theorem above; the generator is
in S(A,B) since its kink lines ⊂ the arrangement). The C(k,3)
padded classes span Σ_s. STAR BASIS (a deterministic convention):
sort the k lines by covector angle in [0,π) (a global
frame/orientation convention), take hub = the first two lines and
stars d^{(1,2,m)}, m = 3..k — always independent (the m-th component
is det(a₁,a₂) ≠ 0), δ = k−2 of them: a max-family basis with unique
coefficients for every f. NOTE: the star basis IS Kahlert–Chua's
construction with an ordered basis pair — the classical machinery
plus one ordering convention.

IMPOSSIBILITY (the sharp hazard locus): at the 4-pencil
{x=0, y=0, x+y=0, x−y=0} the symmetry group is D4 (order 8),
containing the 90° rotation ρ. Hand-derived: ρ acts on Σ_s (2-dim)
by a matrix M(ρ) with M(ρ)² = M(ρ²) = M(−I) = −I (the 180° rotation
fixes every line as a set but acts by −1 on switching classes —
derived directly: jump vectors rotate by −I while rays swap), so
M(ρ) has eigenvalues ±i and NO real invariant line. Therefore NO
basis of Σ_s — max-family or otherwise — can be equivariant under ρ
even up to signs and permutation: **every basis rule breaks the
arrangement's symmetry; the basis gauge at symmetric k ≥ 4 flats is
not eliminable.** This is exactly where Ovchinnikov/Fu-type
non-canonicity enters the max family: not as an f-dependent
complementary-subspace freedom (eliminated by the canonical
switching-data complement) but as a per-flat, f-independent, finite
BASIS gauge that no equivariant rule can close. Any deterministic
rule (star basis etc.) is de-facto canonical at generic
(asymmetric) flats — where equivariance is vacuous — but provably
not at symmetric ones.

### Stratification (the Q2 verdict)

- **k = 3 stratum: CANONICAL** (class d canonical; all valid maxes
  + all K-C gauges realize it; SC1 fixes the scale canonically;
  coefficients unique and representative-independent; equivariance
  holds up to forced signs — machine-checked).
- **k ≥ 4 stratum: existence + unique-coefficients YES (star
  convention); equivariant canonicity NO (D4-pencil obstruction,
  proof-grade); the residual is a finite, f-independent, per-flat
  basis gauge.**

---

## Q3 — machine verification (exact Fractions; ALL 24 BARS PASS)

Script: `l103_l3_canonical.py` (this directory; seconds-scale; run
log retained at `l103_l3_canonical_run.log`). Machinery provenance
dated in the script header: cell/dim machinery copied from
h019_dim_battery.py (2026-11-21), hinge-span checker adapted from
h019_witness_hingespan.py (2026-11-21), udeep net definition copied
from h019_witness_udeep.py (2026-11-21); probe_l92.py never
imported; the sector/ray/switching-vector machinery is NEW this
session (implements the Q2 derivation). Exactness guard: every line
coefficient coerced to Fraction at load; per-ray rank-one jumps,
per-line two-ray decomposition, and the closure Σᵢ sᵢaᵢ = 0 are
ASSERTED exactly inside every switching-vector extraction; every
"valid generator" is validated independently by the machinery
(affinity on all sectors, tangential jump condition), not just by
the enumeration's parallelism test.

### C1 — the concurrent triple {x=0, y=0, x+y=0} (7 bars PASS)

- B1: dim S(A,B) = 7 = 3+3+δ₁ exactly (the δ = k−2 increment).
- B2: the seed witness max(0,x,−y) is OUTSIDE the hinge span
  (inconsistent overdetermined system, rank 6) — reproduced
  first-hand.
- B3: strict valid-max census = exactly 6 generators (3 pairs × 2
  sign patterns); EVERY one has s(φ) = κ·d with d = (−1,−1,1) and
  κ ∈ {±1/2} EXACTLY (no exceptions).
- B4: all 12 Kahlert–Chua gauge × sign setups (3 choices of "third"
  × 4 basis-pair sign conventions) realize the class d (κ ∈ {±2})
  — the Q1 residue (the per-node gauge) is CLASS-IRRELEVANT at
  δ = 1, machine-confirmed.
- B5 (uniqueness / two independent applications): the enumeration
  rule (data-derived keys: covector-slope order, canonical pair
  ordering, sign lexicographic) returns the SAME generator under
  all 6 input line orderings × 8 rep-sign flips (48 relabelings;
  outputs compared as functions on an exact rational grid).
- B6 (representative-independence): all 6 valid generators
  SC1-normalized (s = d exactly) give the SAME flat coefficient
  β_SC1 = 1/2 for the test f = max(0,x,−y) + |x+y| — the
  coefficient is canonical, the representative is not.
- B7 (equivariance): all 6 symmetries of the triple (3 rotations +
  3 reflections) leave the class line invariant — rotations fix d
  exactly (+1); reflections map d ↦ −d (the class LINE is stable;
  only the representative's sign flips: the forced orientation
  sign). Machine-confirmed with exact symmetry matrices (image
  covectors computed via (γ⁻¹)ᵀ).

### C2 — witness #2's flat {x=0, y=0, x+2y=0} (5 bars PASS)

- B1: dim S = 7 exactly.
- B3: strict valid-max census = exactly 2 generators — the witness
  φ = max(0, x, x+2y) and its 180°-translate max(0,−x,−x−2y) —
  both realize the canonical class d = (−1,−2,1) (κ = ∓1/2
  exactly). The other two pairs need rescaled forms.
- B3r: the 4 rescaled valid generators (e.g. max(0,x,−2y),
  max(0,2y,x+2y)) also realize d exactly.
- B4: all 12 K-C gauges realize d.
- B8: the udeep net's flat coefficient RE-DERIVED first-hand:
  β_φ = 1 exactly under the declared φ (expansion consistent,
  rank 7, fresh-point reproduction on a 6×6 off-grid rational
  sweep); s(φ) = (−1/2)·d exactly; hence the CANONICAL coefficient
  is β_SC1 = κ·β_φ = −1/2 (equivalently the SC1 generator is
  −2·φ). **Q2(c) answered: witness #2's declaration was a genuine
  choice of representative among {φ, φ∘(−I)} — but the class, and
  the SC1 coefficient, are canonical, and the rule reproduces
  them.**

### C3 — the k=4 pencil {x=0, y=0, x+y=0, x−y=0} (6 bars PASS)

- B1: dim S = 9 = 4+3+δ₂ exactly.
- B2: the four zero-padded sub-triple det-classes all satisfy the
  closure Σdᵢaᵢ = 0; their rank is exactly 2 = δ; the two
  relations s134 = s123 + s124 and s234 = s123 − s124 hold
  EXACTLY (s123 = (−1,−1,1,0), s124 = (−1,1,0,1)).
- B3: strict valid-max census = 16 generators (pair-dependent:
  6+6+2+2 across the four sub-triples); EVERY one realizes its
  sub-triple's padded class exactly (κ ∈ {±1/2}).
- B4 (spanning + uniqueness): the star basis (hub = first two
  lines under the deterministic slope-order convention, one
  3-term max per star sub-triple, SC1-normalized) + affine + 4
  hinges has rank exactly 9 = dim S; both test functions — the
  seed witness max(0,x,−y) and Fu's §7 non-shallow difference
  max(0,x,x−y) − max(0,x,y) — expand with UNIQUE coefficients
  (rank 9, consistent) and fresh-point reproduction. Note: Fu's
  difference realizes EXACTLY the canonical class d(0,1,3) with
  coefficient 1 — Fu's non-canonical-looking example decomposes
  canonically at the class level.
- B5 (EQUIVARIANCE IMPOSSIBILITY, machine-proven): the 90°
  rotation ρ acts on the 2-dim switching space by a matrix with
  M(ρ)² = −I EXACTLY (verified: the 180° rotation −I fixes every
  line as a set but acts by −1 on switching classes — derived and
  machine-confirmed), tr M(ρ) = 0, det M(ρ) = 1, char poly λ²+1:
  eigenvalues ±i, NO real invariant line ⇒ NO basis of Σ_s —
  max-family or ANY family — can be equivariant under the
  arrangement's symmetries, even up to signs and permutation.
- B5b (concrete non-equivariance): the star rule's hub pair maps
  under ρ to a DIFFERENT pair (ρ(hub) ≠ hub) — the rule's output
  on ρA ≠ the ρ-transform of its output on A.
- B6 (the non-canonicity locus, made precise): two equally valid
  convention bases (star hub {x−y=0, x=0} vs Kahlert–Chua basis
  pair {x=0, y=0}) give DIFFERENT coefficient vectors for the
  same test function (e.g. max(0,x,−y): (1/2, −1/2) vs (1/2, 0))
  — while the class element s(f) is IDENTICAL in both bases for
  every test function. The residual is a per-flat, f-INDEPENDENT,
  finite basis gauge — NOT the f-dependent Fu-type
  complementary-subspace freedom (which the canonical
  switching-data complement eliminates).

### C4 — partial extent + box-locality (4 bars PASS)

- B1: {x=0, y=0, x+y=0, x−y−3=0} on [−2,2]²: dim S = 8 = 4+3+δ₁
  exactly; the ONLY in-box flat is the origin triple; the 4th
  wall crosses x=0 at (0,−3) and y=0 at (3,0) — OUTSIDE the box
  (the partial-extent case as specified), and crosses x+y=0
  in-box at (3/2,−3/2) (a simple vertex).
- B2: the origin flat's canonical machinery is UNCHANGED by the
  partial wall: 6 strict valid maxes, all in the canonical class.
- B3: test f = max(0,x,−y) + |x−y−3| expands over affine ⊕ 4
  hinges ⊕ the SC1 flat generator with UNIQUE coefficients (rank
  8, β_SC1 = 1/2 ≠ 0) + fresh-point reproduction.
- B4 (box-locality side-check): the outside-concurrence triple
  {y=x, y=2x−3, x−2y+3=0} (concurrence at (3,3), all three lines
  crossing the box): dim S = 6 = 3+3 — an out-of-box concurrence
  adds NOTHING; and the would-be flat generator (a valid max at
  (3,3), shape-constrained 3(x−y) − (2x−y−3) = x−2y+3 = the third
  line) restricted to the box IS in the hinge span (consistent
  overdetermined system, rank 6) — the canonical class machinery
  is box-local, machine-confirmed.

### Honesty note on development-stage FAILs (recorded, not
### retro-fitted)

Three bars failed during script development, all SCRIPT bugs, not
mathematical failures, and the bar MEANINGS were unchanged: (i)
C1-B5's rule key depended on enumeration order (fixed by ordering
each pair by the canonical covector keys); (ii) C3-B2's second
relation was encoded backwards in the bar text (s234 = s124 −
s123); the machine's own class data confirmed the correct
hand-derived direction s234 = s123 − s124; (iii) C3-B6's gauge
exhibit initially used only the Fu-difference, whose class
happens to lie in the shared basis direction of the two
conventions (both bases contain d(0,1,3)) — the exhibit now uses
two test functions and the gauge shows. Also fixed during
development: a sector–ray pairing off-by-one in the new
switching machinery (caught by the built-in rank-one assertion)
and a name-shadowing of the box constant. The FINAL run (log
retained) passes all 24 bars with the same pre-committed bar
semantics.

---

## Work log (incremental; dated)

- 2026-11-22 (early hours): skeleton written and committed first per
  the write-first mandate. Background absorbed: H019 record (all
  dated layers incl. the §29 repositioning), λ100 report + orchestrator
  adjudication, seed witness scripts (hingespan, udeep).
- 2026-11-22: **Q1 stage complete.** ERL M89/32 fetched (2.3 MB,
  matches λ100's fetch), pdftotext'd, §§1–5 read at full depth
  (extraction l.1–1638; §3 = l.555–1000, §4 = l.1009–1163, §5 =
  l.1193–1260). Eq. 22 lost to OCR (typeset formula; this model
  cannot render page images — recorded per the honesty rule);
  recovered exactly from Eq. 25 (l.1032–1038) + three structural
  confirmations in their own text. Q1 verdict written into the
  report: NOT a no-residual-choice canonical basis; a canonical
  coefficient map per finite discrete per-node gauge (basis pair +
  order + signs; + free-sign pick at δ ≥ 2). BAR-ANTICIPATED does
  not fire at full strength; the δ=1 gauge is class-irrelevant
  (to be machine-verified in Q3). Committing this stage.
- 2026-11-22: **Q2 stage complete.** Hand derivation written into
  the report BEFORE any machine run: the canonical switching-data
  complement V_F ≅ Σ_s (eliminates the Fu-type f-dependent
  complementary-subspace freedom); the k=3 det-class and the
  max-realization theorem (all valid maxes + all K-C gauges
  realize the one class); the SC1 scale convention; the k≥4 star
  basis (existence + unique coefficients); the D4-pencil
  equivariance impossibility (M(ρ)² = M(−I) = −I ⇒ eigenvalues
  ±i ⇒ no equivariant basis). Committed.
- 2026-11-22: **Q3 stage complete.** l103_l3_canonical.py written
  (provenance notes in the header; machinery copied with dated
  notes; probe_l92.py never imported; exp-042 untouched).
  FINAL RUN: 24/24 bars PASS, exact Fractions, seconds-scale;
  log retained (l103_l3_canonical_run.log). Three development-
  stage FAILs recorded honestly (script bugs, not math — see the
  Q3 honesty note). Machine highlights beyond the bars: the 180°
  rotation acts by −1 on switching classes (derived, then
  machine-confirmed); Fu's §7 non-shallow difference realizes
  exactly the canonical class d(0,1,3) with coefficient 1; the
  udeep witness's canonical coefficient is β_SC1 = −1/2 (β_φ = 1
  re-derived first-hand); the star basis and the K-C basis pair
  construction coincide structurally (K-C + one ordering rule).
- 2026-11-22: **Verdict stage complete — BAR-MIXED.** Report
  finalized; committing and pushing.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-22 (early hours): ACCEPT (BAR-MIXED confirmed; battery re-run clean; the obstruction verified first-hand, two independent ways)

Under the §28 two-hands regime I re-verified the load-bearing
material first-hand:

- **Battery re-run:** exit 0, all bars PASS, exact Fractions
  visible throughout; the committed log agrees.
- **Q1 locators verified verbatim against my own pdftotext
  extraction of ERL M89/32** (retained from the λ100
  adjudication): the sign WLOG (l.786–788: "−a₁ and/or −a₂ may
  equally be used as basis vectors"; plus the "eight tables"
  line immediately after); the node-local index map Eq. (19)
  (l.603); the unique-solvability locators (l.1066, l.1135–
  1139). The Q1 verdict — Kahlert–Chua supply a canonical
  COEFFICIENT MAP per finite discrete per-node gauge, not a
  choice-free basis — is confirmed by their own text.
- **The switching-vector machinery is non-circular:** the data
  (per-line switching scalars s, hinge parts h, per-ray μ) are
  computed from sector-gradient samples of the function itself,
  with the classical dyad constraint (rank-one jumps) and the
  classical closure Σ sᵢaᵢ = 0 asserted as exact checks — a
  genuine two-path measurement, not a restatement of the
  construction under test. The (k−2)-dim claim is consistent
  with the classical count (k line-slots minus the 2 closure
  equations).
- **The D4 equivariance impossibility verified TWO independent
  ways:** (1) the code measures M(ρ) by recomputing the
  switching vector of φ∘ρ from function samples (pullback), not
  by transforming data symbolically — and my re-run reproduces
  M(ρ) = ((−1,−1),(2,1)), M(ρ)² = −I, tr = 0, det = 1 (char
  poly λ²+1, no real invariant line); (2) first-principles
  confirmation independent of any code: ρ² = the 180° rotation
  fixes every line of a central pencil (as an unoriented line)
  while negating every sector gradient, hence s → −s on the
  ENTIRE switching space — M(ρ²) = −I in any basis, forced. The
  signed-permutation argument closing the proof is sound (an
  equivariant basis under the order-4 symmetry requires an
  invariant basis line; a signed permutation's square has
  diagonal entries in {0, +1}, never −1). The k ≥ 4 stratum
  verdict — no equivariant basis in ANY family at symmetric
  arrangements — is PROVEN.
- **BAR-HAZARD scope confirmed:** no f-dependent Fu-type
  complementary-subspace freedom arises (the switching-data
  complement is canonical); the residual at k ≥ 4 is a finite,
  f-independent, per-flat basis gauge — the honest register.

**VERDICT: ACCEPT. BAR-MIXED stands.** L3 resolves as: k = 3
canonical (the det-class is the unique valid class; SC1 makes
k = 3 flat coefficients representative-independent and hence
comparable across nets — a direct methodological gain for the
census object); k ≥ 4 choice-laden BY THEOREM (existence +
unique coefficients under any declared convention; equivariant
canonicity impossible at symmetric arrangements, D4 the witness);
witness #2's φ was class-canonical, representative-conventional.
The k ≥ 4 impossibility is recorded in the H019 record as a
proven small lemma (corollary-grade machinery, elementary
representation-theoretic argument); any EXTERNAL novelty claim
for it would first require its own §29 spot-check (nearest
works: Ovchinnikov; Fu §7; classical equivariant-basis /
representation theory) — none is made now. The H019 record's
dated layer follows.
