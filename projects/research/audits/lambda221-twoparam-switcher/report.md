# λ221 — W17-C TWO-PARAMETER SWITCHER INJECTION (unit 237): the C(18,2) pair census at the λ205 pinned host

**Status: SKELETON (write-first, committed + pushed BEFORE any implementation).** Clock stamp at compose: `Sun Nov 22 09:37:55 CET 2026` read verbatim from `date`. ALL PROVISIONAL §28.

Label: **λ221 / unit 237** (unit = λ+16: 221+16=237 ✓) — the wave-17 register's pre-assigned label for W17-C (register §0 label block, l.13); consumed at this lane's close per the amended marker walk (the 2026-11-22 09:31:45 ledger note: "W17-C consumes λ221/237 → the descoped-unconsumed λ222/238 … is SKIPPED by any advance per the λ182/λ183 skip precedent → W17-E consumes λ223/239"); the NEXT FREE marker NEVER moved backward by this lane. Ledger tail at this lane's opening, re-read first-hand immediately before this compose: **NEXT FREE: λ221 / unit 237** (the λ219 close amendment 786a657 of 09:35:56 CET + its DATED ADDENDUM c70bd67; the already-consumed-in-place λ220/236 skipped; the descoped-unconsumed λ222/238 never re-pointed at) — THIS lane's own pre-assigned held label; NO conflicting amendment exists; the concurrent lanes' files NEVER opened by this lane at any point (status via the ledger tail + git log + git status only).

## §0. The governing text, transcribed VERBATIM (the wave-17 register §C, audits/lambda218-wave17-register/report.md l.36–43 — GOVERNED BY DATED AMENDMENT 1 S4, l.123–125 — the Amendment 1 S4 tightening GOVERNS; the superseded §C draft never fires)

> ### §C. W17-C — TWO-PARAMETER SWITCHER INJECTION (λ221/237; minutes-class; ≤ 4 CPU-min ceiling, hard stop 150 CPU-s; nice 19)
> - **Object**: fire λ215's own named-but-unfired rider — inject all C(18,2) = 153 unordered pairs of λ215's injectable ±1 candidates at the pinned host and register whether the empty one-parameter l2-switcher family becomes non-empty at two parameters.
> - **Pre-check (A6)**: verified first-hand — λ215's enumeration carries 20 candidates of which exactly 18 injectable (the two b2[1]±1 exclusions = the pinned stratum zero-unit disposition); C(18,2) = 153; the predicate frozen at λ215 (l2-switcher existence, same pins, the λ205 leg_b machinery read-only, substrates sha-asserted). The named block's schema carries the clause's statistic — verified by reading one record.
> - **Bars (both-way)**: **(A) FAMILY NON-EMPTY** — any of the 153 pairs yields an l2 switcher at either gap≡0 adjacency → register "the one-parameter empty family is a single-parameter-scope artifact; multi-parameter realizability confirmed," recording the realizing pair(s) and their frozen-list index positions. **(B) TWO-PARAMETER EMPTY** — 0/153 → register "the empty family extends to two parameters at the pinned host; the obstruction is not a single-parameter artifact." NO OTHER VERDICT.
> - Cost pin: 153 × ~0.25 CPU-s ≈ 38 CPU-s (the λ215-measured base); the hard stop 150 CPU-s with the scope-label rule mandatory if hit (the λ205/λ215 idiom), never silently blown.
> - Riders: **AT THIS HOST + THIS PAIR-CLASS only** (λ187 — a three-parameter class a DIFFERENT surface, never implied); the site-class rider; identity≠cost (λ190/λ203); ARITHMETIC-vs-ACTIVITY (exact-arithmetic predicate, no activation claims); the K6-corrected gloss never promoted.
> - Falsifiers: the predicate edited (never — λ215's frozen); the host re-derivation diverging (KILL); the stop blown without the scope label.

> ### S4 ADJUDICATED — W17-C TIGHTENED (DATED AMENDMENT 1, l.123–125 — GOVERNS)
> The pair-application semantics DECLARED: both perturbations applied SIMULTANEOUSLY and additively to the host; the frozen count 153 INCLUDES the 9 same-parameter {+1, −1} net-zero pairs (9 injectable params × the ± pair) — declared expected no-ops (each cancels at the host), read and recorded as such. **The frozen count STAYS 153: a lane "tightening" to 144 would contradict the frozen count — KILL.** The 9 no-ops are part of the census's honesty (the full pair space enumerated, never a silently trimmed space).

## §1. The A6 pre-check, DISCHARGED FIRST-HAND at the records TODAY (re-verified by this lane at freeze, per the register's "re-verified by you at freeze")

1. **λ215's enumeration carries 20 candidates of which exactly 18 injectable** — read first-hand at `audits/lambda215-switcher-absence/results-l215.json` `enumeration` TODAY by this lane: 20 rows; `candidate_universe.n_candidates` 20; `n_injectable` 18; `n_pinned_computed_only` 2 (the b2[1]+1 and b2[1]−1 rows, positions 6 and 7 of the frozen list — the pinned stratum zero-unit disposition, `host_stratum_units` [1]); every row's `cand` triple byte-equal to the frozen k-major/j-minor order re-derived independently (the λ215 §3 declared order). C(18,2) = 153 ✓ (arithmetic: 18·17/2).
2. **The predicate frozen at λ215**: `switches_at_target` False on all 20 rows; `family.n_family_injectable` 0; verdict EMPTY-FAMILY — the empty one-parameter family this lane extends; the same pins (the λ205 leg_b host pins), the λ205 leg_b machinery read-only, substrates sha-asserted.
3. **The substrate shas RE-VERIFIED by this lane TODAY** (shasum -a 256, first-hand): `l215_executor.py` **ab694d07e53a14c6dbdb3b68665672b66acf5945a813a5b8ea382bcf3eb0e879** (the register's pin "ab694d07e53a14c6dbdb3b68665672…" — full hash re-computed by this lane and asserted at load in the registered executor); `l205_executor.py` **71c96072f9aa7dd7196762a01608f0b92d591a2f6de7084511c0c8d6df67f847**; `results-l205.json` **a389dcbdf418a4f699254e9a44cd2fd60b088d5470bdcb8c8a4ba7bf086f593d**; `l176_trained_anatomy.py` **ab0673d6943882bc86ea01ae00ca081048481c4e454b29f1286d7e1923f06158** — all four byte-identical to λ215's own `f1_substrate_shas` block.
4. **The pinned targets**: the two gap≡0 adjacency pairs of the λ205 host — cells [1,3] (segment [−7/2, −3]) and [2,4] (segment [−29/2, −7/2]), both wall 2, l1-kind, class combo, parents exactly {all-off [0,0,0], {1} [0,1,0]}, switchers exactly [["l1:1", 0, 1]], gap ["0","0","0"] `gap_identically_zero` true — re-verified first-hand at results-l205.json leg_b.variants[0] AND re-derived fresh at the host rebuild (byte-equal) by this lane's freeze probe TODAY.
5. **The cost pin, honestly re-measured**: the register's "153 × ~0.25 CPU-s ≈ 38 CPU-s" carries λ215's own skeleton-era arithmetic gloss (λ215's §12.3 surprise 1 already dated that gloss: the probe cost is import + host-rebuild dominated; the true λ215-measured enumeration base is ~0.00056 CPU-s/candidate). This lane's freeze probe measures the 153-pair enumeration at **0.087 CPU-s total (~0.00057 CPU-s/pair)** — the 150-CPU-s hard stop carries > 1700× headroom on the enumeration and > 30× on the whole process; the guard is wired regardless (§7).

## §2. THE 9 DECLARED NO-OPS (Amendment 1 S4 — named at freeze, never trimmed)

The 9 injectable parameters (of the 10 enumerated; b2[1] pinned) each contribute ONE same-parameter {+1, −1} pair — declared expected no-ops, each cancelling at the host, READ AND RECORDED as such (the full 153 enumerated, never a silently trimmed space):

| param | frozen-list positions | pair semantics |
|---|---|---|
| w3[0] | (0, 1) | +1/256 then −1/256 ⇒ host-exact |
| w3[1] | (2, 3) | +1/256 then −1/256 ⇒ host-exact |
| b2[0] | (4, 5) | +1/256 then −1/256 ⇒ host-exact |
| W2[0][0] | (8, 9) | +1/256 then −1/256 ⇒ host-exact |
| W2[0][1] | (10, 11) | +1/256 then −1/256 ⇒ host-exact |
| W2[0][2] | (12, 13) | +1/256 then −1/256 ⇒ host-exact |
| W2[1][0] | (14, 15) | +1/256 then −1/256 ⇒ host-exact |
| W2[1][1] | (16, 17) | +1/256 then −1/256 ⇒ host-exact |
| W2[1][2] | (18, 19) | +1/256 then −1/256 ⇒ host-exact |

The registered run MECHANICALLY VERIFIES each no-op (the doubly-perturbed net's full parameter block byte-equal to the host's — the cancellation asserted, never assumed) and records the pair's reads as part of the census.

## §3. THE PAIR SPACE, DECLARED AT FREEZE (frozen, machine-checkable — never lane-side choice)

- **The 18 injectable candidates** = λ215's frozen 20-candidate enumeration minus the two pinned b2[1]±1 rows; their frozen-list index positions: **0, 1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19**.
- **The 153 unordered pairs**: all (posA, posB), posA < posB, over those 18 positions, enumerated lexicographic (posA-major, posB-minor) — C(18,2) = 153 ✓; 9 same-parameter (§2) + 144 cross-parameter.
- **THE S4-TIGHTENED PAIR SEMANTICS (binding)**: both perturbations applied SIMULTANEOUSLY and additively to the host — `net2 = l194_perturb(l194_perturb(net, candA), candB)` (each perturbation adds sgn/256 to its parameter; the composition is additive and order-free); the frozen count STAYS 153 (never 144).
- **The instrument (frozen, read-only, sha-asserted — NO new instrument invented)**: the pinned λ176 `attribute_pair` (l176_trained_anatomy.py, reached through the λ205 executor's own L176MOD import), applied at the HOST's pinned geometry (the host's walls, fitted cells, witness directions) under the doubly-perturbed net's masked forms; the read per pair per target = the switcher entries whose unit tag starts "l2:".
- **The read convention, pre-declared at freeze (the λ176 §3.7 idiom, the l194_post_rebuild precedent)**: a `WitnessAmbiguous` exception at a pair's read is recorded as class "WITNESS-AMBIGUOUS" for that target (no switcher entries, non-realizing, NAMED in the record — counted in the census, never silent, never trimmed); any other exception propagates as a crash (defect run, honestly preserved, never hidden). The freeze probe observed 0/153 witness-ambiguous.
- **The host re-derivation (λ215 §6.1–§6.2 idiom, verbatim)**: seed 20261124, GRIDS[0] (5-int), ARCHS[PIN_ARCH_IDX=1] = [2,3,2,1], host_id 3 (the first member of leg_a's 5-int membership); ALL λ215 pins re-asserted (host_b2 ["−2","0"], 8 walls, doors 4/1/0, member true, armed [[1,0]], stratum [1], baseline realizes flag False, the b2[1]±1 sensitivity datum); post_rebuild census + the 18-pair 7-key projection + the obstruction byte-equal vs the record; the two target pairs' schema pinned (§1.4).

## §4. The pre-declared outcomes (both-way bars, VERBATIM from §0 — frozen BEFORE the registered run, never shopped)

- **(A) FAMILY NON-EMPTY** — any of the 153 pairs yields an l2 switcher at either gap≡0 adjacency → register "the one-parameter empty family is a single-parameter-scope artifact; multi-parameter realizability confirmed," recording the realizing pair(s) and their frozen-list index positions.
- **(B) TWO-PARAMETER EMPTY** — 0/153 → register "the empty family extends to two parameters at the pinned host; the obstruction is not a single-parameter artifact."
- **NO OTHER VERDICT.** The scope-label rule (hard stop hit): a scoped readout (partial census, the pair index reached, mandatory scope label) is a valid outcome, never a silent trim — deterministically unreachable as composed (§1.5), wired regardless.

## §5. THE FREEZE RESULT (probe, scratch, deterministic — re-run byte-identical; the λ215 idiom: recorded honestly, the registered run re-runs the same deterministic code)

The freeze probe (scratch, $TMPDIR, never registered, never committed) discharged the full machinery end-to-end TODAY: host re-derivation ALL PINS PASS (census {n_adj_pairs 38, n_equalterm_pairs 18, n_glued_cells 12} byte-equal; the 18-pair 7-key projection byte-equal; both target schemas pinned); the 153-pair census executed in the frozen §3 order: **0 of 153 pairs produce an l2 switcher at EITHER gap≡0 adjacency pair; the 9 same-parameter no-op pairs each mechanically verified host-exact (full parameter block byte-equal); 0 witness-ambiguous reads; every read returns the host's own switcher [["l1:1", 0, 1]] with class combo and the parent pair {all-off, {1}} stable.** Enumeration 0.087 CPU-s. **As composed, bar (B) is the live branch: the empty family extends to two parameters at the pinned host.** (The registered run decides — this freeze statement is provenance, never the verdict.)

## §6. The registered run plan (the executor, declared before implementation)

`audits/lambda221-twoparam-switcher/l221_executor.py`, ONE process, nice 19, registered stamps only, NO timestamps in the results record (the wrapper timing-class clause VACUOUS by design — the λ215 idiom):

1. F1: sha-assert the four substrates (§1.3) at load — KILL on divergence; import the λ205 executor read-only (importlib; the substrates NEVER edited, never staged by this lane); reach the pinned λ176 instrument through its own L176MOD import.
2. Re-derive the host per §3 (λ215 §6.1–§6.2 verbatim); assert every pin + byte-equality vs results-l205.json leg_b.variants[0] (census, obstruction, the 18-pair projection, the two target schemas, the gap≡0 datum).
3. Re-verify λ215's enumeration at results-l215.json (§1.1): 20 rows, 18 injectable, the frozen order byte-equal — the A6 pre-check INSIDE the registered run.
4. Enumerate the 153 pairs in the §3 frozen order; per pair: double perturbation (simultaneous-additive) → the 9 no-ops mechanically verified (parameter block byte-equal host) → masked_forms_direct → attribute_pair at BOTH targets → record per target: cells, class, parent_A, parent_B, the full switcher read, the l2 entries; the WitnessAmbiguous convention per §3.
5. Compose the verdict per the §4 frozen bars; the realizing pairs (if any) recorded with frozen-list index positions; the no-op census recorded; the cost ledger isolated (l221-cost.json); the hard-stop guard wired (scope label if ever hit — unreachable as composed).
6. Write results-l221.json (timing-free, fully deterministic, sort_keys, single json.dump) + l221-cost.json (the isolated cost ledger).

## §7. Falsifiers (KILL, declared at freeze)

The predicate edited (never — λ215's frozen); the host re-derivation diverging from any pin or any byte-equality vs the record (KILL); λ215's enumeration diverging at re-read (20/18/order — KILL); a same-parameter pair failing the mechanical no-op verification (KILL — the cancellation is asserted, never assumed); the 153 count trimmed (KILL per S4 — the frozen count STAYS 153); the 150-CPU-s hard stop blown without the mandatory scope label; the ≤ 4 CPU-min all-in ceiling breached. **Informative branches, never KILLs:** a realizer on the registered re-run (deterministically excluded by the freeze — would fire bar (A), a surprise recorded never silent); a witness-ambiguous read (recorded per §3's pre-declared convention, never silent).

## §8. Wrapper protocol (declared)

sha256 snapshot of results-l221.json (+ l221-cost.json) → re-run the UNMODIFIED executor in an ISOLATED $TMPDIR sandbox, nice 19 (cost ledger isolated on re-runs — the λ172 rule) → byte-compare (timing-class diffs ONLY on the cost ledger — the results record is timing-free, expected 0 diverging keys outright) → the registered record re-hashed BYTE-UNCHANGED → l221-wrapper.json, verdict DECLARED never silent; a first-invocation FAIL preserved as evidence (the λ194/λ211 precedents); wrapper-rerun outputs left untracked (the λ192/λ193/λ199/λ202/λ203/λ206/λ220 precedent).

## §9. Riders (carried on every restatement, VERBATIM from the governing text)

**AT THIS HOST + THIS PAIR-CLASS only** (λ187 — a three-parameter class a DIFFERENT surface, never implied); the site-class rider (combo-pair sites); identity≠cost (λ190/λ203); ARITHMETIC-vs-ACTIVITY (exact-arithmetic predicate, no activation claims); the K6-corrected gloss never promoted (its scope stays λ205's own). The two-parameter-empty reading is likewise AT THIS HOST, AT THIS PAIR-CLASS only.

## §10. Close chain (declared; this skeleton is the first link)

This skeleton (committed + pushed BEFORE any implementation) → the executor → the registered run + dated results layer (surprises recorded never silent) → machine wrapper verdict → STATE.md tail entry → ONE dated CRITIC-PROTOCOL.md amendment consuming **λ221/237** (unit arithmetic 221+16=237 ✓; first and only appearance; single consumption, the λ172 idiom) and ADVANCING the marker PAST the descoped-unconsumed λ222/238 (W17-D, never fired, skipped per the λ182/λ183 skip precedent, never re-pointed at) to **NEXT FREE: λ223/239** (W17-E's pre-assigned held label); the tail re-read immediately before every commit; concurrent-lane interleavings recorded as dated notes per the wave-15 race-guard idiom; a push race resolves as a clean fast-forward retry. → push → full report to the orchestrator. ALL PROVISIONAL §28.

## §11. Hygiene

exp-045 (H009, PID 55101) NEVER touched, never relaunched, never screened against as if free; concurrent lanes' files NEVER opened (status via the ledger tail + git log + git status only); the untracked verify-output.txt + prior lanes' wrapper-rerun artifacts NEVER staged; probe/scratch artifacts live in $TMPDIR, never staged; the λ215/λ205/λ176/λ218 substrates READ-ONLY (sha-asserted, never edited, never staged by this lane); targeted git adds only; push after every commit.

---

## §12. DATED RESULTS LAYER — THE REGISTERED RUN + THE MACHINE WRAPPER VERDICT (clock-read 2026-11-22, "Sun Nov 22 09:40:36 CET 2026" read verbatim from `date` at compose; the timestamp-erratum binding rule)

### §12.1 The registered run (l221_executor.py, ONE process, nice 19, registered stamps only)

**Every KILL pin passed at load and at the host re-derivation** (skeleton §6.1–§6.3): the four substrate shas asserted byte-clean at load (l215_executor.py ab694d07e53a14c6dbdb3b68665672b66acf5945a813a5b8ea382bcf3eb0e879 — the register's own pin, full hash re-computed by this lane; l205_executor.py 71c96072…; results-l205.json a389dcbd…; l176_trained_anatomy.py ab0673d6… — the L176MOD load re-asserted post-import); the host re-derived from the fresh seed 20261124 with every λ215 pin byte-asserted (host_id 3 re-derived from leg_a's 5-int membership; host_b2 ["−2","0"] the record's stringified convention; 8 walls; doors 4/1/0; member true; armed [[1,0]]; stratum [1]; baseline realizes flag False; the b2[1]±1 configuration-exit sensitivity datum both signs); net params byte-pinned (W1 [[0,2],[1,−1],[1,1]], b1 [2,2,−2], W2 [[−2,2,2],[1,−1,−1]], b2 [−2,0], w3 [[2,−1]], b3 [0], sizes [2,3,2,1]); post_rebuild census BYTE-EQUAL ({n_adj_pairs 38, n_equalterm_pairs 18, n_glued_cells 12}); **l194_obstruction FULL byte-equality** (all 3 per-unit blocks, all adjacency entries all fields; n_state_witness_failures 0; line_stored True ×3); **all 18 pairs byte-equal on the RECORD's own 7-key projection**; the 2 gap≡0 targets pinned ([1,3] segment [−7/2,−3], [2,4] segment [−29/2,−7/2]; both wall 2, l1-kind, combo, parents {all-off, {1}}, switchers exactly [["l1:1",0,1]], gap [0,0,0] identically-zero TRUE both). **λ215's frozen enumeration re-verified INSIDE the run** (the A6 re-check): 20 rows, 18 injectable (positions 6/7 = b2[1]±1 pinned computed-only), the frozen k-major/j-minor order byte-equal row-by-row, injectable positions exactly [0,1,2,3,4,5,8,9,10,11,12,13,14,15,16,17,18,19].

**THE PAIR CENSUS REGISTERED (the frozen §3 order, 153 = C(18,2) machine-checked, the count NEVER trimmed per S4): 0 of the 153 pairs produce an l2 switcher at EITHER gap≡0 adjacency pair.** All 306 per-pair target-reads return the host's own switcher exactly [["l1:1", 0, 1]] with class "combo" and the parent pair {all-off, {1}} stable under every one of the 153 doubly-perturbed nets (the distinct switcher-read set over all 306 reads is the single host entry; distinct classes {combo}; distinct parent pairs exactly one). **The 9 same-parameter {+1,−1} no-op pairs each MECHANICALLY VERIFIED host-exact**: the doubly-perturbed net's full parameter block asserted BYTE-EQUAL to the host's (the cancellation at the host, asserted never assumed) AND both target reads asserted byte-equal the unperturbed host baseline read (recorded at targets[].host_baseline_read); 0 witness-ambiguous reads (the §3 pre-declared convention never fired); the host's own baseline l2 read [] (λ215's empty-family datum re-confirmed inside this run).

**The registered verdict, per the frozen §4 bars (B) — VERBATIM: "the empty family extends to two parameters at the pinned host; the obstruction is not a single-parameter artifact."** NO OTHER VERDICT; bar (A) deterministically excluded by the census (realizers []); the scope-label rule never fired (the 150-CPU-s hard stop carried > 1600× headroom on the enumeration).

**Registered record:** results-l221.json (sha f3ff9a770c57b8865afea2d7cbe13c38d9f6c2f83e657020718b6acec3ea3321, 9154 leaves, timing-free by design); the isolated cost ledger l221-cost.json (sha b009062b07bc33b6f23ff2b011a327818768cc60e0c3cdc7a9e3f1e890abc1bb).

### §12.2 Cost honest

Registered **4.692 CPU-s process CPU = 1.96% of the ≤ 4 CPU-min all-in ceiling** (ONE process, nice 19 — os.nice(0) reads 19); the 153-pair enumeration itself 0.0913 CPU-s (~0.0006 CPU-s/pair, the λ215-measured base confirmed at the pair scale); the 150-CPU-s hard stop never approached (> 30× headroom on the whole process, > 1600× on the enumeration); NO sub-stop, NO scope label, NO descope, NO aborted registered attempt. Bring-up charged honestly, scratch-only, never registered, never deleted: the freeze probe (~5 CPU-s class, $TMPDIR, the λ215 idiom) + the executor's first-invocation l194_obstruction signature slip (crash BEFORE any record write, one dated in-source fix line). The wrapper re-run 4.694 CPU-s isolated in the sandbox's own ledger, removed after the comparison, never merged into the registered ledger (the standing protocol).

### §12.3 Surprises recorded, never silent

1. **The register's cost-pin gloss is the λ215 §12.3 arithmetic-slip class, carried forward (dated note, never a retro-edit of the register):** the frozen text's "153 × ~0.25 CPU-s ≈ 38 CPU-s (the λ215-measured base)" divides λ215's whole-process probe cost by its 20 candidates — the true λ215-measured enumeration base is ~0.00056 CPU-s/candidate (λ215's own §12.3 dated defect). This lane's skeleton §1.5 carried the correction at freeze; the registered measurement confirms it at the pair scale (0.0913 CPU-s for 153 pairs). NO guard conclusion changes — the 150-CPU-s stop and the ≤ 4 CPU-min ceiling are more unreachable than the register declared.
2. **The executor's pre-registration bring-up defect (no record written, charged honestly):** the first executor invocation crashed at `L.l194_obstruction(net)` — the 2-arg signature `(net, rr)`, λ215's own l.106 call, was transcribed 1-arg. Fixed by one dated in-source line BEFORE the registered run; the crash wrote nothing.
3. **The wrapper harness's two invocation defects (both the established precedent classes, both recorded in l221-wrapper.json's run_history):** run-1 CRASHED PRE-VERDICT (the child launched via the `nice -n 19` CLI from the already-nice-19 wrapper process hit EPERM at l173's own `os.nice(19)` — an macOS niceness-semantics composition defect; no wrapper record written, no verdict, the registered records re-hashed byte-unchanged at the fix; the fix = the child inherits nice 19 from the wrapper process instead); run-2 issued a **FAIL verdict — PRESERVED AS EVIDENCE, untracked, at $TMPDIR/l221-wrapper-FAIL-invocation2-preserved.json** — the λ211 invocation-1 class recurring: the timing-key classifier keyed on the LAST leaf-path element, but `per_pair_cpu_s` is a LIST whose 153 element leaves carry list indices as the last path element — 156 cost diffs of which 153 SPURIOUS non-timing, while the results record was BYTE-IDENTICAL (0/9154) throughout and the registered records re-hashed byte-unchanged; corrected by a wrapper-harness addition ONLY (timing-class by path containment), the registered record never touched; run-3 PASS.
4. **The concurrent W17-E interleave (recorded as a dated note, never a retro-edit):** the orchestrator fired W17-E (λ223/239) at 09:37:04; its write-first skeleton 2c3b946 (09:39:19) landed in the shared working tree between this lane's registered-run push (5fe59db) and its wrapper push (437b7e6) — the wrapper push fast-forwarded cleanly on top (NO push race, NO rebase); audits/lambda223-*/ was NEVER OPENED by this lane at any point (status via git log only); λ223/239 is the in-flight lane's own held label, which this lane's close amendment advances the marker TO per the amended walk (the standard pre-instruction: W17-E consumes λ223/239 at its own close per its own declared plan).
5. **The substantive outcome itself, stated as the headline never a surprise:** 0/153 — the λ215 empty family EXTENDS to two parameters at the pinned host (§12.1); the deeper-obstruction reading gains its second measured support, now at the two-parameter scale, AT THIS HOST + THIS PAIR-CLASS only.

### §12.4 Machine wrapper verdict: **PASS — WRAPPED-OK, run-3** (l221-wrapper.json, sha 55a94c8df1adc23220afa449b9ac0549b3affd04c886440b76b0184c8cbb1f0a)

Protocol discharged as declared (skeleton §8): sha256 snapshot (results f3ff9a77…, cost b009062b…) → the UNMODIFIED executor re-run under nice 19 in the ISOLATED $TMPDIR sandbox (its cost ledger isolated, removed after the comparison) → **results-l221.json BYTE-IDENTICAL both invocations (sha f3ff9a77… equal; 9154 leaves, 0 diverging keys — the timing-class normalization clause VACUOUS BY DESIGN, verified on the schema: 0 timing-class leaves)**; the cost ledger structurally identical (156 leaf diffs ALL under the four declared timing keys {process_cpu_s, enumeration_cpu_s, per_pair_cpu_s (the 153 list elements), ceiling_fraction}, 0 non-timing — after the run-2 classifier fix, the path-containment form); the registered record + cost ledger re-hashed BYTE-UNCHANGED; the first-invocation FAIL (run-2) PRESERVED untracked as evidence per the λ194/λ211 precedent; wrapper-rerun outputs left untracked, sandbox removed after the record.

### §12.5 Riders, restated verbatim (binding on every reading above)

**AT THIS HOST + THIS PAIR-CLASS only** (λ187 — a three-parameter class a DIFFERENT surface, never implied); the site-class rider (combo-pair sites); identity≠cost (λ190/λ203); ARITHMETIC-vs-ACTIVITY (exact-arithmetic predicate, no activation claims); the K6-corrected gloss never promoted (its scope stays λ205's own).

ALL PROVISIONAL §28 — the two-parameter-empty verdict, the 0/153 census, the 9 no-op verifications, the wrapper verdict, the cost figures and every number await the orchestrator's first-hand two-hands adjudication against results-l221.json (sha f3ff9a77…), l221-cost.json (b009062b…), l221-wrapper.json (55a94c8d…) and this §12.

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, "Sun Nov 22 09:42:23 CET 2026" read verbatim at compose; first-hand verification independent of the lane)

**ADJUDICATED ACCEPT — BAR (B) TWO-PARAMETER EMPTY REGISTERS: 0 of 153 pairs produce an l2 switcher at either gap≡0 adjacency of the pinned host — the empty family extends to two parameters; the obstruction is not a single-parameter artifact. NO OTHER VERDICT; bar (A) deterministically excluded by the census.**

### First-hand verification (the orchestrator's own pass at the machine record)

- **The census structure verified at results-l221.json**: 153 enumeration rows = 144 cross-parameter + 9 same-parameter net-zero pairs; the 9 no-op positions ([0,1],[2,3],[4,5],[8,9],[10,11],[12,13],[14,15],[16,17],[18,19]) are ARITHMETICALLY FORCED — the ± pairs of the 9 injectable params, with the (6,7) gap exactly the b2[1] pinned zero-unit's excluded pair; the S4 census-honesty clause discharged (the full space read, never trimmed to 144).
- **The verdict verified row by row**: `realizers` []; every row's per-target `l2_switchers` []; all 306 target-reads return the host's own `["l1:1", 0, 1]` combo switcher — the baseline STABLE under every double perturbation; `n_switching` 0; `n_witness_ambiguous_reads` 0.
- **The 9 no-ops mechanically verified**: each net-zero row carries `host_params_byte_equal: true` (the doubly-perturbed net byte-equal the host) with target reads byte-equal the unperturbed baseline — exactly the S4-declared expectation; the 144 genuine perturbations correctly show `host_params_byte_equal: false`.
- **The host re-derivation byte-equal ×3**: `rederivation_census_byte_equal` (38/18/12), `rederivation_obstruction_byte_equal` (the full obstruction block), `rederivation_pairs_projection_byte_equal` (the 18-pair 7-key projection) — all TRUE.
- **The wrapper**: PASS run-3, results byte-identical (0/9154 leaves), cost diffs all-timing-class; **run-2's FAIL preserved** (the per_pair_cpu_s list-elements misclassification — a harness classifier defect, the λ194/λ211 first-invocation-class episode handled per precedent, zero content impact); run-1's pre-verdict crash recorded in run_history. The kill-machinery worked as designed.
- **The cost honest**: 4.692 CPU-s = 1.96% of ceiling; the enumeration itself 0.0913 CPU-s; the 150-CPU-s hard stop >1600× headroom; no scope label needed.
- **The ledger walk verified**: λ221/237 consumed singly; the marker advanced past the descoped-unconsumed λ222/238 (the λ182/λ183 skip precedent executed) to NEXT FREE λ223/239 — the in-flight W17-E's held label. The W17-E skeleton interleave (2c3b946) recorded as a dated note; the wrapper push fast-forwarded cleanly. Close chain verified in git: 992e105 → 5fe59db → 437b7e6 → 9ca7fd2 → 3993994.

### The lane's self-caught defects, adjudicated

1. **The register's cost-pin gloss ACCEPTED as a register defect** (the orchestrator's own composition, recorded for the wave-17 close's discipline record): "153 × ~0.25 CPU-s ≈ 38 CPU-s (the λ215-measured base)" carried λ215's PROCESS-ATTRIBUTED figure as the base — the true λ215-measured MARGINAL base is ~0.00056 CPU-s/candidate. The lane corrected at its skeleton §1.5 at freeze and the registered run confirmed at pair scale. The direction was conservative (over- not under-estimate; the ceiling and hard stop never in danger). The λ215 §12.3 arithmetic-slip class, caught by the lane at freeze — the same catch-class as the λ209 register counts.
2. The lane's STATE-tail stamp anticipation corrected pre-commit per the timestamp-erratum binding rule (the λ211 idiom) — declared in the entry ✓.
3. The executor's pre-registration crash (the l194_obstruction 2-arg signature) — before any record write, one dated in-source fix ✓.

### The registered reading (scoped per λ187, binding on every future quotation)

**AT THIS HOST + THIS PAIR-CLASS only**: the l2-switcher family at the pinned host is measured EMPTY at one parameter (λ215: 0/20) AND at two parameters (0/153) of the frozen ±1 candidate class — the obstruction is not a single-parameter scope artifact. **NOT a claim about three-parameter space** (a different surface, never implied). The λ194 term-precondition obstruction and the λ215 switcher-absence mechanism remain distinct standing obstructions; the deeper-obstruction reading (at least two-parameter or non-boundary) gains its SECOND measured support — and the two-parameter leg is now CLOSED NEGATIVE, sharpening the reading toward non-boundary or ≥3-parameter classes, each a different surface never implied by this registration. ARITHMETIC-vs-ACTIVITY held (exact-arithmetic predicate, no activation claims); identity≠cost; the K6-corrected gloss never promoted.

*Appends only. This layer adjudicates the lane's registered output; the lane's committed layers stand unedited. ALL PROVISIONAL §28 discharged for this lane by this first-hand verification.*
