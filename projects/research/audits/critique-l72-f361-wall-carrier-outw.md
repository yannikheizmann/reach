# CRITIC λ72 — F-36.1 second-hand audit: the generic Wall–Carrier Law, THIRD direction (outw[0], exp-036 / FB-P6)

Independent second-hand adversarial audit per CRITIC-PROTOCOL UNIT 91
(rules 1–8; compute-first: all checks re-executed from the frozen
exp-026/028 machinery in my own process, exact Fractions, class-10
cache guardrail `fb._dp_cache.clear()` bracketing every direct
`type_key` call). Scratch scripts and raw outputs:
`audits/scratch-l72/` (s2–s7). No git commands were run.

**Bottom line.** The registered verdict REPRODUCES verbatim
(118/118 resolved, 0 K1, 0 K2, ALL PASS; rerun output byte-identical
to `run-output.txt` modulo timing and the results-path line, 747 s).
The empirical core of F-36.1 stands. I found **four real but
non-corrupting flaws** — one in the K1 adjudication criterion
(latent hole), one code bug in the executor's event enumeration
(12 phantom predicted events), one false subsumption claim as
worded, one wrong prose mechanism (the b₂-sign story) — plus scope
caveats. None of them falsifies a single observed wall, jump,
attachment, or the landed verdict; each requires a fix or rewording
before F-36.1 is registered.

---

## Item (i) — independent re-derivation of the outw taxonomy; missing-class hunt; the ED3/ED4 subsumption claim

**Method.** I wrote my own enumerator from the machinery semantics
(tropics.py `tropical_box`/`certified_box`/`pruned_hull`/
`subset_cells`): ED0; ED1/ED2 from difference rows of class-combo
pairs with CORRECT class pools (row 0 ∈ P iff o>0, ∈ Q iff o<0);
ED3 from parallelism of collected lines (fixed = level-1 kink +
live z-form lines; moving = P/Q difference lines, correct region
tagging); ED4 from realized-cell term coincidences (small box, big
box, P/Q/f classes and ref_B-style (termP,termQ) pairs). Plus an
adversarial class NOT in the taxonomy: vertex-tangency of collected
line triples (3-line collapse; quadratic in o). Script:
`scratch-l72/s5_subsumption.py`, `s5b_compare_test.py`,
`s6c_phantom_calm.py`.

**Findings.**

1. **ED1/ED2 re-derivation matches.** My correct-pool ED1/ED2
   in-range values ∪ {0} equal the executor's predicted in-range
   event set exactly on 24/30 nets. The 6 differing nets (k=17, 20,
   22, 24, 27, 29) differ by exactly 12 extra SYMMETRIC values
   (±16/11, ±1/2, ±7/6, ±25/24, ±12/5, ±7/2) — see item (ii).
2. **No missing event class found.** All 59 confirmed walls sit at
   ED0/ED2 values (each of the 29 nonzero walls has a genuine
   full-row difference degeneration at it — verified per-wall in the
   item-(iii) check). My vertex-tangency enumeration (genuinely
   outside the registered taxonomy) produces ~75–180 rational
   in-range candidate values per net beyond the predicted set; 11
   sampled on k=1..3 were machine-tested (canon at v±ε, v): **all
   calm, zero canon change** (`s5b` output). All 4 ED4/big-box
   coincidence values outside ED1∪ED2 (k=29 7/2; k=17 −16/11;
   k=20 −1/2; k=22 −7/6) likewise **calm**. Structural argument:
   every non-ED0 mechanism (pole exclusion at ED1/ED2, parallelism
   strip collapse at ED3, tangency) kills interior only AT the
   value and is symmetric across it → wall-only, never side-type;
   empirically 60/60 side-type instances sit at o=0 and 29/29
   nonzero walls have equal flanking keys. Scope honesty: taxonomy
   completeness is *proven for interval-producing (side-type)
   events* and *machine-verified at all predicted values*; for
   wall-only events at unpredicted values it is established by the
   mechanism arguments + 15 sampled calm candidates, not
   exhaustively (it cannot be established by any scan — that is
   the content of item (iv)).
3. **ED3 subsumption VERIFIED**: with correct region semantics,
   ED3 adds **0** values beyond ED1∪ED2 on all 30 nets
   (ED3extra = 0 everywhere; 0 irrational quadratic roots
   in-cohort).
4. **ED4 subsumption claim is FALSE as stated** (README item 4:
   "ED3 … and ED4 … add NO values beyond the ED1/ED2 … values").
   Runnable counterexamples: the executor's own predicted set
   contains 12 values beyond its own ED1∪ED2 (all machine-tested
   calm, `s5b`/`s6c`), and even with correct pools, small-box ED4
   yields k=29's 7/2 and big-box coincidences yield k=17's −16/11,
   k=20's −1/2, k=22's −7/6 — all outside ED1∪ED2, all calm. No
   ED3/ED4 value is a wall or creates a jump interval outside
   ED1∪ED2 in-cohort, so the law is unaffected; the *claim as
   worded* is falsified. Corrected statement: "ED3 adds no values;
   ED4 adds only calm values, in-cohort."

**Root cause of the 12 phantom predictions (code bug, benign
impact).** `run_exp036.py`'s `class_rows(cls, region)` ignores the
region for row-0 membership: it returns row 0 in the P pool (and in
the Q pool) for BOTH sign regions, whereas the machinery defines
Jp/Jm by the sign of outw (row 0 ∉ Jp at o<0, ∉ Jm at o>0). The
ED3 moving-line loop has the matching defect (P-class lines tagged
region −1, Q-class lines tagged region +1). Consequence: spurious
symmetric ED3/ED4 candidates at the "off" region. All 12 are
machine-verified calm; none is a wall; K1/K2 unaffected.

**Verdict (i): PARTIAL.**
- (i-a) taxonomy re-derivation + missing-class hunt: **VERIFIED**
  (ED0–ED4 re-derived; ED1/ED2 sets match; no missing class found
  at the tested depth; side-type-only-at-0 confirmed).
- (i-b) structural subsumption: **FLAW** (non-corrupting) — the
  ED4 half is falsified by runnable calm counterexamples
  (`scratch-l72/s5_results.json`, `s5b`/`s6c` outputs); ED3 half
  VERIFIED 30/30. Root-cause code bug (`class_rows`/ED3 region
  tagging) documented.

Evidence excerpts (`s5_subsumption.py` output):
```
k=1: |ED12|=4 irr_quad=0 ED3extra=0 ED4extra=0 refextra=0 bigextra=0 tangextra=156
...
k=29: |ED12|=4 irr_quad=0 ED3extra=0 ED4extra=1 refextra=0 bigextra=0 tangextra=167
   ED4+: ['7/2']
k=17: ... bigextra=1  big+: ['-16/11']
(s5b) k=29 v=7/2 [ED4extra]: ... wall-only=False canon-change-at-v=False
(s6c) k=17 v=16/11: calm=True ... k=27 v=12/5: calm=True   (8/8 phantoms calm)
```

---

## Item (ii) — re-run the 30-net scan; confirm 118/118, 0 K1, 0 K2, wall census

**Method.** Copied the frozen executor verbatim to
`scratch-l72/rerun_exp036.py` (writes results to the scratch dir;
frozen artifacts untouched) and re-ran it in my own process.

**Result: REPRODUCED.** `diff` of my rerun output against the frozen
`run-output.txt` is empty modulo the timing numbers and the
results-path line:
```
VERDICT: ALL PASS: 118 jumps resolved (K1) and attached (K2);
60 side-type + 118 wall-only wall-instances; 95/154 predicted events calm
(747s total)
```
Independent JSON audit of the frozen results (`s7_coverage.py`):
118 intervals, all resolved; **0 intervals without a confirmed wall;
0 intervals without a candidate event**; side instances 60, all at
value '0'; 118 wall-only instances (60 at o=0 counted per interval
+ 29 nonzero walls × 2 flanking intervals = 58); 59 distinct wall
values (30 at o=0 + 29 nonzero); all 30 nets have the o=0 wall;
per-net sum of distinct nonzero wall values = 29 ✔.

**Census correction (non-corrupting).** "154 predicted events /
95 calm" counts the 12 phantom values from the item-(i) code bug
(all calm). The honest census for the corrected taxonomy is
**142 predicted events, 83 calm** (walls unchanged at 59). The
event-per-net figures "3–7 per net" become 3–5.

**Verdict (ii): VERIFIED** (with the census-count correction
recorded as part of flaw (i-b): the numbers 154/95 in the README
are inflated by 12 machine-verified-calm phantom predictions).

---

## Item (iii) — adversarial examination of the CONDITIONAL attachment map

**Method.** `scratch-l72/s3s4_identity.py` (all 29 nonzero walls:
independent key recomputation v±ε with the cache guardrail, mech
decomposition, degenerate-record enumeration, identity check),
`s3b_conditional.py` (all 59 walls through the executor's own
attachment logic vs the actual flips), `s3c_adjacency.py` (the glue
adjacency refinement at the contrasting walls k=1/11-12 and
k=2/−11-4).

**Findings.**

1. **All 29 nonzero walls are wall-only with EQUAL flanking keys,
   and big_glob flipped at every one of them** (29/29: flanks_equal
   =True, at-wall canon differs, big=True) — "ED2 → big_glob always"
   confirmed at the canon level.
2. **The b₁-weighted cross-parent identity is EXACT, 29/29**: at
   every wall, every degenerate (class, parent, combo) record
   satisfies c* = Σ β_j w_j b₂[j] identically in exact arithmetic
   (ident_ok=True everywhere). The identity's mechanism (b₁[i]·ΣβwW2
   vanishes because the gradient is zero) confirmed.
3. **The small_glob conditional is SOUND but not an "iff".** Run
   through the executor's own attachment code on all 59 walls:
   **0 under-fires** (every actual small flip was attached — the
   condition is not a silent catch-all in the falsifying
   direction) and **13 over-fires** (8 at o=0, where ED0 attaches
   everything anyway; 5 at the big-only ED2 walls k=2/6/7/8/10).
   The precise over-fire mechanism, demonstrated concretely: the
   executor's check iterates BOTH combos of the degenerating pair,
   so when the pair contains the empty combo (the (1,1)–(0,0)-type
   degeneration), the empty combo's trivially-zero term matches a
   realized empty-combo cell of another parent (an o-INDEPENDENT
   equality that holds on the sides too) and small_glob is attached
   even though no o*-tangential glue exists. At k=2/−11/4 the only
   small-box term coincidences are the o-independent trivial ones
   (s3c output: all equal-term pairs there are empty-combo cells),
   while at k=1/11-12 there is a genuine o*-tangential ADJACENT
   coincidence (class-P cells of parents (0,0) and (0,1), common
   term ((0,0), 11/18), dim2d(combined)=1 → glue) — exactly matching
   the observed both-globs vs big-only contrast. The missing
   refinement in the registered condition is: the coinciding pair
   must be an o*-tangential NEW glue (realized + adjacent +
   nontrivial), not merely equal terms at o*.
4. **The b₂-sign prose is WRONG; the true cohort predictor is
   sign(b₂[0]).** README item 3: "nets with b₂ > 0 flip both globs,
   nets with b₂ < 0 flip big only". b₂ is a 2-vector and both
   readings fail: k=3, 9, 12, 19 have b₂[0] < 0 and flip BOTH;
   k=6, 8, 10 have mixed signs and are big-only. The clean
   in-cohort law (machine-derived, `s3s4` output, 22 nets with
   nonzero walls): **b₂[0] > 0 ⇒ both globs (17/17); b₂[0] < 0 ⇒
   big only (5/5)**; b₂[1]'s sign is irrelevant. Note also that
   "zero c*" alone does NOT predict the small flip (the 5 big-only
   nets have zero-c* degenerate records too) — the realization +
   tangency refinement of point 3 is what tracks the flips.
5. **Conditional surv attachments**: `per_surv_parts` is computed
   directly from the actual at-wall/side raw keys (an oracle, by
   registered design — "iff the per-parent surviving canon differs
   across ±ε"); 0 under-attachments across all walls; the per-only
   intervals number exactly **6** (k=11, 13, 15, both sides of 0),
   as claimed in the README.

**Verdict (iii): PARTIAL.**
- identity + attachment soundness + per-only census: **VERIFIED**
  (29/29 exact identity; 0 under-fires; 6/6 per-only intervals).
- the "iff" exactness of the small_glob condition and the b₂-sign
  mechanism: **FLAW** (non-corrupting, prose/condition level) —
  13 runnable over-fires with the precise trivial-combo mechanism
  above; the b₂-sign statement is falsified by k=3/9/12/19 and
  k=6/8/10, replaced by sign(b₂[0]).

Evidence excerpts:
```
(s3s4) k=1 v=11/12: flanks_equal=True ... small=True big=True c*=[0, 11/36, 11/18] ident_ok=True
(s3s4) k=2 v=-11/4: flanks_equal=True ... small=False big=True c*=[...,0,...] ident_ok=True
(s3b) walls checked=59  small over-fire=13  small UNDER-fire=0  surv under-attachment=0
      per-only intervals: 6  (11,13,15 x [-1/16,0],[0,1/16])
(s3c) k=1 P: equal terms ((0,0),11/18) @ ((0,0),(1,1)) vs ((0,1),(1,1)); dim2d=1 -> GLUE
(s3c) k=2: only trivial empty-combo equal-term pairs (o-independent)
```

---

## Item (iv) — the scan-invisibility argument (augmented-grid protocol)

This is the load-bearing argument; I attacked it on three fronts.

1. **Window-7 miss reconstruction** (`s6_invisibility.py`): on the
   1/16-only grid, k=1's 11/12 and k=3's −14/15, −1/12 each lie
   strictly between grid points; the flanking 1/16 canons are EQUAL
   and the canon AT the event differs — exactly the claimed
   scan-invisibility, reproduced from the frozen machinery:
```
k=1 v=11/12: 1/16-flanks (7/8,15/16) canon equal=True canon(v) differs=True -> scan-invisible=True
k=3 v=-14/15: flanks (-15/16,-7/8) ... scan-invisible=True
k=3 v=-1/12: flanks (-1/8,-1/16) ... scan-invisible=True
```
2. **Equal-flanking-keys, all walls**: 29/29 nonzero walls
   independently measured with canon(v±2⁻²⁰): flanks equal,
   at-wall canon different (`s3s4`). Together with 60/60 side-type
   instances at o=0, every non-ED0 canon change in this direction
   is wall-only with equal flanks → cannot create a jump interval
   on ANY grid that excludes it; the augmented grid (all predicted
   events as grid points) is therefore necessary and sufficient for
   the predicted walls. **VERIFIED.**
3. **Irrational quadratic-parallelism roots — the argument is
   airtight, and in fact VACUOUS in-family (strengthened).** The
   registered argument (irrational wall-only point off any rational
   grid, equal flanking keys, no interval) is sound given the
   wall-only structure established in (iv)2. Additionally I showed
   the irrational case cannot occur at all in this family: for
   [2,2,2,1] identity-W1 nets, the moving difference-line
   directions are A = d₀·r₀|s, B = d₁·w₁·r₁|s with r₀|s ∈
   {(0,0),(a,0),(0,b),(a,b)}, r₁|s ∈ {(0,0),(c,0),(0,d),(c,d)};
   every same-class moving pair's det quadratic has qa ∈ {0, ±ab·…}
   and discriminant a PERFECT SQUARE — symbolically disc = w₁²(ad−bc)²
   for the generating pair types. Exhaustive check over the box
   a,b,c,d ∈ [−4,4]\{0}, u ∈ {±1,±2,3} (`s6b_vacuity.py`):
```
pairs checked=614400  linear(det==0)=122880  disc<0=0  square-disc=491520  NON-SQUARE=0
```
   So all ED3 values are rational in-family (also 0 irrational
   roots in the cohort scan), and the invisibility protocol never
   relies on the irrational case here. **VERIFIED (strengthened).**

**BUT — a latent hole in K1 itself (criterion flaw, non-corrupting
here).** In `run_exp036.py` the K1 resolution check is gated by
`if walls:` — an interval whose canon endpoints differ but which
contains NO confirmed wall leaves `resolved = True` vacuously. The
preregistered K1 text has the same vacuity ("RESOLVED iff for its
confirmed walls …" — an empty wall list makes the chain vacuously
true). This means **K1 as operationalized cannot fire on the law's
primary falsifier** — a jump interval with no predicted event
inside would be silently passed. Precise proof: code path
`resolved = True; if walls: …` with no else-branch and no
`canon(a) == canon(b)` connection when `walls == []`. It did not
corrupt this run: I machine-checked from the results JSON that all
118 intervals contain ≥1 candidate and ≥1 confirmed wall
(`s7_coverage.py`: intervals-without-wall = 0, without-candidate =
0), so every observed jump is explained by a real wall at a
predicted event. But the "0 K1 firings" number alone would NOT have
detected a coverage violation; coverage was verified separately.
**Fix required before any future K1 use**: an interval with
canon(a) ≠ canon(b) and no confirmed wall must FIRE (fail closed).

**Verdict (iv): PARTIAL.**
- the scan-invisibility argument and augmented-grid protocol:
  **VERIFIED** (and strengthened: irrational ED3 vacuous
  in-family).
- the K1 criterion: **FLAW** (latent vacuous-pass hole; precise
  proof above; in-cohort coverage independently verified, so the
  landed verdict is unaffected).

---

## Item (v) — M-pole measurements and the honest probe-bug record

**M-pole: VERIFIED exactly** (`s2_mpole.py`, frozen
`certified_box`, cache guardrail):
```
net2 (b2=[-5/3,-4/3], outw=(-11/6,-3/2), u=-3/2):
o = -11/4:            M = 176/3          (~5.867e+01)
o = -11/4 ± 2^-20:    M ≈ 9.297e+07      (278921317/3, 92973709)
o = -11/4 ± 2^-10:    M ≈ 9.08e+04
```
matching the registered "M(±ε) ≈ 9.3·10⁷ vs M(o*) = 176/3". The
mechanism is confirmed in the machinery source: `certified_box`
collects a monomial-difference line only when (d₀,d₁) ≠ (0,0)
(tropics.py lines 309–312), so the degenerating row's |c/a| is
absent from M2 exactly AT o* (M finite there) and dominates around
it (pole) — the inverted orientation vs the w₁₁ direction, as
claimed.

**Probe-bug record: QUESTION (scope note, no evidence of error).**
The two pre-registered-run probe bugs and their outputs live only
in the "session transcript", which is not in the repo, so the probe
itself is unverifiable from the frozen record. The checkable parts
all hold: (a) the final executor's ED1/ED2 arithmetic is correct
(matches my independent enumeration on all 30 nets); (b) its
ED3/ED4 arithmetic is correct up to the region-tagging bug of item
(i) (which produces only calm phantom values, consistent with the
recorded bug profile "only spurious predicted-calm values"); (c)
all 29 wall values are ED2-degenerations, consistent with "wall
verification was ED1/ED2-based and unaffected". Recommendation: probe
transcripts cited in preregs should be archived as files.

**Verdict (v): VERIFIED** (M-pole exact; mechanism
source-confirmed) **with a QUESTION** on the unverifiable probe
transcript.

---

## Non-blocking observations (rule 4)

1. `per_surv_parts` (surv attachments) is an oracle computed from
   the actual wall keys — by registered design, but it means K2's
   surv component cannot fail by construction; the load-bearing
   content of K2 is the glob attachment, and of K1 the location
   resolution. Worth stating explicitly in future preregs.
2. Dead code in the executor: `main()` lines 526–528 (`wallvals`
   leftover, recomputed immediately as `wset`); `attachments()`
   line 402 (`region = 1 if (km["M"] and True) else 1` — always 1,
   overwritten on the next line). Cosmetic.
3. The README's "6 intervals had per-only mechs — the at-wall
   constant-dominance case": the 6 intervals are verified, but they
   are all at o=0 (k=11/13/15), i.e. ED0 liveness walls where the
   globs happen not to flip; the "constant-dominance" gloss was not
   separately verified and is not needed for attachment (ED0
   attaches ALL_MECH).
4. The remit's "95/154 calm" reproduces, but see the census
   correction in item (ii): 83/142 under the corrected taxonomy.
5. Cohort nets k=4, 11, 13, 14, 15, 18, 25, 28 have no nonzero
   walls (o=0 only) — consistent with their event lists (all their
   non-ED0 predicted values are calm), verified implicitly by the
   rerun and the calm spot checks (9/9 genuine calm events
   re-verified independently, `s6c`).

## Adjudication recommendation

The empirical content of F-36.1-CANDIDATE is confirmed: the verdict
reproduces verbatim; every observed jump interval (118) contains
confirmed walls at predicted events; every wall is wall-only
(nonzero) or the o=0 triple point; every flipping mech part is
covered by the attachment map (0 under-fires in 59/59 walls); the
identity and the M-pole mechanism are exact. The four flaws are
criterion/prose-level and must be fixed before registration:
**(F1)** K1's vacuous-pass hole (fail-closed fix; also patch the
preregistered criterion for future directions); **(F2)** reword
the subsumption claim (ED3 strictly; ED4 adds only calm values
in-cohort); **(F3)** replace the b₂-sign prose with sign(b₂[0]) —
or better, with the exact tangential-adjacent-coincidence
condition of item (iii)3; **(F4)** fix `class_rows`/ED3 region
tagging and re-count the census (142 events, 83 calm; walls
unchanged). None requires re-running the scan (all consequences of
F2–F4 are machine-verified calm; F1's in-cohort coverage was
independently verified).
