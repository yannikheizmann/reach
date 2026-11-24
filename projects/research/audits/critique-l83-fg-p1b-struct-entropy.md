# λ83 — second-hand audit of the FG-P1b landing (exp-039, struct-type entropy ordering)

Date: 2026-11-21. Remit: appended to `knowledge/CRITIC-PROTOCOL.md`
([UNIT ONE HUNDRED-THREE — λ83], fired 2026-11-21 on the FG-P1b
landing; probe-grade prereg
`knowledge/frontiers/FG/PREREGISTRATION-FG-P1b.md` frozen at commit
`27aedac` — verified first-hand: `git log` shows the prereg committed
2026-11-20 11:56, one commit BEFORE the executor (`b9ff808`) and the
landing commit `822bd8d`, which contains all four run artifacts).

Object: `experiments/exp-039-fg1-entropy-headroom/` —
`fg_p1b_struct_entropy.py`, `run-output-fg-p1b.txt`,
`results-fg-p1b.json`, `keys-fg-p1b.json` (10,000 per-net key
triples). Registered outcomes under adjudication: **P-B2 REFUTED**
(`ratio_struct_func` = 1.00051 ≥ 1) and the **P-B1 machinery finding**
(242/7,930 split function classes; exhibit nets 4972/7749).

Audit compute: ~9 min single-core at `nice 20` (subsample re-run 251 s
plus exhibit/probe scripts), concurrent with λ78's FG-P1 remit
(different objects), per the sanctioned budget.

---

## CATCHES (prominent, for main-agent first-hand re-verification)

**No voiding catch.** Both registered outcomes are SUPPORTED. Six
minor catches / scope caveats, none of which flips a bar:

- **CATCH 1 (documentation, no effect): the entropy convention is
  log2, not natural log.** Both frozen executors use the identical
  maximum-likelihood plugin estimator with `math.log2`:
  `experiments/exp-039-fg1-entropy-headroom/fg_p1_entropy.py:47` and
  `experiments/exp-039-fg1-entropy-headroom/fg_p1b_struct_entropy.py:72`.
  The orchestration remit described the convention as "natural log" —
  that description is wrong, but the two executors match each other
  verbatim and every adjudicated ratio is base-invariant, so no bar is
  affected. All H values in the results JSONs are in BITS.

- **CATCH 2 (scope wording for the P-B2 obituary): the exp-022
  struct_key is NOT invariant under function-preserving hidden-unit
  permutations.** First-hand probe: swapping the two layer-1 hidden
  units (rows of W1/b1 + columns of W2), and separately the two
  layer-2 hidden units (rows of W2/b2 + entries of outw), of net 4972
  leaves the canonical region JSON **byte-identical** (func_key
  unchanged — the exp-018 region rep is permutation-invariant here)
  but **changes the struct_key** (both swaps, both directions). So
  part of H_struct's elevation over H_func reflects relabeling
  distinctions the machinery draws, not purely combinatorial ones. The
  prereg's own bar already scopes the verdict "to exp-022 struct_key,
  NOT to 'types' in general" (`PREREGISTRATION-FG-P1b.md`, P-B2 bar),
  so **REFUTED stands as scoped**, but the obituary wording must not
  be read (or written) as "no combinatorial type coarsens function" —
  a relabeling-quotient type is untested by this run.

- **CATCH 3 (honesty on func_key's scope): func_key equality is
  equality on the CERTIFIED BOX.** func_key is the sha of the region
  JSON from `reps.build` (`experiments/exp-018-exact-rep-efficiency/
  reps.py:145` onward), i.e. the routing-table representation over
  the walls of the certified box (`tropics.certified_box`, reps.py:151,
  tropics.py:288 context). "Function-equivalent" in the P-B1 register
  claim should read "equal on the certified box" (the exp-018 frozen
  convention) — no claim outside the box.

- **CATCH 4 (estimator population asymmetry, per the registered
  executor): H_struct is estimated over all 10,000 nets while H_func
  over the 9,860 survivors** (`fg_p1b_struct_entropy.py:94,99` — the
  struct-key branch never raised: `skips` contains only
  `AssertionError: 140`, all from the func branch). Entropies are
  normalized, and the 1.4% population difference is far too small to
  move a 0.05% margin meaningfully — but strictly the ratio compares
  slightly different ensembles. Note in the register; no bar effect.

- **CATCH 5 (assert line reference): the skip-stratum assert is at
  `reps.py:268-269`** (`assert tb["f_B"] == len(comps)`), matching the
  remit's reference; first-hand reproduced on nets 113/114/175 with
  messages `f_B 5 != pieces 6`, `f_B 6 != pieces 7`, `f_B 3 != pieces
  4` — i.e. the certified-box cross-check assert, the M011-flagged
  regime-B λ<0 gluing stratum (context: `knowledge/map.md:137-148`).

- **CATCH 6 (pending landing obligation): the prereg's registered
  execution plan requires "dated results layer in the dir README",
  and `experiments/exp-039-fg1-entropy-headroom/README.md` still
  contains only the FG-P1 (2026-11-20) results layer — no FG-P1b
  section.** All four artifacts ARE committed (landing commit
  `822bd8d`), but the README layer must be added on ACCEPT; do not
  adjudicate the landing as fully landed without it.

**Auditor self-correction (recorded for honesty, no effect on the
object):** my first exhibit probe had an LCG double-consumption bug
(`net_at(4972)` then `net_at(7749)` on one shared generator — the
second call returned stream position 12,721, not 7,749), which
briefly looked like a stored-data corruption. A pure LCG pass
recomputing ALL 10,000 par_keys (no `reps.build`) matched the stored
file with **0/10,000 mismatches**, proving the stream alignment and
clearing the stored data; all exhibit checks were then redone with a
single monotone pass. The stored artifacts were never at fault.

---

## Check (i) — subsample consistency re-run: PASS

Re-ran the registered pass on the FIRST 2,000 nets with the frozen
executor logic verbatim (same LCG seed 20261120, same draw order,
same `sha`/`H` conventions; script and log preserved at
`/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/l83/
rerun_2000.py`, `rerun_2000.log`, `rerun_2000.json`).

- **Key triples: 2,000/2,000 byte-identical** to `keys-fg-p1b.json`
  rows 1-2000 (par, func, AND struct; zero mismatches).
- **Survivor/skip counts: survivors 1,968, skips {AssertionError: 32}
  — exactly the full run's transcript checkpoint at 2,000**
  (`run-output-fg-p1b.txt`: "... 2000/10000 (253s, skips:
  {'AssertionError': 32})"); checkpoint-by-checkpoint skip
  progression 6/13/22/32 matches the full-run cumulative curve.
- **Subsample entropies in line** with the full values: H_par 10.966
  (full 13.288), H_func 9.616 (11.529), H_struct 10.193 (11.535);
  ratio_func_par 0.8769 vs full 0.8677 (within subsample noise, as
  the remit required); ratio_struct_func 1.060 vs full 1.00051 —
  above 1 in the subsample too, same side of the bar.
- Subsample distincts: par 2,000 (injective), func 1,621, struct
  1,445 — proportions consistent with the full 10,000/7,930/5,030.

## Check (ii) — P-B1 exhibit, first-hand + hash-collision guards: PASS

Nets 4972 and 7749 regenerated from scratch (single monotone LCG
pass), both `reps.build` and `e22.struct_key(e15.structure(net))`
recomputed:

- All three stored keys reproduce: par/func/struct match for BOTH
  nets (net 4972 func_key = `00294af6...`, struct_key =
  `fc41a5e7...`; net 7749 func_key = `00294af6...` — same class —
  struct_key = `13898966...`; matches
  `results-fg-p1b.json:18-27`).
- **CONTENT-level func equality (collision guard): the two nets'
  canonical region JSONs are byte-identical as serialized strings**
  (both 237 chars, `json.dumps(..., sort_keys=True, default=str)`)
  **and deep-equal as parsed objects.** sha256 equality here is
  trivially content equality (identical pre-image strings) — a hash
  collision is ruled out by construction, not assumed.
- **struct_key INPUTS differ as content**: the two e22 key tuples
  differ in every component (dims1: net 4972 has two `None` entries
  vs 7749 none; paths: 6 vs 12 entries; FD sets and merge partitions
  differ: `((0,1),(2,4),(3,5))` vs `((0,1,2,4,6,7),(3,),(5,),(8,9))`).
- **Not a relabeling artifact**: swapping layer-1 or layer-2 hidden
  units of either net does not produce the other's struct_key, so
  the exhibit pair is not related by unit permutation — the
  differing combinatorial types are genuine under the machinery.
- Exhibit selection rule verified from stored keys: the exhibit is
  the lexicographically-least split func_key (`sorted(split)[0]`,
  `fg_p1b_struct_entropy.py:117`), and its net list is exactly
  [4972, 7749] (a 2-net class; the `[:6]` truncation in
  `fg_p1b_struct_entropy.py:120` is non-binding here).

## Check (iii) — split-count verification: PASS

From the stored `keys-fg-p1b.json`, recomputed independently of the
run: **PB1_split_classes = 242** (split-class size histogram: 194
classes of size 2, 33 of 3, 8 of 4, and single classes of 15, 16, 17,
18, 25, 27, and one of **702** — the top func class, 15.24% of
survivors per FG-P1, fans out over 702 distinct struct keys);
**PB1_func_classes = 7,930; distinct_struct = 5,030;
struct_classes_with_multiple_funcs = 1,341** — all reproduce the
registered values exactly, as do all 15 registered aggregates
(survivors 9,860, all three H's, all three ratios, distinct counts,
PB3 top share 0.0132 with top class 132/10,000). Additionally, all
10,000 par_keys reproduce from a pure LCG pass (parameter-injectivity
re-confirmed), and the 242 count was verified INDEPENDENTLY of stored
keys on the subsample: the re-run's own triples give **31 splits over
1,621 func classes** in the first 2,000 nets, consistent with the
242/7,930 full-run figure.

## Check (iv) — entropy convention + arithmetic: PASS

Both executors' `H` are the same ML plugin estimator in log2 bits
(`fg_p1_entropy.py:43-47`, `fg_p1b_struct_entropy.py:68-72` — see
CATCH 1 for the "natural log" remit discrepancy). All three
entropies and ratios recompute EXACTLY from the stored triples
(bit-identical to the 16th digit): H_par 13.287712379549449, H_func
11.52910086205841, H_struct 11.535025440577137, ratio_struct_func
1.0005138803614968. **ratio_func_par reproduces FG-P1's frozen value
0.8676512956287613 EXACTLY** (not merely "within subsample noise"):
FG-P1b's func side is byte-identical to FG-P1's frozen measurement
(same 9,860 survivors, same 7,930 classes, same H_func —
`results-fg-p1.json` vs `results-fg-p1b.json`), so the P-B2 ordering
comparison is against exactly the frozen FG-P1 func entropy. The
subsampler's 0.8769 is within noise of this (check (i)).

## Check (v) — skips: PASS

140 `AssertionError` skips, all in the func branch. Cumulative skip
counts at every 1,000-net checkpoint match the transcript exactly
(13/32/48/61/74/88/105/119/127/140 —
`run-output-fg-p1b.txt`). Cause reproduced first-hand on the three
earliest skip nets (113, 114, 175): every message is the
`f_B != pieces` certified-box cross-check assert at
`experiments/exp-018-exact-rep-efficiency/reps.py:268-269` — the
known M011-flagged regime-B λ<0 gluing stratum, as the remit stated.
Skip handling matches the prereg verbatim ("reps.build survivors
(skips recorded as in FG-P1)", `PREREGISTRATION-FG-P1b.md:38`):
skipped nets keep par/struct keys, are excluded from func entropy
and PB1, and are tally-recorded in the results JSON — same discipline
as FG-P1's skip dict.

## Check (vi) — adversarial hunt: two artifacts hunted, one real caveat

1. **Serialization/canonicity artifact in e22.struct_key: NOT FOUND.**
   `experiments/exp-022-general-unit-walls/probe.py:67-85` sorts every
   component (`fd` sorted, partition blocks doubly sorted, dims1 and
   paths sorted, all elements `str()`-ed before hashing); probe:
   permuting the structure dict's insertion orders and the fd list
   order of net 4972's actual structure yields the IDENTICAL key.
   `distinct_struct`/`H_struct` are not inflated by container
   ordering.
2. **Relabeling invariance: NOT HELD (CATCH 2 above)** — the one real
   adversarial finding. Function-preserving unit permutations
   preserve func_key but change struct_key, so the machinery's
   H_struct counts relabelings as distinct. This cannot VOID the
   scoped REFUTED verdict (the bar is about "headroom via THIS type
   machinery", and this machinery genuinely does not coarsen here —
   242 split classes are direct evidence it is not even a
   function-coarsening, let alone an entropy-reducing one), but it
   bounds what the obituary may claim: nothing here rules out an
   ordering headroom for a relabeling-quotient type.
3. **func_key ⇒ functional equality: holds on the certified box
   only** (CATCH 3). The exhibit's "same function" claim is exact in
   the exp-018 certified-box sense.

## Check (vii) — adjudication input

- **P-B2 REFUTED: SUPPORTED — recommend ACCEPT.** The ratio
  H_struct/H_func = 1.00051 ≥ 1 reproduces exactly from stored
  triples, the subsample re-run lands on the same side of the bar
  (1.060) with zero key mismatches, the estimator convention matches
  FG-P1's verbatim (log2; CATCH 1), and the func side is byte-identical
  to FG-P1's frozen measurement. The refutation is correctly scoped by
  the prereg's own bar text; write the obituary with CATCH 2's
  relabeling caveat and CATCH 4's population note.
- **P-B1 machinery finding: SUPPORTED — recommend ACCEPT.** Verified
  at CONTENT level, not hash level: the exhibit nets' canonical
  region JSONs are byte-identical (collision trivially excluded)
  while their e22 struct-key inputs differ in every component, and
  the pair is NOT a unit-permutation artifact. 242/7,930 split
  classes verified from stored keys and independently consistent on
  the subsample (31/1,621). Register the finding with CATCH 3's
  certified-box scope on "function-equivalent".
- **Landing completeness: one pending item** — CATCH 6: the README
  results layer for FG-P1b (required by the prereg's registered
  execution plan) is not yet written; add it on ACCEPT.

λ83 — audit complete; all scripts and logs retained under
`/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/l83/`
(rerun_2000.py/.log/.json, exhibit_content2.py, swapl2.py,
stored_keys_recompute.py, par_all.py, skip_cause.py, skip_cum.py,
diag_7749.py — the last named is the superseded buggy probe, kept for
the self-correction record).
