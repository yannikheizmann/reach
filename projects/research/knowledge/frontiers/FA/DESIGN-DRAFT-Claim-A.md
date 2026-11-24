# DESIGN DRAFT — Claim A: walls as canonical, implementation-
# independent function invariants (the escape-classification skeleton)

Written 2026-11-20 (window 8 late). Status: **REGISTERED-DESIGN**
(2026-11-21 — the λ79 second hand REJECT-AND-REPAIR adjudicated; the
§9 dated repair layer at the tail is BINDING and corrects C1–C7;
every PROVISIONAL item below is boxed to its recorded instances). This
draft ASSEMBLES the frozen hand proofs of math/notes/
M005-claimA-v3-{scoping,worklog}.md into the classification
theorem's skeleton, adds the D1/D2 case map's careful re-derivation
(§10 — the worklog's flagged obligation), and integrates the
registered species S1–S5 + the T6 witness (λ62 ACCEPT).

## §0 — Scope, conventions, status labels

- Universe: in-class [2,2,2,1] two-row nets (dims1 ≡ 2), the escape
  census of exp-016 (B16 machinery: T1/T2/T3 certificate levels;
  the flip tuple (ε₁, ε₂, π₁, π₂) with σ(s) = π₁(ε₁⊕s),
  τ(t) = π₂(ε₂⊕t)). Conventions verbatim from the worklog §1
  (masked forms m_{j,s}; blocks B_s: slot → cell dim or None; the
  RECURRING SLIP warnings: expand σ on the tuple's own bits before
  any hand block-match; pure-swap ≠ translation-(1,1); T3 sees FD
  TERMS only).
- Claim A (the registration target): the T2-level ε₂≠0 escape list
  is exactly {census exemptions (form-vanishing, duplicates), D1-
  pattern compound, the anti-signed genus with its species menu},
  and the transport-level refinement: transport with NON-CONSTANT
  terminal holds only for the designated species (§11). Species-
  menu completeness is CONJECTURE-GRADE pending the census (§12).
- Status labels: **[P]** proved hand+machine (recorded), **[P2]**
  proved + second-hand accepted, **[PR]** provisional (witnessed
  instances, audit pending or partial), **[C]** conjecture.

## §1 — The five lemmas (assembled; proofs cited or given)

**Lemma A (corner value). [P]** For every parent s and row j, the
closure of R_s contains points x* with m_{j,s}(x*) = c_j (take
x*_k = −β_k for active k, arbitrary inactive). Hence a strictly
one-signed row at s carries sign = sign of its value at x*; at
mixed parents and at (1,1) that value is c_j; at (0,0) the row is
constant c_j. *Proof:* worklog §2 (the shifted terms vanish at the
anchor; closed convention load-bearing). ∎

**Lemma B (parent-independence of the all-forced pattern). [P]**
If both rows are strictly one-signed at every parent then every
block is the single-2-slot table at t₀ = (sign(c₁), sign(c₂)).
*Proof:* Lemma A at each parent. ∎

**Lemma C (the anti-signed flip characterization). [P]** With both
rows strictly forced everywhere, ε₂≠0 T2-passing tuples exist ⟺
c₁c₂ < 0; then they are exactly the 8 tuples with τ = swap∘(1,1)
(or its ε₁-translates), and σ ∈ {id-fixing, pure-swap} per the
point-match; same-sign c's force ε₂ = 0 (§5 same-sign mechanism).
Machine-checked 29/29 on the designed Variants A/B/S. *Proof:*
scoping Lemma C + worklog §5. ∎

**Lemma D (the (0,0)-column structure). [P]** B₀₀'s 2-set is
T₀ = t₀ ⊕ V, V = span{e_k : c_k = 0} (point / edge / all-4 as
|{k : c_k = 0}| = 0/1/2). *Proof:* worklog §4. ∎

**Lemma E (mixed-cut ⟹ not-(1,1)-forced). [P2]** If a row strictly
cuts a mixed parent (interior root, opposite-signed endpoint
values) it is NOT strictly one-signed on R₁₁. *Proof:* worklog §3
(corner value c_j vs the far value F at the other-active corner);
machine 286 in-class / 334 events / 0 violations; λ59-verified.
The saga (two failed probes of a true lemma) is recorded there. ∎

**Lemma F (τ-stabilizer catalogue). [P]** For affine bit-maps
τ(t) = π₂(ε₂⊕t): translations fix no point; swap∘(1,1) fixes
exactly the mixed points and exchanges (0,0)↔(1,1); a mixed-point
2-set with ε₂≠0 match forces π₂ = swap, ε₂ = (1,1); edge 2-sets
are never swap∘(1,1)-invariant; 3-point 2-sets are invariant
exactly when the missing slot is mixed; same-signed t₀ point-
match forces ε₂ = 0. *Proof:* worklog §5 (case enumeration on 4
points; machine-corroborated). ∎

**Lemma G (corner lemma for far-edge touchers). [P2]** A row
far-edge-touching at mixed parent (1,0) (root at the far interval
endpoint x₁ = 2) has m_{j,(1,1)} = 0 at the R₁₁ corner (2, −β₂);
mirror for (0,1) at (−β₁, 2). *Proof:* λ60 (identity under the
masked-form semantics; 100 seeded + 4 exact corroborations;
first-hand 45/45). Consequence: a far-edge touch at a mixed
parent forces a dim-0 slot on the B₁₁ diagonal — so B₁₁ point
kills far-touching profiles. ∎

**Lemma W (the wedge kill). [P2]** Two rows strictly cutting a
mixed parent at the SAME interior root, both also cutting at
(1,1): the (1,1)-zero-lines both pass through the shared
boundary point of R₁₁'s near edge (identity m_{j,(1,1)}(−β₁, x₂) =
m_{j,(0,1)}(x₂)); transversal lines through a boundary point give
a full-dim wedge plus a point-sized anti-wedge at anti-diagonal
slots ⟹ B₁₁(0,0) ≠ B₁₁(1,1) (2-set breaks); coincident lines ⟹
proportional rows with λ < 0 ⟹ duplicates (B16-exempt; λ60's
correction: ANY λ < 0, machine case λ = −2). The corner extension
(corner-sharing instead of same-root) machine-confirmed (λ60).
*Proof:* worklog §6 + λ60 verification. ∎

## §2 — The registered species (the genus menu; anti-signed, τ =
## swap∘(1,1) pinned unless stated)

Mixed-block shapes (2-sets + dim-1/dim-0 appendages):

1. **POINT** (both rows strictly forced there) — Lemma A slot t₀.
2. **DIAGONAL** ({(0,1),(1,0)} + dim-1 slots at the diagonal) —
   killed at (1,1) by Lemma W. **[P2]**
3. **FAR-EDGE-TOUCHING PAIR** (S3, finding 109 [P2]): τ-conjugate
   under σ = pure swap; forced-with-segment tables; corner lemma
   puts dim-0 slots on the B₁₁ diagonal (T-CORNER) or B₁₁ all-4
   via interior chord crossing (T-CROSS).
4. **SAME-PARENT SAME-CORNER DOUBLE-TOUCHER** (S4, finding 110
   [PR→registered at birth per λ60's 45/45]): σ = id (!); B₁₁
   carries the τ-invariant 3-slot shape
   {(0,1):2,(0,0):0,(1,1):0,(1,0):0}.
5. **CROSS-CONJUGATE ONE-CUT-ONE-FORCED** (S5, finding 111 [P2,
   λ62 ACCEPT]): one row cuts/one forced per mixed parent, blocks
   τ-conjugate under σ = pure swap; B₁₁ 3-point MISSING THE MIXED
   slot (Lemma F's exactly-when-mixed invariance), chords disjoint
   (crossing-outside; the nested-caps control dies — missing slot
   anti-diagonal).
6. **BOTH-CUTTING CONJUGATE** (T6, the λ62 witness [P2]):
   both rows cut BOTH mixed parents, same-coordinate roots; mixed
   blocks 3-point missing τ-corresponding DIAGONAL slots; B₁₁
   all-4 (chords crossing strictly inside); escape tuple
   ((0,0),(1,1),swap,swap); T3-nullspace {0} (the exact T3
   constraint lemma: the mixed-parent joint pairs force v = 0) —
   terminal-constancy-only transport.

B₁₁ shapes: point (S1) / all-4 (S2 CC-X, T6) / corner-dim-0-
diagonal (S3-corner) / 3-point-mixed-missing (S5).

Transport classes (all machine, per-species): S1 — transports
generically with NON-CONSTANT terminal [P2, finding 107]; S4 —
transports at BOTH levels, non-constant terminal [PR→45/45]; S2,
S5, T6 — T2-escape only, transport only through terminal-
constancy [P2]; S3 — σ=swap flips terminal-constancy only, plus
the CORNER-S3 σ=id FD-LEVEL exception (parent-independent FD
table makes fd-T3 trivial; f non-constant at live outw — the
recorded caveat, λ60-corrected) [P2]. The C1-compound class
(D1-pattern): T3-killed for live outputs [P2, λ58].

## §3 — The D1/D2 case map (the classification skeleton's core)

**D1: σ(0,0) = (0,0).** The (0,0)-block must be τ-INVARIANT (the
match maps B₀₀ to itself). By Lemma D the 2-set is T₀ = t₀⊕V:

- **D1a (ε₂ ∈ V, |V| > 0):** the bloom/duplicate factories E-i /
  E-iii (recorded; census-exempt outcomes dominate — the 68/630
  corrected grid: 15 D1-compound + anti-parallel duplicates).
  **[P2]**
- **D1b (ε₂ = (1,1) ⊕ v, v ∈ V; both c ≠ 0 ⟹ ε₂ = (1,1)):** the
  anti-signed genus (Lemma C forces c₁c₂ < 0 whenever the rows are
  all-forced; in general the genus is the menu regime). τ =
  swap∘(1,1) pinned (Lemma F). σ ∈ {id, pure-swap} BOTH first-class
  (the λ60 lesson: never pre-pin σ by genus intuition — S4 is σ=id,
  S3/S5/T6 are σ=swap). The mixed-block menu is §2's list; the
  case map over (σ, the per-parent profiles) must show every
  T2-passing profile lands in the menu: the kills are Lemma W
  (same-root/corner-sharing double cuts), Lemma E (cut-at-mixed
  vs forced-at-(1,1)), the one-cut/one-forced cardinality kill
  under genus-pinned τ (edge 2-sets never τ-invariant, Lemma F) —
  VALID ONLY under the pinned τ (the λ60 correction), the S5
  conjugate escape under σ = swap, and the T6 both-cutting
  escape. REMAINING UNMAPPED REGIMES (conjecture-grade, census-
  designated): partial-bloom profiles with V ≠ ∅ coincidences;
  touching-forced dim-1 symmetric pairs at σ-fixed parents
  (E-iv-adjacent); both-cutting at (1,1) with B₁₁ all-4 under
  σ = id (T6 is σ=swap — the σ=id analogue is unprobed).
- **D1c (same-signed c, both c ≠ 0):** ε₂ = 0 forced (Lemma F
  same-sign point-match) — NO escape. **[P]** Control-verified on
  every species probe.

**D2: σ(0,0) ≠ (0,0).** (The careful re-derivation the worklog
flagged; NEW hand work this draft — PROVISIONAL, for λ79.)

Write s* = σ⁻¹(0,0) ∈ {mixed} (σ(0,0) ∈ {(1,1), mixed}). The match
conditions: B_{σ(s)} = B_s ∘ τ for all s.

- **D2.i (|T₀| = 1, both c_k ≠ 0):** B₀₀ point at t₀ ⟹ B_{σ(00)}
  is POINT-valued (2-set {τ(t₀)}) and B_{s*} is POINT-valued
  (2-set {τ⁻¹(t₀)}).
  (a) If σ(0,0) = (1,1): both rows strictly forced at (1,1). At
  the mixed s*: Lemma A gives point slot t₀, so τ⁻¹(t₀) = t₀ — τ
  FIXES t₀. By Lemma F: t₀ mixed ⟹ τ = swap∘(1,1) and the genus
  is forced (anti-signed); t₀ non-mixed ⟹ ε₂ = 0, dead. So D2.i
  with σ(0,0) = (1,1) lies INSIDE the anti-signed genus with τ
  pinned and B₁₁ point.
  Now the remaining mixed parent s' (with σ(s') mixed): Lemma E
  (contrapositive, B₁₁ point) kills all strict CUTS at s';
  Lemma G (corner lemma) kills far-edge touches (they would force
  B₁₁ dim-0 slots — not point); the forced-with-segment and
  near-edge-touch residues carry dim-1 slots, which under σ(s') =
  s' must pair τ-symmetrically (Lemma F moves them) — a
  measurable coincidence family (census-designated; not hand-
  closed), and under σ(s') = the other mixed parent they must be
  τ-conjugate touch profiles (the S3-σ=swap mechanism) — but S3's
  own B₁₁ carries dim-0/chord structure, contradicting B₁₁ point.
  CONCLUSION: D2.i(σ(00)=(1,1)) closes into S1 (all-forced) PLUS
  the dim-1-symmetric coincidence residue (census-designated).
  [SUPERSEDED 2026-11-20 later same day — see §8 ADDENDUM: the
  residue is hand-killed + machine-corroborated; D2.i = S1 ∪
  exempt (anti-parallel duplicates), exactly.]
  (b) If σ(0,0) is MIXED: B_{σ(00)} point at a mixed parent, and
  B_{(1,1)} = B_{s*∘...} analysis symmetric — the point blocks at
  (0,0), σ(00), s* pin τ via the mixed-point match unless t₀ is
  non-mixed (dead); the remaining case again reduces to the
  genus with point blocks at three parents and the fourth
  constrained exactly as (a). Same closure + residue.
  [Same SUPERSESSION as (a) — §8.]
- **D2.ii (|T₀| = 2, exactly one c_k = 0):** the target block
  B_{σ(00)} must carry an EDGE 2-set (τ(T₀): parallel under
  translations, perpendicular under swap∘(1,1) — Lemma F). This
  is the (E-iv) factory regime (non-touching-forced target
  profiles) — the B16 grid's underexplored family; NOT hand-
  closed; explicitly census-designated with the forced-pair and
  D1-pattern detectors.
- **D2.iii (|T₀| = 4, both c = 0):** constant rows — dead-row
  degeneracy class (census-exempt family; recorded).

**Honest D2 status:** the worklog's earlier "closes every profile
into the all-forced family (S1)" was stated BEFORE S3/S4/T6 and is
SUPERSEDED by this re-derivation: D2.i closes into S1 plus a
dim-1-coincidence residue that is CONJECTURE-GRADE (not hand-
killed), and D2.ii is the open (E-iv) regime. Both residues are
swept by the §4 census plan by design. **[PR]**
[DATED UPDATE 2026-11-20 later same day: the D2.i half of this
paragraph is FURTHER SUPERSEDED by §8 — the residue is killed,
D2.i = S1 ∪ exempt. The D2.ii sentence STANDS. Status: D2.i
**[P]** pending λ79; D2.ii remains **[PR]**/conjecture-grade.]

## §4 — The census plan (the completeness test; preregistered
## before running — NOT yet run)

Designed parameter grid COVERING the regimes past grids missed:
small |w·span| vs |c| (the (E-iv) regime), both-sign c-pairs,
boundary-touching coincidences (near-edge touches; dim-1
symmetric pairs), partial-bloom profiles (V ≠ ∅), both-cutting
under σ = id at (1,1). Contract: exhaustively classify every
T1+T2-passing ε₂≠0 grid hit via a mechanical exemption classifier
extending B16's (form-vanishing, duplicate) with forced-pair,
D1-pattern, genus-species, and D2-residue detectors; pre-register
expected-zero classes (the D2.i residue; σ=id both-cutting);
pre-register the count contract. A hit outside the mapped menu =
a new species (discovery, not failure). Exact Fractions; CPU-only;
the census engine imports the frozen B16 machinery verbatim.

## §5 — The classification theorem (target statement; [C] until
## the census + second hand)

Within the in-class two-row universe, the ε₂≠0 T2-level escape
list is exactly: census exemptions (form-vanishing; duplicates;
dead rows), the D1a compound, the anti-signed genus with mixed-
block menu {point, S3 far-touch pair, S4 double-toucher, S5
conjugate, T6 both-cutting} (the diagonal shape being W-killed),
and the D2 residues (dim-1 coincidence pairs; E-iv edge-factory)
to the extent the census finds them empty or exempts them. The
transport refinement: non-constant-terminal transport ⟺ {S1
(generic), S4} ∪ {corner-S3 fd-level σ=id exception}; all other
escape species transport only through terminal-constancy.

## §6 — Sources (precise)

- Worklog (frozen): math/notes/M005-claimA-v3-worklog.md §1–§13
  (Lemmas A/D/E proofs; §5 stabilizer facts; §6 wedge; §7 CC-X;
  §7.5 S3; §11 λ60; §13 S5).
- Scoping (frozen): math/notes/M005-claimA-v3-scoping.md (Lemmas
  B/C/D statements; the coincidence threats; the census plan).
- Adjudications: CRITIC-PROTOCOL units 78–84 (λ58 E-5; λ59/λ60
  S2/S3/S4; λ61 E-R1 no-knock-on; λ62 S5 + T6 — all ACCEPT).
- Instances (frozen): exp-016 claimA_* probes (X3P, configT,
  configT2, S4a/F1e literals); E-8 discovery layer in the
  exp-016 README.
- This draft's NEW content: the §3 D2 re-derivation (hand;
  PROVISIONAL — boxed to the cited lemmas; the two residues
  honestly marked conjecture-grade and census-swept).

## §7 — Second-hand remit for this draft (λ79; write at launch)

Verify: (i) every cited proof against its source (A, D, E, F, G,
W — any transcription slip is a FLAW); (ii) the NEW D2.i
re-derivation line by line — especially the Lemma A point-slot
identification at mixed s* (τ⁻¹(t₀) = t₀) and the corner-lemma
kill of far-touches under B₁₁ point; (iii) the claim that S3's
τ-conjugate touch profiles cannot coexist with B₁₁ point (the
dim-0/chord contradiction); (iv) hunt the two residues
constructively: a dim-1-symmetric coincidence instance (D2.i) or
an E-iv edge-factory instance (D2.ii) firing = a SUCCESS; (v)
the transport-class table against the frozen probe outputs.
[UPDATE 2026-11-20 same day: (ii)+(iv)-D2.i are now covered by
the §8 ADDENDUM — the residue is hand-killed + machine-
corroborated; λ79 VERIFIES the addendum (its kill branches, its
probe, and its two recorded prediction misses) instead of
hunting. D2.ii (E-iv) remains open for hunting.]

## §8 — DATED ADDENDUM (2026-11-20, later the same day): the
## D2.i residue is hand-KILLED — D2.i = S1 ∪ exempt, exactly

SUPERSEDES: §3's D2.i "dim-1-symmetric coincidence residue"
sentence and §5's "D2 residues" clause (the D2.ii/E-iv clause
STANDS). Machine corroboration: `probe_d2i_closure.py` +
`probe_d2i_output.txt` (this directory; pre-registered docstring;
run 2026-11-20 ~13:30; exact Fractions; exp-015 machinery
verbatim; ~8 constructed instances; seconds). Status: **[P]**
pending the λ79 second hand.

**Statement.** In the in-class universe (both c_j ≠ 0), every
ε₂ ≠ 0 T1+T2-passing tuple with σ(00) ≠ 00 belongs to the
all-forced anti-signed family (S1/E-iv) or an EXEMPT family
(anti-parallel duplicates E-ii; bloom E-i). The §3 D2.i residue
(the dim-1-symmetric coincidence pairs) is EMPTY.

**Proof structure.** The affine σ's with σ(00) ≠ 00 are five
maps: T1 = (01,id), T2 = (10,id), T3 = (11,id) ≡ (11,swap),
Q1 = (01,swap), Q2 = (10,swap).

- **T3/Q1/Q2 (B₁₁ directly point-matched to B₀₀, possibly via
  one conjugation):** the three-pillar argument. (P1) the match
  against B₀₀ ({t₀: 2, else None}) transports ALL-ELSE-NONE —
  B₁₁ is point-valued with NO dim-0/1 slots. (P2) no-contact
  lemma (closed convention): a row vanishing anywhere on R₁₁
  without cutting creates a nonempty dim-0/1 slot at the flipped
  bit — forbidden; so both rows are BOUNDED AWAY FROM 0 on R₁₁.
  (P3) at mixed parents: near-touch needs c_j = 0 (dead);
  far-touch is killed by Lemma G (corner contact on R₁₁
  contradicts P2); cuts are killed by Lemma E against P2. All
  four parents point blocks ⟹ S1 (Lemma C: the τ-pin t₀ mixed,
  c₁c₂ < 0).
- **T1/T2 (one mixed parent point-matched to B₀₀ — pinning τ =
  swap∘(1,1), t₀ mixed; the OTHER mixed parent m and (1,1)
  mutually τ-conjugate, no direct point match):** the slot-set
  argument. (S1) every nonempty slot of B_m has its region
  meeting the shared edge, so the same sign pattern is nonempty
  at (1,1) — slot-sets satisfy slots(B₁₁) = τ(slots(B_m)) ⊇
  slots(B_m), forcing slots(B_m) τ-INVARIANT. (S2) with
  anti-signed near-values, a mixed parent realizes at most
  three ordered patterns along the active coordinate plus
  closed-convention touch overlaps; the τ-invariant slot-sets
  are: {t₀} (all-forced → S1), {t₀,(0,1)} + diagonal pairs.
  The diagonal-pair configurations die pairwise: both-cut gives
  B_m 3-point missing a diagonal, requiring B₁₁ to miss the
  τ-FLIPPED diagonal — but the between-roots segment of the
  shared edge forces the middle pattern nonempty at (1,1)
  (mismatch when chords diverge; all-4 vs 3-point when they
  cross — the A1 probe instance); one-cut-one-forced gives an
  edge 2-set E requiring τ(E) ≠ E geometric (C1); far-touches
  give dim-1 slots whose τ-flipped placement mismatches (B1) —
  EXCEPT the both-far-touch duplicate case where closed-
  convention multi-slot overlaps make the table τ-invariant and
  the rows anti-parallel everywhere (B2: exempt). (S3) the
  coincident-root vertical family survives the match (D1) —
  with rows anti-parallel duplicates at every parent (E-ii
  exempt).

**Machine corroboration — verbatim results + honest misses.**
- F1 (S1 positive control): exactly 8 hits, ALL with the unique
  τ = swap∘(1,1), 6 with σ(00) ≠ 00 — Lemma C's σ-freedom
  machine-checked (prediction CORRECT).
- A1 (strip-cut, chords crossing: B₁₁ all-4), A2 (diverging:
  both 3-point missing the SAME diagonal), A1m (the T2 mirror),
  C1 (one-cut-one-forced), B1 (far-touch + forced): ZERO ε₂≠0
  hits of any kind (predictions CORRECT; stronger than needed).
- B2 (both far-touch) and D1 (coincident verticals): hits EXIST
  — the probe's own "ZERO σ(00)≠00" (B2) and "all σ" (D1)
  predictions MISSED; both hits carry λ = −1 (anti-parallel
  duplicates at every parent — the probe's duplicate flag),
  i.e. E-ii EXEMPT. The closure STATEMENT is confirmed; the
  misses are recorded, not buried. Lesson (for the census
  design): closed-convention touch edges belong to MULTIPLE
  joints (dim-1 overlap slots) — hand block models must include
  them; B2's survival is exactly this.
- D1's hit count: 2 (σ = id and σ = T1 only — the 4-slot
  duplicate tables are τ-invariant but not conjugate to the
  point blocks, killing the other σ's).

**Census implication.** The D2.i sweep (§4) drops from
discovery-hunt to CONFIRMATORY: expected zero NON-EXEMPT D2.i
hits. D2.ii (the E-iv edge-factory, |T₀| = 2) remains the open
census-designated regime.


## §9 DATED REPAIR LAYER (orchestrator, 2026-11-21 — the λ79 second
## hand, REJECT-AND-REPAIR; every catch re-verified FIRST-HAND by the
## orchestrator — hand computation of the σ-structures, the frozen
## probe output read directly, and λ79's verifier re-run clean. NO
## retro-edit of any frozen text above; THIS layer is the registered
## correction, per the P6 precedent.)

**PROMOTION: the draft is REGISTERED-DESIGN as of this layer** (the
mathematical core — the §8 D2.i closure, the lemma corpus, the
transport table, the census design — stands; the defects below are
precise and repaired here). λ79's report:
audits/critique-l79-claimA-design-draft.md; scratch:
audits/scratch-l79/ (verifier re-run by the orchestrator).

**C1 (§8 "five maps" — FALSE; six maps).** The enumeration "T1 =
(01,id), T2 = (10,id), T3 = (11,id) ≡ (11,swap), Q1 = (01,swap),
Q2 = (10,swap)" is wrong: (11,id) and (11,swap) are DISTINCT maps
((11,id): σ(01)=(1,0); (11,swap): σ(01)=(0,1) — the worklog §1
RECURRING-SLIP warning itself says so, and the frozen probe output
FA-level lines 13–14 print the two DIFFERENT maps). There are EIGHT
affine σ's total, SIX with σ(00) ≠ 00: the pillar branch (B₁₁
point-matched to B₀₀, directly or via one conjugation) = T3, (11,swap),
Q1, Q2 — FOUR maps; the free-pair branch (one mixed parent
point-matched to B₀₀; (1,1) and the free mixed parent mutually
τ-conjugate) = T1, T2. **The closure conclusion is UNAFFECTED:**
(11,swap) has σ(1,1) = (0,0), so it belongs to the pillar branch,
whose argument (P1 all-else-None transport; P2 no-contact; P3
per-parent kills) never uses σ's action on the mixed parents — it
covers (11,swap) exactly as it covers T3. The probe docstring
(probe_d2i_closure.py line 15, "the (11) ε₁ collapses id/swap")
repeats the error and is corrected HERE (frozen file, not retro-
edited): there is NO collapse; the (11) ε₁ gives TWO distinct maps.

**C2 (§3 preamble — false for the (1,1) branch).** "Write s* =
σ⁻¹(0,0) ∈ {mixed}" is FALSE for σ(00) = (1,1): for both (11,id) and
(11,swap), σ⁻¹(00) = (1,1) (the corner), not mixed. s* is mixed
only for the four maps with σ(00) mixed. The argument survives
verbatim — Lemma A's corollary applies at (1,1) (the forced sign
there is the corner value c_j's sign; worklog §2 lines 63–66) — and
§3's D2.i is superseded by §8's correct branch split, but the
sentence is corrected here.

**C3 (§3(b) "the fourth constrained exactly as (a)" — WRONG for the
σ(00)=mixed maps).** For T1/T2 the fourth parent (1,1) is NOT
point-constrained at all (σ(1,1) = the FREE mixed parent; B₁₁ is
matched only to B_m — no point block at (1,1)). For Q1/Q2 it is
point-valued only via a ONE-STEP CONJUGATION CHAIN ((1,1) → the
point-block mixed parent), not "exactly as (a)". Both situations
are handled correctly by §8's branch split; the §3(b) sentence is
corrected here.

**C4 (§2 B₁₁-shapes list — the S4 shape omitted).** The list "point
(S1) / all-4 (S2 CC-X, T6) / corner-dim-0-diagonal (S3-corner) /
3-point-mixed-missing (S5)" misses the FIFTH registered shape: S4's
B₁₁ = {(0,1):2, (0,0):0, (1,1):0, (1,0):0} — point-slot + three
dim-0 slots (unit 82 record; the draft's own §2 item 4 prints it).

**C5 (§3 preamble composition — REVERSED notation).** The machinery
semantics (scoping §1 T2: paths(s,t) = paths(σ(s), τ(t))) gives
B_{σ(s)} = B_s ∘ τ⁻¹ as tables — NOT "B_{σ(s)} = B_s ∘ τ" as the
preamble line has it. All downstream slot computations in the draft
are correct under the true semantics (B_{σ(00)} 2-set {τ(t₀)},
B_{s*} 2-set {τ⁻¹(t₀)}); the inline formula is corrected here so the
census engine's implementers do not inherit the reversal.

**C6 (label normalization).** S4's "[PR→registered at birth per
λ60's 45/45]" / "[PR→45/45]" labels are normalized to [P2] (the
second-hand discovery λ60 + first-hand 45/45 verification the same
window, unit 82 — the [P2] bar is met). S5's [P2] checked and
justified (λ60's unit 81 closure).

**C7 (source-completeness — the stabilizer fixed-point census).**
Worklog §5's catalogue does not state explicitly that the two
order-4 swap-maps swap∘(0,1) and swap∘(1,0) fix NO point (needed for
Lemma F's "same-signed t₀ point-match forces ε₂ = 0" to be complete
over all six ε₂ ≠ 0 maps). The two-line enumeration, machine-verified
by λ79 and re-derived by hand by the orchestrator: among the six
ε₂ ≠ 0 maps, ONLY τ = swap∘(1,1) has fixed points (exactly the two
mixed points); the three translations and the two order-4 swaps fix
NO point. Lemma F's statement is correct as transcribed; the census
grade proof carries this enumeration.

**CONSTRUCTIVE REGISTRATIONS (λ79's R1/R2/R3 — all machine legs
re-run first-hand by the orchestrator; verifier clean):**

**R1 — the D2.ii regime is NON-EMPTY: the W1 calibration instance.**
b1 = (1,1); row 1 = ((−1,−1); +7) (strictly forced + at (0,0),
(1,0), (0,1) and strictly positive on all of R₁₁); row 2 =
((1,−1); 0) (c₂ = 0 ⟹ |T₀| = 2, T₀ = {(1,0),(1,1)}; bloom at
(0,0); near-touch at both mixed parents; strictly cuts R₁₁ along
x₁ = x₂). Blocks (machine == hand): B₀₀ = {(1,0):2,(1,1):2};
B₁₀ = {(1,0):1,(1,1):2}; B₀₁ = {(1,0):2,(1,1):1}; B₁₁ =
{(1,0):2,(1,1):2} (clean edge 2-set). PASSES T1+T2 with ε₂ ≠ 0,
σ(00) = (1,1) ≠ 00, |T₀| = 2 — a NON-EXEMPT D2.ii instance (row 2
live weights; not a duplicate; not strict-forced). Machine: exactly
TWO ε₂≠0 hits — the D2.ii hit plus the known D1a pure-swap
realization ((0,0),swap,(0,1),id) (not new). CONSEQUENCES, BINDING
ON THE §4 CENSUS: (a) D2.ii STAYS OPEN and census-designated (the
§5 theorem's "to the extent the census finds them empty" clause is
load-bearing for D2.ii); (b) the census classifier's D1-pattern
detector must be PROFILE-BASED (bloom + forced-with-segment row
profiles), NOT σ(00)-based — W1's profiles are compound-like while
its σ(00) ≠ 00, so a σ(00)-boxed detector would MISS it; (c) W1 is
PRE-REGISTERED as the D2.ii calibration instance (a known-answer
control in the census battery); (d) the scoping note's Lemma-D D2
parenthetical ("forcing both rows non-touching-forced at σ(00)")
is TOO NARROW — this draft's weaker phrasing ("must carry an EDGE
2-set") is the correct one; a CUTTING row at the target block is
admissible.

**R2 — the σ=id both-cutting regime is CLOSED (hand + machine).**
Hand: any net whose both rows strictly cut both mixed parents has
each mixed block 3-point missing a DIAGONAL slot; a 3-point 2-set is
τ-invariant only when the missing slot is MIXED (Lemma F) — a
diagonal-missing block is NEVER τ-invariant, so under σ = id (which
forces EVERY block invariant under one ε₂≠0 τ) the regime is dead.
Machine corroboration: the λ62 T6 rows give exactly the one recorded
hit (reproduced) and ZERO σ=id hits; a fresh both-cutting instance
(different root ordering, different missing diagonals) gives ZERO
ε₂≠0 hits of any kind. The second reading of "both-cutting at (1,1)
with B₁₁ all-4 under σ = id" (rows forced at the mixed parents,
both cutting only (1,1)) is the REGISTERED S2/CC-X species (finding
108; its σ=id hit machine-recorded in worklog §7) — either reading
is closed. The §3 "unprobed" marker is superseded.

**R3 — the §8 D2.i closure VERIFIED (and its scope sharpened).**
The three-pillar argument (P1/P2/P3) is sound — hand-verified by
λ79, including P2's no-contact lemma (B₀₀ exactly {t₀: 2, else
empty}; the closed convention is load-bearing) — and the T1/T2
slot-set argument is sound (slots(B₁₁) ⊇ slots(B_m) via the shared
edge; T2 forces τ-invariance; the survivors {t₀}→S1 and all-4→
B2/D1-type are both forced into duplicates). The anti-parallel
duplicate disposition is NECESSITY, not the probe instances'
accident: root coincidence forces w₂₁/w₁₁ = c₂/c₁ = λ < 0 with the
full (w₁,w₂,c) triple proportional — GLOBAL anti-parallel, E-ii.
The frozen probe re-ran byte-identical (λ79; the F1 block read
directly by the orchestrator: 8 hits, unique τ = swap∘(1,1), SIX
with σ(00) ≠ 00 — Lemma C's σ-freedom machine-checked).

**CENSUS-LAUNCH STATE:** the §4 census is LAUNCHABLE as of this
layer, WITH the two amendments bound into its prereg at freeze
time: (1) the profile-based D1-pattern detector (R1(b)); (2) the
W1 calibration instance pre-registered (R1(c)); plus the §5
coverage sharpenings (the W1 sub-family — opposite-sign weights on
the zero-bias row — as a NAMED firing cell on the §4 grid, not just
swept; the multi-joint touch-overlap build requirement). The census
takes its own prereg + serial queue slot + second hand per the
standing discipline.
