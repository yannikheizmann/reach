# exp-022 adversarial audit (e24) — v3 unified wall law F-1..F-5 + quadrant anatomy

Auditor: independent critic subagent (re-derivation from first principles +
machine verification at NON-DESIGNED instances + adversarial record checks).
Date: 2026-11-18. Artifacts audited: `experiments/exp-022-general-unit-walls/`
(analysis.md, README.md, probe.py + probe-output.txt, run_exp022.py,
results/exp022-run{,1,2,3}.txt + JSONs). No git operations were used.

Audit tooling (all written under `audits/scratch-critic/`):
- `e24_verify.py` → `e24_verify_output.txt`: 59 independent checks, all OK.
  Re-implements the registered instrument (struct_key, walls_on_line,
  bracket matching) and tests MY OWN first-principles predictions at
  parameter values NEVER measured in any run.
- `e24_probe_nu2.py`: direct partition probe of the coincidence walls.
- `reprod/run_exp022_reprod.py`: the preserved run script, executed with
  outputs redirected to scratch.

Machinery semantics used for the derivations (traced through the source
chain exp-022 → exp-015 → exp-007 → exp-004 → exp-002b/003/pilot): for a
[2,2,3,1] net on the box B=[−2,2]², a level-1 pattern s masks unit j to 0
(s_j=0) or passes u_j = r_j·x + d_j (s_j=1); the level-2 forms are
z_i = Σ_j s_j·W_ij·u_j; a pattern region is {x∈B : s_j=1 ⇒ u_j ≥ 0,
s_j=0 ⇒ u_j ≤ 0} (non-strict on both sides); a path (s,t) is FD iff
dim(region_s)=2 and dim(region_s ∩ {t_i=1 ⇒ z_i ≥ 0, t_i=0 ⇒ z_i ≤ 0})=2;
the terminal is the exact affine form t₁z₁ − t₂z₂ + t₃z₃; struct_key =
(parent dims, all path dims, FD set, FD terminal-merge partition).
Machinery smoke tests (hand-known dims: line→1, point→0, half-box→2,
empty→None) passed.

---

## (a) First-principles re-derivations at NON-DESIGNED instances

### F-1 (unified wall law) — derivation, ν = 5/4 and ν = −3/2 (neither in NUS)

Masked forms of the U1 net (r₁=(1,1), r₂=(1,−1), d₂=0):
- strength form u₁ = x₁+x₂+δ₁ at mask (1,·): max_B|u₁| = |δ₁|+4, so the
  box degeneracies (min_B u₁ = 0 resp. max_B u₁ = 0, i.e. a parent's
  birth/death) are at δ₁ = ±4 = ±max_B|r₁·x|, ν-independently.
- corner form m₁ = u₁ − νu₂ = (1−ν)x₁ + (1+ν)x₂ + δ₁ at mask (1,1):
  max_B|m₁| = |δ₁| + 2|1−ν| + 2|1+ν|.
- reader form −νu₂ at mask (0,1): vanishes iff ν=0 (the bloom).

Instance ν=5/4 (non-designed): c := 2(|1−ν|+|1+ν|) = 2(1/4+9/4) = 5.
At δ₁=+5 the box-min of m₁ is attained at (2,−2), which lies in the live
parent (1,1) (u₁(2,−2)=5 ≥ 0, u₂(2,−2)=4 ≥ 0); for δ₁<5, {m₁≤0}∩P₁₁ is
2-dim (the t₁=0 joints are FD), at δ₁=5 it pinches to the point {(2,−2)}
(dim 0) → FD-set change → wall at +5. At δ₁=−5 the box-max vertex of m₁
is (−2,2) with u₂=−4<0 — and a fortiori at δ₁=−5<−4 all s₁=1 parents are
dead (u₁ ≤ δ₁+4 < 0) → shadowed. **Derived wall set on [−7,7]:
{−4, +4, +5}** — machinery (DS scan and an adversarial 1/8-gap fine scan):
exactly {−4,4,5}, class(−5)=class(−6). VERIFIED, including the c-formula
at a never-measured ν.

Bloom clause at a non-designed internal δ₁=−5/2: for |δ₁|<4 the point
u₁=u₂=0 (= (−δ₁/2,−δ₁/2)) is interior to the box, m₁ is indefinite around
it for ν≠0; the only ν-dependent degeneracy is the zero form −νu₂ at
parent (0,1) at ν=0 → **{0}** — machinery: exactly {0}. VERIFIED.

**FLAW found in the corner clause's general-ν reading.** The clause
"corner wall δ₁ = ±2(|1−ν|+|1+ν|)" is stated in F-1 as a flat law. For
ν<−1 it is FALSE: at ν=−3/2 (c=6) and ν=−5/4 (c=5), machinery shows walls
exactly {−4,4} on [−7,7] — no wall at +c — with class(6)=class(11/2)=
class(13/2). First-principles reason: for ν<−1, m₁ = u₁+|ν|u₂ ≥ 0 is
sign-SEMIDEFINITE on the live parent (1,1), and the box-min vertex
(−2·sgn(1−ν), −2·sgn(1+ν)) = (−2,+2) violates u₂ ≥ 0; the constrained
minimum degenerates at δ₁ = +4, aliasing the strength wall. So the
corner wall needs a ν>1 gate — exactly mirroring the DESIGNED family,
where the corner class (exp-015 `stratum_of`: CIIb-tilted at δ=2ν+2|w|)
exists only for ν>0. The registered NUS grid (−2,…,2) never confronts
this: the only ν<−1 value, ν=−2, gives c=8 outside the [−7,7] scan, so
**every registered prediction is correct**; the symmetrized |·|-formula
is an untested extrapolation that my machinery test refutes. The
analysis's own conjecture caveat ("feasibility-gated recursion") does
not cover this failure mode — the parent (1,1) is FEASIBLE at δ₁=+c; the
infeasibility is of the box-extremal VERTEX within the live parent, a
distinct gate from the stated parent-dead shadowing.

### F-2 (unit degeneracies class-inert) — derivation, non-designed t values

m₁ at mask (1,1) = u₁ − u₂ = (x₁+x₂−3) − (x₁+(t−1)x₂) = (2−t)x₂ − 3.
max_B m₁ = 2|2−t| − 3 = 0 ⟺ t = 1/2 (t = 7/2 outside the scan); the
max-vertex (x₁, 2) with x₁ ≥ 1 is feasible in the live parent (1,1) →
one wall at t=1/2. All other masked forms are t-free or sign-definite on
their parents (z₃ = u₂ ≥ 0 on (1,1) by the parent's own constraint; the
u₂-hyperplane always cuts the box since its x₁-coefficient is 1) → no
other walls; parallelism (t=2: m₁ ≡ −3 < 0, forced bit on both sides) and
axis alignment (t=1) change nothing. Machinery: fine scan of [0,3]
(gap 1/32) gives exactly {1/2}; classes at t=7/8,1,9/8 pairwise equal and
at t=15/8,2,17/8 pairwise equal. VERIFIED.

### F-3 (dead-unit dupe-break) — derivation, non-designed instance

At δ₁=−3: u₁ = x₁−3 ≤ −1 < 0 on B → s₁=1 parents dead; s₁=0 forced.
At parent (0,0) all masked forms vanish → 8 zero-form FD paths, terminal 0.
At parent (0,1): z_i = −νᵢx₂ (sign-definite for νᵢ≠0 → tᵢ = [νᵢ<0]),
z₃ = x₂ ≥ 0 → t₃=1 → exactly 1 FD path, terminal (−ν₁t₁+ν₂t₂+1)x₂;
mixed t dead for same-sign ν's (proportional-form kill).
- Dupe line ν₁=ν₂: terminal ≡ x₂ ≠ 0 always; the only locus is the
  zero-form bloom ν=0. Machinery on the EXTENDED range [−4,4]: exactly
  {0}. The v1 amendment's shadowing argument (m₁ = x₁−3−νx₂ needs a
  live s₁=1 mask; max_B m₁ = 2|ν|−1 vanishing at |ν|=1/2 is shadowed)
  re-derived and confirmed.
- Off-diagonal ν₁+ν₂=1: blooms at ν₁=0,1; terminal-coincidence where the
  p01 terminal vanishes: quadrant (+,−) occurs at ν₁>1 with terminal
  (ν₂+1)x₂ = (2−ν₁)x₂ ≡ 0 ⟺ ν₁=2. Machinery on the EXTENDED range
  [−3,3]: exactly {0,1,2}. VERIFIED beyond the registered [−1,2].
- Anatomy at the NON-DESIGNED point (ν₁,ν₂)=(−1/4,5/4): derived FD =
  8 p00 zero-form paths + p01(1,0,1) with terminal (1−ν₁)x₂ = (5/4)x₂,
  one merged p00 terminal disjoint from it. Machinery: exact match,
  p01 x₂-coefficient = 5/4. VERIFIED (augments the registered (1/4,3/4)).
- Class count 12 over the 8×8 grid: re-measured 12. VERIFIED.

### F-4 (quadrant anatomy) — full re-derivation, 5 non-designed points

Parent regions at δ₁=0 are the four quadrants∩box. Masked forms:
p(0,0): z₁=z₂=z₃≡0 → 8 FD paths, one zero-terminal group.
p(1,0): z₁=z₂=x₁ ≥ 0 (structural dupe, ν-independent), z₃≡0 →
t₁=t₂=1 forced, t₃ free → {(1,1,0),(1,1,1)}, terminal 0 both.
p(0,1): zᵢ = −νᵢx₂ sign-forced (tᵢ=[νᵢ<0]; zero form iff νᵢ=0), z₃=x₂≥0 →
exactly 1 FD path, terminal (−ν₁t₁+ν₂t₂+1)x₂ = quadrant-dependent:
(+,+) x₂ / (−,+) (1−ν₁)x₂ / (+,−) (ν₂+1)x₂ / (−,−) (ν₂−ν₁+1)x₂.
p(1,1): z₃=x₂≥0 → t₃=1 forced (so p11(·,·,0) incl. (0,0,0) never FD);
zᵢ = x₁−νᵢx₂: semidefinite ≥0 for νᵢ≤0 (bit forced to 1), indefinite
for νᵢ>0 (cones) → live sets {(1,1,1)} / +{(1,0,1)} / +{(0,1,1)} /
3-paths by slope order; dupe: mixed bits die → {(1,1,1),(0,0,1)}.
Terminals: (1,1,1)→(ν₂−ν₁+1)x₂, (1,0,1)→x₁+(1−ν₁)x₂,
(0,1,1)→−x₁+(ν₂+1)x₂, (0,0,1)→x₂. Zero group = p00×8+p10×2 = 10.
Permanent merges: p01(+,+) ≡ p11(0,0,1) (x₂); p01(−,−) ≡ p11(1,1,1).
Machine-verified at NON-DESIGNED points (2,5), (3,3), (−3,−5),
(−5/2,1/3), (1/3,−5/2): all FD sets, group-size profiles
([2,10,1,1], [3,10], [2,10], [1,1,1,10]×2), 10-path zero groups, merge
structure, and EVERY FD terminal equal to my closed forms. Note (3,3)
is a (+,+) DUPE: my derivation predicts a 3-group {p01, p11(1,1,1),
p11(0,0,1)} all with terminal x₂ — machinery sizes [3,10]: confirmed.
VERIFIED (and extended beyond the four registered points).

### F-5 (coincidence-wall law) — derivation, two never-measured sweeps

Wall loci in the (ν₁,ν₂) plane at δ₁=0: blooms νᵢ=0 (live-set changes at
p11/p01); global ν₂=ν₁−1 (p11(1,1,1) always live; terminal
(ν₂−ν₁+1)x₂ ≡ 0 → merges into the 10-group, every quadrant where the
line exists); dupe ν₂=ν₁ in (+,+) only (live set 3→2 + terminal merge;
in (−,−) the live set is already {(1,1,1)} and the p01≡p11(1,1,1) merge
is permanent → nothing changes); ν₂=−1 (p01≡0) gated to (+,−).
- Sweep ν₁=2 (never measured; my derivation): {−1, 0, 1, 2}, nothing at
  ν₂=3 (=ν₁+1, retracted: (1,1,0) never FD). Machinery: exactly
  {−1,0,1,2} over [−2, 7/2].
- Sweep ν₁=−2 (never measured): {−3 (global; p11(1,1,1)≡0 AND p01(−,−)≡0
  at the same locus), 0}; dupe at −2 absent; ν₂=−1 gate dead (ν₁<0).
  Machinery: exactly {−3,0} over [−7/2, 2]; dupe at (−2,−2) inert
  (class equal to both sides).
- Registered ν₁=1/2 sweep extended to [−3,3]: {−1,−1/2,0,1/2} — matches
  the recorded/refuted-in-run-2 set, now explained by the v3-1 law.
VERIFIED, including the global-wall and gate claims at non-designed
instances.

**Methodological finding (spike nature of coincidence walls).** The
coincidence walls (ν₂=−1 type; global ν₂=ν₁−1) are ISOLATED on-wall
classes: class(w−ε) = class(w+ε) ≠ class(w) — machine-witnessed at
(2,−1), (2,1), (−2,−3). The registered harness (consecutive-sample
comparison + bisection) can only see such walls when a sample lands
exactly on the locus; my first attempt with an off-grid sweep line
(11/184 gaps) missed all three, while direct partition probing shows
the walls exist exactly there. The registered record is UNAFFECTED: I
checked that every registered spike locus lies on its scan grid
(multiples of 1/8: U3 off-diagonal endpoint 2; U4 sweep points −1, −1/2,
1/2, 1, −2), and the recorded two-sided 2^−23-width brackets are exactly
what on-grid spike detection produces. But the instrument's "walls
exactly {…}" verdicts are, in general, only "no through-going walls
besides the listed ones + no spike walls off the sample grid"; my
first-principles derivation (no other terminal coincidences exist in
these families) closes that gap for the registered sweeps. Future
wall-inventory registrations should add on-locus sampling or
partition-diff probing for spike-type walls.

---

## (b) Adversarial spot-check of the 38 PASS / 0 FAIL v3 record

- Counted `[PASS]` lines in results/exp022-run3.txt: **38**; `[FAIL]`: 0;
  `[RECORDED]`: 3 (v2 sweeps refuted-in-run-2 + U4 grid count, correctly
  not counted as checks). VERDICT SUMMARY line says 38 PASS, 0 FAIL (38
  checks) — consistent; exp022-run3-results.json: 38 checks, 38 pass,
  0 fail, u1=14, u3=12, u4=17, 34.1 s. CONSISTENT.
- **Reproducibility**: executed the preserved run_exp022.py (outputs
  redirected to scratch): VERDICT 38 PASS, 0 FAIL; output file
  byte-identical to the preserved run-3 text (modulo the wall-clock
  line). The artifact was produced by the preserved script.
- Bracket arithmetic cross-check: recorded bracket widths match depth-20
  bisection of the registered grids exactly (2^−20 for width-1 DS gaps,
  2^−19 for the (5,7] gap around the +6 wall, 2^−23 for 1/8-gap sweep
  lines) — the strings are internally consistent with the algorithm.
- Run-1 (exp022-run.txt ≡ exp022-run1.txt, byte-identical): 25 PASS /
  13 FAIL; JSON 25/13, u3=23, u4=59. Failure categories match the
  narrative: (a) harness defect — U2 rotation shows brackets at EVERY
  1/8 step, U3 off-diagonal almost everywhere, U4 sweeps everywhere,
  U3 count 23 (drifting table_key); (b) genuine refutations — the 8
  anatomy checks: machinery p11 live counts 3/2/1 (not 6-of-8; t₃=1
  forced — the region-blindness) and zero-group sizes [1,1,2,10] etc.
  (not 11). Consistent with "a third hand-derivation error, caught by
  the machinery".
- Subtle corroboration of the defect story I verified independently: in
  the dupe-reader family (U1/U5) every FD terminal is δ₁- and ν-free
  (terminal set exactly {0, x₁−x₂}; the dupe cancels), so table_key
  does not drift along U1/U5 lines — explaining why run-1's U1/U5
  checks passed cleanly even under the defective key, while U2 (unit-row
  variation) and U3/U4 lines (ν₁≠ν₂ terminal drift) were confounded.
  The drift appears exactly where the narrative says it should.
- Run-2: 36 PASS / 2 FAIL; JSON 36/2, u3=12, u4=17; the two FAILs are
  exactly the v2-6 sweep sets, whose measured walls ({−1,−1/2,0,1/2} at
  ν₁=1/2; {−3/2,0} at ν₁=−1/2) are precisely the two v3 lessons
  (ν₂=ν₁−1 global; dupe not a wall in (−,−)) and are re-recorded
  verbatim in run-3's [RECORDED] lines. All 16 v2 anatomy checks pass
  in run-2 as claimed.
- Class counts re-measured independently: U1=14, U3=12, U4=17. Wall
  clocks: 47.0/31.3/34.1 s vs claimed 47/31/34 s. CONSISTENT.
- Minor artifact nit (not a results flaw): run_exp022.py's docstring
  still says "THIS script is run-2" although the file is the run-3
  version (contains the v3 checks, writes run-3 outputs) — stale prose
  from the edit-in-place evolution of the harness.

## (c) Quadrant-anatomy claims

All F-4 anatomy claims re-derived from the three-way sign law (see (a))
and machine-confirmed at the four registered points (via the reproduced
run) plus FIVE non-designed points including a (+,+) dupe (3,3) with
the 3-group {p01, p11(1,1,1), p11(0,0,1)} (all terminals x₂) — a
consequence of the law not explicitly stated in the analysis but
implied by v2-1's dupe clause; machinery agrees (sizes [3,10]).
p11(0,0,0) never FD (t₃ forced), zero group = 10, permanent merges,
per-quadrant p01 terminals — all exact. One nuance: the registered
"zero-terminal group (10 paths)" check verifies the 10-path group
exists; my closed-form terminal check additionally confirms the shared
terminal is literally the zero form. No inconsistencies found.

---

## Per-claim verdicts

| Claim | Verdict | Evidence |
|---|---|---|
| F-1 strength walls δ₁=±max_B\|r₁·x\|=±4 at every ν | **VERIFIED** | Re-derived; machinery at ν=5/4, −3/2, −5/4, 3 (non-designed): walls exactly include ±4 everywhere |
| F-1 corner wall δ₁=±2(\|1−ν\|+\|1+ν\|), (1,1)-mask | **VERIFIED on the registered grid / FLAW as a general ν-law** | +6 at ν=3/2 and +5 at ν=5/4 confirmed (derivation + machinery); but at ν=−3/2 and ν=−5/4 machinery shows NO wall at +c (walls exactly {−4,4}; class(6)=class(11/2)=class(13/2)) although the (1,1) mask is live — m₁=u₁+\|ν\|u₂ is semidefinite on the parent and the box-min vertex (−2,2) violates u₂≥0; the clause needs a ν>1 gate (mirroring the designed family's ν>0 corner). No registered prediction is affected (ν=−2 gives c=8, outside scan) |
| F-1 shadowing clause (parent-dead invisibility) | **VERIFIED** | class(−6)=class(−5) at ν=3/2 and class(−5)=class(−6) at ν=5/4, machine-witnessed; re-derived (u₁ ≤ δ₁+4 < 0 kills s₁=1 parents) |
| F-1 bloom ν=0, only boundary on internal-δ₁ ν-lines | **VERIFIED** | Derived (zero form −νu₂ at parent (0,1); m₁ indefinite at interior point for ν≠0); machinery at non-designed δ₁=−5/2 and registered δ₁∈{−3,−1,1,3}: exactly {0} |
| F-2 one wall at t=1/2; t=1, t=2 inert | **VERIFIED** | max_B(2−t)x₂−3=0 re-derived; fine scan [0,3]: exactly {1/2}; classes equal around t=1 and t=2 |
| F-3 U3: 12 classes; dupe-line {0}; off-diag {0,1,2}; p01≡0 coincidence at endpoint 2 | **VERIFIED** | Re-measured 12; {0} on extended [−4,4]; {0,1,2} on extended [−3,3]; anatomy at non-designed (−1/4,5/4) exact; shadowing of the ±1/2 loci re-derived (u₁=x₁−3<0 on B) |
| F-3 FD anatomy at (1/4,3/4) (9 paths, one merged p00 terminal, disjoint x₂) | **VERIFIED** | Reproduced in the re-run; extended to (−1/4,5/4) |
| F-4 quadrant law (all sub-claims) | **VERIFIED** | Fully re-derived from the sign law; machinery at 5 non-designed points: FD sets, live sets (incl. dupe {(1,1,1),(0,0,1)}), terminals (all closed forms exact), 10-path zero group, permanent merges, profiles [2,10,1,1]/[1,1,1,10]×2/[2,10] and [3,10] at a dupe |
| F-5 blooms νᵢ=0 | **VERIFIED** | In every sweep measured |
| F-5 ν₂=ν₁−1 GLOBAL wall | **VERIFIED** | Machine-confirmed at never-measured (2,1) and (−2,−3) (partition merges exactly there; zero group 10→11 resp. 12); consistent with run-2's refutation and run-3's sweeps |
| F-5 dupe wall only in (+,+), inert in (−,−) | **VERIFIED** | Wall at (2,2) in sweep ν₁=2; no wall at (−2,−2) (class equal to both sides) |
| F-5 ν₂=−1 (p01≡0) gated to (+,−) | **VERIFIED** | Wall at (2,−1) in sweep ν₁=2; absent at ν₁=−1, −2 (gate dead) |
| F-5 sweeps ν₁=1 → {−1,0,1}; ν₁=−1 → {−2,0} | **VERIFIED** | Reproduced exactly (registered regression + re-run of preserved script) |
| F-5 retracted lines (ν₂=ν₁±1 as p11-internal, ν₂=1) | **VERIFIED (as retractions)** | No wall at ν₂=3=ν₁+1 in sweep ν₁=2; (1,1,0)/(0,0,0) never FD |
| F-6 class counts 14/12/17 | **VERIFIED (measured)** | Re-measured 14/12/17; note U4=17 is RECORDED (no registered prediction) — the analysis's "machine-verified F-1..F-7" phrasing is fine for a measured count but 17 was never a prediction |
| 38 PASS / 0 FAIL v3 record | **VERIFIED** | 38 [PASS] lines counted; JSON consistent; preserved script reproduces the output byte-for-byte; bracket arithmetic internally consistent |
| Provenance narrative (probe → v1 → run-1 25/13 → v2 → run-2 36/2 → v3 → run-3 38/0) | **VERIFIED** | All counts, wall-clocks, failure categories, and recorded refutation details match the preserved artifacts; run-1's selective confounding (U2/U3/U4 yes, U1/U5 no) explained and machine-checked via terminal drift-freeness; exp022-run.txt ≡ exp022-run1.txt byte-identical |
| Quadrant-anatomy claims (c) | **VERIFIED** | See F-4 above; no inconsistencies |

### New findings contributed by this audit (beyond verification)

1. **Corner-clause counterexample (the one substantive flaw):** the
   F-1 corner formula δ₁=±2(|1−ν|+|1+ν|) fails for ν<−1 (machine-demonstrated
   at ν=−3/2, −5/4: no wall at +c). Correct statement: corner wall at
   +2(|1−ν|+|1+ν|) exists only for ν>1 (aliasing ±4 for |ν|≤1;
   −c always parent-dead-shadowed). This mirrors the designed family's
   ν>0 corner and should be folded into the conjecture-grade law (a
   vertex-feasibility gate, distinct from the parent-dead shadowing).
2. **Spike nature of coincidence walls:** p01-type and global
   coincidence walls are isolated on-wall classes (sides equal,
   on-wall differs) — machine-witnessed at (2,−1), (2,1), (−2,−3). The
   consecutive-sample harness is blind to them off the sample grid. The
   registered runs are unaffected (all registered spike loci are grid
   points), but future registrations should sample predicted loci
   exactly or probe partitions directly.
3. **Dupe-point 3-group:** at a (+,+) dupe the terminal-merge structure
   is a 3-group {p01, p11(1,1,1), p11(0,0,1)} (sizes [3,10]) — implied
   by v2-1 but nowhere stated or checked in the runs; machine-confirmed
   at (3,3).

## Bottom line

The 38/0 v3 record is genuine, reproducible, and every registered
wall-law prediction I re-derived from first principles holds — at the
registered points AND at never-measured instances (including two whole
new sweeps and five new anatomy points). One substantive flaw in the
analysis's stated law was found (the corner clause's ν<−1 branch), plus
one instrument-level caveat (spike-wall blindness off the sample grid)
that does not touch the registered record.
