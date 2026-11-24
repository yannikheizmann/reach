# exp-022 analysis — the general-architecture wall inventory (third family)

Status: **COMPLETE** (probe → registration v1 → run-1 [preserved] →
v2 → run-2 → v3 → run-3: 38 PASS / 0 FAIL). All arithmetic exact
(Fractions); CPU-only; wall-clock: run-1 47 s, run-2 31 s, run-3 34 s.

## Question (M005 Remark 3's open part; STATE next-action #2)

Do the QDADD phase-diagram wall types (edge |δ|=2|w|, corner
δ=2ν+2|w|, reader-sign ν=0) persist beyond the DESIGNED level-1
units, and do general architectures introduce NEW wall types?

## Provenance chain (the discipline record)

- **Probe** (probe.py + probe-output.txt): S0–S4b; established the
  drift-free structural key (dims + feasibility + FD merge
  partition) as the instrument (table_key drifts trivially under
  unit-row variation) and produced the unified-law hypothesis.
  Two hand-derivation errors were caught by the machinery during
  the probe (parent-blind, then masking-blind) — recorded in the
  README + the session-16 erratum.
- **Registration v1 FROZEN** (commit d122ab7) + one dated pre-run
  amendment (0d6c022: the ±1/2 dupe-line walls are shadowed at
  δ₁=−3).
- **run-1** (results/exp022-run1.txt, PRESERVED): 25 PASS / 13
  FAIL. Failure categories: (a) run-harness instrument defect —
  the line-scan helpers returned table_key instead of the
  registered struct_key, confounding U2/U3-lines/U4-sweeps
  (spurious changes at every drifting grid point); (b) GENUINE
  prediction failures: the v1 p(1,1) anatomy was REGION-blind
  (parent (1,1) is the first quadrant ∩ box: z₃=x₂≥0 forces t₃=1;
  the z-lines cut only cones — live counts 3/2/1, not 6-of-8).
  A third hand-derivation error, again caught by the machinery.
- **v2 registration** (quadrant law, corrected partitions, 10-
  path zero group, permanent merges, corrected candidate lines,
  NEW anatomy points) → **run-2**: 36 PASS / 2 FAIL. All v1
  items pass under the registered instrument; all 16 v2 anatomy
  checks pass; the two v2 sweep FAILs teach: ν₂=ν₁−1 is a GLOBAL
  wall (the always-live p11(1,1,1) terminal (ν₂−ν₁+1)x₂ ≡ 0), and
  the dupe is a wall ONLY in (+,+).
- **v3 registration** (the corrected coincidence-wall law; two
  NEW sweeps ν₁=±1) → **run-3**: **38 PASS / 0 FAIL**.

## Findings

**F-1 (the unified wall law; v1 P-1, verified).** For the
generic-unit family (r₁=(1,1), r₂=(1,−1), the ν-reader), every
structural class boundary on the registered lines is a masked-form
box-max/min degeneracy at a feasible mask, or a zero-form locus:
strength walls δ₁=±max_B|r₁·x| = ±4 at every ν (the designed
|δ|=2|w| is the axis special case); the corner wall
δ₁=±2(|1−ν|+|1+ν|) at the (1,1)-mask form (exactly +6 at ν=3/2;
aliasing ±4 for |ν|≤1; outside scan at ν=2); the bloom at ν=0
(the only boundary on internal-δ₁ ν-lines). **Shadowing** (a law
clause, machine-witnessed): the corner wall at −6 is INVISIBLE at
ν=3/2 because the s₁=1 masks are dead for δ₁<−4 (killed by the
strength wall first): class(−6)=class(−5).

> **[2026-11-18 DATED CORRECTION (E24 audit; main-agent
> machine-confirmed — verify_e24_corner_flaw.py, ALL PASS).]** The
> corner clause above, read as a flat ν-law, is FALSE for ν<−1:
> at ν=−3/2 (c=6) and ν=−5/4 (c=5) there is NO wall at +c
> (class(11/2)=class(6)=class(13/2), resp. equal across 5; walls
> exactly {−4,+4}) although the (1,1) mask is live. Mechanism
> (first-principles, confirmed): for ν<−1 the corner form
> m₁ = u₁+|ν|u₂ ≥ 0 is sign-SEMIDEFINITE on the live parent, so
> the t₁=0 joints are never FD and the box-min vertex (−2,+2)
> violates u₂≥0; the constrained minimum degenerates at δ₁=+4,
> aliasing the strength wall. Correct general clause: **the
> corner wall at +2(|1−ν|+|1+ν|) exists only for ν>1** (aliasing
> ±4 for |ν|≤1; the −c side always parent-dead-shadowed) — a
> VERTEX-FEASIBILITY gate within the live parent, distinct from
> the parent-dead shadowing clause, mirroring the designed
> family's ν>0 corner. No registered prediction is affected
> (the registered grid's only ν<−1 value, ν=−2, has c=8, outside
> the scan). Same-day main-agent check note: at ν=−3/2 the
> strength walls are through-going WITH isolated on-wall
> degenerate classes at exactly δ₁=±4 (the dying parent's region
> is the single box vertex: dims None/0/2 — three classes
> meeting at the wall). E24 also contributes two non-FLAW
> findings, recorded here: (i) *methodological* — the
> coincidence walls (ν₂=−1 type; global ν₂=ν₁−1) are isolated
> on-wall SPIKES (class(w−ε)=class(w+ε)≠class(w)), invisible to
> the consecutive-sample harness off the sample grid; the
> registered runs are UNAFFECTED (every registered spike locus
> lies on its scan grid — critic-verified), but future
> wall-inventory registrations must sample predicted loci
> exactly or partition-probe; (ii) *phrasing* — U4's class
> count 17 is a RECORDED measurement, never a registered
> prediction ("machine-verified F-1..F-7" is fine for measured
> counts; predictions are listed separately). Full audit:
> audits/scratch-critic/e24_exp022_report.md (59/59 independent
> critic checks OK; byte-identical reproduction of run-3).]**

**F-2 (unit degeneracies are class-inert; v1 P-2).** The rotation
r₂=(1,−1+t) has exactly ONE structural wall, at t=1/2 (the m₁
box-max: max_B(2−t)x₂−3 = 0). Parallel units (t=2) and axis
alignment (t=1) produce NO class change.

**F-3 (the dead-unit dupe-break; U3, v1 P-3/P-4).** At δ₁=−3
(unit 1 dead): 12 structural classes over the 8×8 (ν₁,ν₂) grid;
dupe-line walls exactly {0} (bloom; the probe's apparent 1/2 was
the bloom's exit-side paired event — the ±1/2 m₁ walls are
shadowed); off-diagonal ν₁+ν₂=1 walls exactly {0, 1, 2} — the
endpoint 2 is the p01≡0 coincidence (ν₂=−1 in (+,−)), the first
observed instance of the terminal-coincidence type. FD anatomy at
(1/4,3/4): 9 paths — 8 zero-form paths at p(0,0) sharing ONE
merged terminal + (0,0,1)@p(0,1)→x₂ (machine-verified MATCH).

**F-4 (the both-alive anatomy: the sign/quadrant law; U4, v2).**
At δ₁=0 the per-parent FD structure follows a three-way sign law
for each masked form: ZERO on the parent → both branches;
sign-SEMIDEFINITE → bit forced; INDEFINITE → cones (within the
parent REGION). Consequences, all machine-verified at 4 new
points: p(0,0): 8 paths, terminal 0; p(1,0): 2 paths
((1,1,0),(1,1,1)) — the dupe is STRUCTURAL there (z₁=z₂=x₁
identically, independent of ν's), terminal 0; p(0,1): exactly 1
FD path, bits sign-forced tᵢ=[νᵢ<0], t₃=1, terminal per quadrant:
(+,+) x₂ / (−,+) (1−ν₁)x₂ / (+,−) (ν₂+1)x₂ / (−,−) (ν₂−ν₁+1)x₂;
p(1,1): t₃=1 forced; live sets: both ν≤0 → {(1,1,1)};
ν₁>0,ν₂≤0 → {(1,1,1),(0,1,1)}; ν₁≤0,ν₂>0 → {(1,1,1),(1,0,1)};
both>0 → 3 paths by slope order; dupe → {(1,1,1),(0,0,1)}.
Zero-terminal group = 10 paths (p11(0,0,0) never FD). Permanent
cross-parent merges: p01(+,+)≡p11(0,0,1); p01(−,−)≡p11(1,1,1).
Group-size profiles match the machinery exactly at all four
points ([1,1,2,10], [1,1,1,10]×2, [2,10]).

**F-5 (the corrected coincidence-wall law; v3, verified on two new
sweeps).** Walls in the (ν₁,ν₂) plane at δ₁=0: blooms νᵢ=0;
**ν₂=ν₁−1 globally** (the always-live p11(1,1,1) terminal
(ν₂−ν₁+1)x₂ ≡ 0 merges into the zero group); the dupe ν₂=ν₁ only
in (+,+) (live-set 3→2 + terminal merge; inert in (−,−));
ν₂=−1 (p01≡0) in (+,−). Verified: sweep ν₁=1 → walls exactly
{−1,0,1}; sweep ν₁=−1 → {−2,0} (the global wall at the endpoint;
the dupe at −1 correctly absent). RETRACTED (v1, dead paths):
ν₂=ν₁±1 as p11 x₀-group-internal, ν₂=1.

**F-6 (class counts).** Generic units (U1): 14 (vs 8 designed);
dead-unit no-dupe (U3): 12; both-alive no-dupe (U4): 17.

**F-7 (the dupe-kill generalizes).** Same-sign νᵢ at a live
parent: proportional forms z₁ ∥ z₂ kill the mixed t-bits; more
generally each masked form's sign on the parent region forces or
frees its bit (F-4's three-way law). The designed families'
dupe-kill is the equality case of the proportional law.

## What is proved vs conjectured

- Machine-verified at all registered points: F-1..F-7 as stated,
  under the exact-arithmetic machinery (dims via dim2d on
  Fractions; terminal merging via canonical state keys).
- NOT yet proved in general (conjecture-grade, the next theory
  target): (i) the box-max wall law as a theorem for all
  architectures/masks (the shadowing clause makes it a
  feasibility-gated recursion); (ii) the coincidence-wall law
  beyond the registered reader structure; (iii) finiteness of
  wall types per architecture (M005 Remark 3's original question
  — now with two positive instances at d=2 and a candidate
  taxonomy: feasibility walls (box-max/zero-form) + live-set
  walls (cone births/deaths at the dupe) + terminal-coincidence
  walls (algebraic loci)).

## Process lessons (recorded for the programme)

1. The machinery is the arbiter: THREE hand-derivation errors
   (parent-blind, masking-blind, region-blind) were caught by it
   in sequence; each correction sharpened the law.
2. Instrument discipline: table_key drifts under unit-row
   variation; the drift-free structural key (dims + feasibility +
   FD merge partition) is the registered instrument for wall
   inventory work. run-1's harness wired the wrong key — preserved
   verbatim, fixed, re-run (the exp-021 precedent).
3. On-wall sample points produce PAIRED events (enter/leave the
   wall class) — fine grids + bisection with closed bracket
   matching (lo ≤ p ≤ hi) handle them.
