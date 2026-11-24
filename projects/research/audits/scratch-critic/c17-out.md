# C17 — exp-017 P-D' adjudication-logic review

Auditor: independent critic (subagent). Scope: the P-D' classifier in
`experiments/exp-017-tropical-sizes-probe/run_exp017.py`, consistency of the
census claims across `run-output.txt` and `results/results.json`, and the
`{"1/2"}` vs `{"3/2"}` edge case. Method: line-level code reading, independent
re-adjudication from the stored per-net signatures, direct execution of the
extracted classifier code text, and independent recomputation of the census
grouping. Scratch scripts: `audits/scratch-critic/c17-verify.py`,
`c17-edge.py`, `c17-census.py`.

## 1. Classifier code vs the registered P-D' prediction

Classifier location: `run_exp017.py` lines 289–363; the pairwise block is
lines 313–351 (grouping by `e15.table_key(e15.structure(net))` at lines
291–294 — exactly the exp-015 reader-sign census key). The 6 global columns
are `(P_B, Q_B, ref_B, f_B, fd_total, P_R2)` per `glob_tuple` (lines 138–140)
and the §4.2 header comment (lines 90–91), so index 0 = P_B, 1 = Q_B,
5 = P_R2.

To avoid transcription risk, I extracted lines 313–351 of the file verbatim
and `exec`'d them against 21 synthetic signature-pair cases. All behaved as
the checklist requires:

**(a) reader-sign mechanism** — `mech_rs = (nuA == {"0"}) != (nuB == {"0"})`
(line 336) fires only when exactly one side's member nu-set is *exactly*
`{"0"}` (a mixed set like `{"0","1/2"}` does not qualify — verified); the
permitted column set is `{1}` (line 341), i.e. Q_B only. Verified with the
real code text: `{"0"}` vs `{"1/2"}` with cols `{Q_B}` → `reader-sign
(predicted, E-017-e)`; with cols `{P_B}`, `{Q_B,P_R2}`, or `{ref}` →
UNPREDICTED. PASS.

**(b) nu=1 mechanism** — `mech_nu1 = (nuA == {"1"}) != (nuB == {"1"})`
(line 333) fires only when exactly one side is exactly `{"1"}`; permitted
columns `{0, 5}` (line 339), i.e. P_B and/or P_R2. Verified: cols
`{P_B}` / `{P_R2}` / `{P_B,P_R2}` → `nu1-wall (predicted, E-017-d/f)`; cols
`{Q_B}`, `{P_B,Q_B}`, `{FD}` → UNPREDICTED. PASS.

**(c) everything else lands in UNPREDICTED** — a per-parent tuple difference
short-circuits to `UNPREDICTED-per-parent-differs` with `continue` (lines
327–330), before any column logic; verified even when the columns would have
matched a mechanism and even with cols empty. The acceptance guard
`if cols <= allowed and allowed:` (line 342) is False whenever no mechanism
precondition holds (`allowed` empty is falsy), so any column pattern without
the matching nu stratum → `UNPREDICTED-cols…` (lines 347–351). Verified:
`{"1/2"}` vs `{"2"}` with cols `{Q_B}` → UNPREDICTED; `{"0"}` vs `{"0"}`
(nu=0-vs-nu=0 difference, both sides `== {"0"}` so `mech_rs` is False) →
UNPREDICTED; `{"1"}` vs `{"1"}` → UNPREDICTED; mixed strata `{"0","1/2"}` /
`{"1","1/2"}` trigger no mechanism. Also confirmed structurally: distinct
signature keys that share equal per-parent dicts must differ in some global
column (the signature at lines 188–192 is exactly per-parent tuples + the 6
global strings), so `cols` is never empty on the acceptance path. PASS.

**(d) both mechanisms** — allowed is the union `{0,5} ∪ {1} = {0,1,5}`
(lines 337–341); a `{"0"}` vs `{"1"}` pair is accepted iff cols ⊆ that union
(line 342). Verified: cols `{Q_B,P_B,P_R2}` → accepted, both labels; cols
`{P_B}` only → accepted (within union); cols `{ref}` or `{Q_B,ref}` →
UNPREDICTED (outside union). PASS.

**(3) edge case `{"1/2"}` vs `{"3/2"}`** — neither side passes the `== {"0"}`
or `== {"1"}` test, so `mech_rs` and `mech_nu1` are both False, `allowed` is
empty, and the line-342 guard fails regardless of the column pattern. Verified
against the real code text with cols `{Q_B}`, `{P_B,P_R2}`, and `{Q_B,P_B}`:
all → `UNPREDICTED-cols…`. NOT accepted by either mechanism. PASS.

The mechanisms' permitted columns also match the frozen split rules the run
enforces: `expect_global` sets `t[1]` (Q_B) for CIIb nu=0 (lines 125–126) and
`t[0]`/`t[5]` (P_B/P_R2) for nu=1 in CI/CIIa/CIIb/CIII (lines 119–128), which
P-B checks per net (lines 229–230).

## 2. Cross-check of the two artifacts

- `run-output.txt` line 15: "15 distinct reader-sign census classes over the
  grid" ↔ `results.json` `census.n_classes = 15`, 15 group entries,
  `counts.n_census_classes = 15`. Consistent.
- `run-output.txt` line 16: "constancy: 8/15 classes single-signature; split
  classes with ONLY predicted mechanisms: 7; UNPREDICTED: 0" ↔ `counts`:
  `n_census_const = 8`, `n_census_pred_split = 7`,
  `n_census_unpredicted = 0`. Consistent.
- Independent recomputation from the stored per-net `sig` values
  (`c17-verify.py`): all 408 grid nets appear exactly once across the 15
  groups; per-group signature counts and stored `mechanisms` reproduce
  exactly; 8 single-signature / 7 predicted-split / 0 unpredicted.
- The 56-member CIIb group: `n_signatures = 3`, mechanisms =
  `["nu1-wall (predicted, E-017-d/f)", "reader-sign (predicted, E-017-e)"]`.
  Its three pairs recompute to: `{"1"}` vs rest → cols `[0,5]`;
  `{"0"}` vs rest → cols `[1]`; `{"0"}` vs `{"1"}` → cols `[0,1,5]` — all
  predicted, matching the union rule. Consistent.
- The CIII classes (40 and 12 members) and the CI class (100 members) split
  by the nu=1 mechanism only (`cols=[5]` for CIII, `cols=[0,5]` for CI); the
  CIIa (12, 16) and CIIb-8 groups likewise nu=1 only. Consistent with the
  claims.
- Strongest check (`c17-census.py`): regrouping all 408 nets by
  `e15.table_key(e15.structure(net))` reproduces the stored census partition
  exactly (15 groups, identical member sets, identical per-group phase
  classes); no census class mixes phase classes, nu=0 members coexist with
  nu≠0 members only inside the 56-member CIIb class, and nu=1 members occur
  only in the nu>0 phase classes (per `cell_of`, exp-013 lines 51–67) — so
  both mechanisms' class scoping holds in the data.

## 3. Observations (none affects the run's adjudication outcome)

1. **QUESTION (robustness, not a flaw here):** the preconditions
   `(nuA == {"0"}) != (nuB == {"0"})` / `(nuA == {"1"}) != (nuB == {"1"})`
   (lines 333, 336) require one side to be *exactly* the stratum but do not
   require the *other* side to *exclude* it, so a hypothetical pure-`{"0"}`
   vs mixed-`{"0","1/2"}` pair with cols `{Q_B}` would be accepted as
   reader-sign even though it contains a nu=0-vs-nu=0 signature difference
   not covered by P-D' (verified the code does accept this). Unreachable in
   this run: all signature-group strata are pure (recomputed), and the
   passing P-B checks pin the global tuple per (class, nu) via
   `expect_global`, so a mixed-stratum signature group cannot occur;
   `results.json` is only written on the all-pass path (`sys.exit(1)` at line
   396 precedes the write at lines 400–404) and `run-output.txt` line 23
   records `ALL_TABLE_CHECKS_PASS` with no FAIL lines.
2. **Label granularity:** when both stratum preconditions hold and acceptance
   passes, both labels are attached even if the differing columns lie in only
   one mechanism's set (e.g. `{"0"}` vs `{"1"}` with cols `{0}` is labeled
   reader-sign without a Q_B difference). The accept/UNPREDICTED decision —
   the only thing that gates new findings — follows the union rule exactly,
   and in this run the sole both-mechanisms pair has cols `[0,1,5]`, i.e. a
   genuine Q_B difference, so both labels are explanatory. No outcome impact.
3. **Bookkeeping nuance:** `run-output.txt` line 16's third number counts
   *classes* (`len(groups) - n_const - n_pred_split`, line 362) while
   `counts.n_census_unpredicted` counts *pairs* (`len(unpredicted)`,
   line 378). They coincide at 0 here; they could diverge in a hypothetical
   run with multiple unpredicted pairs in one class. No inconsistency in
   the current artifacts.

## 4. Conclusion

The P-D' classifier implements the registered prediction faithfully: nu=0
reader-sign wall scoped to Q_B (index 1), nu=1 wall scoped to P_B/P_R2
(indices 0, 5), union acceptance when both apply, per-parent differences and
every other pattern — including the `{"1/2"}` vs `{"3/2"}` edge case —
routed to UNPREDICTED. The census claims (15 classes; 8 constant; 7 split;
0 unpredicted; 56-member CIIb with 3 signatures via both mechanisms; CIII and
CI split by nu=1 only) are consistent between `run-output.txt` and
`results.json`, and both survive independent recomputation from raw data.

VERDICT: VERIFIED — the P-D' classifier matches the registered prediction exactly (nu={"0"}→Q_B only, nu={"1"}→P_B/P_R2 only, union when both, everything else incl. {"1/2"} vs {"3/2"} UNPREDICTED), and the 15/8/7/0 census claims agree between run-output.txt and results.json and reproduce under independent recomputation; only non-outcome-affecting robustness notes remain.
