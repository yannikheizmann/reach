# PREREGISTRATION FE-P3 — the arrangement-confinement law in its
# REFUTABLE CLOSED FORM, on a FRESH pinned universe (exp-040)

Written 2026-11-20 (window 8 late). Status at writing: F-29.6
(arrangement confinement, F-E) was adjudicated λ66-B on 2026-11-20
and REGISTERED IN ITS REFUTABLE RESTATEMENT with ERRATUM
E-029-audit; the restatement tested here is VERBATIM the one
given by the second hand (audits/critique-l66b-exp029-
falsifiability.md, item (6), lines 111–120), and this run is the
RECORDED FOLLOW-UP OBLIGATION from that adjudication ("a fresh
preregistered closed-form confirmation remains the recorded
follow-up obligation"). The two-hands rule binds at registration:
this prereg is committed BEFORE the run; the executor may run
first-hand; all findings CANDIDATE pending the second hand.

## §0 — Question

Does the arrangement-confinement law hold when the moving
carriers are enumerated in CLOSED FORM from the net parameters
alone (no deep_path_data in the prediction), on a FRESH pinned
universe disjoint from exp-029's 414 members and exp-030's 16
combos, with the changed-set census taken SYMMETRICALLY (A-side
and B-side both counted)?

The law (refutable form): for every combinatorial entry that
changes across a clean wall crossing, the entry's old region
and/or new region touches (in closure) at least one line-position
of the closed-form moving set at the entry's parent.

## §1 — The closed form (VERBATIM the λ66-B restatement; frozen)

Enumerate the moved arrangement in CLOSED FORM from the net
parameters — u₁-line w·x₁+δ = 0 and, at each parent s, z-row kink
lines (W₁·diag(s)·W₀)·x + W₁·diag(s)·b₀ = 0 — independent of
deep_path_data. Both nets contribute their own lines; the moving
set at parent s = those lines (from net and net_x) that share a
normal (l₁,l₂) with another line at a DIFFERENT offset l₃.
(This is `closed_lines(net, net_x, s)` from
audits/scratch-l66b/audit67_census.py, logic frozen verbatim.)

The regions (the TEST OBJECTS, not the prediction) come from the
frozen exp-029 machinery: dims1 regions =
e2b.unit_cons_from_state(tropics.net_sigma1(net), s) + BBOX;
path/fd regions = R.joint_cons(net, s, t, pd) with
pd = deep_path_data(net) (machinery verbatim; regions are what
the law constrains, so machinery computation here is not
circularity — the circularity defect λ66-B found lived in the
PREDICTION, which is now closed-form).

## §2 — Fresh universe (pinned LCG; frozen)

For k = 1..40: g = lcg(seed 1000·k + 80009) (the standard LCG:
x ← (1664525·x + 1013904223) mod 2³²; values v() = F(next(g)
% 25 − 12, 6)). Draw w = nonzero(v()), ν = nonzero(v()) —
values on the 1/6 grid in [−2, 2], both signs possible, ν ≠ 0.
This seed family is DISJOINT from every recorded cohort
convention (exp-029's family; exp-030's 16 combos; exp-032/033's
seeds 1000k+70007; the LCG cohort nets' 1000k+7). The executor
ASSERTS the drawn (w, ν) pairs do not occur in exp-029's stored
members (results-e029.json fam names) nor equal exp-030's 16
(W, NUS) combos.

Walls (from the REGISTERED Wall Law F-33.1; the wall law is not
under test here — it defines the moves): walls(w, ν) =
{2|w|, −2|w|} ∪ {2ν + 2|w|} if ν > 0, sorted.

Members (δ values, per exp-030's PIN structure): bounds =
[walls[0] − 6] + walls + [walls[−1] + 6]; member δ = midpoint of
each consecutive-bounds interval (off-wall by construction).

## §3 — The crossings (frozen; exp-029 PIN-2/PIN-3 conventions)

From each member δ: dmin = min distance to a wall; target wall =
the nearest, ties → the LARGER wall value; dcross = δ + (±)·2·dmin
(signed toward and past the target). Each (w, ν, δ) member
generates exactly one crossing record (net = net_wnu(w, δ, ν),
net_x = net_wnu(w, dcross, ν)). Clean by construction: the open
interval (δ, dcross) contains exactly the one target wall, and
dcross is off-wall (mirror of an off-wall point). No on-wall
members, no multi-wall crossings — F-29.6's census scope is clean
crossings only, matching the adjudicated in-cohort census.

## §4 — The symmetric census (frozen; λ66-B logic verbatim)

Per crossing record, states stA/stB = {dims1 map, path dims, fd
set} via the frozen machinery (fd = paths at parents with
dims1(s)=2 and path dim 2). CHANGED entries =
  (a) dims1: s with stA.dims1[s] ≠ stB.dims1[s] (either side;
      None counts as a value);
  (b) paths: the SYMMETRIC DIFFERENCE with dim comparison —
      (s,t) in A with dim ≠ stB's (including absent-in-B:
      A-only) and (s,t) in B absent-in-A (B-only);
  (c) fd: stA.fd Δ stB.fd.
For each changed entry: moving set = closed_lines(net, net_x, s)
(§1); PASS iff old region or new region (whichever exist —
B-only has only the new; A-only only the old) touches a
moving-line position (R.touches verbatim).

## §5 — Controls and attribution (reported, not gated)

Verbatim λ66-B: unchanged-entry base rates (paths and dims1,
with the dim-is-not-None guard); moving-set size histogram
(positions and distinct normals); attribution (u1-only / zrow-
only / both / neither); parent-kind split (s[0] active or not);
and the deep_path-vs-closed-form moving-set comparison count
(the circularity monitor — reported; any mismatch EXHIBITED).

## §6 — Verdicts (frozen bars)

- PRIMARY: falsifier count over the FULL symmetric census
  (a)+(b)+(c). 0 falsifiers ⟹ the refutable restatement is
  CONFIRMED at this fresh universe (out-of-cohort, closed-form
  prediction, symmetric census) and F-29.6's registration
  upgrades to that scope, with the honest counts and base-rate
  separation recorded. ≥ 1 falsifier ⟹ REFUTED at this scope;
  the falsifier exhibited (entry, both regions, the closed-form
  moving set — machine-checkable by rerun).
- No other pass/fail bars. The base-rate separation and
  attribution shares are HONESTY constraints on the REPORT,
  not gates: the confirmation statement must quote them
  alongside the X/X count, per λ66-B's item (7) finding.
- Expected-magnitude predictions are NOT preregistered (no
  in-cohort numbers are extrapolated; the in-cohort census is
  6147/6147 A-side + 2091 B-side, base rates 98.4%/97.1%,
  recorded as context only).

## §7 — Guardrails (frozen)

- Class-10 cache discipline: any module-level cache in the
  imported machinery that keys on nets (e.g. deep_path_data
  memoization) is either content-addressed or cleared per
  member; the executor records which caches exist and the
  handling (verbatim audit trail in the output).
- Determinism: pinned LCG; full stdout preserved in-repo;
  results JSON with per-record falsifier exhibits.
- No editing of frozen files; deviations = dated layers.
- Frozen prereg: this file is committed before the executor
  runs; the executor cites it and never contradicts §1–§6.

---

## DATED LAYER 2026-11-20 (PIN-3a, recorded BEFORE the run; body above
## preserved verbatim): the §3 "clean by construction" claim is WRONG
## in two edge cases — the executor applies the clean-crossing filter
## explicitly

Hand-check after freezing, before execution: the mirror construction
dcross = δ ± 2·dmin (ties → LARGER wall) does NOT always give a
single-wall open interval. (a) TIE case: δ equidistant between two
walls, target = larger, dcross = 2·target − δ can overshoot the NEXT
wall (e.g. W=1, ν=1: walls {−2, 2, 4}; δ=0 ties, target=2, dcross=4
— ON the third wall: on-wall endpoint). (b) CLUSTERED case: when the
gap past the target wall is ≤ dmin, dcross lands beyond the next
wall (multi-wall interval; e.g. W=1, ν=1/2: walls {−2, 2, 3}; δ=5/2
midpoint, target=3, dcross=7/2 > 3 fine — but δ=1/2, target=2,
dcross=7/2 ≥ 3: interval (1/2, 7/2) contains BOTH 2 and 3).

OPERATIONALIZATION (exp-029 PIN-3 convention, verbatim): the
executor applies the clean-crossing filter — the open interval
(δ, dcross) must contain EXACTLY one registered wall and dcross
must be off-wall; excluded records are PRESERVED in the results
JSON as "boundary_artifacts" with their wall-in-interval lists
(never silently dropped). The census §4 runs on the clean records
only. This is a strict reading of §0's scope ("F-29.6's census
scope is clean crossings only, matching the adjudicated in-cohort
census") — no other § of the frozen body is altered.
