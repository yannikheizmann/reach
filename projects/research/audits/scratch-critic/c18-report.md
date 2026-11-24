# C18 adversarial fairness audit — exp-018 registered cost models (REVIEW)

Verified first-hand: README §1–§9, analysis.md (F-1, F-2, F-6 + full file),
reps.py:57–91, run_exp018.py:100–131, exp-013 run_exp013.py:37–43,
exp-016 run_exp016.py:299–310 (the net's own eval).

1. **Op counting: formulas match the verbal derivation; no NET undercount.**
   §2.1: L1 row "dot W1[i]·x (d mult + (d−1) add), add b1[i] (1 add), ReLU (1
   compare — the compare includes the select)" = 2d+1; output "n2 mult + (n2−1)
   add + 1 add" (no compare). Sum n1(2d+1)+n2(2n1+1)+2n2 = 5n1+7n2 for d=n1=2
   (family 31, six 24) ✓. The missing output ReLU is correct, not an
   undercount: source `eval_net` applies relu on `net.layers[:-1]` only — the
   last layer is affine. §2.2: wall "2d+1 = 5 ops" + "one table index (1 op)" +
   term "2d = 4 ops" = 5W+5 ✓. reps.py implements both exactly.

2. **Density symmetric.** §2.1: "each is counted, none elided (dense model,
   including multiplication by 0)". REGION obeys the same density: family wall
   (0,1,0) is charged the full 5 ops and term (0,1,0) the full 4 (ops_REGION =
   10 = 5·1+5) — zero-coefficient mults counted. Storage is dense on both sides
   too (NET stores all #p incl. dead rows; REGION: "No cross-piece term dedup
   (registered)"). No sparsity gift to either side.

3. **Table index: disclosed, non-load-bearing.** §2.2 explicitly registers
   "one table index (1 op)". NET performs no lookup anywhere, so nothing was
   waived on its side. Stress test: charging REGION W−1 extra bit-packing ops
   gives 10 / 16 / 16 / 5 vs NET 31 / 24 / 31 / 24 — every P-A comparison
   still holds. No flip possible (D1-class margin is 9 ops).

4. **Storage: no header choice flips any verdict.** Both sides 16 B/rational;
   NET hdr 16 ("4 × int32" shape), REGION hdr 8 ("P, W as int32") — both
   disclosed; table honestly 2^W bytes (even D5's degenerate 1-entry table is
   charged: 57 = 48+1+8). Flip arithmetic for D1-class (REGION 300 = 288
   payload + 4 + 8; NET 256 = 240 + 16): REGION loses by 48 B on payload
   alone; a loss flips only if NET hdr ≥ 61 B (≥53 if REGION hdr = 0) — the
   registered 16 B is the natural encoding and nothing cheaper is hidden.
   D3's 20-B win survives REGION hdr 16 (308<320), hdr 20 with a d field
   (312<320), and NET hdr 8 (300<312); flipping it needs simultaneously
   REGION hdr ≥ 17 B and NET hdr ≤ 7 B (h_reg − h_net > 12) — no such
   convention exists (all headers are int32 fields). Family/D5 wins are
   robust by >100 B. The 8-vs-16 asymmetry favors REGION by 8 B, is
   disclosed, and changes no verdict; the four losses are registered
   honestly in P-B.

5. **Worst case on both sides.** §2.1 "**Evaluation protocol** (worst case,
   dense)"; §2.2 "**Evaluation protocol** (worst case): evaluate all W wall
   lines … one table index …" (no early exit) — F-1: "Worst-case exact
   operation counts (dense model, registered)". NET likewise evaluates all
   rows. No average-case discount anywhere.

6. **Conversion counted; scope binding.** §1: "Metrics are **exact counts** …
   No wall-clock claims about evaluation; no asymptotic claims; no claims
   beyond this universe." §2.4: "No efficiency claim is made about conversion."
   P-F: "Conversion dwarfs a single evaluation's savings; it is one-time…".
   F-6: "break-even … ~10²–10³ evaluations against the ~10² dim2d-call
   conversion. No wall-clock speedup is claimed."

7. **Degenerate-correlated win disclosed.** analysis.md: "The family's 2.08×
   storage win is one function seen 408× — the per-net fact is that the
   machinery *detects* the collapse, not that 408 independent wins were
   found." README §4.1: "The REGION object is identical for all 408 nets";
   P-B: "The family win is the dupe collapse". The same disclosure covers the
   408/408 share of the ops win (10 < 31 on one object).

## Demonstrable biases found

None. The only conventions asymmetric in REGION's favor (1-op table index;
8-B vs 16-B header) are disclosed, mild, and non-load-bearing: under the
harshest symmetric recount (index ≈ W ops; equal 16-B headers; +4 B for a d
field) every registered verdict is unchanged — P-A 10<31, 16<24, 16<31,
5<24; P-B 158<320, 57<256, 304<320, and D1/D1p/D2/D4 remain losses under any
header within ±48 B. Implementation matches registration; probes and the run
(6,223 checks) tested the §4 tables, not just the direction.

C18 VERDICT: PASS
