# CRITIQUE — (λ63) second hand, finding 112 (exp-026) + F-26.6 component–carrier correspondence

**Critic:** λ63, independent second-hand auditor (fresh session, no stake).
**Remit:** knowledge/CRITIC-PROTOCOL.md rules 1–8 + UNIT 86 remit (lines
3975–4006): independently re-tabulate the F-26.6 correspondence from
`fb1b-results.json`; independently recheck the 144=144 W_trop = W_FA2
equality, the 24/24, 24/24, 8/8 exactness rows, the 48/51 sliver agreement
with 3 edge−-superposed exceptions, the 8/8 u₁-live kink-cancel set, the
2-point superposition residue; adversarial item: is any "exact" row an
artifact of the mech vocabulary's coarseness.
**Method (compute-first, exact Fractions throughout):**

1. `audits/scratch-l63/retab_l63.py` — re-tabulation of
   `fb1b-results.json` with my own independent strata/W_FA2
   implementation from the PREREGISTRATION definitions.
2. `audits/scratch-l63/rerun_l63.py` — a full independent RE-RUN of the
   KEY-2 census (machinery imported verbatim via `run_fb1b.py` → exp-017
   `tropics.py` + exp-013 grid; 408 points × 6 perturbations, ε = 1/256,
   exact Fractions; output `audits/scratch-l63/l63-rerun.json`; nothing
   in the frozen experiment touched, no git). This is stronger than
   re-tabulation: it recomputes W_trop from the nets themselves, and at
   a FINER diff vocabulary than fb1b's (each glued count split into its
   four components P_B/Q_B/ref_B/f_B; `cells` split into cells_P/cells_Q;
   survP/survQ; presence).
3. `audits/scratch-l63/final_l63.py` — cross-checks: fb1b's recorded
   first-direction `mech` vs my re-run's first-direction diff, the UNION
   law, the corrected sliver separator, the coarseness inventory.

No git operations were performed (rule 7). Scratch files in
`audits/scratch-l63/` only.

---

## Item 1 — the 144 = 144 W_trop = W_FA2 equality (F-26.1)

Three independent determinations agree exactly:

```
|W_FA2 (my strata math from PREREG defs)| = 144
|W_trop (fb1b 'jump' flags)|              = 144
|W_trop (my full machinery re-run)|       = 144
fb1b jump == my rerun jump: True
falsifier A (wall, no jump): []
falsifier B (jump, no wall): []
```

My re-run additionally confirms, at the finest vocabulary, that **all 264
non-jump points have an EMPTY diff in all six directions** (`non-jump
points with nonempty fine union diff: 0`) — so the equality is not an
artifact of the coarse canonical key: no fine part moves anywhere off the
wall locus.

Run-1 cross-check (`fb1-results.json` = run 1, the refutations): wfa=151,
wtrop=189, falsifier A = 4 (all tilted-shadowed), falsifier B = 42 — and I
verified **all 42 are ν = −1 and partP-only** (`distinct mechs:
{('parent(0, 1).partP')}`), exactly as E-FB1-a/F-26.5 state. Run-2 mirror:
0 mismatches (fb1b verdict block; not re-run — out of remit).

*Non-blocking observation:* the remit says the 144=144 claim is "from
fb1-results.json"; it actually lives in `fb1b-results.json` /
`fb1b-run-output.txt` (fb1 is run 1, which correctly records the 151/189
refutation state). A pointer slip in the remit, not in the work.

**VERDICT: VERIFIED** — the census equality holds under a fully
independent re-execution of the machinery, and off-wall calm holds at a
finer grain than the original key.

---

## Item 2 — the exactness rows: edge+ 24/24, edge− 24/24, tilted 8/8

With my independent strata assignment and fb1b's first-direction mech
(the semantics the note's PRECISION CORRECTION explicitly scopes all
rows to):

```
counts: edge+ = 24  edge- = 24  tilted = 8
edge+ deviations from {parent(0,0).cells, parent(0,1).cells, small_glob}: 0
edge- deviations from {parent(1,0).cells, parent(1,1).cells, small_glob}: 0
tilted deviations from {parent(1,1).cells, small_glob}: 0
```

Zero deviations, including all 8 edge-superposed points (edge+ carries
reader-sign at 3 points, kink-cancel at 3, shadowed-corner at 2; edge−
similarly) and both kink∧tilted points. The tilted row's side claim
("NO (0,·)/(1,0) components anywhere") also holds. F-26.2's component
frequencies re-tabulate exactly: parent(1,1) 57+45+45 = 147, small_glob
124, parent(0,1) 24+45+45 = 114, big_glob 88, (1,0)/(0,0) 24 each.

I additionally verified fb1b's recorded `mech` equals my re-run's
first-jumping-direction diff **token-for-token at all 144 points**
(`fb1b mech == my rerun first-direction diff: mismatches: 0`), and the
`mech[:8]` truncation never binds (max length 7).

**VERDICT: VERIFIED** — as first-direction tabulations, which is the
note's own declared semantics; and the union-semantics version
(the note's superseding calibration) also re-verifies (Item 6).

---

## Item 3 — the sliver law: 48/51 with "the 3 edge−-superposed exceptions"

The COUNT is right; the IDENTIFICATION of the exceptions is wrong —
this is a genuine flaw in the ANALYSIS note (and in the Unit-86
first-hand record, which repeats it).

My re-tabulation of the stated iff — parent(1,1).cells jumps (first
direction) ⟺ sliver present (|δ| ≤ 2|w|) — over the 51 reader-sign jump
points:

```
agreement: 48/51
mismatches: 3
   (1, 2, 0)  sliver: True  parent(1,1).cells: False  strata: [reader-sign, edge+]
   (-1, 2, 0) sliver: True  parent(1,1).cells: False  strata: [reader-sign, edge+]
   (2, 4, 0)  sliver: True  parent(1,1).cells: False  strata: [reader-sign, edge+]
```

The three mismatches are the **edge+-superposed** points, not the edge−
points the note names. At the note's named points the stated ≤-law
AGREES: e.g. at (1, −2, 0) the first jumping direction is w+, giving the
edge− pattern, which *contains* parent(1,1).cells, and the sliver is
present (|δ| = 2|w|) — both sides true. Precise diagnosis: the note's
numbers (48/51, exceptions = the 3 edge− points where cells jumps "via
the parent BIRTH carrier") are exactly the numbers of the **strict**
form |δ| < 2|w| (under which the edge− points mismatch: strict-sliver
false, cells true), while the note *states* the law with the
non-strict ≤ form (under which the edge+ points mismatch: sliver true at
the boundary, cells absent from the first-direction = edge+ pattern).
The paragraph mixes the two boundary conventions; as literally written
it is false in both directions (≤ with edge− exceptions; the strict
form would have exactly the edge− exceptions but is not what is stated).

Both genuine laws re-verify cleanly:

- strict form on non-edge-tagged reader-sign points: **45/45** (the note
  says "48/48" — the count 48 corresponds to "all reader-sign minus the
  3 edge−", which also holds, but that set is not "non-edge-tagged",
  which has 45 points; minor labeling slip);
- under UNION semantics (the note's own superseding reading), the ≤
  conditional is **exact with 0 deviations** over all 51 (31 with, 20
  without; pure-reader 25/20 — matching the note's calibration numbers).

**VERDICT: FLAW** (in `ANALYSIS-FB2-carrier-correspondence.md` §"Sliver
law", and repeated in CRITIC-PROTOCOL UNIT 86's first-hand record) —
runnable evidence above; a one-line erratum (flip edge− ↔ edge+, or
restate as the strict form) fixes it. Does NOT affect F-26.1/26.2/26.3
(finding 112 core) and does not affect the union law, which is exact.

---

## Item 4 — the u₁-live kink-cancel law (8/8)

```
kink-cancel jump points: 51  pure: 41  superposed: 10
pure kink-cancel u1-live/small_glob deviations: 0
pure kink points WITHOUT small_glob (predicted 8): 8
   (±1, -3, 1), (±1, -5, 1), (±1, -7, 1), (2, -5, 1), (2, -7, 1)
   all with delta < -2|w| (u1 dead): True
set == ANALYSIS-named set: True
big_glob present at ALL pure kink-cancel points: True (41/41)
pure kink live: 33  dead: 8
```

Exactly as claimed: 41 pure points, small_glob ⟺ δ > −2|w| with the 8
dead points exactly the named set, big_glob at all 41. Under union
semantics the law also re-verifies (0 deviations; big at all 41).

**VERDICT: VERIFIED.**

---

## Item 5 — the 2-point superposition residue

```
kink∧tilted points: (-1, 4, 1), (1, 4, 1)
first-direction mech at both: {parent(1,1).cells, small_glob}  (no big_glob)
```

Exactly the 2 recorded residue points; big_glob is absent from the
first-direction mech there. My re-run also confirms the note's own
supersession reading: under UNION semantics both points show
`big.P_B` in the diff (the ν-wall components jump in the n± directions
that first-direction recording hid) — the residue is a first-direction
artifact, not an unexplained physical fact, exactly as the UNION
CALIBRATION section states. The residual "unexplained" status in the
note's candidate-law paragraph is therefore honestly outdated by its
own later section (non-blocking: the note already says so).

**VERDICT: VERIFIED** (as recorded; and the superseding union reading is
confirmed by my re-run).

---

## Item 6 — adversarial: is any "exact" row an artifact of vocabulary coarseness?

I re-ran the census with the vocabulary split as fine as the key allows
(each of P_B/Q_B/ref_B/f_B per box; cells_P/cells_Q; survP/survQ;
presence). Concrete inventory over the 144 jump points (union over
directions):

```
small.P_B: 89   small.Q_B: 89   small.ref_B: 56   small.f_B: 0
big.P_B: 51     big.Q_B: 51     big.ref_B: 0      big.f_B: 0
cells_P and cells_Q always co-move (e.g. parent(1,1): 60/60)
survP and survQ always co-move at reader-sign (51/51)
presence flips: none anywhere
```

So the tokens ARE demonstrably coarse: `f_B` never moves at any wall
(the glob tokens' jump is always carried by a proper subset of the four
counts); `small_glob` is not uniform — at reader-sign points only Q_B
moves, at pure kink-live points only P_B moves, at edge/tilted points
P_B+Q_B+ref_B move (and at the w=2 edge+ points Q_B does not move);
`big_glob` is P_B-only at kink, Q_B-only at reader-sign. However — and
this is the answer to the adversarial question — **no exactness row
breaks under the refinement**: the full UNION law re-verifies with 0
violations over all 144 points at the finest grain
(`UNION-law violations: 0`), both conditionals (sliver, u₁-live) are
exact at fine grain, no component family outside the refined 10 appears
(anywhere: the fine vocabulary has exactly 17 tokens = the 10 names
refined), and no parent presence ever flips. The coarseness hides real
sub-structure, but that sub-structure is itself lawfully organized
(reader-carrier → Q_B, kink-carrier → P_B), which *strengthens* the
carrier correspondence rather than undermining it. The one place
coarseness did shape a conclusion is the first-direction/union
distinction — already self-corrected in the note's PRECISION CORRECTION
and UNION CALIBRATION sections, both of which my re-run confirms.

**VERDICT: VERIFIED (no artifact)** — with the concrete coarseness
inventory above recorded as a refinement-layer fact worth keeping.

---

## F-26.3 (shadowed calm) — covered incidentally by Item 1

My fine-grained re-run shows all 264 non-jump points (which include the
shadowed tilted loci δ = 2ν+2|w|, ν<0, and the shadowed corners
δ = −(2ν+2|w|) not otherwise walled) have empty diffs in all six
directions at the finest vocabulary. F-26.3 VERIFIED (stronger than
claimed: calm even at fine grain).

---

## Verdict summary

- **Item 1 (144=144, W_trop = W_FA2): VERIFIED** — independent machinery
  re-run reproduces it; off-wall calm holds at finer key granularity;
  run-1 refutation structure (42×ν=−1 partP-only, 4 shadowed tilted)
  re-verified.
- **Item 2 (edge+ 24/24, edge− 24/24, tilted 8/8): VERIFIED** — 0
  deviations; fb1b's mech recording matches my re-run token-for-token at
  all 144 points.
- **Item 3 (sliver law): FLAW** — the 48/51 count is right, but the 3
  first-direction exceptions are the **edge+-superposed** points
  (1,2,0), (−1,2,0), (2,4,0), not the edge− points named in the note and
  in UNIT 86's record; the note mixes the ≤ and < boundary conventions.
  Erratum required (one line); union law unaffected (exact, 0/51).
- **Item 4 (u₁-live kink law): VERIFIED** — 41 pure, 33 live/8 dead, the
  8 exactly the named set, big_glob 41/41.
- **Item 5 (2-point residue): VERIFIED** — exactly (±1, 4, 1); and the
  note's own union-supersession of the residue is confirmed by my
  re-run (big.P_B present in union at both).
- **Item 6 (coarseness adversarial): VERIFIED (no artifact)** — glob
  tokens are provably coarse (f_B never moves; P_B/Q_B split by
  stratum) but no exactness row breaks under full refinement; union law
  0 violations at finest grain.

Finding 112 core (F-26.1/26.2/26.3): **VERIFIED**. F-26.6 candidate
(ANALYSIS note): sound in substance, with one sign-level erratum
required in its sliver-law paragraph before registration rides on it.
