# D21 — prose-vs-rows audit for exp-021 (analysis.md + STATE.md finding 25)

Auditor: chunk D21 (prose-vs-rows). READ-ONLY audit; this report is the only
file written. Every number below was re-derived from the committed machine
artifacts:

- `experiments/exp-021-region-at-d3/results/results.json` (952 rows + canonical objects)
- `experiments/exp-021-region-at-d3/run-output.txt`
- `audits/scratch-critic/e21_b21_output.txt`
- cross-references: `experiments/exp-021-region-at-d3/run_exp021.py`,
  `reps3.py`, `results/results-run1.json`,
  `experiments/exp-018-exact-rep-efficiency/README.md`

Recompute summary: 952 rows parsed (408 + 408 + 136); n_checks accounting
re-derived from the committed run script (18 base checks/net + per-wall
load-bearing checks + 1 canonicalization check/family) = 408·19 + 408·19 +
136·20 + 3 = **18,227** — matches the stored `n_checks` exactly.

---

## Claim 1 — run-2 headline (18,227 / 0 / 952 / 143.0 s; dim3d median 36 / max 115)

**VERIFIED.**
- results.json: `n_checks: 18227`, `n_fails: 0`, `n_nets: 952`,
  `wall_seconds: 143.0`, `verdict: ALL_PASS`; rows total 952 (408/408/136).
- run-output.txt: `checks: 18227 fails: 0`, `nets: 952 wall: 143.0s (0.15s/net
  incl. gates)`, `RUN: ALL_PASS`.
- dim3d recomputed over all 952 rows: sorted values give s[475]=36, s[476]=36,
  max=115 → true median 36.0, max 115. Stored `dim3d_median: 36`,
  `dim3d_max: 115` match (the script's `sorted(...)[n//2]` = s[476] = 36).
- 143.0 s / 952 nets = 0.1502 s/net, matching the "0.15 s/net" prose in both
  documents.
- Corroboration for STATE (e) / analysis §3 (not in the claim list but checked):
  results-run1.json has `n_checks: 18227, n_fails: 238, wall_seconds: 147.9,
  verdict: FAIL` — matching "Run-1 (147.9 s) returned 238 FAILs / 18,227
  checks"; ν=−1 row counts are 51 (A) + 51 (B) + 17 (C) = 119 nets, 119×2
  CELLS checks = 238.

## Claim 2 — ops (REGION 14<35, 14<35, 21<48; ratios 2.50/2.50/2.29)

**VERIFIED.**
- Distinct values over rows: partA opsR=14, opsN=35; partB opsR=14, opsN=35;
  partC opsR=21, opsN=48. All single-valued; 14<35, 14<35, 21<48 hold.
- Ratios: 35/14 = 2.50 exactly; 48/21 = 2.2857… → 2.29 as stated. The run
  script checks exact Fractions F(35,14), F(48,21) per net with 0 fails.

## Claim 3 — bytes (REGION 202<352, 202<352, 396<464; ratios 1.74/1.74/1.17)

**VERIFIED.**
- Distinct values over rows: bytesR = 202 (A), 202 (B), 396 (C);
  bytesN = 352 (A), 352 (B), 464 (C). 202<352, 202<352, 396<464 hold.
- Ratios: 352/202 = 1.7426… → 1.74; 464/396 = 1.1717… → 1.17. STATE.md's
  condensed "202<352, 396<464" with "1.74×/1.74×/1.17×" is consistent.

## Claim 4 — CELLS ops ordering flip; CELLS bytes ranges

**VERIFIED.**
- opsC distinct per rows: A = 36, B = 36, C = 43. So prism families
  CELLS(36) ≥ NET(35) — the claimed d=3 ordering flip — and non-prism
  CELLS(43) < NET(48). REGION remains strictly below both everywhere
  (14/14/21).
- bytesC distinct: A/B ∈ {661, 727, 791}; C ∈ {1381, 1579, 1771}. Range
  661–1771 vs REGION 202–396 — matches "CELLS worst on bytes everywhere
  (661–1771 vs 202–396)". Also bytes order REGION < NET < CELLS holds on
  every row (202<352<661/727/791; 396<464<1381/1579/1771).

## Claim 5 — canonicalization (408→1, 408→1, 136→1, byte-identical; objects match analysis.md)

**VERIFIED.**
- Each family's `distinct_region_objects` list has exactly 1 entry
  (408→1, 408→1, 136→1). The run script collects the byte serialization of
  every net's REGION object into a set and gates `len(objs) == 1` per family
  (n_fails = 0), so all 952 per-net serializations are byte-identical within
  family.
- Stored object A: bytes 202, ops 14, pieces 2,
  terms [[0,0,0,0],[0,1,0,0]] → pieces {0, x₂}; wall [[0,1,0,0]] → {x₂ = 0};
  table {0→0, 1→1}. Matches analysis.md A exactly.
- Stored object B: terms [[0,0,0,0],[0,1,1,0]] → {0, x₂+x₃}; wall [[0,1,1,0]]
  → {x₂+x₃ = 0}; table {0→0, 1→1}. Matches B exactly.
- Stored object C: pieces 4; terms [[0,0,0,0],[0,0,1,0],[0,1,0,0],[0,1,1,0]]
  → {0, x₃, x₂, x₂+x₃} (in exactly the order analysis.md lists); walls
  [[0,0,1,0],[0,1,0,0]] → {x₃ = 0, x₂ = 0}. Matches C.
- C table: stored keys {"0":0, "1":2, "2":1, "3":3}. Serialization
  convention verified against reps3.py (walls sorted, key bits MSB-first over
  the sorted wall list, bit 1 iff a·x+c ≥ 0): walls sort as [x₃-wall,
  x₂-wall], so stored key = 2·b₃ + b₂. Decoding gives the piece map
  (b₂,b₃): 00→0, 10→x₂, 01→x₃, 11→x₂+x₃ — i.e. exactly analysis.md's
  "00→0, 01→x₃, 10→x₂, 11→x₂+x₃" (analysis presents the map keyed by
  (b₂,b₃); the stored integer key orders the same bits with b₃ in the high
  position — the underlying function mapping is identical). No discrepancy.

## Claim 6 — ν-class byte distributions

**VERIFIED.** Recomputed from the 952 committed rows:
- A: {791: 204, 727: 102, 661: 102}; B: {727: 102, 661: 102, 791: 204}
  (same distribution); C: {1771: 68, 1579: 34, 1381: 34}.
- ν-class attribution confirmed: 661/1381 ↔ ν ∈ {0, −1}; 727/1579 ↔
  ν ∈ {−2, −1/2}; 791/1771 ↔ ν ∈ {1/2, 1, 3/2, 2}.
- The independent B21 recompute output (e21_b21_output.txt) prints the
  identical three distributions and `B21 checks: 462882 fails: 0 /
  INDEPENDENT_RECOMPUTE_PASS`.

## Claim 7 — "1,088 wall checks"; "1,366 grid routings per net, 1.3M total"

**VERIFIED.**
- Wall checks: rows show W=1 for all A and B nets, W=2 for all C nets
  (the load-bearing check runs once per wall, per net):
  408·1 + 408·1 + 136·2 = 1,088.
- Grid routings: grid_vals(−2, 2, 4) → 5 values → 5³ = 125 points
  (tie-inclusive: contains 0); GRID_B = 8 odd-quarter values → 8³ = 512
  (strict-side, never zero); grid_vals(−M, M, 8) → 9 values → 9³ = 729
  (big-box). 125+512+729 = 1,366 per net; × 952 = 1,300,432 ≈ 1.3M.
  All rows have grid_fails = 0 (total 0), matching "zero failures".

## Claim 8 — d=2 reference values (ops 10/31 = 3.10×; bytes 154/320 = 2.08×)

**VERIFIED.**
- exp-018 README §4.4 table: family rows have ops NET 31, ops REGION 10,
  bytes NET 320, bytes REGION 154 (all three ν-class family rows).
- exp-018 README §5 P-A: "family 10 < 31 (3.1×)"; P-B: "all 408 family
  (154 < 320, 2.08×)". 31/10 = 3.10 exactly — analysis.md's "3.10×" and the
  README's "3.1×" are the same value (presentation difference only).
  154/320 = 2.0779… → 2.08× as stated.

---

## Verdict

**8/8 claims VERIFIED, 0 FLAW.** Every number in analysis.md §1/§2/§6 and the
STATE.md finding-25 bullet that falls in this chunk's envelope matches the
committed machine artifacts exactly. The only nuances found (none rising to
FLAW):
1. Claim 5: analysis.md renders the C routing table keyed by (b₂,b₃) while
   the stored integer key is 2·b₃+b₂ (wall sort order); the decoded function
   mapping is identical to the prose.
2. Claim 8: exp-018 README writes "3.1×" where analysis.md writes "3.10×" —
   the same number 31/10.
3. The stored `dim3d_median` is computed as sorted[n//2] (upper middle of
   952 values); both middle elements are 36, so the true median is also 36.

Cross-checks beyond the claim list (run-1: 238/18,227 fails, 147.9 s; 119
ν=−1 nets = 51+51+17) also match the artifacts.
