# λ169 (unit 185) — C-1 MEMO-BUILD lane (wave-11 register §C-1 l.118–125, adjudicated FIRE conservative #1 at 19dd319): λ163's named free-cut target made decisive — the memoized-build probe

## 0. The register + the adjudication layer read FIRST-HAND (done before this skeleton)

- The wave-11 register §C-1 (audits/lambda168-wave11-register/report.md l.118–125) read in full, first-hand, this session — the object (item 1), the mechanism grounding with the front-loaded prediction (item 2), the frozen seed probe spec (item 3), the novelty pre-scan (item 4), the dependency screen (item 5), the disposition (item 6).
- The orchestrator adjudication layer 19dd319 read in full, first-hand: **ADJUDICATED ACCEPT — C-1 FIRE (cons #1), λ169/unit 185, NOW**; "C-1's grounding verified … the front-loaded prediction asm′/asm = 1 − 2·(S1 share)/3 ∈ [0.4081, 0.4615] re-derived arithmetically EXACT from the S1 shares ✓ — correctly declared as prediction, never measurement"; the FIRING ORDER ruled (λ169 = C-1; λ170 = C-4 concurrent; λ171 = C-2 ON THIS LANE'S LANDING — C-2 consumes this lane's committed memo MACHINERY as a frozen substrate); "the lazy/caching classical credit on C-1" named BINDING as this lane's mandatory first-hand read.
- The λ163 substrate read FIRST-HAND IN FULL this session: report.md (all sections incl. §12 R-D′ correction + §13 results layer + the adjudication layer whose closing words are THE OBJECT's provenance), l163_assembly_anatomy.py (the byte-verified instrumented probe whose S1a/S1b/S1c/S2/S3 sub-stage windows are the FROZEN ATTRIBUTION this lane never re-draws), results-l163.json (the frozen sub-stage columns — this lane's prediction inputs).
- The frozen columns read FIRST-HAND this session: results-l157.json (the A-VERBATIM assembly column per class + the ride column + walk_meta/cell anchors), results-l135.json (the λ115 per-cell build columns: `lambda115_build_ops_total`, `lambda115_cells`, `derived_cells`, `derived_slabs`), results-pointloc.json (the λ115 build column), results-l112.json + the λ112 report §"THE SERIALIZATION CONVENTION" (the byte-price conventions this lane declares from — the FING UTF-8 serialization idiom + the A-UNI16 uniform 16-bytes-per-rational accounting).
- λ157's machinery source read FIRST-HAND (l.487 `cell_vertices` plain; l.596 `build_structure`; l.775 `CF`; l.1549 `derive_skip`; l.1688 `build_structure_ride`; l.1764 `uncf_struct`; l.1778 `struct_divergences`; the import side effects per λ163 §7.1).

## 1. THE OBJECT (register §C-1 item 1, VERBATIM from l.120; the register's own brackets and emphasis)

> λ163's adjudication closed with: "the FLOOR IS THE GEOMETRY, AND THE REDUNDANCY IS THE TARGET: memoizing one of the three identical passes is a free ~2/3 cut of S1 (≈ 54–59% of assembly) — registered here as the named follow-on axis (never a claim; a target)." MEMO-BUILD := the memoized variant of the λ157 A-VERBATIM assembly on the frozen 28 primaries: compute `cell_vertices(cell)` once per cell at the FIRST call site (S1a, the allverts pass), memoize the per-cell vertex list, and have the S1b (edge-pieces) and S1c (slab-bounds) call sites consume the memo hit. Deliverables: (i) the memoized build's exact per-class op count asm′ vs the verbatim asm (the cut measured under the frozen λ115 CF convention); (ii) product identity (the memoized structure byte-identical to λ157's A-VERBATIM structure); (iii) the honest new compile-cost map: the asm / A-MEMO / A-RIDE ladder (the three measured routes to the same product: verbatim, memoized, walk-polygon-ridden), the NEW dominant stage of asm′, the per-cell-after-memo census (does the complexity verdict survive?), and the byte price of the memo table under the λ112-style storage conventions (the compute-vs-storage trade made explicit); (iv) the convention-boundary declaration: the λ115 op convention counts 1 unit per exact rational mul/add-sub/cmp and does NOT count integer/index control flow — the memo hit itself is therefore ZERO counted ops BY THE FROZEN CONVENTION'S OWN DESIGN; this boundary is declared at L0, priced in bytes as the honest complement, and never hidden (a descriptive co-report of a lookup-charged variant under a declared 1-op-per-lookup charge is included, never bar-carrying).

## 2. THE FROZEN BARS (register §C-1 item 3, VERBATIM from l.122; both-way, no bar-shopping; frozen at THIS commit)

- **BAR-MEMO-FREE**: product identity 28/28 AND the exactness leg (asm′[k] == asm[k] − 2·S1a[k], all four classes) on 28/28 — the ~2/3 S1 cut lands free under the frozen op convention; the new compile-cost map + the byte price + the ladder delivered; the named target converts from axis to datum.
- **BAR-MEMO-BOUNDARY**: any net fails either leg — the failure class NAMED exactly (which class, which net, the delta decomposed by the λ163 sort-variance machinery); the memoization is NOT free under the frozen conventions; the boundary datum registered. Both registrable.
- **Graded middle**: cmp-only residues matching the shim-predicted sort variance on some nets (the R-D′ class) with mul/add/div exact — reported as measured, never elevated.
- **Falsifiers**: **F1** SITE==CF disagreement at any sub-stage (abort); **F2** the memo-hit accounting re-drawn after L1 (prohibited — frozen at L0, the λ138/λ139 lesson); **F3** floats in any count/decision (KILL).
- **Cost ceiling: ≤ 5 CPU-min, nice 19.**

### 2.1 Bar-reading operationalization (pre-committed, exact integers and exact Fractions only)

- **Product identity (net i)** := `struct_divergences(λ157_plain_struct_i, uncf(memo_struct_i)) == []` via the pinned λ157 module's own comparator — 0 divergences; additionally `uncf(memo_struct_i) == uncf(verbatim_instrumented_struct_i)` (the two in-lane routes agree byte-level; the λ163 R-B idiom extended). Count over 28.
- **The exactness leg (net i, class k ∈ {mul, add, cmp, div})**: `asm′_measured_i[k] == asm_measured_i[k] − 2·S1a_i[k]` — all FOUR classes (cmp included: the memo returns identical lists in identical order, so every downstream order-sensitive sort sees identical sequences); `asm_measured_i[k]` == the frozen λ157 assembly column per class (gate R-A §6); `S1a_i[k]` == the frozen λ163 S1a column per class (gate R-A2 §6); the predicted values are pinned at §5 (PRED_PIN, frozen at this commit, asserted at L1 BOTH WAYS). Count over 28 × 4 class-equalities.
- **VERDICT procedure (frozen)**: BAR-MEMO-FREE fires iff (product identity count == 28) AND (the exactness leg holds on 28/28 × all four classes) AND (the new compile-cost map + the byte price + the ladder are delivered in the results). BAR-MEMO-BOUNDARY fires iff any net fails either leg; the failure class NAMED exactly: which class (mul/add/cmp/div), which net, the delta decomposed by the λ163 sort-variance machinery (the SORTS per-site counters of both routes + the per-cell memo-list vs fresh-recompute order comparison M-ORD — the R-D′ §12 decomposition class). **Graded middle**: cmp-only residues with mul/add/div exact, each residue checked against the shim-predicted sort variance at the four C-level sort sites (the R-D′ class) — reported as measured, never elevated.
- **The ladder (deliverable iii)**: per net — asm (verbatim measured), asm′ (memoized measured), ride (λ157's frozen `assembly_ride_ops` column, reproduced first-hand per class via the pinned module — gate R-L §6); the shares (each route / asm); the NEW dominant stage of asm′ (the largest sub-stage share of asm′, per net + the cohort range); the per-cell-after-memo census (`pasm′_i = asm′_i / dcells_i` vs `p115_i = b115_i / c115_i`, exact Fractions; `ratio′_i = pasm′_i / p115_i`; the count #{ratio′ > 2}).
- **The byte price (deliverable iii, conventions declared at §3.3, frozen here)**: per net, MEMO-FING + MEMO-UNI16 (§3.3) + the compute-vs-storage trade `bytes / (2·S1a_ops)` (exact Fractions, both conventions).
- **The lookup-charged co-report (deliverable iv's honest complement, declared at §3.2, frozen here)**: per net, `asm′_LK = asm′ + 2·dcells` under the declared 1-op-per-lookup charge (descriptive ONLY — never bar-carrying, never compared to the frozen-convention columns as if commensurate).

## 3. THE MEMO DESIGN (FROZEN at THIS prereg, BEFORE any measurement)

### 3.1 The memo layer (the S1a-first memo; the S1b/S1c hit sites)

The assembly's three `cell_vertices` call sites (the λ163 §3 frozen attribution — S1a l.600–603 allverts pass; S1b at the top of `cell_edge_pieces` in the by_line pass; S1c l.626–629 slab-bounds pass) are treated as follows in the MEMOIZED instrumented copy:

- **S1a (computed + stored)**: `for i, cell in enumerate(cells): vs = cell_vertices_i(cell); MEMO[i] = vs; allverts.extend(vs)` — the ONE full counted recompute per cell, identical to the verbatim S1a pass in values, order, and counted cost.
- **S1b (hit site)**: `cell_edge_pieces_memo(cell, M, vs)` — the VERBATIM copy of `cell_edge_pieces_i` with its top `cell_vertices` call REPLACED by the memo-supplied `vs` (the stored list object itself); the S2 remainder (edge identification, upward orientation, key divisions, xlo/xhi) is byte-identical code on identical values.
- **S1c (hit site)**: `for i, cell in enumerate(cells): vs = MEMO[i]; for p in vs: xs.add(p[0])` — the vertex call replaced by the memo hit.
- The memo key is the cell's position index in `cells` (each of the three passes iterates `cells` in the same order); the memo stores the per-cell ordered vertex list (CF-wrapped exact rationals) as produced by the S1a pass — the stored order is INHERITED, never re-sorted (the λ112 serialization order-inheritance convention, applied to the table).
- THE ATTRIBUTION IS NEVER RE-DRAWN (F2): the S1a/S1b/S1c/S2/S3 windows are λ163's frozen windows, byte-unchanged; the memoized run's sub-stage columns are s1a′ = s1a, s1b′ = 0, s1c′ = 0, s2′ = s2, s3′ = s3 (each per class).

### 3.2 THE CONVENTION-BOUNDARY DECLARATION (deliverable iv, frozen at L0 — F2 protects it)

The λ115 CF op convention (the frozen convention, VERBATIM, never re-drawn) counts **1 unit per exact rational mul / add-sub / cmp / div** — every counted op is an arithmetic/comparison operation on exact rationals routed through the CF counting class. Integer and index control flow (loop counters, dict/list indexing, `len()`, integer equality on indices) is NOT counted — by the convention's own design. **The memo hit — an integer-keyed list/dict lookup — is therefore ZERO counted ops under the frozen convention.** This boundary is DECLARED here at L0, never hidden: the cut's headline (asm′ = asm − 2·S1a) is exact UNDER THE FROZEN CONVENTION, and the honest complement is (a) the byte price of the stored table (§3.3) and (b) the descriptive lookup-charged co-report: under a DECLARED 1-op-per-lookup charge, `asm′_LK = asm′ + 2·dcells` per net (2 hits per cell: S1b + S1c). The co-report is declared, descriptive, and never bar-carrying; no bar reads it. The memo-hit accounting is FROZEN HERE — re-drawing it after L1 is F2 (prohibited).

### 3.3 THE BYTE-PRICE CONVENTIONS (declared from the λ112 lineage, frozen here)

Per net, the memo table's storage cost under TWO declared conventions (the λ112 report §"THE SERIALIZATION CONVENTION" idioms):

- **MEMO-UNI16** (the A-UNI16 uniform-16-bytes-per-rational accounting, the region-model class): `bytes = 16·R + I + 8` where **R** = Σ over cells of `2·len(verts_c)` (the stored vertex rationals: x,y per vertex, as exact Fractions), **I** = `dcells` (the per-cell integer key/separator integers at 1 byte each — mirroring λ112's 1-byte line-index integers), **+8** structural overhead (mirroring the exp-018 model's +8 carried by λ112).
- **MEMO-FING** (the FING serialization idiom): the UTF-8 byte length (`len(s.encode('utf-8'))`) of the canonical serialized table `MEMO:<netid>|<M>|<v_0>|<v_1>|…|<v_{dcells−1}>` where `<M>` = str(Fraction) of the box bound and each cell's field is its stored vertex list IN THE MEMO'S OWN INHERITED ORDER, each vertex `x,y` (str(Fraction) each, canonical lowest terms as Python renders), vertices joined by `;`, cells joined by `|` (ASCII-only in practice; the order inherited, never re-sorted — the λ112 convention).
- **The compute-vs-storage trade**: `bytes_per_saved_op = memo_bytes / (2·S1a_ops_i)` per net (exact Fractions), under both conventions — the storage price of the compute cut, made explicit (the programme's storage-priced frame).

## 4. THE INSTRUMENTED COPIES + DUAL COUNTERS (design frozen; the λ163 §4 idiom carried byte-verbatim)

- **The VERBATIM instrumented copy** (`build_structure_i` + `cell_vertices_i` + `cell_edge_pieces_i` + `merge_intervals_i` + `CF`/`cfify`/`uncf`/`cnt_reset`/`cnt_snap` + the SITE mirrors + the `_CmpF` sort shim) is copied VERBATIM from l163_assembly_anatomy.py (committed 2933ba4 — the byte-verified probe), provenance-dated in the probe header. The real sorts are NEVER replaced; the shim counts only.
- **The MEMOIZED instrumented copy** is the VERBATIM copy + the §3.1 memo layer — the ONLY deltas are: (a) `MEMO[i] = vs` at S1a; (b) `cell_edge_pieces_memo` (S1b's vertex call replaced by the memo-supplied list; the S2 remainder byte-identical); (c) the S1c hit. No other byte changes.
- **Dual counters, per sub-stage (F1)**: the CF cnt_snap deltas at the λ163 boundaries (the authoritative λ115-convention cost column) and the hand-incremented SITE mirrors at every Python-level arithmetic site, asserted equal per sub-stage per class in BOTH runs (the memoized run's s1b′/s1c′ rows are 0 == 0 — the hit sites carry zero SITE mirrors by design, exactly as the frozen convention counts zero CF ops there).
- **M-ORD (the order-purity kill-bar support, uncounted, outside every counted window)**: per cell, the memo's stored list (uncf'd to plain Fractions) is compared — as an ORDER-SENSITIVE list equality — against a fresh plain recompute `l157.cell_vertices(plain_cell)` (the pinned module's own l.487 function, plain values, no counting). 28/28 × per-cell equality expected; any mismatch is the impurity/order-leak class the product-identity gate would catch — recorded with the per-site SORTS decomposition (the λ163 §12 machinery class).
- **F3 (this lane's form)**: no floats in any op count, byte census, or bar decision — exact integers and exact Fractions everywhere; decimals in the report are display-only. NO enumeration anywhere (`cells_of` not copied; `ENUM_GUARD["cells_of_calls"]` snapshotted around every pinned-module use and asserted unchanged; `probe_pair87.py` NEVER imported; `l78-fg-p1-verify2.py` NEVER imported).

## 5. THE FRONT-LOADED PREDICTION (declared as PREDICTION at L0, never a measurement — the λ163 §3.2.3 discipline, VERBATIM from register item 2)

The exactness leg is arithmetically determined by the frozen columns under the declared premise (the memo returns identical lists in identical order — R-C's empirical basis: s1a == s1b == s1c per class on 28/28, the three call sites run identical full recomputes on identical inputs in identical insertion order). **The predicted asm′[k] == asm[k] − 2·S1a[k] per net per class, all four classes**, re-derived first-hand this session in exact integers from results-l157.json (the assembly column per class) − 2 × results-l163.json (the S1a column per class), and FROZEN HERE as the PRED_PIN table (asserted at L1 BOTH WAYS — measured == predicted, and measured == frozen-columns-derived):

| net | asm | S1a | asm′_pred | mul | add | cmp | div | asm′/asm | S1a%′ | S2%′ | S3%′ | ratio′_pred | >2× |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rand02 | 92313 | 24876 | 42561 | 20916 | 12018 | 7573 | 2054 | 4729/10257 | 58.45 | 9.49 | 32.06 | 23645/1848 | yes |
| rand03 | 29931 | 8605 | 12721 | 6179 | 3786 | 2042 | 714 | 12721/29931 | 67.64 | 12.83 | 19.53 | 12721/1188 | yes |
| rand05 | 17677 | 5108 | 7461 | 3548 | 2288 | 1183 | 442 | 7461/17677 | 68.46 | 14.06 | 17.48 | 4974/653 | yes |
| rand06 | 92122 | 24802 | 42518 | 20885 | 12012 | 7563 | 2058 | 21259/46061 | 58.33 | 9.49 | 32.18 | 212590/16643 | yes |
| rand15 | 18445 | 5101 | 8243 | 3903 | 2510 | 1364 | 466 | 8243/18445 | 61.88 | 14.82 | 23.29 | 8243/918 | yes |
| rand22 | 87988 | 24486 | 39016 | 19218 | 11031 | 6747 | 2020 | 9754/21997 | 62.76 | 9.32 | 27.92 | 195080/17523 | yes |
| rand23 | 62184 | 16822 | 28540 | 13826 | 8196 | 5046 | 1472 | 7135/15546 | 58.94 | 10.33 | 30.73 | 22832/1989 | yes |
| rand27 | 60653 | 16696 | 27261 | 13290 | 7817 | 4706 | 1448 | 27261/60653 | 61.25 | 10.76 | 28.00 | 6058/543 | yes |
| rand30 | 17802 | 5106 | 7590 | 3621 | 2334 | 1193 | 442 | 55/129 | 67.27 | 15.81 | 16.92 | 1012/123 | yes |
| rand07 | 86923 | 24556 | 37811 | 18682 | 10728 | 6405 | 1996 | 37811/86923 | 64.94 | 9.58 | 25.48 | 340299/26554 | yes |
| rand08 | 84825 | 24554 | 35717 | 17688 | 10213 | 5852 | 1964 | 35717/84825 | 68.75 | 10.05 | 21.20 | 16235/1571 | yes |
| rand09 | 85885 | 24558 | 36769 | 18205 | 10476 | 6108 | 1980 | 36769/85885 | 66.79 | 9.80 | 23.41 | 183845/17369 | yes |
| rand10 | 17683 | 5172 | 7339 | 3507 | 2249 | 1149 | 434 | 7339/17683 | 70.47 | 14.25 | 15.27 | 14678/1857 | yes |
| rand11 | 9657 | 2756 | 4145 | 1956 | 1281 | 656 | 252 | 4145/9657 | 66.49 | 16.16 | 17.35 | 4145/612 | yes |
| rand12 | 61840 | 16691 | 28458 | 13790 | 8154 | 5042 | 1472 | 14229/30920 | 58.65 | 10.45 | 30.90 | 6324/551 | yes |
| rand14 | 9457 | 2793 | 3871 | 1822 | 1222 | 591 | 236 | 79/193 | 72.15 | 16.58 | 11.26 | 3871/619 | yes |
| rand16 | 17682 | 5068 | 7546 | 3609 | 2312 | 1183 | 442 | 539/1263 | 67.16 | 15.82 | 17.02 | 15092/1845 | yes |
| rand17 | 87053 | 24696 | 37661 | 18599 | 10697 | 6373 | 1992 | 37661/87053 | 65.57 | 9.58 | 24.84 | 338949/26576 | yes |
| rand18 | 60680 | 16704 | 27272 | 13290 | 7821 | 4713 | 1448 | 3409/7585 | 61.25 | 10.77 | 27.98 | 3409/306 | yes |
| rand19 | 85441 | 24449 | 36543 | 18117 | 10380 | 6066 | 1980 | 36543/85441 | 66.90 | 9.87 | 23.22 | 60905/5764 | yes |
| rand20 | 88469 | 24586 | 39297 | 19366 | 11109 | 6802 | 2020 | 39297/88469 | 62.56 | 9.28 | 28.16 | 353673/27236 | yes |
| rand21 | 29106 | 8614 | 11878 | 5797 | 3568 | 1823 | 690 | 5939/14553 | 72.52 | 13.46 | 14.02 | 41573/4188 | yes |
| rand24 | 29020 | 8583 | 11854 | 5795 | 3547 | 1822 | 690 | 5927/14510 | 72.41 | 13.55 | 14.05 | 41489/4056 | yes |
| rand26 | 60273 | 16841 | 26591 | 12947 | 7688 | 4524 | 1432 | 26591/60273 | 63.33 | 10.93 | 25.73 | 26591/2864 | yes |
| rand29 | 59265 | 16760 | 25745 | 12592 | 7442 | 4295 | 1416 | 5149/11853 | 65.10 | 11.21 | 23.69 | 25745/2876 | yes |
| rand01 | 18552 | 5134 | 8284 | 3919 | 2526 | 1373 | 466 | 2071/4638 | 61.97 | 14.85 | 23.18 | 16568/1833 | yes |
| rand04 | 58986 | 16703 | 25580 | 12508 | 7416 | 4240 | 1416 | 12790/29493 | 65.30 | 11.24 | 23.47 | 5116/495 | yes |
| rand25 | 18379 | 5078 | 8223 | 3903 | 2494 | 1360 | 466 | 8223/18379 | 61.75 | 14.90 | 23.35 | 5482/597 | yes |

(asm′/asm, the shares and ratio′ are exact Fractions; the S1a%′/S2%′/S3%′ and ratio′ display columns are display-only decimals of the exact values.)

**The predicted ranges (exact, re-derived first-hand from the frozen columns this session):**
- **asm′/asm = 5939/14553 ≈ 0.40809 .. 21259/46061 ≈ 0.46154** — byte-equal the register's declared [0.4081, 0.4615] ✓ (the prediction is exact, never approximate).
- **The new-floor shares of asm′**: S1a 58.33–72.52% (register: 58.3–72.5 ✓); S2 9.28–16.58% (register: 9.3–16.6 ✓); S3 11.26–32.18% (register: 11.3–32.2 ✓). The single remaining pass S1a is the new dominant stage on every net; the rung below it is λ157's A-RIDE (zero passes).
- **The per-cell-after-memo census**: ratio′ = pasm′/p115 > 2 on **28/28** (the COMPLEXITY verdict survives the cut — predicted, gate-tested at L1); the exact predicted range **3871/619 ≈ 6.2536× (rand14) .. 353673/27236 ≈ 12.9855× (rand20)**.

**DATED L0 PREMISE CORRECTION (this lane's own §3.2.8 duty, executed pre-measurement — the register text stands unedited above):** the register's front-loaded prose range "6.3–13.6×" for the memoized per-cell ratio is LOOSE documentary arithmetic — its endpoints combine per-net ratio extremes with cohort-wide asm′/asm extremes across DIFFERENT nets (15.28 × 0.4081 ≈ 6.2; 29.49 × 0.4615 ≈ 13.6), not the per-net products. The exact per-net range re-derived from the frozen columns is **3871/619 ≈ 6.25× .. 353673/27236 ≈ 12.99×**. The SUBSTANCE of the register's claim ("> 2× λ115's per-cell on 28/28 — the complexity verdict survives the cut") is CONFIRMED exactly at L0: 28/28 predicted strictly > 2. §5's table is the corrected baseline of record; the bars (§2) never read the 6.3–13.6 prose.

**THE DECISIVE NEW CONTENT is NOT the cut's arithmetic (predetermined under the declared premise)** but: the product-identity + exactness GATES as kill-bars (if `cell_vertices` is not actually pure/deterministic per cell, or any order-sensitivity leaks between the S1a-produced list and the S1b/S1c-consumed sequences, the gates catch it — the λ163 R-D′ lesson's own class, armed here with M-ORD), the measured byte price, the new floor map, and the ladder join (asm / A-MEMO / A-RIDE — the three measured routes to the same product, joined per net for the first time).

## 6. THE SUBSTRATES (frozen, sha-pinned first-hand this session; asserted at probe load) + the verification battery

### 6.1 Substrate sha-pins (sha256, first 16 hex, verified this session)

- `audits/lambda157-derive-skip/l157_derive_skip.py` — 41ba22c0cb66cc00 (committed 864aa40; == λ158's == λ163's own pin)
- `audits/lambda157-derive-skip/results-l157.json` — da0f042cf2714abe
- `audits/lambda135-s-form/results-l135.json` — 24f6b6fbf1bc69e8
- `audits/lambda115-point-location/results-pointloc.json` — b5efb6878da324c2
- `audits/lambda112-bytes-sc1-census/results-l112.json` — c47864c778a97f17
- `experiments/exp-028-hinge-expansions/run_fc1.py` — a1e7fffbc4d15c63
- `audits/lambda163-assembly-anatomy/l163_assembly_anatomy.py` — the machinery source copied VERBATIM (sha recorded at probe load; the λ163 lane's committed probe)
- `audits/lambda163-assembly-anatomy/results-l163.json` — the frozen sub-stage columns (sha recorded at probe load)

### 6.2 The verification battery (pre-committed; per net, all 28)

- **R-A (substrate, KILL-grade)**: the VERBATIM instrumented run's assembly total per class == the frozen λ157 `derive_skip_phases.assembly` columns, per net.
- **R-A2 (λ163 cross-instrument)**: the verbatim run's sub-stage columns (s1a/s1b/s1c/s2/s3, per class) == results-l163.json's `substages_cf` on every net — my copied machinery byte-equal λ163's committed machinery's output.
- **R-C-class (three-pass identity, verbatim side)**: s1a == s1b == s1c per net per class (re-asserted; the memo premise's empirical basis).
- **R-B-class (product, verbatim side)**: the verbatim instrumented struct, uncf'd, == λ157's own plain A-VERBATIM struct (`derive_skip(st, wrap=False)["struct"]`) via `struct_divergences` == [].
- **M-GATES (the memo gates, this lane's object)**: (i) **product identity**: `struct_divergences(λ157_plain_struct, uncf(memo_struct)) == []` AND `uncf(memo_struct) == uncf(verbatim_struct)`; (ii) **the exactness leg**: asm′[k] == asm[k] − 2·S1a[k] == PRED_PIN[k] per class (all four); (iii) **F1** SITE == CF per sub-stage per class in BOTH runs; (iv) **the partition identity** (every counted op attributed exactly once) in BOTH runs; (v) **M-ORD** per cell: uncf(memo[i]) == `l157.cell_vertices(plain_cell_i)` as ORDER-SENSITIVE list equality (uncounted; the purity/determinism kill-bar support); (vi) **the hit census**: s1b′ == s1c′ == 0 per class (the hit sites carry ZERO counted ops by the frozen convention — §3.2's declaration, now measured).
- **R-L (ladder substrate)**: the ride replica on the PINNED module (`build_structure_ride`) reproduces the frozen λ157 `assembly_ride_ops` column per class, per net (the R-D′(a) idiom; the ladder's third route measured first-hand; A-RIDE output == A-VERBATIM output re-asserted via `struct_divergences` == []).
- **R-E/R-F/R-G/R-H**: the λ163 substrate anchors, verbatim — cell/walk anchors (derived cells == λ135 == λ157; walk_meta; verify points), the λ115 comparator pins (b115/c115/slabs), the st anchors inside the pinned module, the G0 9×9 sweep.
- **L0 pins**: all sha-pins; the §5 PRED_PIN table re-derived from the frozen JSONs at load (exact-integer equality — the §3.2.8 standing rule executed); the smoke gate (rand02 + rand14, the λ163 anchors) ALL-GATES-GREEN BEFORE the registered run.

## 7. THE MEASUREMENTS (frozen plan; ≤ 5 CPU-min, nice 19, single process)

- **L0 (seconds)**: sha-pins; the PRED_PIN re-derivation from the frozen columns; smoke (rand02 + rand14) with ALL gates.
- **L1 (seconds–minutes)**: the 28 primaries in λ157's frozen PRIMARY order; per net — the pinned-module cell production (λ157's own walk + pieces + verify + plain assembly, `derive_skip(st, wrap=False)`, ENUM_GUARD-asserted); the VERBATIM instrumented assembly (R-A/R-A2/R-C/R-B-class + F1 + partition); the RIDE replica on the pinned module (R-L); THE MEMOIZED instrumented assembly (the §3.1 design; dual counters; the M-GATES battery; the byte census of the memo table under both §3.3 conventions). Expected cost: λ163's full-battery run was 19.4 s over 28 nets; this lane adds the memoized assembly (~1/3 the verbatim S1 work) + the plain M-ORD recomputes — far under the ceiling.
- **L2 (seconds)**: the ladder table (asm / asm′ / ride per net + shares); the new-floor naming (the largest sub-stage of asm′, per net + cohort range); the per-cell-after-memo census (ratio′ exact Fractions; the > 2× count); the byte-price table (both conventions + bytes-per-saved-op); the lookup-charged co-report (descriptive); the verdict — bars read VERBATIM both ways; graded middles never elevated.
- **Output**: `results-l169-smoke.json` / `results-l169.json` (atomic write; per-net records with both runs' sub-stage columns, the gates, the byte census, and the L2 sections) + the dated results layer in this report.
- **Determinism (the wrapper re-run protocol)**: after the registered run — snapshot → re-run → byte-compare (timing-class diffs only) → restore; recorded in the dated log.

## 8. NOVELTY / CREDITS (this lane's OWN targeted scan, run this session; scan-grade, never exhaustive)

- **Provenance**: the websearch integration was LIVE this session — the CONTROL PROBE ran first (Sarnak–Tarjan 1986 "Planar point location using persistent search trees", CACM 29(7) — confirmed at 3+ independent sources, the standing flakiness discipline honored), then THREE targeted queries: (1) "arxiv 2026 exact geometric computation memoization recomputation elimination op census caching redundant vertex computation"; (2) "lazy evaluation exact geometric computation Yap caching paradigm arXiv 2026 piecewise linear build cost redundancy"; (3) "arxiv November 2026 exact op count census redundant computation elimination piecewise affine structure build memoized assembly cost". Query strings recorded here. NO scan treated as exhaustive.
- **(i) The lazy-evaluation/caching line in exact geometric computation — MANDATORY CLASSICAL CREDIT (the register's own, re-confirmed live this session)**: Pion–Fabri, "A generic lazy evaluation scheme for exact geometric computations", Science of Computer Programming 76(4) 2011 (surfaced directly by query 2; the Yap exactness-paradigm school); the caching note in arXiv:2105.09772 (indirect predicates; its λ/d caching). Deferring/avoiding redundant exact computation is ESTABLISHED technique. **The declared delta**: an exact op-census quantification of a NAMED three-fold redundancy under a FROZEN op convention, with product-identity kill-bars and a byte-priced storage trade, on a frozen cohort — a measurement, never a technique claim.
- **(ii) The classical point-location preprocessing trade-off line** (Bayat–Johansen–Jalali 2011, Sarnak–Tarjan 1986 — confirmed live at the control probe — the TBST/k-d-tree families): asymptotic structure-design trade-offs, never an exact per-sub-stage redundancy census.
- **(iii) The incremental-arrangement line** (the zone theorem; de Berg 1994 lazy randomized incremental construction — λ159's own scan credit): the walk already carries the genre; this probe decomposes the BUILD's internal redundancy.
- **Fresh-surface observations (scan-grade, non-adjacent, recorded for completeness)**: 2610.14566 (manylp — lazily computed affine laws for BATCHED LP certification; batching/wall-clock genre, never a per-sub-stage exact-op census); 2605.31481 (tiered lazy-evaluation cache in GPU rigid-body dynamics; wall-clock genre). **NO fresh < 6-month work on recomputation-elimination/memoization exact-op censuses found; nothing since 2026-11-22 observed adjacent.** Verdict: scan-grade SCOPED-NOVEL at measurement level (the register's verdict carried); trap risk LOW (the lazy/caching classical line credited at source, live).

## 9. NEGATIVE BARS / NO-RUN PROTECTIONS / QUEUE SCREEN (register item 5 + the binding context)

- **Negative bar (λ163's pre-determination front-loading, §3.2.3)**: the exactness leg is front-loaded as arithmetically predicted under the declared premise (§5, with the DATED L0 premise correction of the register's loose 6.3–13.6 prose — the substance re-pinned exact); the gates-as-kill-bars, the byte price, the new floor map, and the ladder named as THE decisive new content; the prediction is never presented as a measurement. The λ115 CF convention is consumed VERBATIM, never re-drawn; the memo-hit accounting is frozen at §3.2 (F2).
- **Never a re-run of λ163**: no λ163 bar is re-read (BAR-FLOOR-CELLCOUNT/BAR-FLOOR-COMPLEXITY appear nowhere in this lane's bar frame); the memo columns, the byte census, the ladder, and the per-cell-after-memo census are NEW measurements. λ163 is the PREDECESSOR whose named axis this fires — a new object in the λ145→λ157→λ163 precedent class, one rung down.
- **Queue screen, ONE-BY-ONE**: **λ170 (C-4 SYNTH-WALLS) IN FLIGHT in its own session, fired concurrently per 19dd319 — its files (audits/lambda170-synth-walls/, NOT on the wall at this lane's L0, checked first-hand) NEVER touched, its outcome never depended on; different object (the walk ladder's synthetic-W extension vs the assembly's internal-redundancy cut)**; **exp-045 (H009 skeleton-timing) IN FLIGHT, heavy tail alive ~240 CPU-min — NEVER touched, never relaunched, never screened against as if free (different object; coexistence per the minutes policy)**; exp-046 (H012, gated on exp-045 — arrangement identification, different object); exp-047 (FC-P4 K=4 — concurrence arity, different object); chirotope (CE-B — counting, different object); exp-048 (H4 — distill/verify, different object); exp-053 (Claim-A escape census — canonicity, different object); exp-054 (H016B δ-tubes — separability, different object); EXP-055 (H011 intervention — training-time, different object); H022 ×2 (trained-cohort census + pair granularity — different cohort and object); H023 (δ_D tightening — different object); H013 (iterative roots — different object); H025 (stasis, exp-045-gated — different object); **C-2 END-TO-END (λ171, fires ON THIS LANE'S LANDING — consumes this lane's committed memo MACHINERY as a frozen substrate, never its outcome)**; C-3/C-5/C-6 — different objects. `probe_pair87.py` NEVER imported; `l78-fg-p1-verify2.py` NEVER imported; the untracked `verify-output.txt` at repo root NEVER staged; targeted git adds only; push after every commit.
- **Ledger handling (checked first-hand this session)**: the ledger tail (knowledge/CRITIC-PROTOCOL.md l.6957–6959) reads **NEXT FREE: λ169 / unit 185** (set by λ168's abd924f) — MY label. Branch rule at close: (i) if the marker still reads λ169/185 — write my OWN dated amendment consuming λ169/185 → NEXT FREE: λ170/186, recording λ170's in-flight status first-hand; (ii) if λ170's close already covered my label — NO amendment, record the state in my STATE tail; (iii) any other unexpected state — recorded in the STATE tail, never overwritten. (unit = λ+16: 169+16=185 ✓, 170+16=186 ✓.)
- **ALL RESULTS PROVISIONAL §28** — the orchestrator adjudicates first-hand.

## Dated log

- **2026-11-22 (this skeleton)**: the register §C-1 + the 19dd319 adjudication read FIRST-HAND; the λ163 substrate read FIRST-HAND IN FULL (report incl. §12/§13 + adjudication; the probe source; results-l163.json); the frozen columns read first-hand (λ157 assembly/ride per class; λ135 λ115-columns; pointloc; λ112 report's serialization conventions); λ157's module surface verified at source (l.487 cell_vertices plain, l.1778 struct_divergences, l.1688 build_structure_ride); the §5 PRED_PIN table re-derived first-hand in exact integers (28 nets × 4 classes + totals + ranges); **the DATED L0 PREMISE CORRECTION recorded (the register's "6.3–13.6×" per-cell-after-memo prose is loose cross-net documentary arithmetic; the exact per-net range 3871/619 ≈ 6.25× .. 353673/27236 ≈ 12.99×; the > 2× on 28/28 substance confirmed exact)**; the asm′/asm range 0.40809–0.46154 byte-equal the register's [0.4081, 0.4615] ✓; the S1a/S2/S3 share ranges byte-equal ✓. The memo design frozen (§3.1); the convention-boundary declaration frozen (§3.2 — ZERO counted ops per memo hit BY THE FROZEN CONVENTION'S OWN DESIGN, F2-protected); the byte-price conventions declared (§3.3 — MEMO-UNI16 + MEMO-FING, the λ112 idioms); the verification battery frozen (§6.2). Own targeted novelty scan: websearch LIVE (control probe first — Sarnak–Tarjan confirmed; 3 targeted queries; the Pion–Fabri 2011 classical credit re-confirmed live; two non-adjacent fresh observations recorded; NO fresh adjacency). Substrates sha-pinned (§6.1). **Skeleton committed + PUSHED BEFORE any implementation or measurement.** (commit 88d9588)
- **2026-11-22 (implementation + smoke, commit 37f9744)**: the probe implemented (l169_memo_build.py — the λ163 instrumented machinery copied VERBATIM, sha-pinned at load: l163_assembly_anatomy.py 597327f314b9454f, results-l163.json a14e49baf0f67740 added to the pin set; the memo layer per §3.1; the S1b/S1c hit windows KEPT and measuring zero). ONE bring-up fix BEFORE the registered run, bookkeeping only, values never touched (the λ160/λ161/λ163 precedent class): M-GATE i's full-plain-dict equality initially compared the memo struct INCLUDING its extra `"memo"` bookkeeping key — caught by the smoke, fixed by stripping that one key for the equality (struct_divergences had already passed: the assembled product fields identical). SMOKE ALL-GATES-GREEN on both λ163 anchors (rand02: asm 92,313 → asm′ 42,561 = 46.11%, byte-equal PRED_PIN, ride 17,685 reproduced, ratio′ 23645/1848 ≈ 12.79×; rand14: 9,457 → 3,871 = 40.93%, byte-equal PRED_PIN, ratio′ 3871/619 ≈ 6.25×).
- **2026-11-22 (THE REGISTERED RUN — complete; results-l169.json committed at this layer)**: all 28 primaries in λ157's frozen order, every gate first-try, single process `nice -n 19`, wallclock 21.2 s ≈ 7.1% of the ≤ 5 CPU-min ceiling. The wrapper re-run protocol held: snapshot → full re-run → byte-compare (DETERMINISTIC — the full record byte-identical with the timing fields stripped) → restore (the committed record byte-exact, sha 4bb2fb6e7423c52d). **ALL PROVISIONAL §28.**

---

## DATED RESULTS LAYER (2026-11-22; the registered run; ALL PROVISIONAL §28)

**Provenance.** Single process, `nice -n 19`, wallclock 21.2 s (≪ the 5 CPU-min ceiling). All 28 primaries; every net passed every gate FIRST-TRY: R-A (the verbatim instrumented run reproduces the frozen λ157 assembly column per class — the λ163 gate, 28/28), R-A2 (the verbatim sub-stage columns byte-equal λ163's committed record — 28 nets × 5 sub-stages × 4 classes, the cross-instrument gate), R-C (s1a == s1b == s1c per class, re-asserted), R-B-class (the verbatim struct == λ157's plain A-VERBATIM struct), R-L (the ride replica on the pinned module reproduces the frozen ride column per class AND λ163's recorded per-class ride; A-RIDE output == A-VERBATIM output), **the M-GATES** (product identity via `struct_divergences` == [] AND full-plain equality vs the verbatim struct, 28/28; the exactness leg BOTH WAYS — asm′[k] == asm[k] − 2·S1a[k] == PRED_PIN[k], all four classes, 28/28; the hit census — s1b′ == s1c′ == 0 per class on 28/28, the §3.2 declaration now a MEASURED zero; M-ORD — the memo's stored lists order-equal fresh plain recomputes per cell, 28/28), F1 (SITE == CF per sub-stage per class in BOTH runs), the partition identity in BOTH runs, R-E/R-F/R-G/R-H, F3 (ENUM_GUARD unchanged; no floats in any count/byte/decision).

**THE BAR READ, VERBATIM, BOTH WAYS (§2):**

> **BAR-MEMO-FREE** (product identity 28/28 AND the exactness leg (asm′[k] == asm[k] − 2·S1a[k], all four classes) on 28/28 — the ~2/3 S1 cut lands free under the frozen op convention; the new compile-cost map + the byte price + the ladder delivered; the named target converts from axis to datum): **FIRES.** Product identity **28/28**; the exactness leg **28/28 × 4 classes** (every asm′ value byte-equal the §5 PRED_PIN table on every class — the prediction, declared as prediction, measured exact); the new compile-cost map, the byte price, and the ladder delivered below.

> **BAR-MEMO-BOUNDARY** (any net fails either leg): **DOES NOT FIRE** — the failure list is empty; no net, no class, no delta.

> **graded_middle: FALSE** (a bar fired; the cmp-only-residue class was never reached — no sort-variance residue exists between the memoized and verbatim routes, exactly as the purity premise predicts: the memo returns the stored lists, the sequences identical, the four sort sites counting identically on 28/28).

**THE LADDER (deliverable iii — the three measured routes to the same product, per net; shares exact Fractions):**

| net | asm | asm′ | asm′/asm | ride | ride/asm | S1a%′ | ratio′ | memo B (uni16) | memo B (fing) |
|---|---|---|---|---|---|---|---|---|---|
| rand02 | 92313 | 42561 | 4729/10257 | 17685 | 655/3419 | 2764/4729 | 23645/1848 | 2654 | 674 |
| rand03 | 29931 | 12721 | 12721/29931 | 4116 | 1372/9977 | 8605/12721 | 12721/1188 | 1428 | 540 |
| rand05 | 17677 | 7461 | 7461/17677 | 2353 | 2353/17677 | 5108/7461 | 4974/653 | 1105 | 388 |
| rand06 | 92122 | 42518 | 21259/46061 | 17716 | 8858/46061 | 12401/21259 | 212590/16643 | 2654 | 875 |
| rand15 | 18445 | 8243 | 8243/18445 | 3142 | 3142/18445 | 5101/8243 | 8243/918 | 1105 | 382 |
| rand22 | 87988 | 39016 | 9754/21997 | 14527 | 14527/87988 | 12243/19508 | 195080/17523 | 2654 | 783 |
| rand23 | 62184 | 28540 | 7135/15546 | 11718 | 1953/10364 | 8411/14270 | 22832/1989 | 2202 | 776 |
| rand27 | 60653 | 27261 | 27261/60653 | 10562 | 10562/60653 | 16696/27261 | 6058/543 | 2202 | 822 |
| rand30 | 17802 | 7590 | 55/129 | 2484 | 6/43 | 37/55 | 1012/123 | 1105 | 428 |
| rand07 | 86923 | 37811 | 37811/86923 | 13255 | 13255/86923 | 24556/37811 | 340299/26554 | 2654 | 873 |
| rand08 | 84825 | 35717 | 35717/84825 | 11163 | 3721/28275 | 24554/35717 | 16235/1571 | 2654 | 990 |
| rand09 | 85885 | 36769 | 36769/85885 | 12210 | 2442/17177 | 24558/36769 | 183845/17369 | 2654 | 818 |
| rand10 | 17683 | 7339 | 7339/17683 | 2167 | 2167/17683 | 5172/7339 | 14678/1857 | 1105 | 328 |
| rand11 | 9657 | 4145 | 4145/9657 | 1389 | 463/3219 | 2756/4145 | 4145/612 | 718 | 273 |
| rand12 | 61840 | 28458 | 14229/30920 | 11764 | 2941/15460 | 16691/28458 | 6324/551 | 2202 | 781 |
| rand14 | 9457 | 3871 | 79/193 | 1078 | 22/193 | 57/79 | 3871/619 | 718 | 255 |
| rand16 | 17682 | 7546 | 539/1263 | 2478 | 59/421 | 362/539 | 15092/1845 | 1105 | 463 |
| rand17 | 87053 | 37661 | 37661/87053 | 12965 | 12965/87053 | 24696/37661 | 338949/26576 | 2654 | 887 |
| rand18 | 60680 | 27272 | 3409/7585 | 10565 | 2113/12136 | 2088/3409 | 3409/306 | 2202 | 874 |
| rand19 | 85441 | 36543 | 36543/85441 | 12092 | 12092/85441 | 24449/36543 | 60905/5764 | 2654 | 950 |
| rand20 | 88469 | 39297 | 39297/88469 | 14707 | 14707/88469 | 24586/39297 | 353673/27236 | 2654 | 918 |
| rand21 | 29106 | 11878 | 5939/14553 | 3264 | 544/4851 | 4307/5939 | 41573/4188 | 1428 | 501 |
| rand24 | 29020 | 11854 | 5927/14510 | 3271 | 3271/29020 | 8583/11854 | 41489/4056 | 1428 | 460 |
| rand26 | 60273 | 26591 | 26591/60273 | 9750 | 3250/20091 | 16841/26591 | 26591/2864 | 2202 | 767 |
| rand29 | 59265 | 25745 | 5149/11853 | 8985 | 599/3951 | 3352/5149 | 25745/2876 | 2202 | 876 |
| rand01 | 18552 | 8284 | 2071/4638 | 3150 | 525/3092 | 2567/4142 | 16568/1833 | 1105 | 457 |
| rand04 | 58986 | 25580 | 12790/29493 | 8877 | 2959/19662 | 16703/25580 | 5116/495 | 2202 | 744 |
| rand25 | 18379 | 8223 | 8223/18379 | 3145 | 3145/18379 | 5078/8223 | 5482/597 | 1105 | 426 |

**Cohort joins (exact):** asm 1,448,291 (the frozen cohort assembly total, R-A-verified) → **asm′ 636,495 = 636495/1448291 ≈ 43.95%**; ride 230,578 = 230578/1448291 ≈ 15.92%; ops saved by the memo 811,796 = 2 × ΣS1a = 2 × 405,898 ✓ (the three-pass identity's arithmetic, measured). Per-class cohort cut: mul 717,318 → 311,478 (43.42% remains); add 415,039 → 183,315 (44.17%); cmp 223,802 → 107,794 (48.16%); div 92,132 → 33,908 (36.80%) — the div-heavy geometry of the S1a pass (the key divisions) makes div the deepest cut.

**The share ranges (exact, byte-equal the front-loaded §5 predictions):** asm′/asm = 5939/14553 ≈ 0.40809 .. 21259/46061 ≈ 0.46154 (the register's [0.4081, 0.4615] ✓); ride/asm = 544/4851 ≈ 11.21% .. 8858/46061 ≈ 19.23% (the rung below the new floor — λ157's A-RIDE, the zero-pass route, consistent with the λ157 adjudication's primaries band 11.2–19.2% of A-VERBATIM).

**THE NEW COMPILE-COST MAP (deliverable iii):** the NEW dominant stage of asm′ is **S1a — the ONE remaining full `cell_vertices` pass — on 28/28** (share 12401/21259 ≈ 58.33% .. 4307/5939 ≈ 72.52%); S2 3646/39297 ≈ 9.28% .. 642/3871 ≈ 16.58%; S3 436/3871 ≈ 11.26% .. 13681/42518 ≈ 32.18%. **The new floor is ONE pass; the rung below it is A-RIDE (zero passes).**

**THE PER-CELL-AFTER-MEMO CENSUS (does the complexity verdict survive?):** **YES — ratio′ = pasm′/p115 > 2 on 28/28** (exact range 3871/619 ≈ 6.25× (rand14) .. 353673/27236 ≈ 12.99× (rand20)) — byte-equal the §5 corrected pin (the register's loose "6.3–13.6×" prose corrected by the dated L0 layer; the substance — the COMPLEXITY verdict survives the cut — confirmed exact). Even with the redundancy gone, one geometric vertex pass per cell costs 6.25–12.99× λ115's ENTIRE per-cell build: the floor remains the geometry, exactly as λ163 named it.

**THE BYTE PRICE OF THE MEMO TABLE (deliverable iii; the λ112-lineage conventions, §3.3):** cohort MEMO-UNI16 **52,755 B**; cohort MEMO-FING **18,309 B**; per-net ranges 718–2,654 B (uni16) / 255–990 B (fing). **The compute-vs-storage trade, explicit:** the cut saves 811,796 counted ops cohort-wide for 18,309–52,755 bytes of stored table — **bytes-per-saved-op: FING 18309/811796 ≈ 0.0226 B/op, UNI16 52755/811796 ≈ 0.0650 B/op cohort-wide** (per-net ranges: fing 337/24876 ≈ 0.0135 .. 21/424 ≈ 0.0495; uni16 1327/24876 ≈ 0.0533 .. 359/2756 ≈ 0.1303). The three-fold redundancy's elimination is bought at one-and-a-half to two ORDERS OF MAGNITUDE less than one byte per saved exact rational op, under both declared conventions — the storage side-price of the named free cut, measured.

**THE CONVENTION-BOUNDARY CO-REPORT (deliverable iv; descriptive ONLY, never bar-carrying):** the memo hit is ZERO counted ops BY THE FROZEN λ115 CONVENTION'S OWN DESIGN (integer/index control flow uncounted; §3.2, frozen at L0, F2 held — never re-drawn) — and the hit windows MEASURED zero per class on 28/28 (the hit census). Under the DECLARED 1-op-per-lookup charge, cohort asm′_LK = 637,365 = 637365/1448291 ≈ 44.01% of asm (vs 43.95% uncharged) — the 2·dcells lookup charges add 0.10–0.31% of asm′ per net (max 12/3871 ≈ 0.31% on rand14). **The cut is robust to the declared charge: the boundary is real (the convention does not price lookups) but immaterial at this scale (≤ 0.31% either way) — declared, priced in bytes above, never hidden.**

**Honest notes.** (1) The exactness leg's arithmetic was arithmetically predetermined under the declared premise (§5, front-loaded per the λ163 §3.2.3 discipline); the lane's decisive new content is the GATES as kill-bars (product identity + M-ORD order-purity + the hit-census zeros — all green, the purity premise now MEASURED), the byte price, the new floor map, and the ladder join. (2) The registered run is THE registered run (first-try all-gates; the only pre-run event was the smoke-time M-GATE-i bookkeeping fix, recorded at 37f9744 — no results existed before it). (3) C-2 END-TO-END (λ171) consumes this lane's committed memo MACHINERY (l169_memo_build.py's memoized instrumented copy, committed here) as a frozen substrate per the 19dd319 schedule ruling — never this lane's outcome. (4) ALL PROVISIONAL §28 — the orchestrator adjudicates first-hand against results-l169.json.

---

## ORCHESTRATOR ADJUDICATION LAYER (2026-11-22, ~22:00 CET) — λ169
## ADJUDICATED ACCEPT: BAR-MEMO-FREE FIRES — the ~2/3 S1 cut
## lands free under the frozen op convention; λ163's named
## target converts from axis to datum.

First-hand recompute by the orchestrator (every leg against
results-l169.json + the frozen λ157/λ115 columns, never the
lane's own verdicts):

1. **The cut verified exact**: asm′ cohort total 636,495 /
   asm 1,448,291 = 43.948% — inside the front-loaded
   prediction [0.4081, 0.4615] ✓; the exactness leg clean at
   **112/112** per-class comparisons (asm′[k] == asm[k] −
   2·S1a[k], all four classes, all 28 nets) — and the measured
   per-class columns EQUAL the front-loaded prediction pins on
   28/28 (the strongest form: the prediction was exact).
2. **Product identity + all gates clean on 28/28** (the memo
   structure byte-identical to λ157's A-VERBATIM product via
   struct_divergences; the sorts_memo == sorts_verbatim
   identity — every order-sensitive sort sees identical
   sequences); the R-A gate re-verified against the frozen
   λ157 assembly column: **asm == λ157's assembly on 28/28**
   (the orchestrator's own set-comparison against
   results-l157.json's phase totals).
3. **The hit census a measured zero** (870 hit sites cohort,
   0 counted ops — by the frozen λ115 CF convention's own
   design, declared at L0, never hidden); the lookup-charged
   co-report arithmetically consistent (asm′_LK = asm′ +
   lookups: 42,561 + 44 = 42,605 on rand02 ✓ — descriptive
   only, never bar-carrying, exactly as registered).
4. **The new floor verified**: the single remaining S1a pass
   at 58.33–72.52% of asm′ (byte-equal to the lane's range);
   per-cell-after-memo 6.254–12.985× λ115's per-cell on
   28/28, ALL > 2× — **the λ163 complexity verdict SURVIVES
   the cut** (with the same margin class).
5. **The byte price verified**: 52,755 B (uni16) / 18,309 B
   (fing) for 811,796 saved ops = 0.0650 / 0.0226
   B-per-saved-op — the compute-vs-storage trade made
   explicit (the programme's storage-priced frame extended to
   the memo table).
6. **The wrapper re-run by the orchestrator**: DETERMINISTIC —
   29 diffs, ALL timing-class, zero others; the committed
   record restored byte-exact; cost 21.2 s ≈ 7.1% of the
   ≤ 5 CPU-min ceiling.
7. **Prediction-calibration note (note-only)**: the register's
   front-load said "6.3–13.6×" per-cell; the measured is
   6.254–12.985× — the low end sits 0.05 below the front-load,
   tracing to the prediction's per-cell denominator
   derivation, NOT to a measurement defect (the exactness leg
   is clean and the load-bearing clause — "> 2× on 28/28" —
   holds with huge margin). Recorded, never elevated.

**THE REGISTERED RESULT (candidate-grade, now adjudicated)**:
λ163's named redundancy target is CONVERTED TO A DATUM — the
λ157 A-VERBATIM assembly's three identical cell_vertices
passes carry 80.77–88.79% of assembly, and memoizing the
first pass cuts the build to 43.95% cohort-wide (asm′ 636,495
/ asm 1,448,291) with product identity and per-class
exactness on 28/28, at a measured-zero op price under the
frozen convention and an explicit byte price (0.023–0.065
B/saved-op). The new compile-cost map: the asm / A-MEMO /
A-RIDE ladder (verbatim 1,448,291 → memoized 636,495 → ride
~2.5–3.8% of verbatim); the new floor is ONE cell_vertices
pass (58.33–72.52% of asm′); the complexity verdict survives
(per-cell still 6.25–12.99× λ115's per-cell). The
compute-vs-storage trade is now a measured table on the same
machinery.

**DISPOSITION**: C-2 END-TO-END fires next as **λ171/unit
187** (its registered substrate — this lane's committed
memoized instrumented machinery — now exists); the ledger
branch rule applies (λ170 in flight holds NEXT FREE λ170/186;
C-2's close covers per the branch).
