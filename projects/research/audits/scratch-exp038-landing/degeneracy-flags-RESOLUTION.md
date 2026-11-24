# DEGENERACY-FLAG AUDIT — RESOLUTION (2026-11-20, first-hand)
**Closes the two landing-audit flags raised by the ladder-dynamics
worker (ladder-dynamics-analysis-2026-11-20.md §6.2): rand06 r2
d2_min = '0' and rand23 r1 mass_within_quarter = '0'. Probe:
degeneracy-flag-audit.py (same directory, seconds-scale, uses the
frozen executors' own deterministic machinery: fc1.random_net,
fc1.reps.build, run_exp038.wall_triple_points).**

## Flag 1 — rand06 rung-2 d2_min = 0 (transcript line 82)

rand06 has 7 walls and 3 triple points; **one of them is exactly
(1, 4) — a half-integer point that lies ON the initial 17×17
constraint grid** (cons_pts = fc1.grid_points(−4, 4, 1/2), the
289-point iter-1 grid). The other two triples ((1, 7/3) and
(18/11, 5/3)) are at positive squared distance from the grid
(1/36 and 101/2178).

Resolution: **not a bug, and mechanically unremarkable** — a grid
constraint point coincides exactly with a wall-concurrency vertex,
so a zero-distance support point requires no exotic explanation
(the support point at d²=0 is either the grid point (1,4) itself
or a failure-injected cell vertex sitting on a triple; both
sources exist by construction — the witness-scan falsifier injects
cell vertices, and vertices of the arrangement include its triple
points). **Structurally it is meaningful and consistent with the
concurrency-obstruction story:** the dual certificate can and did
place support EXACTLY on the obstruction vertex. Caveat for the
results layer: rand06's cross-rung d2_min drop (1/263538 → 0) is
driven by grid-coincidence availability, not by a subtle
localization character change — state this when citing the
monotone-d2_min candidate law (11/11 still holds; rand06 is one of
its strict cases either way).

## Flag 2 — rand23 rung-1 mass_within_quarter = 0 (line 128)

Arithmetically confirmed: observed d2_min = 5/72 ≈ 0.06944 >
1/16 = 0.0625 — the NEAREST support point misses the quarter-ball
(dist ≤ 1/4 ⟺ d² ≤ 1/16) by a hair (distance ≈ 0.2635 vs 0.25).
Both of rand23's triple points ((1/2, 5/3) and (17/18, −4/3)) are
box-interior. So mass = 0 is **correct arithmetic, not a defect**,
and it is a genuine finding: **rand23's rung-1 certificate does
NOT localize near the concurrency at all** — an honest
counterexample to any blanket "certificates localize at the
obstruction" narrative at rung 1. (Its rung-2 certificate does:
d2_min = 13/576 ≈ 0.0226 < 1/16, i.e., mass > 0 and the rung-2
certificate localizes — consistent with the monotone cross-rung
candidate law d2_min(rung2) ≤ d2_min(rung1), rand23 being a strict
case: 13/576 < 5/72.)

## Results-layer consequences (for the landing audit)

1. The two "degenerate" localization values are now EXPLAINED —
   neither blocks trusting localization stats; the landing
   cross-checks can cite this note.
2. The localization narrative in the results layer must carry the
   rand23-r1 counterexample: localization-at-concurrency is a
   TENDENCY (with a monotone cross-rung direction, candidate law
   11/11), not a universal — write it that way.
3. rand06's d2_min = 0 is a grid-coincidence artifact-flavored
   data point; harmless for the candidate law, but exclude it
   from any "generic distance" statistics or mark it.
