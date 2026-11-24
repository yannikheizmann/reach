# ADV-B2 adversarial audit verdict (lambda74, 2026-11-20)

Target: audits/scratch-exp038-landing/b2-RESOLUTION.md (R1–R5, NO
COINCIDENCE verdict), its probes b2-coincidence-probe.py /
b2-p3-verify.py, and the frozen build_atoms machinery.

Verdict per claim (all checks exact-rational, seconds-scale; every
inconsistency carries a self-verifying certificate y with y@A=0,
y@t=1, re-verified from raw data):

1. Counting convention ..................... CONFIRMED
2. R2 identity (incl. edge cases) .......... CONFIRMED (916/916)
3. R3 subsumption .......................... INSUFFICIENTLY STATED
   (blanket reading BROKEN: 8/28 KMPS sign-variants provably NOT in
   our span over the rung-2 library)
4. R4 pair atoms quadratic / no PWL family . CONFIRMED
5. R5/P1 witness not in registered span ..... CONFIRMED
   (independent solver + 64 generic non-collinear samples, rank 23)
6. P2 a-fortiori direction .................. INSUFFICIENTLY STATED
   (direction is VALID but needs the bridge identity; conclusion
   survives and is now also first-hand vs the correct KMPS family)
7. Arithmetic citations ..................... CONFIRMED (7/7)

## Item 3 — R3: what is true and what is not

VERIFIED: dual_raw (exp-038 run_exp038.py:75-94) for wall pair {x1,x2}
emits (1,1,0),(1,-1,0) = exactly l1+l2, l1-l2 through the crossing, so
at rung 2 every WALL pair is difference-covered; build_atoms emits
s∈{+1,-1} per canonical line (8 singles over 4 lines), so ONE stored
line gives both sigma(+(l1-l2)) and sigma(-(l1-l2)); R2 then puts
max(li,lj) in our single-hinge span LIBRARY-GLOBALLY (function
identity, checked to 1e9 from the crossing, on kinks, at the origin)
— not merely "over the wall-pair crossings".

BROKEN as a blanket statement: over the enriched rung-2 library
L={x1,x2,x1+x2,x1-x2}, 8 of the 28 KMPS sign-variant atoms (and 1 of
the 6 unsigned pairs) have difference lines NOT in L and are PROVABLY
outside our span (certificates verified): e.g. max(x2,x1-x2) (diff
2x2-x1), max(x1,-(x1+x2)) (diff 2x1+x2). So "our dictionary ⊇ the
Breiman closure pieces" over L is false, and "F-38.1's rung-2
negative is strictly stronger than a Breiman-2-term negative over the
same crossing structure" holds only for the difference-COVERED pairs
(all wall pairs, all |l|, 20/28 sign variants in the witness config).
Minimal repair: scope R3 to pairs whose difference line lies in the
rung-2 line set (up to scale); state the subsumption as global
function-level; keep the strictly-stronger claim only in that scope.
(In the witness instance the Breiman-over-L negative also holds
first-hand: witness not in the 31-atom KMPS span, certificate.)

## Item 6 — P2 a-fortiori: the missing bridge

The claim "zero-extended family is strictly larger" is TRUE at span
level but was never justified: max(l1,l2) is NOT max(0,l1,l2) minus
anything obvious, and Z ⊇ KMPS is not a set containment of atoms.
The valid bridge (verified 916/916 incl. edge cases):
max(a,b) = max(0,a,b) + max(0,-a,-b) - sigma(-a) - sigma(-b),
which needs only SIGN closure of the library (all four RHS terms are
Z-atoms), not difference closure. Mechanically: 24/24 KMPS pair atoms
are in span Z (64 samples); witness max(0,x1,x2) IS a Z atom (P3
degeneracy reproduced) but NOT in the KMPS span, so span(Z) ⊋
span(KMPS) and the a-fortiori direction is the correct one.
Redundantly, the product is now shown DIRECTLY outside the correct
KMPS family (31 atoms incl. same-line |l| atoms, 64 samples, rank 11,
certificate) and outside Z (rank 17, matching the orchestrator's 17).
Minimal repair: paste the bridge identity as the justification.

## Confirmed items (evidence)

- Counting convention: sigma(l)=max(0',l) is a max of 2 affine
  functions (zero affine counts), so our singles are their arity-2
  atoms in disguise; the witness is literally a Z atom (index 11) —
  P3 was degenerate by construction. The n=2 KMPS negative also
  holds first-hand: gradient-jump argument (a max(l1,l2) combination
  has constant gradient jump along each full kink line; the witness
  needs jump (-1,1) on the ray x1=x2>0 and 0 on x1=x2<0) +
  mechanical confirmation over L.
- R2: 916 instances (300x3 seeded random + 16 structured edge cases:
  l1=l2, l1=-l2, constants, both constant, 1e18-scale rationals,
  points on kinks, origin, far on kink, parallel lines), 0 failures.
- R4: exact mixed/second differences 1, 2, 2 on activation cones
  (incl. parallel-lines pair x1(x1+3)); affine through 3
  non-collinear cone points fails at 4/5 further points; product not
  in KMPS span on 64 samples AND on 6 points of the single kink-free
  cell {x1>2x2>0} where every KMPS combination is provably affine.
- R5/P1: independent solver, own 64-point design (8 cones x (6
  non-collinear interior + 2 nearline), >=5 strictly inside each cone,
  disjoint from the orchestrator's points, no collinear triples per
  cone): consistent=False, rank 23/35, certificate verified;
  orchestrator's 40-sample design reproduced exactly (inconsistent,
  rank 23); rank 23 is the function-space rank (identical on 40 and 64
  generic samples) — their collinear-ray sample design did NOT
  distort the conclusion.
- Arithmetic: 5/72>1/16; 13/576<1/16; 25/1296=50/2592>5/2592 with
  factor EXACTLY 10; plus 5/72>13/576 and 1/72=8/576>5/576 — all PASS.

## Net effect on b2-RESOLUTION.md

VERDICT "NO COINCIDENCE" SURVIVES (both separators first-hand with
certificates: witness outside our span; product outside the KMPS
span). Required edits before the registration pastes: (i) rescope R3
and the "strictly stronger" sentence to difference-covered pairs
(wall pairs always covered at rung 2) and make the subsumption
library-global; (ii) add the A4 bridge identity as the P2 a-fortiori
justification. No claim of R1-R5 needs to be retracted.

## Probe scripts (all under audits/scratch-exp038-landing/)

- adv-b2-common.py        (solver w/ certificates, sample design, families, self-tests)
- adv-b2-r2-identity.py    (R2 + A4 bridge + sign closure + global check)
- adv-b2-r3-scope.py       (28-atom coverage/membership table, dual premise)
- adv-b2-r4-p2.py          (quadracity, counterexample hunt, a-fortiori audit)
- adv-b2-r5-p1.py          (P1 independent + reproduction)
- adv-b2-arith.py         (arithmetic citations)
