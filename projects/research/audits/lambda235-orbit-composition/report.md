# λ235 (unit 251) — W19-C PER-NET NULL ORBIT-COMPOSITION — LANE REPORT

**[Dated results layer — clock-read 2026-11-22, "Sun Nov 22 10:34:16 CET 2026" read verbatim at compose (`date` output copied verbatim; the timestamp-erratum binding rule). The machine record is results-l235.json (sha256 `296fcea9c43e726de7a5886612ca20fc3e35ed12515e8e74541e447afa87ad1c`), cost l235-cost.json (sha256 `3d83bfeaed25c4f41e95977ca1f8018d28cec2447fb9d604e63309757a015047`), wrapper l235-wrapper.json (sha256 `b64de828f16122689683830a224f24b2f51dac12c661d997ce2375b13ee960ee`), executor l235_orbit_composition.py (sha256 `a87b1c1776f138ea475a3fe538e098622ff5cc43514e8240895fca498bf1a4cf`, committed fd9f8b1 BEFORE the registered run). The skeleton (sha256 `91ed9a5d8e8797900e7a42c1c5f3380976bba8d36fd862f858e097a6d728be59`, commit 54ad6d0) is the frozen pre-registration — write-first satisfied. ALL PROVISIONAL §28 — the orchestrator adjudicates at this lane's machine records.]**

## §1. THE VERDICT (the frozen bars, both-way; the decided outcome re-derived fresh)

**VERDICT (B) HOMOGENEOUS, registered VERBATIM per the frozen bar: "ALL 24 nets have CONSTRUCTIVE valid odd-T3 draws → the lemma stays global-only; the observed support differences are rate effects, not structure."**

- **24/24 nets constructive-yes** — every net has an exhibited, fully draw-validity-pinned draw with T3 ≡ 3 (mod 6). Every exhibit was computed BOTH by the pinned dictionary route AND the exact-Fraction brute-force route (routes_agree ×24) and its weighted orbit decomposition byte-matched Σ contributions == T3 on the pinned machinery counts (asserted per draw; any mismatch would have been KILL — none fired; `kill: []`).
- **(A) STRUCTURED never fired and never could**: the (A) predicate is "some net PROVEN 6ℤ-latticed" = "no valid odd-T3 draw exists for that net" — FALSE constructively on every net; no proof route was declared in hand (the skeleton's own declaration). The predicate was never conflated with size-3-orbit infeasibility: the separate size-6 datum ALSO landed constructive-yes on 24/24 (§5), so neither reading of the (A) bar has a live instance.
- **(M) EXPLICIT-OPEN MIDDLE never fired**: `unresolved_nets: []`.
- The parity pin (stated at the skeleton BEFORE the run): T3 = 3·W + 6·D with W = Σ_a mult(a)²·mult(−2a); **T3 ≡ 3 (mod 6) ⟺ W odd** — realized on every exhibit (W odd ×24) and cross-checked against the pinned machinery over 300 synthetic draws in the battery (green).

## §2. THE λ223 REPRODUCTION CHAIN — byte-equal, no KILL

The FULL 24-net canonical protocol ONLY: ONE shared LCG (seed 20261122), the λ204 record's own canonical order, 10,000 draws/net — never a sub-run. All **14 fields × 24 nets** (`n_draws, obs_t3, median, p95, p99, max, p_ge_obs, p_ge_1, n_pos, cond_p95, cond_max, cond_p99, p_ge_obs_given_pos, positive_support` — the full field list is in results-l235.json `reproduction_chain.fields_compared`) byte-match results-l223.json `part2.per_net_conditional` (sha256 `77fd9249964f7df71e309dfb24a4fbed126948da1762bab44183f162e9f9fe77`, sha-asserted at load, read-only), including the string-formatted fractions. **`divergences: []`, byte_match_all_nets: True.** No KILL fired. The reproduction gate ran as LEG-A FIRST; the constructive searches and censuses were computed only after the gate passed. The positive draws (Σ n_pos = 15,884, range 30–1,695 per net) were retained from LEG-A's own stream for LEG-C and the size-6 census-first search — never re-drawn.

## §3. THE PER-NET CONSTRUCTIVE TABLE (results-l235.json `per_net_constructive`)

Every row: an exhibited λ216-valid draw (per-class multiplicity match, per-class distinctness, reduced form gcd(k,d)=1, |value| ≤ the grid's own M — all four leaves green on BOTH W2 and w3), routes agree, Σ weighted contributions = T3.

| net | T3 | W | D | phases | phase tallies | orbit-size multiset |
|---|---|---|---|---|---|---|
| bump-a0-s0 | 9 | 3 | 0 | 1 | p1 374 | [3,3,3] |
| bump-a0-s1 | 9 | 3 | 0 | 1 | p1 13 | [3,3,3] |
| bump-a0-s2 | 9 | 3 | 0 | 1 | p1 53 | [3,3,3] |
| bump-a1-s0 | 21 | 7 | 0 | 1 | p1 1474 | [3,3,3,3,3,3,3] |
| bump-a1-s1 | 3 | 1 | 0 | 1 | p1 1585 | [3] |
| bump-a1-s2 | 9 | 3 | 0 | **2** | p1 40000, p2 1797 | [3,3] (weighted — §4) |
| fold-a0-s0 | 9 | 3 | 0 | 1 | p1 19 | [3,3,3] |
| fold-a0-s1 | 3 | 1 | 0 | 1 | p1 22 | [3] |
| fold-a0-s2 | 9 | 3 | 0 | 1 | p1 141 | [3,3,3] |
| fold-a1-s0 | 3 | 1 | 0 | 1 | p1 27534 | [3] |
| fold-a1-s1 | 3 | 1 | 0 | 1 | p1 77 | [3] |
| fold-a1-s2 | 3 | 1 | 0 | 1 | p1 818 | [3] |
| pwl3-a0-s0 | 9 | 3 | 0 | 1 | p1 37 | [3,3,3] |
| pwl3-a0-s1 | 9 | 3 | 0 | 1 | p1 26 | [3,3,3] |
| pwl3-a0-s2 | 9 | 3 | 0 | 1 | p1 12 | [3,3,3] |
| pwl3-a1-s0 | 15 | 1 | 2 | 1 | p1 1163 | [3,6,6] (mixed — §4) |
| pwl3-a1-s1 | 3 | 1 | 0 | 1 | p1 25427 | [3] |
| pwl3-a1-s2 | 3 | 1 | 0 | 1 | p1 6 | [3] |
| xor4-a0-s0 | 15 | 3 | 1 | 1 | p1 22 | [3,3,3,6] (mixed — §4) |
| xor4-a0-s1 | 9 | 3 | 0 | 1 | p1 80 | [3,3,3] |
| xor4-a0-s2 | 3 | 1 | 0 | 1 | p1 1 | [3] |
| xor4-a1-s0 | 3 | 1 | 0 | 1 | p1 2516 | [3] |
| xor4-a1-s1 | 3 | 1 | 0 | 1 | p1 1012 | [3] |
| xor4-a1-s2 | 3 | 1 | 0 | 1 | p1 348 | [3] |

Phase budgets: uniform N1 = 40,000; structured pair-class N2 = 150,000; two-pair N3 = 50,000 (never needed — p3 0 ×24); separate size-6 search N4 = 50,000. Deterministic seeds seed_for(kind, idx) = 235235000 + kind·7919 + idx. **bump-a1-s2 is the only phase-2 net** — 40,000 uniform draws tested no odd-T3, and the structured pair-class search (the class derived from the parity pin: force a value a with both mult(a) and mult(−2a) odd) found one after 1,797 candidates.

## §4. THE WEIGHTED-COMPOSITION REALIZATIONS (the SHARPEN-3(b) weights extension, byte-matched)

The weights are not decoration — all three composition classes landed constructively, and every decomposition Σ'd byte-exactly to the pinned machinery count:

- **Weight > 1 realized (bump-a1-s2)**: T3 = 9 from just TWO size-3 two-equal orbits with cells-weights {2, 1} → contributions 6 + 3; `products_all_distinct: false` with the collision value `339963/32768` realized by 2 w-cells — the product-collision weighting is exactly what makes this draw's odd-T3 possible at [3,3].
- **Maximal two-equal fan (bump-a1-s0)**: W = 7 from seven weight-1 two-equal orbits, T3 = 21, orbit multiset [3,3,3,3,3,3,3].
- **Mixed compositions**: pwl3-a1-s0 (W=1, D=2 → [3,6,6], T3=15) and xor4-a0-s0 (W=3, D=1 → [3,3,3,6], T3=15) — both the two-equal and the all-distinct orbit classes in ONE draw.
- D = 0 on 22/24 exhibits — odd-T3 is carried by the two-equal (weighted) term everywhere it was exhibited; the mixed nets prove the D-term composes too.

## §5. THE SEPARATE SIZE-6 ORBIT DATUM — 24/24 (the (A)-conflation guard)

The separate census-first search (N4 = 50,000, own seed class) landed a CONSTRUCTIVE valid draw containing at least one all-distinct (size-6) orbit on every net: multisets from [6] (e.g. bump-a0-s1, T3=6) through [6,6,6] (bump-a0-s0, T3=18) to [3,3,3,3,3,3,6] (bump-a1-s0, T3=36) and [3,3,6,6] (pwl3-a1-s2, T3=18). Full per-net blocks with exhibited draws, validity leaves, and decompositions in results-l235.json `separate_orbit_size_datum`. The (A) bar's predicate (no valid odd-T3 draw) is FALSE on every net under BOTH readings — odd-T3 achievability AND size-6-orbit presence are constructive-yes 24/24.

## §6. THE CORROBORATIVE CENSUS (LEG-C — CORROBORATION ONLY; the sampled supports NEVER ground the law)

Over the SAME reproduced 10,000 draws per net (LEG-A's own stream), per net: the T3-mod-6 class counts, the odd-value support observed, and — on the positive draws only — the per-draw orbit-size multisets with the per-net tally (full tallies in results-l235.json `corroborative_census`; n_zero = 0 ×24, consistent with the frozen no-zeros null).

**THE HEADLINE (the rider's own proof of relevance): 4 nets — bump-a1-s1, bump-a1-s2, fold-a1-s0, pwl3-a1-s1 — have an EMPTY sampled odd support: 0 odd-T3 draws in their entire 10,000-draw census stream.** The sampled support ALONE would have read (falsely) as odd-T3 infeasibility on these nets; the constructive exhibits of §3 settle each one (found at p1 = 1,585 / phase 2 / p1 = 27,534 / p1 = 25,427 on the searches' own deterministic streams). This is the exact failure mode the register's rider names — a census is a rate statement, never a feasibility statement.

20/24 nets show a nonempty sampled odd support (the skeleton's rate hint said 19/24 — a hint only, never law-grounding; the realized census count is 20/24). Observed odd supports range from singletons ({9} on bump-a0-s0; {3} on four nets) to 8-value supports ({3,9,15,21,27,33,39,45} on bump-a0-s1; {3,9,15,21,27,33,45,57} on xor4-a0-s2). Orbit-multiset tallies over positive draws realize weighted and unweighted size-3 fans, size-6 blocks, and mixtures (e.g. bump-a0-s2: '3,3,3,3,3,3' ×797 — six weight-1 two-equal orbits in one sampled draw).

## §7. THE SMOKE BATTERY (pre-run; ALL GREEN 16/16) — and the pre-run control repair

All 16 battery checks green before the registered run: the machinery-sha RED control (perturbed pin trips), the reproduction-gate RED control (perturbed leaf `fold-a0-s0/cond_p95` trips at exactly that leaf), four draw-validity RED controls (distinctness / size / magnitude / class-count), the hand-derived known-answer decomposition (the lane's OWN example w3={1,2,6}, W2={1,−2,5,7,9,11}: T3 = 39 = dictionary = decomposition = brute-force; W = 3 odd; D = 5; orbit multiset [3,3,3,6,6,6,6,6]), the 300-draw parity-pin cross-check (W odd ⟺ T3 ≡ 3 mod 6 vs the pinned machinery), the decomposition-sum RED control, production write END-TO-END, determinism, exhibit-block shape.

**The pre-run repair (honest record): the class-count negative control AS FIRST WRITTEN was vacuous for its target leaf** — the 7-element draw `[256, 3, -1, 53, -6, 32, 64]` trips the SIZE gate (len 7 vs 6 observed), never reaching `per_class_multiplicity`. Repaired BEFORE the registered run to the size-correct `[-53, 3, -1, 53, -6, 32]` — the d=1 entry replaced by a fourth d=256 value (odd k, |k/256| ≤ M), tripping `per_class_multiplicity` at d=256 with draw_count 4 vs observed 3, and the check additionally asserts the leaf's `d` and `draw_count`. This touched the executor in calibration only — the frozen skeleton surface was never edited, and write-first was already satisfied by the skeleton commit 54ad6d0 (the executor landed fd9f8b1, before the registered run).

## §8. THE WRAPPER (both invocations dated; verdicts declared never silent)

- **Invocation 1 — PASS with an operator-side invocation defect (record preserved here; its JSON was replaced by invocation 2's artifact):** registered records re-hashed byte-unchanged; results byte-identical (0 diverging keys); cost structural compare clean on the declared timing-class keys. **DEFECT:** the wrapper parent was invoked under `nice -n 19`, contrary to the pinned protocol's "the wrapper parent NOT niced" — the rerun subprocess (whose own call carries exactly one nice prefix) inherited 19 and landed at the macOS unprivileged cap: getpriority read **20**, not 19. No double-nice/EPERM class occurred (the wrapper's internal subprocess call is single-niced); the byte-compare gate is timing-free by design and unaffected; the PASS was genuine. The honest repair: one clean re-invocation.
- **Invocation 2 (protocol-exact, parent NOT niced) — PASS: the committed l235-wrapper.json.** Snapshot shas (executor + results + cost) → isolated system-temp sandbox → the UNMODIFIED executor re-run, rerun subprocess SINGLE-niced, **rerun niceness (getpriority route): 19** ✓ → byte-compare results-l235.json: byte-identical, sha `296fcea9c43e726de7a5886612ca20fc3e35ed12515e8e74541e447afa87ad1c` both sides → structural compare l235-cost.json: diffs [] (only the 9 declared timing-class keys excluded) → registered records re-hashed byte-unchanged → verdict declared. Rerun cost 6.769 CPU-s (isolated sandbox ledger; the sandbox removed — nothing untracked added to the repo).

## §9. COST (the ceiling honored)

Registered stage: **7.322011 CPU-s of the 300.0 CPU-s ceiling (2.44%)** at nice 19 — LEG-A 5.597, LEG-B 0.736, LEG-C 0.987; wall 7.70 s; maxrss 24,854,528 KB (the retained positive-draw pool, Σ n_pos = 15,884 draws); 10,000 draws/net; budgets N1/N2/N3/N4 = 40,000/150,000/50,000/50,000. Wrapper invocation 2: 6.769 CPU-s rerun + 0.003 CPU-s parent. No scope extension needed — the scope-label rule was never triggered by compute.

## §10. SCOPE LABEL + RIDERS (verbatim from the record)

**SCOPED READOUT (declared at the skeleton §2, the scope-label rule): the FULL per-net achievable-T3-set characterization is NOT computed at this ceiling (the valid-draw space is ~10^20 per net — exhaustive enumeration intractable, declared); the registered orbit-sum feasibility readout is scoped to the pinned constructive questions (odd-T3 achievability per net + the separate size-3/size-6 orbit datums + the achieved orbit-size multisets per exhibited draw — constructive lower bounds on the realizable sets, never claimed exhaustive).**

Riders (all carried in results-l235.json `riders`): λ187 (AT THIS SAMPLE — the frozen 24-net λ204 cohort, this null construction, this machinery); THE INSURANCE FRAMING (this surface SHARPENS λ223, never flips it); the null-side-arithmetic-only rider (the one-seed calibration agenda untouched — nothing here is a trained-cohort calibration); the POOLING BAN (per-net searches, per-net censuses, never a pooled statement); the sampled supports NEVER ground the law (every feasibility claim rests on the constructive exhibits only).

## §11. SHA PINS (all verified at load, read-only)

- l216_t3_significance.py (the machinery pin): `cf54003a84e36cb13c145b52b5e98f7454d4b8c53ba5c5295e7afb8a05bb46db`
- results-l204.json: `de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d`
- results-l216.json: `430238b7423d22aa8d72d04887269dbbc10a767eaeddfb18aa27691981efafe6`
- results-l223.json (the reproduction target): `77fd9249964f7df71e309dfb24a4fbed126948da1762bab44183f162e9f9fe77`

**KILL clauses: none fired. `kill: []`.**
