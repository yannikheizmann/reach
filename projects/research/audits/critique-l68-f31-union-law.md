# Second-hand audit λ68 — exp-031 / FB-P2, finding candidate F-31.1 (the Union Law of wall-jump components)

Auditor: λ68 (independent second hand, UNIT 87 remit,
CRITIC-PROTOCOL.md lines 4008–4044).  Method: compute-first — the
entire experiment was re-executed in my own process from the FROZEN
machinery (`experiments/exp-026-wall-corner-locus-equality/run_fb1b.py`
imported unmodified via importlib with explicit paths), exact
`fractions.Fraction` arithmetic, universe and Union-Law formula
re-derived from the PREREGISTRATION text (not copied from the
executor), all key computations through `fb.key_at` (which clears
`_dp_cache` per call — recurring-error class 10 guardrail honored; no
direct `type_key` call on fresh nets was made).  Scratch scripts and
verbatim outputs: `audits/scratch-l68/` (`run_l68.py`,
`run_l68_output.txt`, `item4_sliver.txt`, `item3_counts.txt`,
`item3_kinkdead2.txt`, `my-results-e031.json`).  No frozen file was
touched; no git command was run.

## Item 1 — the 144 registered points re-derived from the prereg δ-lists; the prose-count slip

I transcribed the δ-lists from PREREGISTRATION-FB-P2.md lines 43–46
verbatim into my own script (independent of `run_exp031.py`, which I
deliberately did NOT import since it writes frozen artifacts on
import) and built the universe: w ∈ {3, 1/2, −1/2, −3}; ν ∈ {1/3, 3,
4, −1/3, 0, 1} with the registered per-ν δ-lists.  Result: 144
points, machine-asserted pairwise distinct, and **the set MATCHES the
executor's universe exactly** (compared against the per-point keys of
the frozen `results-e031.json`, 144/144 identical).

Predicted-class census computed from the LIST (not the prose
sentence) — my own output (`run_l68_output.txt`):

```
calm 52, edge+ pure 16, edge- pure 16, edge+^kink 4, edge-^kink 4,
edge+^reader 4, edge-^reader 4, tilted pure 12, kink^tilted 4,
reader sliver 4, reader non-sliver 8, kink live 8,
kink dead 8 (pure 4 + ^shadowed-corner 4)   [sum 144; 92 jump + 52 calm]
```

This confirms the README's shape table exactly, and adjudicates the
recorded prose-count slip as the README states it: the prereg
sentence's "kink pure 16" is 12 from the list, and "shadowed loci +
controls 48" is 52 (the two slips cancel in the 144 total).  **One
additional, UNRECORDED prose slip found:** the prereg sentence also
says "reader pure 12 (6 sliver + 6 non-sliver)"; from the list it is
4 sliver (δ=0) + 8 non-sliver (δ=3W, 4W+1).  The README's shape
table has the correct 4/8, but the honesty record does not mention
this third slip.  Impact: none — adjudication is per-point against
the formula, never against prose counts; the registered δ-lists,
law, and kill criteria are unaffected.

**VERIFIED** (universe exact, 144/144; recorded slip confirmed from
the list; one additional minor prose-count slip noted, no effect on
adjudication).

## Item 2 — Union Law formula in the executor identical to the prereg statement

I transcribed the law from prereg lines 19–27 into my own
`predicted()` and compared, per point, against the executor's frozen
`predicted` fields in `results-e031.json`:

```
my prereg-transcribed predicted() vs executor's frozen 'predicted'
fields: IDENTICAL (144/144)
```

Clause-by-clause source check of `run_exp031.py::predicted`
(lines 77–96) against the prereg: edge+ {p(0,0).cells, p(0,1).cells,
small_glob} at δ=2W; edge− {p(1,0).cells, p(1,1).cells, small_glob} at
δ=−2W; tilted {p(1,1).cells, small_glob} at δ=2ν+2W ∧ ν>0; reader-sign
(ν=0) six-name pattern ∪ ({p(1,1).cells} iff |δ| ≤ 2W); kink-cancel
(ν=1) {big_glob} ∪ ({small_glob} iff δ > −2W); shadowed loci
contribute nothing (no clause).  Component-name spellings
(`small_globP_B/Q_B/ref_B/f_B` etc.) match `diff_parts` output
exactly.  No drift, no silent rescue.

**VERIFIED** (no drift; formula byte-equivalent in behavior, 144/144).

## Item 3 — adversarial semantics: fb1b's `mech` is first-direction-only; ANALYSIS addendum consistent with fb2-calibration.json

From `run_fb1b.py` source (lines 197–204): the six-direction loop
appends every jumping direction to `jumped_dirs`, but sets `mech`
only from the FIRST jumping direction encountered —

```python
if canonical(kq) != canonical(k0):
    jumped_dirs.append(...)
    if not mech:
        mech, rawd = diff_parts(k0, kq)     # FIRST jumping dir only
```

so fb1b's recorded `mech` is a first-direction diff, never a union.
Confirmed exactly as the exp-026 ANALYSIS "PRECISION CORRECTION"
(added before any F-B-2 run) states.

Consistency of the ANALYSIS "UNION CALIBRATION RESULT" addendum with
the frozen `fb2-calibration.json` (144 entries, all in-grid w ∈
{1, −1, 2} = e13.WS; produced by `calib_fb2_union.py`, which uses
only `fb.key_at` — cache-guardrail safe, and touched only in-grid
points):

- In-grid Union Law, my prereg-transcribed `predicted()` vs the
  frozen calibration unions: **0/144 deviations** — the "144/144
  in-grid, 0 deviations" claim reproduces.
- small_glob at EVERY pure reader-sign point: 45/45 ✓ (matches the
  addendum's 45/45).
- Sliver separator at pure reader points: 25 with p(1,1).cells, 20
  without, 0 wrong ✓ (matches 25/20 exactly, under the addendum's
  pure-reader convention; including the 6 in-grid edge±∧reader
  sliver points the with-count is 31, still 0 wrong).
- Vocabulary ever seen in the calibration: exactly the 10 names ✓.

**One minor count discrepancy in the ANALYSIS addendum (not in the
prereg, not in any registered criterion):** the addendum says the kink
u₁-live conditional is "33 live with small_glob, 8 dead without".
From the frozen calibration I count 33 live-with ✓ but **10**
dead-without (10 in-grid pure-kink dead points, all small_glob-absent,
0 wrong; two of them are kink∧shadowed-corner, which the addendum's
"8" apparently excluded).  The substantive claim — the conditional is
exact both ways, 0 wrong — is CONFIRMED by my data; only the dead-side
count in the dated prose note is off by two under my counting.

**VERIFIED** (mech first-direction-only confirmed from source;
addendum substantively consistent with the frozen calibration; one
minor prose-count note recorded above).

## Item 4 — the non-strict sliver conditional |δ| ≤ 2W

Fresh data (`item4_sliver.txt`), all 20 ν=0 points:

- p(1,1).cells is in the observed union **exactly at the sliver
  points** (|δ| ≤ 2W), absent at every non-sliver reader point — the
  non-strict conditional is confirmed, 0 wrong either way.
- At the 8 edge±∧reader boundary points (|δ| = 2W exactly):
  p(1,1).cells PRESENT at **8/8**.
- Strict reading (|δ| < 2W) falsified by the fresh data: it fails at
  exactly the **4 edge+∧reader points** (δ = +2W), e.g.
  `('3', '6', '0')`, `('1/2', '1', '0')`, `('-1/2', '1', '0')`,
  `('-3', '6', '0')` — predicted-without-cells vs observed-with.
  At the 4 edge−∧reader points (δ = −2W) the edge− pattern itself
  carries p(1,1).cells, so strict and non-strict are indistinguishable
  there (the conditional is redundant, not contradicted).

Precision note on the remit's phrasing "load-bearing exactly at the 8
edge±∧reader points": the non-strict inequality is *required* at the
4 δ=+2W reader points; at the 4 δ=−2W reader points it is consistent
but not isolable (edge− supplies the same component).  It is inert
everywhere else (cells present exactly at sliver points; the
conditional never applies off the ν=0 stratum).  The fresh data does
NOT support a strict reading — strict is falsified at 4 points.

**VERIFIED** (non-strict load-bearing; strict falsified at the δ=+2W
reader boundary; inert elsewhere).

## Item 5 — K4 vocabulary closure

Collecting every component name emitted by `fb.diff_parts` over all
six directions at all 144 fresh points (my own re-execution): exactly
the 10 registered names appear — big_glob, small_glob (in diff_parts'
spelled forms), parent(0,0).cells, parent(0,1).cells, parent(1,0).cells,
parent(1,1).cells, parent(0,1).survP, parent(0,1).survQ,
parent(1,1).survP, parent(1,1).survQ — and nothing else.  K4 = 0.
The same closure holds in the frozen in-grid calibration data.

**VERIFIED** (10/10 names, no extras, K4 = 0).

## Item 6 — independent re-execution verdict and scoping

My own re-execution of the full registered run (own process, frozen
machinery imported unmodified, 115 s, exact arithmetic, output
`run_l68_output.txt`):

```
exact 144/144   K1=0 K2=0 K3=0 K4=0
frozen results-e031.json observed unions vs mine: IDENTICAL (144/144)
```

Every per-point observed union in the frozen results reproduces
byte-for-byte in my independent run; the frozen run-output.txt's
verdict line ("exact: 144/144, K1–K4 all zero") reproduces.  No check
in the remit failed.  Residual observations, all minor and
prose-level, none touching the registered law, universe, kill
criteria, or adjudication:

1. Unrecorded prereg prose slip "reader pure 12 (6 sliver + 6
   non-sliver)" — actual 4 + 8 (Item 1).
2. ANALYSIS addendum kink dead-side count "8" vs 10 from the frozen
   calibration under my counting (Item 3); substantive claim
   unaffected.
3. Remit phrasing refinement: the sliver conditional's non-strictness
   is falsifiable-isolable at the 4 edge+∧reader points, redundant at
   the 4 edge−∧reader points (Item 4).

**VERIFIED — F-31.1 ACCEPTED as scoped:** the Union Law of
wall-jump components, exactly as prereistered (PREREGISTRATION-FB-P2,
50e5a4f), is confirmed out-of-sample at the 144 registered fresh-w
points by an independent re-execution from the frozen machinery, with
the non-strict sliver conditional and the kink u₁-live conditional
both load-bearing and exact, and a closed 10-name vocabulary.
