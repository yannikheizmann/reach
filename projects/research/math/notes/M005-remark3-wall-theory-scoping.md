# M005 Remark 3 — the wall-type theory unit: scoping note
# (conjectures (i) and (iii) of exp-022's analysis)

Status: SCOPING NOTE (design document; nothing registered; the unit's
probe/registration/run/second-hand follow per the standard protocol).
Dated: 2026-11-19. Companion records: experiments/exp-022-general-
unit-walls/ (README + analysis.md, COMPLETE: run-3 38 PASS / 0
FAIL); M005-qdadd-phase-diagram.md (Remark 3); M006 (the
function-level wall analogy: parameter-space walls = QDADD decision
degeneracies, the deep analog of the proved exact query-hyperplane
complexity).

## 1. The two conjectures, stated precisely

**(i) The unified wall law as a THEOREM.** exp-022's F-1 (machine-
verified at all registered points, two families): every structural
class boundary on the registered parameter lines is one of:

  (W1) a MASKED-FORM BOX-EXTREMAL DEGENERACY — some unit's masked
       affine form on some live parent has its box-max or box-min
       (over the parent's region, at a region-feasible vertex)
       equal to 0 — the strength walls δ₁ = ±max_B|r₁·x| and the
       corner/tilted walls δ₁ = ±max_B|m₁| are both instances;
  (W2) a ZERO-FORM LOCUS — a masked form vanishing identically on
       its parent region (the reader-sign bloom ν = 0);
  (W3) a LIVE-SET WALL — the feasibility of a joint flips (cone
       births/deaths, e.g. the dupe's live-set 3→2);
  (W4) a TERMINAL-COINCIDENCE LOCUS — two FD terminal state keys
       merge (ν₂ = ν₁−1 globally; ν₂ = −1 in (+,−); the dupe in
       (+,+)).

Conjecture (i): this four-type list is COMPLETE for the machinery's
structural class function — no other mechanism changes the class —
AND each wall is subject to the GATE ORDERING (the "shadowing"
recursion): a wall of the list is VISIBLE only if (G1) its parent
is live at the approach (parent-dead shadowing: the ±1/2 dupe-line
walls at δ₁ = −3) and (G2) its box vertex is feasible within the
live parent (vertex-feasibility gate, the E24 correction: the
corner wall exists only for ν > 1).

**(iii) FINITENESS OF WALL TYPES per architecture.** M005 Remark 3's
original question. Sharpened form: per skeleton ([2,2,n2,1] at
d = 2 first), the wall TYPES are exactly {W1, W2, W3, W4}; type
INSTANCES per parameter family are finite unions of piecewise-
linear loci (W1, W3, W4 in the scans so far) and algebraic loci
(W2: codim-1 coincidences of affine coefficients). Positive
instances: the designed family (8 classes) and the generic-unit
family (14 classes, U1). OPEN: a third family with genuinely new
tilt geometry.

## 2. The proof skeleton for (i) (hand target; machinery to
## corroborate at each step)

The structural key (the drift-free instrument, exp-022 §Probe) is
the tuple: per-parent dims (dims1), per-joint feasibility/dims
(paths), and the FD merge partition (terminal state-key equality
over FD joints). Every ingredient is a boolean/partial function
of SIGNS of affine forms on fixed polyhedral regions (the masked
forms per (parent, unit); the terminal forms per FD joint; the
feasibility functionals). Parameters enter AFFINELY in each form.

STEP 1 (sign-locus decomposition): for a single affine form
m_p(x; θ), θ affine in the parameters, the sign pattern over a
fixed polytope P is locally constant in θ off the loci where
(L-a) the zero hyperplane {m = 0} crosses a VERTEX of P
      (piecewise-linear in θ: the extremal values are max/min of
      affine functions of θ; a flip ⟺ an extremum = 0) — W1/W3;
(L-b) {m = 0} CONTAINS a face of P over a positive-dimensional θ-
      locus — the form's coefficients vanish on the face's span:
      W2 (and its terminal-space twin W4);
and NOTHING ELSE (the sign pattern is otherwise rigid: an affine
form's sign on P is determined by the signs at the vertices, all
continuous in θ).

STEP 2 (from single forms to the class): the structural key is a
finite function of the sign patterns (finitely many forms, joints,
vertices). Its jumps are contained in the union of the single-form
jump loci. Hence every wall is of type W1–W4. ∎ (target)

STEP 3 (the gates): G1 and G2 are not extra types — they are the
SAME loci for the FORMS THAT GOVERN liveness/feasibility,
evaluated in gate order: a parent dies exactly at its own W1 wall;
a vertex's feasibility is the region-constraint sign pattern of
the OTHER active units' forms; "shadowing" = the class-relevant
sign flip happens behind a closer flip of the same list. The
recursion terminates because each gate is itself a W-locus of a
lower-complexity form family. (This is where the E24 ν < −1
mechanism lives: the corner vertex (−2,+2) violates u₂ ≥ 0, i.e.
the vertex-feasibility form's sign gates the corner wall.)

RISKS to the proof (honest): (a) whether the FD MERGE PARTITION's
equality relation introduces a mechanism beyond W4 (terminal
forms are outputs of masked-form composition — plausibly affine
in θ per FD joint, to be pinned by reading the machinery's
term-key construction); (b) boundary conventions (closed
constraints; zero forms passing through both branches) must be
exactly the machinery's, else Step 1's rigidity claim drifts;
(c) the "locally constant off the loci" claim needs the
piecewise-linear structure of max/min-of-affine — standard, but
the FEASIBILITY interaction (dims 2 ↔ 1 ↔ 0 ↔ None cascades)
must be shown to be captured by W1/W3 jointly.

## 3. The census plan for (iii) — the third family probe

A third family with genuinely new tilt geometry, machinery-
identical (the exp-015 structure machinery; the exp-022
structural key, VERBATIM from run_exp022.py):

  Family T3: level-1 r₁ = (1,1), r₂ = (2,−1) (non-rotation,
  non-axis generic pair; all four parents full-dim to be
  confirmed by the machinery), d₂ = 0; level-2 = the standard
  reader (1,−ν),(1,−ν),(0,1), out (1,−1,1).

LAW PREDICTIONS (pre-register before the scan; derived from the
W-list, to be written out exactly before running):
  - strength walls δ₁ = ±max_B|r₁·x| = ±4 at every ν (same as
    U1 — r₁ unchanged);
  - corner walls δ₁ = ±max_B|m₁| with m₁ = (1−2ν)x₁ + (1+ν)x₂ +
    δ₁ (r₂ tilt changes the coefficients): candidate
    δ₁ = ∓2(|1−2ν| + |1+ν|), gated by G1/G2 (the E24 lesson:
    derive the gate conditions BEFORE trusting any flat formula);
  - reader-sign bloom at ν = 0 (W2, unchanged);
  - NO other walls on the scan lines.

FALSIFIABLE OUTPUT: scan (δ₁, ν) (exact Fractions, bisection on
events); classify EVERY event into {W1..W4} with its governing
form and vertex; report ANY unclassifiable event (a candidate
FIFTH type — the refutation the census is built to seek).
Also: a (ν₁,ν₂)-plane sub-census at fixed internal δ₁ for the
coincidence law F-5's generalization (the always-live terminal
(ν₂−ν₁+1)x₂ law should survive the tilt).

## 4. Unit protocol

Probe (machine corroboration of Step-1 rigidity + the T3 census)
→ registration (predictions frozen; the scoping note's formulas
the registration content) → the second hand AT BIRTH → run →
records. Cost estimate: 1 focused window-unit (the probe ~30–60
CPU-min; the run bounded by the registered grids). This unit runs
ALONGSIDE the Claim-A formal unit (the portfolio cadence: this is
the designated next sample; the Claim-A design draft remains the
formal-unit head).

## 5. What this unit does NOT claim

No d ≥ 3 claim yet (the exp-020 corner-splitting at d = 3 is the
known stress point for the wall LOCUS formulas, but the TYPE list
is conjectured architecture-general — a d = 3 census is the
natural follow-up unit, NOT this one). No claim that the wall
INSTANCE loci are finite (they are unions of loci; finiteness is
claimed for the TYPE list only).
