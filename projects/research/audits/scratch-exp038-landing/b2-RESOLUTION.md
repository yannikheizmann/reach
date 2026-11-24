# B2 coincidence check — RESOLUTION (2026-11-20, first-hand; pending λ74 adversarial audit)

**Status: RESOLVED — NO COINCIDENCE, with a counting-convention
correction that sharpens (and slightly complicates) the family
comparison. The naive probe was DEGENERATE; the corrected analysis
below is the operative record.**

## What happened (honest trail)

1. Initial probe (`b2-coincidence-probe.py`): P1 (witness max(0,x1,x2)
   ∉ OUR registered span over L = {x1, x2, x1+x2, x1−x2}) →
   consistent=False, rank 23/35 atoms, 40 samples. P2 (our pair atom
   σ(x1)σ(x2) ∉ external 2-max span) → consistent=False, rank 17.
   P3 (witness ∈ external 2-max span) → consistent=True — SURPRISE.
2. Verification (`b2-p3-verify.py`): the extracted expression is
   `1 · max(0, x1, x2)` — **the target is itself an atom of the
   probe's external family**. P3 was degenerate by construction.
3. Root cause (counting convention): in the KMPS/HBDS/Mukherjee–Basu
   counting, an arity-k atom is a max over k affine functions with
   **NO implicit zero** — max(ℓ₁,…,ℓ_k) (Breiman hinges). My probe
   family used max(0, ℓ₁, ℓ₂) — an arity-3 atom in their counting,
   in which the witness max(0,x1,x2) is trivially a member. The
   published negative (max{0,x₁,…,xₙ} is not a linear combination of
   maxima of fewer than n+1 affine functions, n=2: maxima of ≤2
   affines, no implicit zero) is untouched by my degenerate P3.

## The corrected family comparison (the operative B2 answer)

Registered programme vocabulary (frozen build_atoms, exp-028
run_fc1.py:185–231): span{1, x1, x2} ∪ {σ(s·ℓ) : ℓ ∈ L, s ∈ {±}} ∪
{σ(s₁·ℓᵢ)·σ(s₂·ℓⱼ) : ℓᵢ ≠ ℓⱼ ∈ L, s₁,s₂ ∈ {±}}.

External KMPS/Breiman arity-≤2 vocabulary: span{affines} ∪
{max(ℓᵢ, ℓⱼ)} — no implicit zero.

Relationships (each verified or classical):
- (R1) Our singles ARE their arity-2 atoms: σ(ℓ) = max(0', ℓ) with
  0' the zero affine function. So their arity-2 family restricted to
  (0', ℓ) pairs ⊂ our singles.
- (R2) Their 2-term hinges reduce to our singles when the library is
  difference-closed: max(ℓ₁,ℓ₂) = (ℓ₁+ℓ₂+σ(ℓ₁−ℓ₂)+σ(ℓ₂−ℓ₁))/2 —
  verified mechanically 200/200 random rational instances
  (b2 run, this file's date). So Breiman-hinge spanning over wall
  pairs ⊆ our single-hinge span whenever ℓᵢ−ℓⱼ-type forms are in L.
- (R3) **Our rung-2 library contains exactly the difference forms**:
  the dual-pair prescription adds lines with normals nᵢ−nⱼ (and
  nᵢ+nⱼ) through each wall-pair crossing. Consequence: at rung 2,
  our single-hinge span over the wall-pair crossings subsumes the
  Breiman 2-term hinge closure there. **F-38.1's rung-2 negative is
  therefore STRICTLY STRONGER than a Breiman-2-term negative over
  the same crossing structure**: our dictionary (single hinges +
  pair products over walls ∪ duals) ⊇ the Breiman closure pieces and
  still fails per instance.
- (R4) Our pair atoms σ(s₁ℓᵢ)·σ(s₂ℓⱼ) are piecewise-QUADRATIC (e.g.,
  σ(x1)σ(x2) = x1x2 on the ++ quadrant) — they lie in NO
  piecewise-linear max family at any arity. P2 (consistent=False
  even against the zero-extended, strictly larger external family I
  built) confirms mechanically: a fortiori not in the correct
  smaller KMPS family.
- (R5) The witness max(0,x1,x2) ∉ OUR span over the dual-enriched L
  (P1: exact, 40 samples, rank 23) — so our vocabulary does not
  merely re-derive their witness failure; it is a genuinely
  different dictionary with its own incompleteness geometry
  (concurrency-localized, per the exp-038 structural record).

**VERDICT: NO COINCIDENCE.** The registered K≤2 hinge-PRODUCT
vocabulary and the KMPS arity vocabulary are distinct families
related by (R1)/(R2) at the single-hinge level and separated by
(R4) at the pair level. F-38.1's restricted-dictionary negative is
NOT the KMPS unrestricted negative in disguise; the registration
should state (R1)–(R5) and particularly (R3) as a strengthening.
The λ74 auditor must adversarially re-derive (R2), (R3), (R5) and
the counting convention itself before the registration pastes.

## New recurring hand-error class (10th)

**PROBE-FAMILY DEGENERACY (class 10):** when probing membership of a
target in an externally-defined family, (a) pin the external
counting conventions FIRST (implicit zeros, sign variants, whether
constants count as affine functions), and (b) assert the target is
not itself a member of the probe family by construction. My P3
violated both: the "surprise" consistent=True was the target
finding itself in the atom list. The verify-with-extraction step
caught it (the expression was `1·target`), but the probe should have
smoke-asserted non-degeneracy before running. Recorded alongside
classes 1–9 in the CRITIC-PROTOCOL tradition.

## Provenance

- Probe scripts: audits/scratch-exp038-landing/b2-coincidence-probe.py
  (initial, degenerate P3) and b2-p3-verify.py (extraction +
  fresh-point verification, which exposed the degeneracy).
- Frozen atom machinery: experiments/exp-028-hinge-expansions/
  run_fc1.py build_atoms (:185) / atom_value (:212) — imported via
  the same importlib mechanics as the registered executors.
- Blocking provenance: staged as B2 in
  experiments/exp-038-dualpair-forms-census/FRONTIERS-REGISTRATION-
  SKELETON.md (2026-11-20), from the worker novelty scan
  (audits/scratch-exp038-landing/F-38.1-novelty-scan-2026-11-20.md).

---

## DATED AMENDMENT 2026-11-20 (adversarial pass landed — worker
ses_e04ebea94ffe8S005HHrsPeeWF, full verdict adv-b2-VERDICT.md,
probes adv-b2-*.py; all checks exact-rational, every non-membership
carrying a self-verifying certificate y@A=0, y@t=1)

**The NO-COINCIDENCE verdict SURVIVES; two statements needed
repair. Nothing retracts.**

### Repair 1 — R3 was OVERREACHING as written (INSUFFICIENTLY
STATED; blanket reading BROKEN)

The subsumption mechanism is sound and every premise verified
first-hand by the adversary: dual_raw emits exactly ℓᵢ+ℓⱼ and
ℓᵢ−ℓⱼ through each wall-pair crossing (so every WALL pair is
difference-covered at rung 2); build_atoms emits s∈{±} per
canonical line, so one stored line yields both σ(±(ℓᵢ−ℓⱼ)); the
subsumption is library-GLOBAL (function identity, not
crossing-local). **But the blanket reading is false:** over the
rung-2 library L = {x1, x2, x1+x2, x1−x2}, 8 of 28 KMPS sign-
variant atoms are provably NOT in our span (with certificates);
e.g. **max(x2, x1−x2)** needs the difference line 2x2−x1 ∉ L.

**Corrected (R3):** at rung 2 our single-hinge span subsumes the
Breiman 2-term hinge closure FOR ALL PAIRS WHOSE DIFFERENCE LINE
LIES IN THE RUNG-2 LINE SET — which includes every wall pair and
every same-line |ℓ| atom — and NOT for other pairs. Consequently
F-38.1's rung-2 negative is strictly stronger than a
Breiman-2-term negative RESTRICTED TO WALL PAIRS AND
LIBRARY-INTERNAL DIFFERENCES; no claim about the remaining pairs.

### Repair 2 — P2's a-fortiori was valid but UNJUSTIFIED as written

**The bridge identity (verified 916/916):**
max(a,b) = max(0,a,b) + max(0,−a,−b) − σ(−a) − σ(−b)
— needs only sign closure, not difference closure. All four RHS
terms are atoms of the zero-extended family Z = {max(0, s·ℓᵢ,
s'·ℓⱼ)} I tested against; mechanically 24/24 KMPS pair atoms lie
in span(Z) while the witness lies in Z but not in the KMPS span,
so **span(Z) ⊋ span(KMPS)** — the a-fortiori direction is
correct: the product ∉ Z ⟹ product ∉ KMPS. The adversary
additionally verified the product is DIRECTLY outside the
correct KMPS family (31 atoms incl. same-line |ℓ|; rank 11).

### Sharpened overall statement (replaces the (R5) framing)

The two vocabularies are genuinely **INCOMPARABLE** (neither
contains the other), which is the cleanest form of
"no coincidence": the KMPS witness max(0,x1,x2) ∉ our span
(rank 23, reproduced with an independent solver on a disjoint,
fully non-collinear 64-point design — rank 23 is the
function-space rank, identical on both designs; the original
collinear-ray sample design does not change the conclusion);
8/28 KMPS sign-variant atoms ∉ our span; our product atom ∉ the
KMPS span (direct, rank 11). The n=2 KMPS negative also
reproduced first-hand via the gradient-jump argument.

### Status

This adversarial pass is the SECOND HAND arriving early (before
landing). λ74's staged remit (adversarial re-derivation of (R2),
(R3), (R5), the counting convention) reduces at landing to:
re-confirmation of the two repaired statements above and a spot
check of the adv-b2 probes. All other items confirmed: counting
convention; R2 identity incl. structured edge cases (ℓ1=ℓ2,
ℓ1=−ℓ2, constants, on-kink points, huge rationals — 916/916); R4
(strict quadraticity on activation cones via exact
mixed/second differences; no KMPS combo reproduces the product
on 64 generic samples nor on 6 points of the kink-free cell
{x1>2x2>0}); arithmetic citations 7/7.

### Reproducibility confirmation (2026-11-20, orchestrator first-hand)

All six adv-b2 probe scripts were re-run verbatim after the
adversarial pass and reproduce their claimed outputs exactly:
R2/A4 identities 916/916 with 0 failures; R5/P1 consistent=False
rank 23/35 with the non-membership certificate re-verifying
(y@A=0 across all 35 columns, y@t=1), AND reproducing the
orchestrator's original 40-sample design at the same rank 23;
R3 scope test confirming max(x2, x1−x2) uncovered and NOT in our
span while the wall pair IS covered; R4 strict quadraticity on
activation cones (mixed/second differences 1, 2, 2); product ∉
KMPS span rank 11 with certificate; 24/24 KMPS pair atoms in
span Z; P2 rank 17 reproduced; arithmetic 7/7 PASS. The B2
record's second hand is therefore fully reproducible from the
committed scripts — λ74's spot-check duty is mechanical.
