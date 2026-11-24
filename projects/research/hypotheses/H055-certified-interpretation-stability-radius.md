# H055 — The certified interpretation-stability radius of stored canonical artifacts (embryonic; scan verdict SCOPED-NOVEL)

**Status:** P1 REGISTERED (skeleton frozen 2026-11-23,
audits/h055-interpretation-stability-radius/skeleton.md —
bars before instrument; the embryonic record and scan stand
as registered; see the P1 registration section at the tail). Family: STRUCTURAL STABILITY /
bifurcation theory (Andronov–Pontryagin structural stability,
versal deformation) — OUTSIDE the exact-representation family
(§28 rule 14; the currency is the interpretation's certified
robustness, not a new exact representation). Rule-16a scan
LANDED 2026-11-23 (queries phrased from the claim; abstracts
verified first-hand): verdict **SCOPED-NOVEL** — region-count
behavior under parameter perturbation is qualitatively studied
(Montúfar et al. 2014 §3.3: positive-volume regions survive
small perturbations, and more may appear at intersections;
Hanin–Rolnick 2019: near-saturation configurations are
"numerically unstable" in the average/random-init sense, with
boundary volume proposed as a stability measure), but the
CERTIFIED, PER-ARTIFACT, EXACT interpretation-stability radius
— the minimum parameter perturbation at which a specific stored
complex's combinatorial type changes, computable exactly and
storable as an artifact property — is unoccupied.
NOVELTY-SCAN-LOG entry booked alongside this record.

## Plain-language question (§30 rule 22)

**"When the network's parameters drift by a tiny certified
amount, does the interpretation — the wall list, the cell
count, the adjacency — change abruptly, and is the canonical
form's interpretation certified MORE stable than the dense
form's per-unit hyperplane picture?"** Goal property:
INTERPRETABILITY (the interpretation's robustness is a
precondition for trusting any explanation), plus STORAGE
(the radius is a storable artifact-header field). Scale: TOY
(the frozen 9-net universe, exact rational arithmetic).
**Decision the outcome changes:** whether stored artifacts
carry a certified stability margin alongside the walls+terms
(the artifact-design decision H052/H054 feed), and whether
canonicalization is claims-grade "interpretation repair"
(it provably moves the artifact away from measure-zero
degeneracies the dense form sits ON).

## Central insight

The interpretation is a DISCONTINUOUS function of the
parameters (cells are born and killed at exact wall-crossing
and kink-vanishing events) while the represented function
itself is Lipschitz in the parameters — so "how much drift
does the interpretation tolerate" is a well-posed certified
quantity ρ(artifact) = the distance to the nearest
bifurcation event. And the dense form systematically sits AT
degeneracies the canonical complex merges away: pencil's four
duplicate units induce FOUR COINCIDENT dense hyperplanes
(split apart by any perturbation → the per-unit picture
changes at radius 0) while the canonical complex stores ONE
wall whose kink is genuine (survives small drift with its
combinatorial type intact). **Candidate law: canonicalization
increases the certified interpretation-stability radius** —
canonicity pays in a currency nobody has priced.

## The mechanism to be measured

Per corpus net, two storable pictures: (i) the DENSE per-unit
hyperplane arrangement (with multiplicity, dead units
included) and (ii) the CANONICAL geometric complex (walls +
cells + terms, exactly as H049 stores them). Under a frozen
certified perturbation model (ℓ∞ parameter ball, exact
rational radii), the measured quantities: the exact radius at
which each picture's combinatorial type first changes
(pencil-class degeneracy census: coincident walls, dead
units, phantom walls — the corpus is KNOWN to contain them,
cf. H054-P1's smoke finding of a (0,0,c) dead-unit form in
tr-bump-a0-s0); the event taxonomy (wall crossing a vertex,
kink vanishing into a phantom, wall-pair coincidence split);
and the radius ratio ρ_canonical / ρ_dense-unit-picture per
net.

## Expected failure cases (honest)

- The canonical radii could be 0 across the corpus
  (bifurcation-dense: trained nets with near-tangent walls at
  16-bit dyadic spacing would mean the interpretation is
  fundamentally unstable at ANY storable precision) ⇒ the
  interpretability claims of the region form get a certified
  fragility annotation instead.
- No canonical advantage (radii equal, or the dense picture
  coincidentally equally stable) ⇒ park with the null.

## Cheapest informative test

An exact census over the 9-net universe: enumerate the
finitely many bifurcation events per net (2D, exact rationals
— wall-vertex crossings, vanishing kinks, coincidence
splits), compute each event's exact critical radius, take the
minimum; contrast with the dense arrangement's degeneracy
radius (coincident multiplicity ⇒ 0 unless the corpus
surprises). Minutes-class; reuses the H049/H052 machinery
(net_cells, cell_terms, wall forms) and the corpus facts
already machine-verified (dead-unit forms, tie walls). A
falsifier firing (radius 0 on the canonical side, or no
separation) is equally first-class: it certifies fragility.

## What supports / refutes / follows

Supports the strand if: ρ_canonical > 0 for every corpus net
AND ρ_canonical > ρ_dense-picture for the degenerate
(pencil/ν/trained-dead-unit) class, with the event taxonomy
closed under hand-verified examples. Refutes if the canonical
radii are 0 or the separation is absent. Consequences: the
artifact header gains a certified stability field; FE-P3's
gluing-separation degeneracy events get a priced census; the
mother-formulation line gains a stability notion for stored
complexes; a trained-scale leg (stability radius vs. wall
spacing of real nets) becomes the user-gated follow-up.

## Nearest works and the exact delta (rule 17)

1. **Montúfar–Pascanu–Cho–Bengio 2014 (arXiv:1402.1869,
   §3.3 "Stability to Perturbation")** — qualitative
   statement that positive-volume regions survive small
   perturbations and new ones can appear; generic and
   class-level. DELTA: here the radius is computed EXACTLY,
   PER ARTIFACT, as a storable certified number, and the
   dense-vs-canonical stability comparison is made at all.
2. **Hanin–Rolnick 2019 (arXiv:1901.09021, "Complexity of
   Linear Regions in Deep Networks")** — average-case region
   counts at initialization, "numerically unstable" near
   saturation, boundary volume as a stability proxy.
   DELTA: worst-case certified event radii on stored
   artifacts, exact arithmetic, no averaging; the boundary
   volume is a different (and coarser) currency.
3. **Edelsbrunner–Mücke, Simulation of Simplicity** — the
   perturbation machinery for degenerate arrangements treats
   degeneracy as a nuisance to perturb away; DELTA: here the
   degeneracies ARE the measured datum (the radius-0
   locations), and the certified distance to them is the
   product.
Internal anchors: NOTE-5 (sheaf gluing dichotomy),
FE-P3 (gluing-separation degeneracy events), H052 §0 (the
corpus's known phantom/dead walls), H054-P1 AMENDMENT-1 A2
(the dead-unit phantom-wall instance).

**No instrument exists at this commit; fires only through a
full preregistration (bars before instrument; the
degeneracy census never silently repairs — a radius-0 event
is a FINDING, recorded, never patched).**

## P1 registration (2026-11-23; skeleton frozen at
audits/h055-interpretation-stability-radius/skeleton.md,
bars frozen pre-instrument)

The preregistration landed with no executor in existence;
the instrument + smoke fire behind the heavy queue (after
the H052-P1 and H054-P1 registered fires). The
hand-verification pass that preceded the freeze sharpened
the record's law in four ways (skeleton §0, dated, never
silent): (1) P1 measures the STORAGE-TRANSLATION radius
(each stored wall's c, each term's t2, each dense unit's b
translate by ±r, simultaneous drifts in the ℓ∞ ball — every
event critical is a small EXACT LP; the full parameter-space
radius with bent-wall dependency is the P2 gate, not
claimed); (2) term drifts move NO partition geometry — the
only term-sensitive interpretation datum is the
kink↔phantom structure (event class E4, exact |Δt2|/2-class
criticals); (3) the stored complexes CARRY their degeneracy
structure (zero-area cells, coincident walls — H054-P1's S0
leg had to skip zero-area cells), so the naive
"canonicalization increases the radius" is FALSE as first
phrased: duplicated-unit nets have radius-0 splits on the
canonical side too. The law SPLITS: every event is
classified DEGENERACY-INTERNAL (zero-area cells, coincident
splits, dead-unit carriers — invisible to the positive-area
piece structure) or FUNCTION-VISIBLE; the sharpened candidate
law is ρ_visible > 0 on the corpus with every radius-0
event degeneracy-internal and named — canonicalization
ISOLATES the degeneracies into a quotient-able substructure
while the visible interpretation stays certified stable;
(4) dead units are NOT radius-0 (their activation flips at
exactly |b| — the tr-bump-a0-s0 dead unit is the RED
control) while coincident duplicates ARE (any r > 0
splits — the dense picture's certified degeneracy).

Frozen design in brief (skeleton §2–§8 is governing): both
sides' event taxonomies (E1–E4 canonical, D1–D3 dense) with
exact critical radii certified BOTH directions (realizing
drift proves change at ρ; enumeration completeness proves no
earlier event); seven legs incl. the hand-pinned pencil
radii (dense 0 exhibited; canonical E1/E4 values pinned),
the RED dead-unit control at exactly |c|, and mandatory
classification closure (an unclassifiable event ⇒ X). Bars:
W-H55 = (i) dense radius-0 on the degenerate class
exhibited, (ii) ρ_canonical_visible > 0 on every corpus net,
(iii) every canonical radius-0 event degeneracy-internal and
named, (iv) taxonomy closed ⇒ the artifact header carries
(ρ_visible, degeneracy list); K-H55 = a function-visible
radius-0 event exists (bifurcation-dense at storage scale ⇒
the certified fragility annotation replaces the repair
claim — the annotation is itself the deliverable) OR no
dense-side degeneracy anywhere (the premise refuted); X-H55
= any leg failure, floats, silently dropped events, or
post-freeze protocol change without a dated amendment.
