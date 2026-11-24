# Critique λ62 — UNIT 84: finding 111 / S5 the CONJUGATE-CUTTER (second hand, at birth)

Auditor: λ62 (independent second hand, fresh session, no stake in the results).
Date: 2026-11-20. Rules: knowledge/CRITIC-PROTOCOL.md 1–33. Remit:
CRITIC-PROTOCOL.md 3847–3870 (UNIT 84). Claim under audit: the E-8 passage of
experiments/exp-016-fourth-mechanism-probe/README.md (S5, the CONJUGATE-CUTTER,
finding-111 candidate), the frozen probe claimA_X3P.py +
claimA_X3P-output.txt, and the FRONTIERS.md registration line ("S5
conjugate-cutter [finding 111 candidate, PROVISIONAL pending (λ62) at
birth]").

Method (compute-first, rule 2): every checked quantity was re-derived with
exact `fractions.Fraction` arithmetic. I wrote my OWN structure/certificate
machinery from the written conventions (audits/scratch-l62/l62lib.py):
parent regions and slot polyhedra as exact halfplane intersections, dims by
exact vertex enumeration (pairwise line intersections, collinearity by exact
cross products), masked forms, FD joints, affine terminal keys, T1/T2/T3 at
both levels re-implemented from the definition — no repo `structure()` in
the derivation path. The repo machinery was then used only as a
cross-check, and the frozen probe was re-executed verbatim. Scratch:
audits/scratch-l62/ (l62lib.py, l62_main.py, l62_main-output.txt — 39/39
checks PASS, claimA_X3P-rerun-l62.txt). No git was run; nothing outside
audits/ was written.

---

## Item 0 (baseline): frozen-record reproduction and machinery cross-validation

- Re-executed the frozen probe `claimA_X3P.py` verbatim: output is
  **byte-identical** to `claimA_X3P-output.txt` (diff clean), including the
  20/20 PASS summary and the CC-X calibration pair
  {((0,0),(1,1),id,swap), ((0,0),(1,1),swap,swap)}.
- My independent geometry reproduces repo `structure()` exactly (dims1,
  paths, fd) on all 10 calibration instances: X3P, X3S, X3N, CCX, D1, D2,
  D4, D5, and my two new instances below. (One representation difference,
  resolved: the repo omits absent slots as missing keys, mine stores
  explicit None — the README's own "missing keys = None" convention; `.get()`
  semantics coincide, and with normalization all 10 agree slot-for-slot.)
- My census (T1/T2/T3, both levels) equals repo `transports()`/t12 output on
  X3P, my M5, and my T6 at all four outw × both levels; my CCX hit census
  equals the frozen P0 pair.
- My own re-implementations of B16's exemption functions (form-vanishing,
  duplicate, strict-forced) agree with the probe's verdicts on X3P.

**VERIFIED** — the frozen record is faithfully reproducible and the
machinery semantics were re-derived, not pattern-matched.

## Item 1: independent instance of the flagged branch (own b1, own weights)

My instance **M5**: b1 = (1, 1/2) (own — differs from X3P's (1,1); u₂ = x₂+1/2
cuts the box), rows r1 = (0, 1; −2), r2 = (−1, 2; +1) (own weights).
Hand-derivation (machine-confirmed, exact): r1 strictly cuts (0,1) (root
x₂ = 3/2 ∈ (−1/2,2)) and is constant −3/2 < 0 at (1,0); r2 strictly cuts
(1,0) (root x₁ = 0) and is forced > 0 at (0,1) (2x₂+2 ∈ [1,6]) — one-cut/
one-forced τ-conjugate mixed blocks; both rows strictly cut R₁₁ with
disjoint caps (chords x₂ = 3/2 and x₂ = (x₁−1)/2, non-interleaved endpoints,
crossing outside); c₁c₂ = −2 < 0 anti-signed, t₀ = (0,1); B₁₁ = 3-point
{(0,1),(0,0),(1,1)} missing the MIXED slot (1,0), τ-invariant under
swap∘(1,1).

Machine results (my census + repo cross-check, both agreeing):
- dims1 ≡ 2; block table exactly the S5 shape;
- **exactly one ε₂≠0 T1+T2 hit at BOTH levels: ((0,0),(1,1),swap,swap)**;
- non-exempt per B16's own functions (not fv, not duplicate — the zero
  component trips the bad-flag, not strict-forced);
- transports: {identity, flip} at outw=(0,0) both levels; identity-only at
  every live outw (both levels); T1+T2 passers at (0,0) = {identity, flip}
  (every ε₂=0 non-identity tuple fails T2 — the docstring's hand claim,
  confirmed); f non-constant at outw=(1,0) (grid values {0, 1/2}).

The full first-hand S5 profile reproduces on an independently constructed
instance. **VERIFIED.**

## Item 2: the kill re-derivations (each a lemma, hand proof + machine check)

Space of ε₂≠0 tuples: 8 (ε₁,π₁) × 6 (ε₂,π₂) = **48**; 47 non-flip tuples,
each killed exactly once in the taxonomy below (machine-verified per tuple,
exact arithmetic):

- **Lemma K-σid (σ = id mixed-block failure).** With σ = id, T2 needs a
  single bit-map τ preserving every block. B₁₀ = {(0,1),(0,0)} (present),
  absent {(1,0),(1,1)}. Enumerating the six ε₂≠0 maps, only τ = ((0,1),id),
  t ↦ (t₁, 1−t₂), preserves B₁₀'s present/absent pattern; but it sends
  B₀₁'s present slot (0,1) to (0,0), absent in B₀₁. Hence σ = id is dead.
  (Machine: all 6 σ=id tuples fail at a mixed-parent slot.) ∎
- **Lemma K-τpin (τ pinning).** σ = swap fixes parent (0,0), whose block
  has the single present slot (0,1); T2 forces τ((0,1)) = (0,1). Among the
  six ε₂≠0 maps exactly ((1,1),swap) (τ = swap∘(1,1)) fixes (0,1) — the
  B₀₀ point-match pins τ uniquely. With that τ all blocks match: B₁₀ ↦ B₀₁
  (2-set to 2-set), B₁₁ 3-point τ-invariant (missing mixed slot), B₀₀ point
  fixed — the unique hit. (Machine: the 5 other σ=swap tuples die at the
  B₀₀ point slot.) ∎
- **Lemma K-count (the "D2 point-valued target block" kill).** τ is a
  bijection on t-slots, so a block's count of value-2 slots is a T2
  invariant: #{t: paths(s,t)=2} must equal that of σ(s). X3P counts:
  B₀₀=1, B₁₀=B₀₁=2, B₁₁=3. Any σ moving (0,0) to a 2- or 3-slot block dies
  (1≠2/3); in particular σ ∈ {(1,1),id} and {(1,1),swap} (the flip/complement
  families that swap B₀₀↔B₁₁) would need B₁₁ point-valued — it is 3-point.
  (Machine: 36 tuples die this way, each verified.) ∎
- **Lemma K-samesign (same-sign kill).** X3S (c₂ = −1): at (0,0) both rows
  are constant-forced (m₁ ≡ −3/2 < 0, m₂ ≡ −1 < 0), so B₀₀ is a point at
  the DIAGONAL slot (0,0) — and B₁₀ is also a single-slot block at the same
  diagonal slot (row 2 same-signed forced at (1,0)). For any σ with
  σ(0,0) ∈ {(0,0),(1,0)}: T2 needs τ((0,0)) = (0,0), i.e. π₂(ε₂) = (0,0),
  i.e. ε₂ = 0 — contradiction. The remaining targets (0,1),(1,1) have 3 and
  4 slots → count kill. Hence ZERO ε₂≠0 hits (machine: full and fd, both
  confirmed). Structural gloss: the same-sign point sits at a diagonal
  slot, which no nonzero translation can fix; every anti-signed species
  (S1–S5) has its B₀₀ point at a MIXED slot, which swap∘(1,1) fixes — this
  is precisely why same-sign dies and the anti-signed genus lives. ∎
- Nested-caps control X3N re-derived en passant: B₁₁ = 3-point missing the
  ANTI-DIAGONAL (1,1) (machine 2-set [(0,0),(0,1),(1,0)], matching the
  frozen output), not τ-invariant under the pinned τ, and B₁₀(2) ↛ B₀₁(3);
  zero hits at both levels — the §6 "missing slot anti-diagonal ⟹ dead"
  branch machine-confirmed by my own census.

**VERIFIED** — all four kills are correct, complete (47/47 accounted), and
the unique survivor is exactly the recorded hit.

## Item 3: the T3 mechanism at live outw

Re-derived as an exact lemma: for a fixed flip tuple, T3 is a system of
linear homogeneous equations in the output weights v = (v₁,v₂) (each FD
joint contributes three equations — x-coeff, y-coeff, constant — from
term(s,t; v) = term(σ(s),τ(t); v)); the flip transports at outw v **iff v
lies in the nullspace**. Computed exactly (Gaussian elimination over
Fractions):

- X3P: the 8 constraint pairs include ((1,0),(0,1))↔((0,1),(0,1)) and
  ((1,0),(0,0))↔((0,1),(1,1)) and the B₁₁ pair ((1,1),(0,0))↔((1,1),(1,1));
  the stacked equations include v₂·(−1) = 0 (from −v₂x₁ vs v₂(x₂+2) — the
  mixed-parent pairs read different ambient coordinates) and force
  **nullspace = {0}**: the flip transports ONLY at v = (0,0), i.e. only at
  terminal-constancy. Same for my M5 (equations include −v₂ = 0, then v₁ = 0).
- Machine confirmation: transports = {identity, flip} at outw=(0,0) (both
  levels), identity-only at (1,0),(0,1),(1,1) (both levels), for X3P and M5,
  my census and repo `transports()` agreeing everywhere.
- The recorded first-hand reasoning (which FD pairs force which components)
  is correct except for one narrative slip in the probe docstring — see
  Item 5.

So the S5 transport class is exactly as registered: T2-real at both levels,
transport-level only through terminal-constancy (f non-constant at every
live outw), the S2/S3-σ=swap class. **VERIFIED.**

## Item 4: the open BOTH-CUTTING mixed-block risk (the configuration-T pattern)

Resolved: **the risk is REAL.** My instance **T6**: b1 = (1,1), rows
r1 = (2, 1; −2), r2 = (−1, −2; +2) (anti-signed, in-class, dims1 ≡ 2).
Hand construction, machine-confirmed (my census + repo cross-check agree):

- Both rows strictly cut BOTH mixed parents (roots x₁ = 1 and x₁ = 0 at
  (1,0); x₂ = 1 and x₂ = 0 at (0,1)). Anti-signed rows cutting the same
  coordinate are forced to opposite weight signs, so each mixed block is
  3-point missing a DIAGONAL slot: B₁₀ = {(0,1),(1,0),(1,1)} (missing
  (0,0)), B₀₁ = {(0,1),(1,0),(0,0)} (missing (1,1)) — the two missing
  diagonals are exactly τ-corresponding under swap∘(1,1).
- Both rows strictly cut R₁₁ with chords 2x₁+x₂ = −1 and x₁+2x₂ = −1
  crossing strictly inside R₁₁ at (−1/3,−1/3) (no shared-boundary wedge
  kill): **B₁₁ = ALL-4**, which is τ-invariant under swap∘(1,1).
- B₀₀ = point at the mixed slot (0,1); τ pinned as in K-τpin.
- **Exactly one ε₂≠0 T1+T2 hit at BOTH levels: ((0,0),(1,1),swap,swap)** —
  the same signature tuple as S5.
- NON-EXEMPT per B16's own functions (ratios −1/2, −2, −1 inconsistent —
  not duplicate; not fv; not strict-forced). So this is a genuine
  non-census T2-level escape in the fully-cutting minimal class, NOT in the
  E-8 provisional menu (whose mixed-block entry is pinned to
  one-cut/one-forced): a further genus shape, same grade of miss as
  S2–S5.
- Transport class: the exact T3-nullspace lemma gives **nullspace = {0}**
  (the mixed-parent pairs ((1,0),(1,0))↔((0,1),(1,0)) and
  ((1,0),(0,1))↔((0,1),(0,1)) force v₁ = v₂ = 0); transports = {id, flip}
  at (0,0), identity-only at all live outw (both levels, machine-verified);
  f non-constant at live outw (grid 0..7). So it transports ONLY at
  terminal-constancy — the S2/S3/S5 transport class, NOT a new
  transport-with-non-constant-terminal species.

The structural reason the risk is systematic (not a numeric fluke):
anti-signed + both-cutting forces the mixed blocks into the
3-point-diagonal-missing shape with τ-corresponding missing diagonals
(arrangeable by root ordering), and B₁₁ = all-4 is automatically
τ-invariant — the configuration T2-passes generically whenever the R₁₁
chords cross inside. (B₁₁ shapes that are not τ-invariant die, as X3N
shows.) **VERIFIED** — the open risk is confirmed REAL at the T2 level,
terminal-constancy-only at transport level. Discovery-layer consequence
for the first hand: the E-8 provisional menu needs a BOTH-CUTTING entry
(candidate further species); per protocol this requires first-hand
re-verification before any registration — my instance T6 above is the
pre-registered-style witness.

## Item 5: claim-text defect search

- **The recorded first-hand docstring defect is confirmed exactly as
  recorded.** The probe docstring's row-1-at-(1,0) narrative "FORCED < 0 at
  (1,0) (values −3/2, −13/6)": the masked form m₁|(1,0) is the CONSTANT
  −3/2 (machine: (0,0,−3/2)); the quoted −13/6 is the UNMASKED z₁ at x₂ =
  −2, i.e. the value including the inactive coordinate's contribution —
  precisely the defect E-8 describes. Non-load-bearing: the machinery
  computes masked forms, and all 20/20 verdicts are unaffected. ✓
- **One additional minor narrative defect found (unrecorded, in the frozen
  probe docstring P6):** the "e.g." equation "−v₂x₁ = v₁((2/3)x₂−5/6) as
  forms ⟹ v = 0" is **not an actual T3 constraint of the flip**: the image
  of ((1,0),(0,1)) is ((0,1),(0,1)) (τ fixes (0,1)), giving the true
  constraint −v₂x₁ = v₂(x₂+2); the quoted RHS v₁((2/3)x₂−5/6) would require
  the joint ((0,1),(1,0)), which is ABSENT. The correct B₁₁-pair constraint
  (0 = v₁((2/3)x₂−5/6) + v₂(−x₁+x₂+1), from ((1,1),(0,0))↔((1,1),(1,1)))
  and the two mixed-parent pairs listed in the docstring are all real
  (machine-listed). The conclusion (v = 0) is unaffected. This is a
  one-line garbled example in a frozen pre-registration docstring, not in
  the E-8 record; no machine verdict or registered claim depends on it.
  (Rule-2 grade: demonstrated precisely by the constraint-pair listing —
  a text defect, immaterial.)
- All other E-8 claim-text assertions checked and verified: B₁₁ slot
  witnesses ((−1,−1)→(0,1), (2,−1/2)→(0,0), (−1,3/2)→(1,1)), slot (1,0)
  empty (cap₁ ∩ cap₂ = ∅), chord endpoints and non-interleaving, row-2
  (0,1)-forcing (x₂+2 ∈ [1,4]), (1,0)-cut root x₁ = 0, the "mixed missing
  slot ⟺ τ-invariant" stabilizer fact for 3-point sets, the fd-hit-count
  trick's soundness (zero output ⟹ fd-T3 vacuous), the X3N anti-diagonal
  control, and the FRONTIERS registration line's accuracy.

**PARTIAL** — the recorded defect verified; every load-bearing registered
claim-text assertion verified; one additional minor, immaterial narrative
defect found in the frozen docstring (reported for first-hand adjudication;
it corrects nothing in the E-8 record or the verdicts).

---

## Overall adjudication recommendation (for the first hand)

Every load-bearing assertion of the E-8 finding-111 candidate reproduces
under independent re-derivation: the flagged branch is REAL, the hit
census, kills, exemptions, controls, transport class, and both docstring
defects are as recorded. Recommendation on landing: **ACCEPT and register
finding 111 (S5, the conjugate-cutter)**, with (i) the minor P6-docstring
example correction noted above, and (ii) the BOTH-CUTTING configuration-T
risk now resolved as REAL (my T6 witness) — a candidate further genus
shape requiring first-hand machine re-verification before its own
registration; the E-8 provisional menu line should be extended accordingly.

## Verdict summary

- Item 0 (frozen record + machinery cross-validation): **VERIFIED**
- Item 1 (independent instance, own b1=(1,1/2)/weights): **VERIFIED**
- Item 2 (kill re-derivations: D2 point-valued, σ=id, τ pinning, same-sign):
  **VERIFIED**
- Item 3 (T3 mechanism at live outw): **VERIFIED**
- Item 4 (both-cutting / configuration-T risk): **VERIFIED** — risk REAL
  (T2-level escape, terminal-constancy-only transport; new witness T6)
- Item 5 (claim-text defect search): **PARTIAL** — recorded defect
  verified; one additional immaterial narrative defect found (docstring P6
  "e.g." equation)
