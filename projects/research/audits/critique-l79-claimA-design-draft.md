# Critique λ79 — UNIT 98: the Claim-A DESIGN DRAFT second hand (DRAFT at commit bd0a50f)

Auditor: λ79 (independent adversarial second hand, fresh session). Date: 2026-11-21.
Remit: knowledge/CRITIC-PROTOCOL.md:4873–4922 (verified first-hand at exactly those
lines). Target: knowledge/frontiers/FA/DESIGN-DRAFT-Claim-A.md at commit bd0a50f
(= HEAD; the staged prompt's dec8c61 is stale — the draft gained the §8 dated
addendum). Math-draft audit, rule 7: a FLAW = precise counterexample or citation
slip. Scratch: audits/scratch-l79/. This file written INCREMENTALLY per the
continuation instruction (skeleton first, refinements appended below).

## VERDICT (see final section for the audited version)

REJECT-AND-REPAIR (drafted after analysis; machine legs re-run first-hand this
session — see "Machine verification" below). The draft's mathematical CORE is
sound (the §8 D2.i closure is correct; lemmas A–G/W are faithfully transcribed
with correct status labels; the transport table matches the frozen records),
but it carries four precise defects that must be repaired before DRAFT →
REGISTERED-DESIGN promotion, plus one constructive SUCCESS (a hand-built,
machine-verified D2.ii instance — the open regime is confirmed non-empty of
non-exempt T2-passers, vindicating the draft's refusal to close it and
sharpening the census classifier requirement).

## CATCHES (precise; each with first-hand evidence)

**C1 (FLAW, citation-slip-grade, in §8's load-bearing enumeration): "five maps"
is false — there are SIX affine σ's with σ(00) ≠ 00.** Draft §8 "Proof
structure": "The affine σ's with σ(00) ≠ 00 are five maps: T1 = (01,id), T2 =
(10,id), T3 = (11,id) ≡ (11,swap), Q1 = (01,swap), Q2 = (10,swap)." The
claimed congruence "(11,id) ≡ (11,swap)" is FALSE: (11,id) is the (1,1)-
translation (σ: 00↔11, 01↔10; order 2, exchanges the mixed parents), while
(11,swap) is swap∘(1,1) (fixes BOTH mixed points, swaps 00↔11; order 2) —
distinct maps, differing at every mixed parent. The worklog §1 RECURRING-SLIP
warning itself states these two are different. Decisive first-hand evidence
(two independent legs): (1) the draft's own frozen probe output
(FA/probe_d2i_output.txt, F1 block, lines 7–14) records SIX hits with
σ(00)≠00, each with a printed σ map, and the two ε₁=(1,1) entries print
DIFFERENT maps (hit line 13: σ(01)=(1,0); hit line 14: σ(01)=(0,1)); (2)
my own exact enumeration (scratch-l79/l79_verify-output.txt, section (b)):
8 distinct affine maps total, SIX with σ(00)≠00, the two ε₁=(1,1) maps
listed separately (one fixes both mixed parents, the other exchanges them).
The probe docstring repeats the error
("(the (11) ε₁ collapses id/swap)", probe_d2i_closure.py line 15). Immaterial
to the closure CONCLUSION: the sixth map (11,swap) has σ(00)=(1,1), so it
belongs to the T3/Q1/Q2 pillar branch, whose argument (P1 all-else-None
transport; P2 no-contact; P3 per-parent near-touch/far-touch/cut kills) never
uses σ's action on the mixed parents — so it covers (11,swap) exactly as it
covers T3. Repair: correct the enumeration to six maps / four pillar-branch
maps (T3, (11,swap), Q1, Q2) and two free-pair-branch maps (T1, T2); fix the
docstring in a dated layer (frozen docstrings are corrected by dated layer,
per the P6 precedent in the λ62 report, Item 5).

**C2 (FLAW, in §3's preamble — SUPERSEDED text but still a false statement in
the draft): "Write s* = σ⁻¹(0,0) ∈ {mixed}" is false for the σ(00)=(1,1)
branch.** For σ = (11,id) or (11,swap), σ⁻¹(00) = (1,1), not mixed; s* is
mixed only for the four maps with σ(00) mixed. §3's case (a) then says "At the
mixed s*: Lemma A gives point slot t₀" — for σ(00)=(1,1) the parent in
question is (1,1), not a mixed parent. The argument survives verbatim (Lemma
A's corollary applies at (1,1): forced sign there is the corner value c_j's
sign, worklog §2 lines 63–66), and §3's D2.i is superseded by §8's branch
split (which does not repeat the error), but the false preamble sentence must
be corrected before registration since §3 remains in the draft with only a
partial supersession marker on the conclusion, not the preamble.

**C3 (defect, §3(b)): "the fourth constrained exactly as (a)" is wrong for the
σ(00)=mixed maps.** For T1/T2/Q1/Q2 the fourth parent (1,1) is NOT
point-constrained (as it is in case (a)): for T1/T2 it is τ-conjugate to the
FREE mixed parent (no point block at (1,1) at all — B₁₁ is matched only to
B_m); for Q1/Q2 it is point-valued only via a one-step conjugation chain.
§3(b)'s claim that the analysis "reduces to the genus with point blocks at
three parents and the fourth constrained exactly as (a)" does not match
either situation. Again superseded in substance by §8's correct branch split
(T1/T2 = the slot-set argument on the free pair; Q1/Q2 = the pillar branch),
but the §3 sentence is false as written and needs a dated correction.

**C4 (minor defect, §2's B₁₁-shapes summary line): the S4 B₁₁ shape is
omitted.** Draft line 127–128 lists B₁₁ shapes: "point (S1) / all-4 (S2 CC-X,
T6) / corner-dim-0-diagonal (S3-corner) / 3-point-mixed-missing (S5)" — the
registered S4 shape B₁₁ = {(0,1):2,(0,0):0,(1,1):0,(1,0):0} (unit 82 record,
CRITIC-PROTOCOL lines 3782–3784; the draft's own §2 item 4 prints it) is a
FIFTH shape (point-slot + three dim-0 slots) absent from the list.

**C5 (notation remark, §3 preamble, non-FLAW): the inline composition "The
match conditions: B_{σ(s)} = B_s ∘ τ" is reversed under literal function
composition.** The machinery semantics (scoping §1 line 56–57; the probe's t12,
probe_d2i_closure.py lines 126–136) is paths(s,t) = paths(σ(s),τ(t)), i.e.
B_{σ(s)} = B_s∘τ⁻¹ as tables. All downstream slot computations in the draft
are correct under the true semantics (B_{σ(00)} 2-set {τ(t₀)}, B_{s*} 2-set
{τ⁻¹(t₀)} — both verified by direct computation from the T2 condition), so
this is a notation slip only, but it should be fixed to avoid propagating the
composition-reversal to the census engine's implementers.

**C6 (labeling inconsistencies, non-FLAW):** (a) §2 item 4 and the transport
table label S4 "[PR→registered at birth per λ60's 45/45]" / "[PR→45/45]" — S4
meets the [P2] bar (second-hand discovery λ60 + first-hand 45/45 verification
the same window, unit 82); the label should be normalized to [P2] or the
notation defined. (b) The §2 species-2 line "DIAGONAL ... **[P2]**" — the
wedge kill was λ60-verified (unit 81 closure, "verified the standing kills
(wedge kill + its CORNER extension ...)"), so [P2] is justified; no change
needed, recorded here as checked.

**C7 (source-completeness note, non-FLAW): worklog §5's stabilizer catalogue
does not explicitly state that the two order-4 swap-maps swap∘(0,1) and
swap∘(1,0) fix NO point** — needed for Lemma F's "same-signed t₀ point-match
forces ε₂ = 0" to be complete over all six ε₂≠0 maps. I verified by exact enumeration
(scratch-l79/l79_verify-output.txt, section (c)): across all six ε₂≠0
maps, ONLY τ = swap∘(1,1) has fixed points (exactly the two mixed
points); the two order-4 swaps — like the three translations — fix NO
point, so the claim is TRUE; the draft's Lemma F statement is correct as
transcribed, but the census-grade proof should add the two-line
enumeration.

## CONSTRUCTIVE RESULTS (remit iii)

**R1 (SUCCESS, D2.ii hunt — remit iii(b)): a hand-built, machine-verified
non-exempt D2.ii instance.** Instance W1: b1 = (1,1); row 1 = ((−1,−1); +7)
[strictly forced + at (0,0),(1,0),(0,1) AND strictly positive on all of R₁₁:
5−x₁−x₂ ≥ 1]; row 2 = ((1,−1); 0) [c₂ = 0 ⟹ |T₀| = 2, T₀ = {(1,0),(1,1)};
bloom at (0,0); near-touch at both mixed parents (roots at the near
endpoints, forced by c₂=0); strictly cuts R₁₁ along the diagonal x₁=x₂].
Hand-derived blocks: B₀₀ = {(1,0):2,(1,1):2}; B₁₀ = {(1,1):2,(1,0):1};
B₀₁ = {(1,0):2,(1,1):1}; B₁₁ = {(1,1):2,(1,0):2} (clean edge 2-set, row 2
cutting, row 1 strictly signed — a shape the scoping's D2 parenthetical
"forcing both rows non-touching-forced at σ(00)" wrongly excludes: a CUTTING
row at the target block is admissible). The tuple ((1,1),id,(0,1),id) — σ =
(1,1)-translation, τ = (0,1)-translation (the unique ε₂≠0 stabilizer of the
bit-2 edge T₀) — passes T1+T2 with ε₂ ≠ 0, σ(00) = (1,1) ≠ 00, |T₀| = 2.
Machine-verified first-hand with the frozen machinery (scratch-l79/
l79_verify.py, output l79_verify-output.txt, section (d)): in-class ✓;
all four machine block tables EXACTLY equal the hand tables above (B₀₀ =
{(1,0):2,(1,1):2}; B₁₀ = {(1,0):1,(1,1):2}; B₀₁ = {(1,0):2,(1,1):1};
B₁₁ = {(1,0):2,(1,1):2}); |T₀| = 2 ✓; duplicate λ: None ✓; exactly TWO
ε₂≠0 T1+T2 hits: the predicted D2.ii hit ((1,1),id,(0,1),id) (σ =
(1,1)-translation, σ(00)=(1,1)) AND a second hit ((0,0),swap,(0,1),id) —
the PURE-SWAP realization with σ(00)=(0,0), which is a D1a-family hit
(ε₂ = (0,1) ∈ V = span{e₂}, the registered bloom/compound factory) and
so is NOT new — the D2 realization is the new bit. NOT exempt: row 2 is not
form-vanishing (live weights), not a duplicate (c₂=0 vs c₁=7), not
strict-forced (the touches/cut). Consequences: (a) the draft's §3 D2.ii
status — "NOT hand-closed; explicitly census-designated" — is CORRECT and
must stay open (the regime is non-empty of non-exempt T2-passers; the §5
theorem's "to the extent the census finds them empty" clause is load-bearing
for D2.ii); (b) the §4 census classifier's "D1-pattern" detector must be
PROFILE-based (bloom + forced-with-segment rows), not σ(00)-based — W1's row
profiles are compound-like (bloom at (0,0) + segment profiles) while its
σ(00) ≠ 00, so a σ(00)-boxed compound detector would MISS it; W1 should be
added to the census contract as the D2.ii calibration instance. Note: W1 also
shows the scoping note's Lemma-D D2 parenthetical (scoping lines 119–122,
"forcing both rows non-touching-forced at σ(00)") is too narrow — the draft's
own weaker phrasing ("must carry an EDGE 2-set") is the correct one.

**R2 (STRENGTHENING, remit iii(c) — σ=id both-cutting): the regime is
hand-closed at T2 by Lemma F; corroborated by machine on T6 and one fresh
instance.** Machine (scratch output, section (e)): the λ62 T6 rows give
exactly 1 ε₂≠0 hit = ((0,0),(1,1),swap,swap) (reproducing the frozen λ62
record) and ZERO σ=id hits; a fresh both-cutting instance (rows
((−1,0);+1),((1,2);−2), b1=(1,1) — different root ordering, different
missing diagonals) gives ZERO ε₂≠0 hits of any kind. Hand closure: any net
whose BOTH rows strictly cut BOTH mixed parents has each mixed block
3-point missing a DIAGONAL slot (near pattern t₀; far pattern with both
bits flipped; exactly one middle pattern — the two between-root patterns
are complementary so exactly one is realized), and a 3-point 2-set is
τ-invariant only when the missing slot is MIXED (Lemma F / worklog §5
line 116–117). Under σ = id, T2 forces EVERY block invariant under one
ε₂≠0 τ; the mixed blocks are 3-point missing diagonal ⟹ never τ-invariant
⟹ σ = id is dead for every both-cutting-mixed-parents net. (The draft
calls this regime "unprobed", §3 line 165–166; it closes by pure Lemma-F
reasoning.) Note the draft's phrase "both-cutting at (1,1) with B₁₁ all-4
under σ = id" has a second reading — rows forced at the mixed parents but
both cutting only (1,1) — which is exactly the REGISTERED S2/CC-X species
(finding 108; its σ=id hit ((0,0),(1,1),id,swap) is machine-recorded in
worklog §7), so under that reading the regime is not unmapped at all.
Either reading is now closed.

**R3 (D2.i addendum verification — remit iii(a)): VERIFIED.** (Details in the
"(iii)(a)" section below; summary: the three-pillar argument (P1/P2/P3) is
hand-verified sound — P2's no-contact lemma holds because B₀₀ is exactly
{t₀:2, else empty} (constant nonzero rows), the match transports all-else-
EMPTY, and any zero of either row on the closed R₁₁ creates a nonempty
non-t₀ slot (closed convention load-bearing); the slot-set argument for the
T1/T2 branch is sound — every nonempty slot at the free mixed parent m has
its region meeting the shared edge (masked forms at m are x₂-free), so
slots(B₁₁) ⊇ slots(B_m), and T2 gives slots(B₁₁) = τ(slots(B_m)), forcing
τ-invariance; the surviving τ-invariant slot-set families are exactly
{t₀} (→S1) and all-4 (→ both-far-touch B2-type or coincident-interior-root
D1-type), and BOTH survivors are forced into duplicates: the (1,1) zero-lines
of both rows pass through the shared corner (2,−β₂) resp. the shared near-edge
point (r,−β₂); if transversal, the wedge lemma kills the required table; if
coincident, the root coincidence forces w₂₁/w₁₁ = c₂/c₁ = λ < 0 with the
full (w₁,w₂,c) triple proportional — GLOBAL anti-parallel duplicates, E-ii.
The "anti-parallel everywhere" disposition is thus NECESSITY, not just the
probe instance's accident. The probe re-ran first-hand: byte-identical to
FA/probe_d2i_output.txt. The two recorded prediction misses (B2, D1) and the
λ=−1 duplicate disposition are exactly as recorded; F1's 8 hits / unique
τ=swap∘(1,1) / 6 with σ(00)≠00 confirmed — Lemma C's σ-freedom
machine-checked.)

## REMIT POINT STATUS

- (i) Transcription audit of Lemmas A,B,C,D,E,F,G,W + status labels: DONE —
  all statements verified against worklog §2–§6/§11, scoping §2, unit 80/81/82
  closures, λ62 report; all [P2] labels have recorded second hands (E→λ59,
  G/W→λ60, S5/T6→λ62, finding 107→λ58); one source-completeness note (C7).
  Details in section "(i)" below.
- (ii) D2 re-derivation line by line: DONE — the load-bearing steps are all
  correct (Lemma-A point-slot pinning, Lemma-F dichotomy — verified against
  all six ε₂≠0 maps, Lemma-G corner kill under B₁₁ point, S3-type exclusion);
  defects C2/C3/C5 in the superseded §3 text; the §8 replacement is sound.
- (iii)(a) Addendum verification: DONE (R3). (b) D2.ii hunt: DONE — SUCCESS
  (R1, instance W1). (c) σ=id both-cutting: DONE — hand-closed (R2).
- (iv) Transport-class table vs frozen probe outputs: DONE — every line
  matches (S1 generic non-constant [λ58/finding 107]; S4 both levels all four
  outw, non-constant at live (0,1),(1,1) [unit 82]; S2/S5/T6
  terminal-constancy only [worklog §7/§13; λ62 Items 3–4]; S3 σ=swap
  terminal-constancy only + the corner-S3 σ=id FD-level exception at live
  (0,1),(1,1) [unit 81 closure]; C1-compound T3-killed for live outputs
  [λ58/worklog §8]). No discrepancy.
- (v) Census-plan coverage read: DONE — see section "(v)" below; one cell
  needs an explicit grid axis (W1-type: exactly one c_k = 0 with row 2
  two-signed weights of OPPOSITE signs across coordinates, which is what
  makes the B₁₁ clean edge reachable — a same-sign w₂ would keep B₁₀/B₀₁
  face-slots mismatched; the §4 axes as written cover V≠∅ but the W1
  sub-family is the one that actually fires, so it should be a named grid
  cell, not just swept).

## FINAL ADJUDICATION RECOMMENDATION

REJECT-AND-REPAIR: the four defects (C1–C4; C5–C7 as cleanups) are precise,
none touches the classification's correctness (the §8 closure, the lemma
corpus, the transport table, and the census design all stand; C1 is covered
by the surviving branch argument but is a false enumeration in a frozen
addendum and must be dated-layer corrected exactly like the P6 precedent),
and the constructive legs strengthen the draft (R1 calibrates the census
classifier; R2 closes a regime the draft left open). On repair of C1–C5 the
draft should promote DRAFT → REGISTERED-DESIGN and the §4 census becomes
launchable with two amendments: the profile-based D1-pattern detector (R1)
and the W1 calibration instance pre-registered.

---

## DETAIL SECTIONS (appended incrementally)

### (i) Transcription audit — per-lemma findings

Verified line-by-line against: math/notes/M005-claimA-v3-worklog.md (§1–§13),
math/notes/M005-claimA-v3-scoping.md (§0–§2), CRITIC-PROTOCOL units 80–84
closures (lines 3673–3686, 3750–3798, 3847–3873, 3875–3897), and
audits/critique-l62-finding111.md (Items 0–5).

- **Lemma A [P]** (draft lines 35–41): matches worklog §2 (lines 56–66)
  exactly, including the closed-convention load-bearing note and the (0,0)
  constant case. VERIFIED. [P] justified: hand proof written + machine
  corroboration recorded in the worklog §3 census context.
- **Lemma B [P]** (43–46): matches scoping §2 (lines 96–100); proof "Lemma A
  at each parent" is the scoping's own "(by A1)" argument. VERIFIED.
- **Lemma C [P]** (48–54): statement matches scoping §2 Lemma C (102–111)
  including the 8-tuple structure ({(ε₁,π₁)} × τ = swap∘(1,1)) and the
  same-sign ε₂=0 mechanism; the "29/29" machine record is the scoping's own
  citation (round-2, audits/exp016-E4-antisigned-pair). One wording nit: the
  parenthetical "(or its ε₁-translates)" is loose (the 8 tuples vary (ε₁,π₁),
  and τ is the single map swap∘(1,1); "σ-translates" would be accurate) —
  not a math error. VERIFIED. (Label note: Lemma C is arguably [P2] via
  λ58/finding 107's ACCEPT — the weaker [P] label is permissible.)
- **Lemma D [P]** (56–58): matches worklog §4 (98–103) exactly (T₀ = t₀⊕V;
  point/edge/all-4). VERIFIED.
- **Lemma E [P2]** (60–65): matches worklog §3 (70–94) including the saga;
  second hand λ59 recorded ("Lemma E verified", unit 80 closure line 3676).
  [P2] justified. VERIFIED.
- **Lemma F [P]** (67–74): matches worklog §5 (105–119) item for item
  (translations fix no point; swap∘(1,1) fixes mixed, exchanges 00↔11;
  mixed-point match pins π₂=swap, ε₂=(1,1); edge 2-sets never
  swap∘(1,1)-invariant; 3-point invariant iff missing slot mixed; same-sign
  point-match forces ε₂=0). See C7 for the one completeness gap in the SOURCE
  (order-4 swap-maps fix no point — machine-verified here). VERIFIED.
- **Lemma G [P2]** (76–83): matches the λ60 corner lemma exactly (unit 81
  closure lines 3752–3754: far-edge touch at (1,0) ⟹ m_{j,(1,1)}(2,−β₂)=0;
  100 seeded + 4 exact, then 45/45). VERIFIED.
- **Lemma W [P2]** (85–95): matches worklog §6 (121–154) INCLUDING both
  λ60 corrections (any λ<0 proportional rows; one-cut kill valid only under
  genus-pinned τ — both dated markers present in the worklog) and the
  corner extension (λ60-verified, unit 81 closure line 3763 area / worklog
  §11 lines 399–401). VERIFIED.

No transcription slip found in any lemma. All [P2] labels have recorded
second hands; no [P2] is unrecorded (the remit's flaw condition is not
triggered anywhere).

### (ii) The D2 re-derivation — line-by-line (draft §3 + §8)

Verified by hand from the pinned conventions (worklog §1) with exact
arithmetic spot-checks:

1. **The five/six-map enumeration (§8)** — see C1. The branch taxonomy itself
   is otherwise correct and COMPLETE over the true six maps: pillar branch
   (B₁₁ point-matched directly or via one conjugation) = T3, (11,swap), Q1,
   Q2; free-pair branch (one mixed parent point-matched to B₀₀; the other
   mixed parent m and (1,1) mutually τ-conjugate) = T1, T2. I verified each
   map's σ-orbit structure by direct computation (scratch output).
2. **Lemma-A point-slot identification / τ pinning**: at any parent whose
   block is the transported B₀₀ table ({t₀:2, else EMPTY}), the rows are
   strictly one-signed there (a zero on the closed region would create a
   nonempty non-t₀ slot), so by the Lemma-A corollary the 2-set slot is t₀;
   hence τ(t₀)=t₀ / τ⁻¹(t₀)=t₀ (both directions used, both correct under the
   machinery semantics). The draft's §3 slot labels {τ(t₀)} / {τ⁻¹(t₀)} are
   CORRECT under paths(s,t)=paths(σ(s),τ(t)) — the inline composition
   notation is the only defect (C5). The pinning dichotomy (t₀ mixed ⟹ τ =
   swap∘(1,1), the unique ε₂≠0 fixer of a mixed point; t₀ diagonal ⟹ dead,
   since translations and both order-4 swaps fix no point — machine-checked)
   is correct. VERIFIED with C2/C5 noted.
3. **Lemma-G corner kill under B₁₁ point**: a far-edge touch at a mixed
   parent puts a zero at an R₁₁ corner (Lemma G), i.e. a zero ON R₁₁,
   contradicting the transported all-else-EMPTY B₁₁ table (P2). VERIFIED.
4. **S3-type exclusion**: S3's touch profiles at σ-exchanged mixed parents
   are τ-conjugate forced-with-segment tables whose B₁₁ realization carries
   dim-0 corner slots (T-CORNER) or an interior-chord all-4 (T-CROSS) — both
   contradict the point-valued (all-else-EMPTY) B₁₁. VERIFIED. (In the
   free-pair branch the analogous exclusion is the slot-set argument's
   B1/far-touch case.)
5. **The honest-residue conclusion (§3) and its §8 supersession**: §3's
   residue (dim-1-symmetric coincidence pairs at σ-fixed mixed parents)
   is correctly superseded by §8's slot-set argument, which kills it:
   every nonempty slot at the free mixed parent m has region meeting the
   shared edge (the masked forms there are independent of the inactive
   coordinate — the same identity Lemma W uses), so slots(B₁₁) ⊇ slots(B_m),
   while T2 demands slots(B₁₁) = τ(slots(B_m)) — bijection ⟹ slots(B_m) is
   τ-INVARIANT. Enumerating the realizable τ-invariant slot-sets (t₀ is
   always present via the near endpoint; near-touch needs c_j=0, dead;
   ≤3 ordered patterns + closed-convention overlaps): {t₀} (all-forced →
   S1) or all-4 (both-far-touch B2-type / coincident-interior-root
   D1-type). One-cut-one-forced and single-far-touch give non-invariant
   edge-type slot-sets — dead (probe C1/B1 confirm zero hits); both-cut
   with distinct roots gives a 3-point set missing a diagonal — not
   τ-invariant, dead (probe A1/A2/A1m confirm; the direct mismatch reading
   in §8 — the between-roots shared-edge segment forces the middle pattern
   nonempty at (1,1) — is the same kill stated geometrically). The all-4
   survivors: transversal (1,1) zero-lines through the shared point die by
   the wedge lemma's table mismatch; coincident lines force w₂,₁/w₁,₁ =
   c₂/c₁ = λ < 0 across the full row triples — global anti-parallel
   duplicates (E-ii). Necessity verified by hand (the root-coincidence
   ratio argument); the probe's B2/D1 hits carry λ = −1 exactly as the
   argument predicts. The two prediction misses are honestly recorded in
   §8 (not buried) — process-clean. VERIFIED.

### (iii)(a) Addendum verification — probe leg

Re-ran FA/probe_d2i_closure.py first-hand this session
(audits/scratch-l79/probe_d2i_closure-rerun-l79.txt): output byte-identical
to FA/probe_d2i_output.txt (diff clean). Verified against the §8 text: F1 =
8 hits, all τ = swap∘(1,1) (ε₂=(1,1), π₂=swap in every hit line), 6 with
σ(00)≠00 ✓; A1/A2/A1m/B1/C1 = zero ε₂≠0 hits ✓; B2 = 2 hits, 1 with
σ(00)≠00, duplicate λ=−1 ✓; D1 = 2 hits (σ=id and σ=(0,1)-translation),
λ=−1 ✓; blocks as §8's narrative requires. The addendum's closure step
(the five-branch → genus/exempt conclusion) is sound per (ii)5 above, with
C1's enumeration correction the only repair needed. Status label "[P]
pending the λ79 second hand" — this audit supplies that second hand for the
mathematical content; the C1 correction must land (dated layer) before the
label finalizes.

### (iv) Transport-class table (draft §2 tail, lines 130–138)

Checked line by line against the frozen records:
- S1 generic non-constant-terminal [P2, finding 107]: worklog §6 S1 record
  (integer witness, f ∈ [3,5]; live outw) + λ58 ACCEPT (units 78/79). ✓
- S4 both levels, non-constant at live (0,1),(1,1), f≡0 at (0,0),(1,0)
  (output-dead): unit 82 record (CRITIC lines 3784–3788). ✓
- S2/S5/T6 T2-escape only, transport via terminal-constancy only: worklog §7
  (CC-X: outw=(0,0) only among live... precisely: flip transports only at
  (0,0); identity-only at (1,0),(0,1),(1,1)), worklog §13 / λ62 Item 3 (S5:
  T3-nullspace {0}), λ62 Item 4 (T6: nullspace {0}). ✓
- S3 σ=swap terminal-constancy only (T-CROSS: (0,0); T-CORNER: (0,0) +
  output-dead (1,0)) + the corner-S3 σ=id FD-level exception at live
  (0,1),(1,1) with f non-constant (max 3/2): unit 81 closure (λ60
  corrections ii). ✓
- C1-compound T3-killed for live outputs [P2, λ58]: worklog §8 (8 C1 hits,
  T3-killed). ✓
No discrepancy with any frozen probe output.

### (v) Census-plan prereg (§4) — adversarial coverage read

The three unmapped regimes named in §3 (E-iv small-|w·span|; dim-1 symmetric
pairs; σ=id both-cutting) map to §4's axes: small-|w·span|-vs-|c| ✓ (scoping
§3's own axis); boundary-touching coincidences (near-edge touches; dim-1
symmetric pairs) ✓; both-cutting under σ=id ✓. Partial-bloom V≠∅ ✓. Named
uncovered/sharpened cells:
1. **The W1 sub-family (from R1)**: exactly one c_k = 0 with the zero-bias
   row's two weights of OPPOSITE signs (w₂₁>0, w₂₂<0 up to mirror) — the
   sign opposition is exactly what aligns the mixed-parent face-slots with
   the τ-flip so the free pair matches; same-sign w₂ keeps the tables
   mismatched (I verified both signs by hand). The §4 axes cover V≠∅
   generically but should NAME this sub-family as the firing cell (it is
   the D2.ii live wire) and pre-register W1 as the calibration instance.
2. **The classifier requirement (from R1)**: the D1-pattern detector must be
   row-PROFILE-based (bloom at (0,0) + forced-with-segment/touch at live
   parents), not σ(00)-based — W1 has compound-like profiles under σ(00)≠00.
   Without this, the census could misclassify or miss D2.ii hits.
3. **σ=id both-cutting is now hand-closed (R2)** — the §4 pre-registration
   "expected-zero (σ=id both-cutting)" gains a hand PROOF (Lemma F at the
   mixed blocks) plus machine corroboration, upgrading that census cell from
   discovery-hunt to confirmatory, exactly as §8 did for D2.i.
4. The dim-1-symmetric-pairs axis must include the §8 lesson's multi-joint
   touch-edge overlaps in the hand block models (§8 records this lesson
   itself; the prereg should bind it as a build requirement).

## Machine verification (this session, exact Fractions, seconds)

Script: audits/scratch-l79/l79_verify.py; output:
audits/scratch-l79/l79_verify-output.txt. Runs: (a) re-execution of the
frozen probe (byte-identical diff vs FA/probe_d2i_output.txt); (b) the
six-map σ enumeration (refutes C1's "five maps / (11,id)≡(11,swap)"); (c)
the ε₂≠0 fixed-point census over all six maps (both order-4 swaps fix no
point — closes C7's gap); (d) full T1+T2 self-pair enumeration on W1 (R1:
the predicted D2.ii hit set confirmed; blocks machine-equal to the hand
tables); (e) σ=id ε₂≠0 enumeration on the λ62 T6 rows and one fresh
both-cutting instance (R2: zero hits); (f) duplicate-flag checks on B2/D1
(λ=−1) and W1 (no duplicate). All exact Fractions, no randomness, no writes
outside audits/scratch-l79/.

## END
