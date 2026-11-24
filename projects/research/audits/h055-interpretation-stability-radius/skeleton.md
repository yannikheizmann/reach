# H055-P1 skeleton — the certified interpretation-stability radius:
# the storage-translation drift census over the frozen 9-net
# universe

Registered 2026-11-23 (embryonic record:
hypotheses/H055-certified-interpretation-stability-radius.md;
scan verdict SCOPED-NOVEL, NOVELTY-SCAN-LOG 2026-11-23, batch
3 record 1 of 3). Bars FROZEN at this commit; no instrument
exists yet. Registration precedes the probe per the
preregistration discipline. Fires BEHIND the heavy queue
(after the H052-P1 and H054-P1 registered fires).

## §0 Registration-time design findings (dated, pre-instrument,
## never silent — the hand-verification pass that preceded this
## freeze)

1. **P1 measures the STORAGE-TRANSLATION radius, not the
   full parameter-space radius.** The decision-relevant drift
   model is the artifact's own: each stored wall form's c and
   each stored term's t2 translate by ±r (form-value units,
   the H052 AMENDMENT-1 width convention); each dense unit's
   bias translates by ±r (matched semantics); drifts may be
   simultaneous within the ℓ∞ ball. Under this class every
   event's critical radius is a small EXACT LP (≤ 3 rational
   variables, linear zero-conditions — vertex positions are
   linear in translation drifts). The full parameter-space
   radius (bent-wall dependency on upstream weights) is the
   P2 gate, NOT claimed at P1. Consequence: P1's currency is
   the artifact-header stability field under storage-level
   drift (rounding, corruption — the same model class as
   H057), which is the artifact-design decision anyway.
2. **Term drifts do not move the partition geometry.** The
   interpretation's term-sensitive datum is ONLY the
   kink/phantom structure (which walls carry a term
   discontinuity); a term-translation drift changes no cell
   shape. So the event taxonomy needs a distinct class for
   kink↔phantom transitions (E4) with exact radius
   |Δt2|/2-class values, and nothing else term-related.
3. **The stored complexes CARRY their degeneracy structure,
   so the naive law is FALSE as first phrased.** The stored
   cell lists include ZERO-AREA cells (H054-P1's S0 leg had
   to skip them in art.polys) and duplicated-unit nets store
   coincident walls: under any r > 0 a coincident pair splits
   and a zero-area cell becomes positive-area — a
   combinatorial-type change at radius 0 on the CANONICAL
   side too. The law therefore SPLITS: the census classifies
   every event as (a) DEGENERACY-INTERNAL (zero-area cells,
   coincident-wall splits, dead-unit carriers — invisible to
   the function's positive-area piece structure) or
   (b) FUNCTION-VISIBLE (a positive-area cell's adjacency,
   count, or kink structure changes). The sharpened candidate
   law: **ρ_visible > 0 on the corpus while every radius-0
   event is degeneracy-internal and named** —
   canonicalization isolates the degeneracies into a
   quotient-able named substructure; the visible
   interpretation is certified stable. The artifact header
   then carries BOTH: ρ_visible (a positive certified
   number) and the degeneracy list.
4. **Dead units are NOT radius-0 — coincidences are.** A
   dead unit (zero-weight row) with constant pre-activation
   b ≠ 0 flips its activation at drift exactly |b| (a
   global wall birth/death — a finite, certifiable event;
   the tr-bump-a0-s0 dead unit found at H054-P1 smoke is the
   corpus's RED instance). Coincident duplicate units
   (pencil-class) split at ANY r > 0 — radius 0 exactly.
   A dead unit at criticality (b = 0) is radius 0 (the
   census checks for its existence; none is known on the
   corpus — its discovery would be a first-class finding).

## §1 The unit (§30 rules 21–22)

**Plain-language question:** "When a stored constant shifts
by a tiny certified amount, does the region form's
INTERPRETATION — the visible piece structure a person reads —
change abruptly, and is that visible interpretation certified
stable exactly where the dense form's per-unit picture is
radius-0 degenerate?" **Goal property:** INTERPRETABILITY
(+ STORAGE: the storable radius field). **Scale:** toy (the
frozen 9-net universe, exact rational arithmetic,
minutes-class). **Decision the outcome changes:** whether the
artifact header carries (ρ_visible, degeneracy list) — the
same artifact-design decision H052 (verification bill) and
H054 (roundoff price) feed — and whether canonicalization is
recorded as claims-grade interpretation repair.

## §2 Frozen universe and machinery (reused verbatim)

The 9 nets of H044's `load_universe()` exactly as in
H049-P1/H051-P1/H052-P1/H054-P1 (loader committed 0eef35b).
Canonical side: `net_cells` + `cell_terms` (H049) as stored —
zero-area cells INCLUDED (the degeneracy datum); positive-area
classification via `poly_area2`. Dense side: the per-unit
hyperplane arrangement (pre-activation hyperplanes with
multiplicity, dead units included). Exact rational LP for
event criticals (3 variables max, Fraction arithmetic).

## §3 The frozen drift classes and event taxonomy

- **Drift class (both sides, ℓ∞):** canonical: each wall form
  (a,b,c) may have c → c ± r; each term (t0,t1,t2) may have
  t2 → t2 ± r. Dense: each unit's (w, b) may have b → b ± r.
  Simultaneous drifts within the ball are allowed; a,b,w are
  FROZEN (translation-only — the storage-relevant model; the
  angle/parameter axes are the P2 gate).
- **Canonical-side events:** E1 wall-exits-box (a wall's
  clipped segment length hits 0 — box-corner form-value
  straddle); E2 triple event (a vertex W_i∩W_j inside the
  box crosses a third wall W_k — g_k(v) is linear in
  (δc_i, δc_j, δc_k): exact LP); E3 vertex-exits-box (crosses
  a box edge — same LP form); E4 kink↔phantom transition
  (adjacent positive-area cells' t2 difference hits 0 —
  radius |Δt2|/2 single-axis, LP simultaneous).
- **Dense-side events:** D1 coincident-split (multiplicity ≥
  2 units share a hyperplane: any r > 0 separates — radius
  0, exhibited by the realizing drift); D2 dense analogs of
  E1–E3 (unit hyperplanes' vertices/crossings — same LP
  form); D3 dead-unit flip (zero-weight unit: activation
  sign flips at |b|; b = 0 ⇒ radius 0).
- **Classification (mandatory, never silent):** every
  canonical-side event is tagged DEGENERACY-INTERNAL
  (involves only zero-area cells, coincident walls, or
  dead-unit carriers) or FUNCTION-VISIBLE (touches a
  positive-area cell's adjacency, count, or kink structure).
  An event classifiable as neither ⇒ X-H55 (diagnose first;
  dated amendment; no silent absorption).

## §4 The measured quantities (FROZEN)

Per net and side: the full event list with per-event exact
critical radius, realizing drift, and classification; ρ_side
= the exact minimum over events (CERTIFIED BOTH DIRECTIONS:
the realizing drift proves the type changes at ρ; the
enumeration's completeness over the frozen event classes
proves no earlier event). Reported per net: ρ_dense,
ρ_canonical_all (all events), ρ_canonical_visible
(function-visible events only), the degeneracy list (every
radius-0 event with its realizing drift), and the zero-area
cell / coincident-wall / dead-unit census.

## §5 Legs (any leg failure = X-H55)

1. **S0 exact-consistency gate** (the H052-P1 idiom, incl.
   area sums 32 per net).
2. **Hand-pinned pencil radius:** the dense side's
   coincident-split exhibited (realizing drift at r = ε for
   an arbitrary ε > 0 ⇒ ρ_dense = 0 certified, multiplicity
   verified at run) AND the canonical side's positive radii
   recomputed by hand (E1 wall-exit at the exact box-straddle
   value; E4 at |Δt2|/2 for the pinned adjacent pair) — the
   battery asserts the executor's values byte-exactly.
3. **RED dead-unit control:** tr-bump-a0-s0's known dead-unit
   form (0,0,c) — the census MUST contain its D3 flip at
   exactly |c| (battery recompute) and tag it
   degeneracy-internal; the H054-P1 smoke phantom-wall
   instance must likewise appear as a named degeneracy.
4. **Classification closure:** every event on every net
   classified into the frozen taxonomy (an unclassifiable
   event ⇒ X-H55, never dropped).
5. **Ground-truth float-freedom:** all radii exact Fractions;
   the battery re-evaluates 5 pinned event criticals
   independently.
6. **Completeness:** all 9 nets, both sides, all fields
   populated (degeneracy list empty only if truly empty).
7. **P-DET:** two passes byte-identical.

## §6 Bars

- **W-H55 (the decision datum):** the census lands with all
  legs green AND the sharpened law confirms: (i) ρ_dense = 0
  on the degenerate class with the realizing drifts exhibited
  (the dense picture's certified degeneracy); (ii)
  ρ_canonical_visible > 0 for EVERY corpus net (the visible
  interpretation is certified stable under storage drift);
  (iii) every radius-0 canonical event is
  degeneracy-internal AND named (the isolated substructure);
  (iv) the taxonomy closed with no unclassifiable events.
  The artifact-header design follows: carry (ρ_visible,
  degeneracy list).
- **K-H55 (the honest fragility verdict):** some corpus net
  has a FUNCTION-VISIBLE radius-0 event (the interpretation
  is bifurcation-dense at storage scale) ⇒ the region form's
  interpretability claims get the certified fragility
  annotation; canonicalization is NOT interpretation repair;
  park with the finding (the annotation is itself the
  deliverable). Equally K: no dense-side radius-0 anywhere
  (the degeneracy premise refuted — both pictures stable or
  both fragile alike; report which).
- **X-H55 (falsifiers):** ANY §5 leg failure; any float in
  the exact path; any silently dropped/unclassified event;
  any change of drift class, event taxonomy, or
  classification rules after this freeze without a dated
  amendment; the census missing a battery-planted event.

## §7 Smoke (before the registered fire)

pencil + tr-bump-a0-s0: the S0 gate; the hand-pinned pencil
radii (dense 0 exhibited; canonical E1/E4 values); the RED
dead-unit control; the classification closure on both; the
5-critical independent recompute; P-DET two passes on the
subset.

## §8 Outputs

results-h055p1.json (per net: both sides' event lists with
radii, realizing drifts, classifications; ρ values; the
degeneracy census; leg results; P-DET flag) + run output.
Adjudication first-hand from the JSON against these frozen
bars; one LEDGER line at booking; commit message ≤ 3
sentences (rule 23). Minutes-class CPU; fires BEHIND the
heavy queue (after the H052-P1 and H054-P1 registered fires),
nice 19. The parameter-space radius and the trained-scale
leg are the P2 gate (user-gated per the standing scale
rules).

## §9 AUTHORING-HALT DESIGN NOTE (dated 2026-11-24,
## PRE-INSTRUMENT — design complete to implementable detail;
## executor authoring HALTED by the user's finalization order
## 2026-11-24 before any instrument, smoke, or fire existed.
## Preservation only (§13); bars above UNCHANGED and unfired.
## A future session implements from this note or amends it —
## nothing here is measured, everything is hand-derived.)

1. **Storage-model resolution (forced by §0(3)'s own words).**
   §0(3) pins per-OCCURRENCE axes: "under any r > 0 a
   coincident pair splits and a zero-area cell becomes
   positive-area" — a zero-area cell grows only if its OWN
   two same-line occurrences split, impossible under
   triple-deduplicated axes. So: each (cell, stored form)
   occurrence carries its own c axis; each cell's term its own
   t2 axis. CONSEQUENCE (honest, expected): every genuine wall
   line is stored by ≥2 occurrences (both side-cells) ⇒ the
   coincident-split class gives ρ_canonical_all = 0 on every
   corpus net, DEGENERACY-INTERNAL by the frozen rule — the
   law's substance lives in (ii) ρ_visible > 0 and (iii) the
   radius-0 census closed internal+named, exactly as §0(3)
   phrases it.
2. **Structural events at the distinct-triple/line level.**
   E1 per distinct stored triple: closed form r = ||c| − S||,
   S = 2(|a|+|b|) — the box-corner form-value straddle, BOTH
   directions (exit AND enter; inert walls |c| ≥ S are
   enumerated — entering breaks the carrying positive-area
   cells' coverage). Hand pin: pencil's (1,−1,0) ⇒ S = 4,
   r = 4. E2/E3 per distinct-line pair with a vertex in the
   CLOSED box, solved as exact 4-D vertex-enumeration LPs
   (equality always active + n−1 more actives from {|δ| ≤ r,
   r ≥ 0, |x_v| ≤ 2, |y_v| ≤ 2}; ≤165 solves per E2, ≤10 per
   E3 slab; concurrent-at-0 and on-slab-at-0 pre-checked as
   radius-0 events). Lines carried at multiple derivation
   scales: use the max-‖(a,b)‖ triple per line (cheapest
   form-value movement; radii in form-value units, the H052
   AMENDMENT-1 convention).
3. **E4 semantics (the class the K-bar lives on).** For each
   pair of positive-area cells adjacent across a shared line
   (opposite keep flags, positive-length shared segment): if
   (t0,t1) agree, r = |Δt2|/2 (simultaneous ℓ∞); Δt2 = 0 ⇒
   radius-0 (phantom wall; realizing drift ε on one side's
   t2). E4 events are FUNCTION-VISIBLE by construction (the
   frozen rule names no internal class for positive-area
   pairs) ⇒ tr-bump-a0-s0's 4-cells-one-term datum (H056
   smoke-measured) predicts E4 radius-0 VISIBLE ⇒ the
   registered K-H55 expectation (canonicalization is NOT
   interpretation repair). The battery MUST NOT assert W or
   K on it (the H054-A2 lesson) — the census reports, the
   bars adjudicate.
4. **Dense side.** Entries = layer-1 hyperplanes (all units,
   dead included) + layer-2 composed pre-activation forms on
   POSITIVE-area s1-regions only (per-entry region clipping
   not modeled — the layer-1 entries carry the region
   boundaries' own events; authoring choice, recorded here).
   Axes = per-unit biases; entry δc = δb2_i + Σ_{j active}
   w2_ij δb1_j (layer 2) or δb1_j (layer 1). D1: entries
   grouped by normalized line; ≥2 entries with DISTINCT drift
   linear forms ⇒ radius-0 split. Hand-verified pencil pin:
   line x−y=0 carries FOUR entries (2×L1: axes δb1_0, δb1_1;
   2×L2 on region s1=(1,1): axes δb2_0+δb1_0, δb2_1+δb1_1) —
   multiplicity 4, distinct drift forms ⇒ ρ_dense(pencil) =
   0 ✓. D2 = E1/E2/E3 analogs as exact LPs in the AXIS
   variables (D2-E1 closed form r = ||c|−S|/‖L‖₁, L the
   axis-coefficient vector; worst support 6 axes on pencil2
   [2,3,3,1]). D3: per-unit dead flips at |b|; b = 0 ⇒
   radius 0 (existence-checked, §0(4)).
5. **Canonical degeneracy census (radius 0, internal).**
   Coincident splits per line (multiplicity); zero-area cells
   each named (growth mechanism = its own copies splitting;
   growth drift per form: δ = +ε if keep_pos else −ε — opens
   every kept half-plane); dead-unit stored forms (0,0,c),
   c ≠ 0: canonical flip at |c| — the carrying s=1 cell
   vanishes when c+δ crosses 0 while the s=0 pattern is
   unstored ⇒ a coverage hole; enumerated OUTSIDE E1–E4 (per
   the design pin; §0(4) governs). This is also leg 3's
   "H054-P1 smoke phantom-wall instance" venue: the dead
   unit's degenerate form, adjacent terms agreeing — the
   census MUST name it internal with the terms-agree datum
   asserted (pattern-computed terms, no poly needed).
6. **Classification operationalization (frozen rule applied
   structurally).** Internal = rule-named classes only
   (coincident splits, zero-area cells, dead-unit carriers);
   E4 always visible; E1 with |c| < S visible (a
   positive-length in-box segment separates positive-area
   cells by S0 coverage); E1 tangent (|c| = S), E2, E3: the
   incident-cells test — a cell is incident iff its poly
   satisfies every form inequality at the event point; all
   incident zero-area ⇒ internal, else visible. An
   unclassifiable event cannot occur structurally; leg 4
   asserts closure anyway (None ⇒ X-H55).
7. **S0 gate (leg 1, the H052 idiom adapted).** (a)
   positive-area cells' shoelace sum == 32 per net; (b) the
   inclusive enumeration's positive-area subset == h048
   net_cells byte-exactly (patterns + forms) — the inclusive
   variant is net_cells with `abs(poly_area2) > 0` removed
   (keep `ok and poly2` nonempty; h048 drops zero-area cells
   — the §2 "INCLUDED" mandate made concrete); (c) per
   positive cell: term == exact forward pass at the cell's
   vertex centroid (strict interior of a positive-area convex
   poly).
8. **Battery pins (all hand-verified in the design pass).**
   pencil E1 = 4; pencil ρ_visible = 4 (single line ⇒ no
   E2/E3; the positive pair (2,−2,0) vs (0,0,0) differs in
   (t0,t1) ⇒ kink wall, no E4); pencil ρ_all = 0 (splits +
   zero-area cells, internal); pencil ρ_dense = 0 (D1
   multiplicity 4 exhibited). Planted synthetic: E2 lines
   x=0, y=0, third x+y=1 ⇒ r = 1/3, realizing drift
   (−1/3,−1/3,1/3) [hand-check: g = −δ1−δ2−1+δ3 = 0 at that
   drift]; E3 vertex (0,0) exits x=2 ⇒ r = 2; E4 terms
   (1,0,0)/(1,0,1) ⇒ r = 1/2. RED control: tr-bump-a0-s0's
   dead unit (zero input-weight row, bias c ≠ 0, read from
   the net at run time — never hardcoded): canonical flip at
   exactly |c| AND dense D3 at |c|, both internal, with the
   H054-A2 adjacent-terms-agree datum asserted.
9. **Scoping notes for the implementing session (not silently
   dropped).** E3's dual — an OUT-of-box vertex of two
   box-crossing lines ENTERING the box — is outside the
   frozen taxonomy ("a vertex … inside the box"); §4's
   completeness is over the frozen classes, and any real-
   artifact census wanting that class must add it by dated
   amendment. Inert-line E2 is auto-excluded (an in-box
   crossing point on k's line contradicts |c_k| ≥ S).
   Outputs/P-DET/exit codes follow the house idiom
   (results-h055p1.json; core ×2 byte-identical; 0/1/2).
