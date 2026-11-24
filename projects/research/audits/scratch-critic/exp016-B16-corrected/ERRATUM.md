# ERRATUM (2026-11-19): the B16 search's t12 argument-order bug

**Scope.** The frozen artifacts `../exp016-B16-main.py` and
`../exp016-B16-main.md` (the 630-candidate adversarial Claim-A search)
are **preserved untouched** as the faithful record of what was run.
This directory records that the run was itself buggy, and preserves
the corrected run verbatim.

## The bug

`../exp016-B16-main.py` line 60 defines

    def t12(A, B, e1, p1, e2, p2):

but the call site (line 226) reads

    if t12(st, st, e1, e2, p1, p2) is None:

i.e. **eps2 and pi1 are transposed in every call**. Consequences:

- every tuple with eps2 = (1,1) — the anti-signed mechanism's
  signature — was never actually evaluated (pi1 is a permutation
  tuple and can never be (1,1));
- the bug is **invisible** for the 15 frozen D1-pattern hits because
  there eps2 = pi1 = (1,0) numerically, so the transposition acts as
  the identity on those tuples;
- a verbatim copy of the frozen script (only ROOT patched) reproduces
  the frozen `exp016-B16-main.md` **byte-for-byte** (verified
  2026-11-19) — the record faithfully preserved a buggy run's output.

## Corrected run (2026-11-19)

`exp016-B16-corrected.py` = the frozen script with exactly two
patches: (i) the call-site argument order fixed to
`t12(st, st, e1, p1, e2, p2)`, (ii) ROOT adjusted three levels up
(this script lives one directory deeper). Its full output is
preserved as `exp016-B16-corrected-output.md`.

| quantity | frozen (buggy) | corrected |
|---|---|---|
| no T1+T2-passing eps2 != 0 | 615 | **568** |
| passing flips, all flipped rows exempt | 0 | **68** (C3/C4 anti-parallel duplicate rows — legitimate census escapes) |
| REFUTATIONS | 15 | **47** |

Classification of the 47 corrected refutation tuples (all flipped
rows non-exempt per the B16 criterion):

- **15** D1-pattern compound tuples (the frozen hits, unchanged);
- **24** anti-signed strictly-forced-pair tuples — 8 tuples x 3 outw
  values for the in-grid candidate `b1=(-3/2, 1/2), rows ((1,-1);-1),
  ((1,1);1)` (rowclass `(fv=False, du=False, fo=True)`) — the E-4
  mechanism sitting **inside the original 630-candidate grid all
  along**, misclassified as "no-flip" by the bug;
- **8** compound-variant tuples (C1 rows `((-1,0);0), ((0,1);0)`
  across 4 b1 values x 2 outw; tuple `((0,0),(1,1),swap,swap)`;
  T3-killed for live outputs, terminal-constant for dead ones —
  covered by the existing compound/terminal clauses).

Note: the corrected log prints duplicate EXEMPT-FLIP lines for some
C3/C4 specs (cosmetic: the candidate dedup key does not merge specs
shared across classes); the header counts (568/68/47) are per
candidate and are the operative numbers.

## Consequences for the record

1. The E-3 layer's search-evidence numbers ("615 no-flip", "15 hits,
   ALL the D1-pattern compound", "SUPPORTED by the search") are
   **artifacts of the bug** and are superseded by the corrected run.
   The registered P1–P6 prediction-check run used a different,
   `transports()`-verbatim, cross-validated script and is unaffected.
2. The E-4 erratum's causal claim ("the 630-search missed it:
   C1–C5 never entered the |w|·span < |c| regime for BOTH rows of a
   non-proportional anti-signed pair") is **refuted in its causal
   form**: the grid did contain the regime (reached via small parent
   spans at `b1=(-3/2,1/2)`, not small weights). The miss was the
   t12 transposition bug, not grid coverage. The E-4 erratum's
   substantive conclusion (the escape-list incompleteness; the third
   T2 escape) stands, as does its numeric observation that the
   small-weights region itself is ungridded.
3. The E-4 erratum's parenthetical "the census universe (b2 = 0
   throughout)" is factually wrong: exp-015's micro cohort includes
   ID and IL with `b2 = (5, 0)`. Immaterial to the conclusion (no
   census net can host c1*c2 < 0: ID/IL have c2 = 0 and all
   GRID/AXIS nets have b2 = 0), but the sentence is corrected here.

## Provenance

Discovered by the (lambda58) second hand during the E-4 adjudication;
re-verified by the first hand before acceptance: direct file read
(lines 60 vs 226); independent corrected re-run (the numbers and
classification above reproduce); verbatim-copy control (byte-for-byte
frozen reproduction). See CRITIC-PROTOCOL unit 79.
