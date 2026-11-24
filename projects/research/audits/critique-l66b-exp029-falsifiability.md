# λ66 chunk B (items 5–8) — second-hand audit: exp-029 falsifiability & mechanism

**Auditor:** independent second hand (λ66-B), spawned fresh; no stake in the results.
**Date:** 2026-11-20. **Rules:** CRITIC-PROTOCOL.md 1–33 (FLAW needs runnable
counterexample or precise proof; clean verification is a valued outcome; files
only, no git).
**Remit:** CRITIC-PROTOCOL.md lines 3947–3962 (λ66 items 5–8 only; items 1–4 = chunk A, not audited here).
**Sources:** exp-029 README.md, PREREGISTRATION-FE-P1.md (§5b), run_exp029.py,
debug_conf6.py, debug_conf7.py, results-e029.json, mechanism-check.txt,
fd-findings-check.txt, posthoc-arrangement-confinement.txt; exp-013
run_exp013.py (net_wnu, cell_of), exp-007 deep_path_data, exp-015 structure.
**Method (compute-first):** every geometric claim re-derived by hand from the net
form and confirmed by exact-Fraction machine checks; the census-wide statistics
recomputed from the frozen results-e029.json by an independently written script.
Scratch scripts + outputs: `audits/scratch-l66b/` (audit5_handpin.py,
audit67_census.py).

**Net form used for the hand derivations** (from `net_wnu`, exp-013 line 37):
u₁ = ReLU(w·x₁+δ), u₂ = ReLU(x₂); z₁_pre = z₂_pre = u₁ − ν·u₂, z₃_pre = u₂.
At parent s=(s₁,s₂) the level-1 sigma is (by hand composition through the ReLU
masks) M = W₁·diag(s)·W₀, v = W₁·diag(s)·b₀, so the z₁ kink line at parent s is
w·s₁·x₁ − ν·s₂·x₂ + s₁·δ = 0; at s=(1,1): **L_A: w·x₁ − ν·x₂ + δ = 0** (w=ν=1:
x₂ = x₁+δ), and the z₃ line x₂ = 0 is δ-independent (fixed).

---

## Item (5) — the L_A hand-pin at w=1, ν=1, δ: 3→5

**Hand derivation (exact, all coordinates confirmed by machine, 21 checks):**

- **L_A form.** z₁_pre = x₁ + δ − x₂ at parent (1,1) ⇒ L_A: x₂ = x₁+δ ✓
  (machine-extracted sigma2 row at parent (1,1) is exactly (1,−1,δ); the z₃-row
  line (0,1,0) is fixed, i.e. δ-independent, in both nets).
- **Wall arithmetic.** 2ν+2|w| = 4 ✓; `fam(w=1,d=3,nu=1)` is in the frozen census
  and is one of the 17 `confinement_bad` members, crossing exactly wall {'4'}
  (results-e029.json), i.e. a tilted-wall crossing as claimed.
- **δ=3: L_A ∩ box = segment (−2,1)→(−1,2)** ✓ (machine corners_of_cell on
  BBOX+line: exactly {(−2,1),(−1,2)}).
- **δ=4: L_A passes exactly through the corner (−2,2)** ✓ (2 = −2+4; machine:
  L_A∩box = the single point (−2,2)) — the corner event is a dim-0 touch, so
  `touches` still fires at the wall itself.
- **δ=5: L_A outside the box.** x₂ = x₁+5 ≥ 3 > 2 for x₁ ≥ −2 ✓ (machine:
  L_A∩box = ∅, dim2d = None, touches = False).
- **The changed path (1,1),(0,0,1).** Old region (joint_cons, δ=3) = exactly the
  triangle (−2,1),(−2,2),(−1,2), dim 2, whose boundary contains L_A (the
  hypotenuse) and does NOT touch the u₁-line ✓; new region (δ=5) is empty
  (joint_cons → None) ✓. Constraint readout confirms the region is
  {x₂ ≥ x₁+3} ∩ {x₂ ≥ 0} ∩ {x₁ ≥ −3} ∩ box — the u₁-constraint is slack
  (dominated by the box), exactly the mechanism.
- **u₁-line.** x₁ = −δ: positions x₁ = −3 and x₁ = −5, both outside [−2,2] ✓
  (touches = False at both); general claim |δ| ≥ 2|w| at the tilted wall
  (δ = 2ν+2|w| ≥ 2|w| for ν>0) ✓ — the u₁-line is outside the box at both
  positions for every tilted-wall crossing.
- **This member's changed entries:** exactly 3 changed paths
  ((1,1),(0,0,1), (1,1),(0,1,1), (1,1),(1,0,1)) — the (·,·,1) wedge — plus the
  fd item (1,1),(0,0,1); each changed path is L_A-adjacent (old or new position)
  and u₁-non-adjacent, reproducing mechanism-check.txt's row for this member.
- **Census cross-check of the mechanism (17 members):** my independent census
  finds exactly 47 changed entries on the 296 clean crossings that are NOT
  u₁-line-adjacent — all at parent (1,1), all of the wedge form
  (1,1),(·,·,1) — and every one is adjacent to the co-moving z₁-row line (L_A
  form (w,−ν,δ)); 0 touch any u₁ position. This matches and extends the
  README's mechanism claim (see item (8) note on the 37-vs-47 count).

**VERDICT: VERIFIED** — every stated coordinate of the hand-pin re-derived by
hand and confirmed by exact machine arithmetic; the L_A-exits-box mechanism is
real and is exactly the tilted-wall event.

---

## Item (6) — definitional circularity of debug_conf6's arrangement-confinement

**The circularity concern is structurally real.** `moving_lines` extracts the
z-row lines from `deep_path_data(net)` / `deep_path_data(net_x)` — the same data
structures (`levels[1]["sigmas"]`, `trans`) that `joint_cons` uses to build the
regions being tested. A composition bug in deep_path_data would move the lines
and the regions consistently, and the confinement check could not detect it.
This is not hypothetical: `debug_conf3.py`'s own header note records that the
author's first L_A extraction "double-composed with W1" — the exact shared-mode
error class — caught by hand, not by the confinement machinery.

**But no circularity was realized on this data — demonstrated computationally.**
I derived the moving lines independently from the net parameters alone (u₁-line
(w,0,δ); z-row lines = rows of (W₁·diag(s)·W₀, W₁·diag(s)·b₀)) and compared
against debug_conf6's deep_path-derived sets on all 6147 changed entries:

- parents trans-feasible in both nets (1016 entries): the two sets are
  **exactly equal in 1016/1016 cases**;
- the remaining 5131 entries: debug_conf6's set is a strict **subset** of the
  closed-form set in 6147/6147 cases (never the reverse) — the gap is only the
  feasibility guard (parents infeasible in one net contribute no lines), which
  makes debug_conf6's test *harder*, i.e. conservative.

So the deep_path extraction is geometrically faithful wherever it applies, and
the 6147/6147 passes are not an artifact of a self-consistent bug.

**A genuine operationalization gap (coverage, not geometry).** The changed-entry
census is asymmetric: `compare_nets`'s `changed_paths` iterates **A-side keys
only**, so path states that exist only in net_x ("B-only" paths — new rows in
the joint-dim table, hence changes in the prereg's sense) are never enumerated.
I counted **2091 B-only path changes** across the 296 clean crossings that are
in neither the run's confinement adjudication nor debug_conf6's 6147. I tested
them myself: all 2091 pass the arrangement-adjacency test (2091/2091), so the
empirical conclusion is unaffected — but the headline "6147/6147 changed
entries" silently excludes ~34% more changes. Additionally, the "moving" filter
is relative to the run's own two endpoints (a line moves iff its offset differs
between them); this is sound here (all δ-coupled offsets are affine in δ with
nonzero coefficient; the fixed z₃ line is correctly excluded), but the law as
stated is per-crossing, not per-family.

**Refutable restatement for the fresh preregistered run (required before F-29.6
registration, as the README itself says):** enumerate the moved arrangement in
CLOSED FORM from the net parameters — u₁-line w·x₁+δ = 0 and, at each parent s,
z-row kink lines (W₁·diag(s)·W₀)·x + W₁·diag(s)·b₀ = 0 — independent of
deep_path_data; enumerate the changed set SYMMETRICALLY (A-only paths, B-only
paths, fd symmetric difference, dims1); adjacency = region closure meets a line
position; preregister on fresh members/walls before running, and report the
unchanged-entry base rate alongside (see item 7). Such a run could refute the
law by producing one changed entry whose old and new regions avoid every
closed-form moving line.

**VERDICT: PARTIAL** — circularity structurally present (shared deep_path_data
substrate; the author's own conf3 near-miss shows the error class is live) but
NOT realized: closed-form parameter derivation agrees exactly in all 1016
both-feasible cases and is a superset elsewhere (conservative). Real defect
found: the changed-entry enumeration misses 2091 B-only path changes (all
verified passing here); the refutable preregistered restatement is given above.

---

## Item (7) — is F-29.6 falsifiable as operationalized, or vacuous?

Numbers (my independent census over all 296 clean crossings, reproduced
debug_conf6's 6147/6147 exactly):

- **Moving sets are SMALL, not large:** per changed entry, the moving
  arrangement consists of **1 geometric line (5749/6147 entries)** — the u₁-line
  — or **2 geometric lines (398/6147)** — u₁-line plus the z₁-row L_A line
  (4 line-positions old+new). So the remit's worry "moving-line set so large
  the claim is vacuous" is refuted by the count: the sets are minimal (at
  parents with s₂=0 the z₁-row line coincides with the u₁-line; the z₃ line is
  fixed and excluded).
- **But adjacency is nearly universal (the real vacuity pressure):** applying
  the SAME adjacency test to UNCHANGED entries (base rate): unchanged path
  entries pass **3074/3125 = 98.4%**; unchanged dims1 entries pass
  **575/592 = 97.1%**. So ~98% of *all* entries "touch a moving line" —
  because when the u₁-line lies inside the box it bounds most parent cells.
  The predicate is not literally universal: 68 unchanged entries (51 path, 17
  dims1) FAIL adjacency, so a failing configuration is realizable inside this
  universe; under a uniform base-rate null, ~100 failures would be expected
  among 6147 changed entries — observing 0 is informative, but "6147/6147"
  sounds far stronger than the ~2%-separation it actually demonstrates.
- **Attribution — where F-29.6's new content lives:** 6100/6147 changed entries
  (5749 u₁-only + 351 both) already satisfy the REFUTED prereg clause
  (u₁-adjacency); only **47 entries (0.8%)** are carried by the z-row (L_A)
  line alone — exactly the 17 failures' mechanism set of item (5). F-29.6's
  incremental content over the prereg clause is thus precisely F-29.5's
  mechanism, restated census-wide; it is not an independent census-wide
  discovery.
- **Structural near-tautology to disclose at registration:** a changed entry's
  region is a cell of the arrangement {u₁-line, z-row lines at its own parent,
  box}; since the only δ-dependence in this family is through these line
  offsets (M is δ-independent at fixed parent — verified: closed form matches),
  a cell whose closure avoids all moving positions is generically identical in
  both nets, i.e. unchanged. Confinement-to-the-moved-arrangement is therefore
  close to definitional *given* the line enumeration; the falsifiable residue
  is (a) the completeness of the enumeration (no δ-coupled geometric feature
  outside {u₁, z-rows} — e.g. changes driven by the trans/parent-structure
  itself), and (b) the 47 L_A cases. Both survived here, and (a) is what a
  fresh preregistered run on NEW members/walls would test.

**VERDICT: VERIFIED with qualifications** — F-29.6 is falsifiable as
operationalized (small moving sets; 68 unchanged entries show failure is
realizable; 0/6147 vs a ~2% base rate is genuine evidence) and is NOT vacuous;
but its discriminative content is thin (98% base rate; 99.2% of the passes are
trivial u₁-adjacency already covered by the refuted clause), and the 6147
census is not the full change set (2091 B-only changes uncounted, all passing
when tested). Registration should carry these numbers, not the bare 6147/6147.

---

## Item (8) — claim-text defect search (softness naming; scope statements)

1. **"Softness theorem" naming.** README line 71–73 presents the §5b criterion
   as a verbatim quote: "H¹ ≡ 0 everywhere including wall members ⇒ cohomology
   is vacuous in this class (register the softness theorem, close direction (b)
   at this scope)." I checked PREREGISTRATION-FE-P1.md lines 158–160: the
   prereg's §5b falsifier sentence reads exactly this way — "register the
   softness theorem" is **the prereg's own phrase**, not a post-hoc
   embellishment; the README's quote is verbatim and correctly attributed.
   Note (QUESTION-level, not a flaw): the prereg itself names a *universe-scoped
   negative* a "theorem"; both the prereg sentence and the README qualify it
   in the same breath ("in this class", "at this scope"), and the README
   registers it as F-29.1 "negative". At registration, prefer "softness
   negative (universe-scoped)" to keep the naming from implying generality —
   but no overclaim occurs in the text as written.
2. **Scope of the negative.** The README scopes F-29.1 three times: the
   registrable-negative paragraph ends "Scope: the frozen 2-hidden-unit
   universe; acyclicity beyond it is untested" (lines 80–81); the F-29.1 bullet
   says "cohomology detects nothing about walls/species **on the frozen
   universe**" (line 151); and follow-up 3 reiterates "the F-29.1 negative is
   explicitly universe-scoped" (line 208). The strong-sounding sentence "sheaf
   cohomology detects NOTHING about walls or species" (line 79) sits inside that
   scoped paragraph and is accurate within it (H¹ ≡ 0, Γ = 1 uniformly ⇒ the
   invariants are constant across members, walls and species included). No
   general-theorem overreach found.
3. **One wording defect found (mechanism section, "37/37").** README lines
   103–109: "30 path entries, plus 7 fd-loop entries — 37/37 changed entries".
   The run's `confinement_bad` lists across the 17 clean failures contain **47
   items (30 path + 17 fd)**, not 37: every one of the 10 members with 4 bad
   items also carries an fd item (1,1),(0,0,1) that **duplicates** its path
   item (same (s,t), same region — verified, e.g. fam(w=1,d=3,nu=1):
   [['path','(1, 1)','(0, 0, 1)'], …, ['fd','(1, 1)','(0, 0, 1)']]). So "37"
   is correct only under the distinct-(member,(s,t)) reading; under the run's
   own entry-list reading the fd count is 17, not 7. The CONCLUSION is
   unaffected — my census independently confirms all 47 items are the same 37
   distinct wedge regions, all L_A-carried, 0/47 u₁-carried — but the sentence
   conflates the two counts and should say "37 distinct changed paths (the
   conf_bad lists hold 47 items; 10 fd items duplicate path items)". QUESTION,
   not FLAW: no false claim under the natural distinct-case reading, and the
   mechanism verdict is independently re-verified here at 47/47.
4. **"6147/6147 changed entries" (line 126).** As established in item (6), this
   is the A-visible changed set; 2091 B-only path changes are also changes and
   are not counted (all pass when tested). The README already discloses the
   post-hoc, failure-informed nature of the check and requires a fresh
   preregistered confirmation before registration — the disclosure is honest;
   the count's label "changed entries" is nonetheless incomplete and should be
   fixed in the confirmation run (symmetric enumeration). QUESTION-level text
   defect, remediation specified.

**VERDICT: VERIFIED** (two QUESTION-level wording defects recorded: the 37/47
fd-entry conflation in the mechanism section, and the A-side-only "changed
entries" label on the 6147 census; the "softness theorem" phrase is the prereg's
own, quoted verbatim, and the negative is correctly universe-scoped in three
places — no FLAW).

---

## Verdict summary

- **(5) L_A hand-pin (w=1, ν=1, δ 3→5): VERIFIED** — all coordinates re-derived
  by hand + exact machine checks; corner event 2 = −2+4 at δ=4; wedge region
  triangle → empty; u₁-line outside at both positions; mechanism 47/47
  census-wide, 0/47 u₁-carried.
- **(6) debug_conf6 circularity: PARTIAL** — shared-substrate circularity
  structurally present but not realized (closed-form lines equal in 1016/1016
  feasible cases, conservative subset otherwise); real coverage gap: 2091
  B-only changed paths never tested by run or post-hoc census (all pass;
  verified here); refutable closed-form restatement provided.
- **(7) F-29.6 falsifiability: VERIFIED with qualifications** — moving sets
  small (1–2 lines/entry), failure realizable (68 unchanged entries fail),
  so not vacuous; but base rate 98.4%/97.1% and 6100/6147 trivial u₁-passes
  mean the law's new content is the 47 L_A entries (0.8%); register the
  numbers, not the bare 6147/6147.
- **(8) Claim-text search: VERIFIED** — "softness theorem" is prereg §5b's own
  phrase, quoted verbatim; negative universe-scoped in three places; two
  QUESTION-level wording defects recorded (37-vs-47 fd conflation;
  "changed entries" = A-side-only census).
