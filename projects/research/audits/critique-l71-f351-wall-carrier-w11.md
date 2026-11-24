# λ71 second-hand audit — F-35.1-CANDIDATE: Wall–Carrier Law, second direction (w₁₁ rotation, 30-net cohort)

**Unit 90 (UNIT NINETY), second hand λ71. Date: 2026-11-20.**
Audited: `experiments/exp-035-w11-wall-carrier/` (README.md, run_exp035.py,
run-output.txt, results-e035.json, adjudication_exp035.py,
adjudication-e035.json, adjudication-output.txt) against
`knowledge/frontiers/FB/PREREGISTRATION-FB-P5.md` and the frozen exp-026
machinery (`run_fb1b.py`, `tropics.py`) and exp-028 cohort generator
(`run_fc1.py`).

Method: compute-first. All checks re-executed in a fresh process from the
frozen modules, exact `fractions.Fraction` arithmetic throughout; the
class-10 cache guardrail (`fb._dp_cache.clear()` bracketing every direct
`type_key` call on a fresh net) is applied in every script
(`audits/scratch-l71/common.py`). Scratch scripts and verbatim outputs:
`audits/scratch-l71/s1_invariants.py … s5_readjudicate.py`,
`s1_output`-style captures inline below. No git commands were run.

Cohort facts established first (s1): all 30 nets have the pinned identity
W1 (so w₁₂ = 0, u₂ kink line horizontal at x₂ = −b₁ᵥ), sizes [2,2,2,1],
nonzero outw, **b₁₀ ≠ 0 on all 30 nets** (so the E4 gate `b10 ≠ 0` fires
at w = 0 for every net); net 3 has one zero b₂ⱼ; small box is [−2,2]².

---

## Item (i) — independent re-derivation of the w-direction taxonomy; adversarial hunt for a missing class

### Hand re-derivation (from first principles, W1 = I ⇒ w₁₂ = 0)

With the u₁ kink line vertical (x₁ = −b₁₀/w for w ≠ 0) and the u₂ kink
line horizontal (x₂ = −b₁ᵥ), the masked z-lines are: z_j|(1,1) row
(W2ⱼ₀w, W2ⱼ₁), bias c_j = W2ⱼ₀b₁₀ + W2ⱼ₁b₁ᵥ + b₂ⱼ; z_j|(1,0) vertical
x₁ = −(W2ⱼ₀b₁₀+b₂ⱼ)/(W2ⱼ₀w); z_j|(0,1) horizontal FIXED; z_j|(0,0) none.

**Small-box / arrangement events** (all crossing conditions are affine or
strictly 1/w in w, so every solution is rational and the w·(−b₁₀/w)
cancellation makes moving-vertex conditions w-independent — I re-derived
each cancellation by hand; they all check):

- **E1**: u₁-line exits [−2,2]² ⇔ |b₁₀| = 2|w| ⇒ w = ±b₁₀/2. (The
  registered 4-value code enumeration collapses to exactly these two
  values when w₁₂ = 0.) Also covers every u₁-line vertex crossing of a
  box edge.
- **E2(1,1)**: z_j|(1,1) through box corners (±2,±2) and through
  (±2,−b₁ᵥ) (the u₂∩edge points); the code's y ∈ {−b₁ᵥ,−2,2},
  x ∈ {±2} enumeration is exactly this set.
- **E2(1,0)**: z_j|(1,0) vertical through x₁ = ±2 gives
  w = ∓(W2ⱼ₀b₁₀+b₂ⱼ)/(2W2ⱼ₀) — I verified these values are IDENTICAL
  to the E2(1,1) y = −b₁ᵥ family (since
  −(W2ⱼ₁b₁ᵥ−c_j)/(W2ⱼ₀x) = (W2ⱼ₀b₁₀+b₂ⱼ)/(W2ⱼ₀x) for both x = ±2):
  a harmless double prediction.

[DATED LAYER 2026-11-20 (main agent, post-UNIT-90 close): the dense
hunt (s4) COMPLETED after the UNIT 90 adjudication commit — k=27–30
finished 10:54 (k=23–30: 6,8,4,8,6,4,8,4 dense walls), closing all 30
nets at 2559 s. Totals preserved verbatim in scratch s4_output.txt:
202 canonical change points (per-net sum = 202, cross-checked),
WALLS AT UNPREDICTED w (missing class) = [] , dense-vs-registered
match True. This completes the "(to be reviewed)" s4 item recorded in
the UNIT 90 adjudication (CRITIC-PROTOCOL: "s4 dense-hunt output
reviewed"); the verdicts are UNCHANGED — the completion STRENGTHENS
(i) (no missing class at 4× resolution). Also corrected in place
above (conclusion unchanged): the E2(1,0) display of the algebraic
identity behind the "harmless double prediction" note. Limitation 3
(the 1/64 pair-resolution limit, analytic argument primary) stands.]
- **E2cross**: z_j∩z_k has constant x₂ (num₁/det₀ — w-independent) and
  x₁ = num₀/(w·det₀); events only at x₁ = ±2 ⇒ w = num₀/(±2·det₀) —
  matches the code exactly. Crossings of the u₁-line, u₂-line and other
  fixed heights are w-independent (persistent or never).
- Every other arrangement degeneracy I could construct (u₁∩z_j through
  the quadrant vertex; three-line concurrencies on the small box; z-line
  crossings on box edges) reduces to a w-independent identity or to E1.

**Certified-box / surv events**: with monomial rows (a₁w, c) and
w-independent second component, I proved:

- two difference-lines are parallel only at w = 0 (cross product ∝ w);
- three monomial points are coplanar only at w = 0 (determinant ∝ w);
- all three-line concurrencies among {difference lines, u₁, u₂} are
  w-independent (the w·(1/w) cancellations), EXCEPT that difference-line
  pairs' intersections move horizontally at constant height;
- the certified box (by construction containing ALL pairwise line
  intersections and axis intercepts at each w) can never cut off a
  region, so big-box edge events are impossible — this discharges the
  prereg's anticipated "E5" (certified-box moving-M z-line) class.

Hence ALL non-E1/E2 events concentrate at w = 0, which is exactly the
E2'/E2''/E4 cluster. **No missing class exists for the in-cohort
structure** (the derivation uses w₁₂ = 0, i.e. the pinned identity W1;
the w₁₂ ≠ 0 generalization is out of the registered scope — see
Questions).

### Computational cross-checks (s1, s4)

- My independently implemented event set (E1 ∪ E2a ∪ E2b ∪ E2c ∪ {0}) is
  a **subset of the registered predicted set on all 30 nets** — the
  registered set under-predicts nothing I derived. All 286 registered
  extra values are **E3-tagged** (e.g. `tags=['E3f']: 119 values`): the
  coded E3 equation (−Δb/Δa₁) does not correspond to any true degeneracy
  I could derive (true row coincidences satisfy w·(Δa₁Δb′−Δa₁′Δb) = 0,
  i.e. also concentrate at w = 0); E3 is pure over-prediction. Harmless
  for K1 (over-prediction cannot hide a wall), consistent with "E3
  never fired".
- **Dense hunt (s4)**: full registered range [−6,6] re-scanned at step
  1/64 (4× the registered resolution; 769 keys/net, all 30 nets, 2559 s),
  every canonical change bisected to tolerance 2⁻³⁰ and matched against
  the predicted event set. Output:
  ```
  TOTAL canonical change points at 1/64 resolution: 202
  WALLS AT UNPREDICTED w (missing class): []
  dense 1/64 walls match registered walls exactly (all 30 nets,
  wall-only counted twice): True
  ```
  The 202 change points are exactly the registered wall structure
  (142 side-type changes + 60 wall-only instances, i.e. w = 0 counted
  twice per net); no wall hides inside any calm grid interval, and no
  change point sits at an unpredicted w. This closes the one blind spot
  of the registered 1/16 scan (wall pairs inside a single grid interval
  would be invisible to K1/K2) — none exist.

**VERDICT (i): VERIFIED** — taxonomy re-derived from first principles,
complete for the in-cohort structure; no missing class found
analytically or computationally (1/64 dense hunt: 202/202 change
points at predicted events, none unexplained).

---

## Item (ii) — re-run of the 30-net scan: K1 = 0, 202/202, the 14 K2 firings

Full independent re-execution (s2_replicate.py, 862 s, fresh process,
frozen modules, cache guardrail): every net re-scanned on the
registered 1/16 grid, K1/K2 re-evaluated, and EVERY per-interval record
(interval, walls, mech, resolved flag, unattached list) compared
against results-e035.json.

```
TOTAL jumps: 202  (stored verdict jumps: 202)
K1 fails: 0 []
K2 fails: 14
    nets 10, 12, 14, 17, 26, 27, 29 — intervals (-1/16, 0) and (0, 1/16),
    unattached parts exactly the (1,·) survP/survQ parts
walls: side=142 only=60 (stored: 142/60)
MISMATCHES vs results-e035.json: 0
```

The 14 firings are exactly the registered ones: 7 nets × 2 intervals at
the wall-only point w = 0, unattached parts solely `parent(1,·).survP/
survQ` (the run's own printed lines for k=26/27/29 match; the stored
per-interval `unattached` lists for 10/12/14/17 contain only surv
parts as well — my first s2 console print mislabeled the mech as
"unatt", the recorded comparison `unatt != jr["unattached"]` is what
yielded 0 mismatches). The registered verdict REFUTED/SCOPED
(0 K1, 14 K2) is reproduced exactly; taxonomy completeness at the
registered resolution (K1 = 0: every wall of every jump sits at a
predicted rational event) is confirmed by re-execution.

**VERDICT (ii): VERIFIED** — exact replication, zero discrepancies.

---

## Item (iii) — adversarial examination of the E4 adjudication: one mechanism or over-broad rescue?

My independent checks (s3, s5):

- **Anti-rescue boundary**: 30/30 nets: canon(−ε) = canon(+ε) at w = 0,
  and the 0-vs-±ε mechs contain ONLY certified-box parts — my own
  classifier (no `.cells`, no `small_glob` anywhere in the at-0 part
  inventory; the inventory across all 30 nets is exactly: dead-side
  `presence` (14 nets b₁₀>0 → (0,·); 16 nets b₁₀<0 → (1,·)), `big_glob`
  (30/30), and surv parts of the (1,·) parents on the 7 K2 nets). E4
  attaches nothing small-box — confirmed.
- **Superset law**: verified on ALL 30 nets (stronger than the stored
  7/7): the at-0 surviving sets are subsets of the at-±ε sets per
  parent, both sides, both directions — 30/30, zero violations.
- **Blow-up mechanism**: M(0) < M(±ε) on 30/30 (e.g. net 30:
  M(0) = 46/15 vs M(ε) = 82313246/15 — five orders of magnitude), and
  M(w) ≈ b₁₀/|w| structurally (my re-derivation of certified_box: the
  u₁-line and the (1,0)-masked z-lines contribute |c/a| terms ~ 1/|w|).
- **Is "attach ALL certified-box semantics" one mechanism?** The
  certified box is an input to exactly the three semantics that change
  at 0 (presence via full-dim test on big_cons, big_glob via
  tropical_box(big_cons), survP/survQ via pruned_hull(big_cons)) — I
  verified by reading tropics.py that ALL three consume big_cons and
  nothing else in the canonical key does. The map's breadth ("surv of
  ANY parent") is inert everywhere except w = 0: no non-zero-interval
  mech on any of the 202 intervals contains a surv part (s3 check D:
  empty), so the added attachment cannot mask any other wall.
- **Independent re-adjudication (s5)**: my own corrected-map pass:
  202/202 attached, still-failing = ∅, matching the stored
  adjudication-e035.json exactly; the corrected map applies at exactly
  the 60 E4-tagged wall-instances (30 nets × 2 intervals).

Adversarial residual: the corrected map is broader than the observed
phenomenon needs (surv of (0,·) parents never changed at 0 in this
cohort), but the breadth is derived from the mechanism (every parent's
surv consumes the certified box), not fitted, and it is provably inert
away from w = 0 in this run. No counterexample exists in-cohort.

**VERDICT (iii): VERIFIED** — one mechanism, boundary machine-verified
30/30, superset law 30/30 (stronger than the stored 7/7), corrected map
independently re-executed 202/202; breadth noted as a scoping remark,
not a rescue.

---

## Item (iv) — WALL-ONLY key semantics and the bearing on λ70's exp-034 remit

- 30/30 nets: canon(0) ≠ canon(−ε), canon(0) ≠ canon(+ε), and
  canon(−ε) = canon(+ε) — the at-0 key differs from BOTH sides
  (wall-only), exactly as registered.
- All **142 side-type wall instances**: canon(w) equals one of
  canon(w∓ε) — 142/142 (s3 check E). So in this experiment the exp-034
  "at-wall key equals a side" convention holds for every side-type wall
  and FAILS exactly and only at the wall-only E4 points.
- **Datum for λ70 confirmed and sharpened**: at-wall keys are
  wall-TYPE-dependent (side-type → equals a side, 142/142; certified-box
  blow-up → equals neither, 30/30). λ70 must adjudicate exp-034 with
  this in hand; exp-035's own records (README §finding) state this
  correctly.

**VERDICT (iv): VERIFIED.**

---

## Item (v) — E2'/E2'' calmness and the true calm counts (580/752)

- **True calm counts**: recomputed independently: **580/752** predicted
  in-range events calm — matches the recomputation stored in
  adjudication-e035.json (the run's printed 3790 is indeed the
  loop-placement bug: the tally sat inside the jump loop; K1/K2 are
  unaffected since they use per-interval candidates).
- **Hidden-wall check**: all 172 non-calm predicted events (752 − 580)
  lie inside the CLOSED union of the 202 jump grid intervals (my first
  strict-interior pass flagged 64, all of them grid-multiples — interval
  endpoints handled by the registered K1 endpoint provision; the closed
  pass gives zero exceptions). No wall hides in a calm interval among
  predicted events; unpredicted hidden walls are excluded by the dense
  1/64 hunt (item i).
- **E2'/E2'' calmness**: in-cohort, E2'par/E2'' are always co-located
  with E4 (b₁₀ ≠ 0 on all 30 nets) and the small-box parts are
  continuous across 0 on 30/30 nets (the at-0 mechs contain no
  `.cells`/`small_glob` part) — the parallelism itself moves nothing in
  the canonical key; the wall at 0 is entirely the certified-box
  mechanism. My analytic derivation independently shows every
  parallelism/coincidence/coplanarity degeneracy concentrates at w = 0,
  where E4 sits. Synthetic out-of-cohort probes (b₁₀ := 0) show w = 0
  is NOT calm there, but in those probes the degeneracy of the u₁-row
  itself (u₁ ≡ 0) is predicted by E1/E2''/E2'par at 0 — no taxonomy
  violation, and the prereg's "special case b₁₀ = 0" note covers the E4
  side. The calmness claim as stated ("calm in-cohort") is correct;
  it is not detachable from E4 in-cohort by construction.

**VERDICT (v): VERIFIED** (with the scoping note that "E2' calm
in-cohort" is necessarily a co-located-claim: E2' never occurs without
E4 in this cohort, and the at-0 small-box continuity is what the claim
asserts and what is machine-verified).

---

## Questions / non-blocking observations (rule 2: no counterexample → QUESTION, not FLAW)

1. **E3's coded equation** `Δa₁·w + Δb = 0` (run_exp035.py line 184)
   does not correspond to any degeneracy I could derive; true
   row-coincidences satisfy `w·(Δa₁Δb′−Δa₁′Δb) = 0` (w = 0). All E3
   predictions are therefore junk values — harmless over-prediction
   (286 in-range values, all calm), and consistent with the registered
   "E3 never fired". No impact on any verdict; noted for the machinery
   hand-off.
2. **Taxonomy scope is cohort-structural**: my completeness derivation
   uses the pinned identity W1 (w₁₂ = 0). The w₁₂ ≠ 0 universe is NOT
   covered by this audit nor claimed by the registered cohort run;
   any future generic-W1 experiment needs its own taxonomy derivation
   (the E1 four-sign enumeration in the code is written for w₁₂ ≠ 0 but
   I only verified it at w₁₂ = 0).
3. **Dense-hunt resolution limit**: the 1/64 scan cannot exclude wall
   PAIRS closer than 1/64 inside a single calm sub-interval; the
   analytic completeness argument (all events rational, families
   enumerated) is the primary evidence, the dense scan the secondary.

---

## Verdict summary

- (i) Taxonomy re-derivation + missing-class hunt: **VERIFIED**
- (ii) 30-net scan re-run (K1/K2): **VERIFIED**
- (iii) E4 adjudication (one mechanism, anti-rescue boundary, superset
  law, corrected map): **VERIFIED**
- (iv) Wall-only key semantics + λ70 datum: **VERIFIED**
- (v) E2'/E2'' calmness + true calm counts 580/752: **VERIFIED**
