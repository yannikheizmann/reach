# D18 audit — exp-018 correction log and preserved outputs (record-discipline REVIEW)

## 1. E-018-a vs probe-output-run2.txt — CONFIRMED
Counted exactly 14 FAIL lines (file lines 10–23; summary line 25: "checks: 447  fails: 14"), every one of the form `FAIL  fam(w,d,nu): bytes_cells N` — all bytes_cells, all family nets; ν tags are only −2, −1, 0, −1/2 (all ≤ 0). The six (lines 3–8) draw no FAILs. Observed values 551 (ν ∈ {−2, −1/2}) and 501 (ν ∈ {−1, 0}) match the corrected strata exactly. README §4.3 line 209: "at (1,1): **C = 2 ⟺ ν > 0** (z₁ = u₁ − νu₂ is sign-forced positive for ν ≤ 0 — E-018-a)"; §4.3 lines 213–215 register bytes 599 (ν>0), 551 (ν<0, ν≠−1), 501 (ν∈{0,−1}); §4.4 table rows list 599/551/501; §5 P-D: "bytes 599/551/501 ≥ 154" and "(599/551/501 > 320 …)". All consistent.

## 2. Independent derivation (E-018-a math) — HOLDS
Line 1: At parent {u₁>0, u₂>0} the ReLUs drop: z₁ = u₁ − ν·u₂. For ν ≤ 0 this is u₁ + |ν|·u₂ with u₁ > 0 and |ν|·u₂ ≥ 0, hence z₁ > 0 — sign-forced. For ν > 0 both signs occur (u₁=0.1, u₂=1, ν=1 → z₁=−0.9; u₁=2, u₂=1 → z₁=1), so the sign is free exactly when ν > 0, i.e. C(1,1) = 2 ⟺ ν > 0.
Line 2: The only other live form at (1,1) is z₃'s u₂ = x₂ > 0 — also forced; so for ν ≤ 0 both live bits are fixed ⇒ exactly one live cell at (1,1), and with C = 1 at each of (0,0), (1,0) (z₁ = u₁ > 0 forced), (0,1) (z₁ = −ν·u₂ sign-forced, z₃ forced), ΣC = 4 for ν ≤ 0 (ΣC = 5 for ν > 0).
Byte arithmetic from §2.3's formula: ν<0, ν≠−1: 16·3·(2+5+4)+4+(1+2+4+4)+8 = 551; ν∈{0,−1}: 16·3·(2+4+4)+4+(1+2+2+4)+8 = 501; ν>0: 599. Matches §4.3 and the probe's observed 551/501.

## 3. E-018-b vs probe-output-run1.txt — CONFIRMED
Exactly 4 D1 pattern FAILs (lines 4–7), covering patterns (0,0), (0,1), (1,0), (1,1) — all 4 of D1's 2²=4 table entries ("failed 4/4 patterns"). Then the crash (lines 8–25): probe_smoke.py:136 `fails = R.grid_check(None, rep, F(-4), F(4), F(1, 2))` → "AttributeError: 'NoneType' object has no attribute 'layers'" — the `None`-net crash of E-018-b(ii). The fixed pairing is visible in reps.py:226–230: pairs built `(cons0, cons1)` with comment "(index == bit value)", indexed `wall_cons[d][bits[d]]`.

## 4. §9 run-1 / run-3 claims — CONFIRMED
run-output-run1.txt (preserved): line 14 "dim2d med 99 max 116", line 15 "FAIL  P-F dim2d magnitude", lines 17–19 "checks: 6223  fails: 1 / RUN FAIL / - P-F dim2d magnitude" — exactly 1 FAIL, of the stated kind. run-output.txt: "checks: 6223  fails: 0", "ALL_TABLE_CHECKS_PASS", "total wall-time 20.3 s". The fixed check (run_exp018.py:250–253) carries the comment "registered claim is the MAGNITUDE O(10^2-10^3) per net; run-1 used a hard bound of 100 which the true median 99 violates by one" and code `check(10 <= pF["dim2d_med"] <= 10000, "P-F dim2d magnitude")` — bounds are the registered 10²–10³ widened by one decade on each side, data-independent (not hugging 99), i.e. a magnitude test, not a rigged bound. Median 99 (min 68, max 116) is ~10², consistent with the registered O(10²–10³) claim.

## 5. Run-2 overwrite disclosure + Fraction fix — HONEST, VISIBLE
README §9: "run-2 (stdout overwritten by run-3's tee before preservation — recorded here honestly): all 6,223 checks PASSED, then the script crashed writing results.json (Fraction not JSON-serializable; the `M` fields). Fixed by serializing `M` as a string." Present and honest: it admits the unpreserved artifact instead of fabricating one, and STATE 22's artifact list correspondingly omits run-output-run2. Fix visible in run_exp018.py:159 and 203: `"M": str(rep["M"])`.

## 6. Cross-artifact consistency (STATE 22 / README §9 / analysis.md) — AGREE
- 414/414 eval: STATE 22 "414/414, P-A"; README §9 P-A "414/414"; analysis F-1 "414/414".
- 410/414 storage: STATE 22 "wins 410/414"; README §9 "410/414 wins"; analysis F-2 (408 family + D3 + D5 wins; losses exactly D1/D1p/D2/D4).
- 5 objects: STATE 22 "5 distinct objects"; README §9 "414 nets → 5 distinct objects"; analysis F-3 "5 distinct objects".
- 6,223 checks: STATE 22 "6,223 checks 0 fails"; README §9; analysis.md line 3; run-output.txt:16.
- 20.3 s: STATE 22; README §9; run-output.txt:19.
- 447 probe checks: probe-output.txt:11 "checks: 447  fails: 0"; README §8 "447 checks, 0 fails"; STATE.md:892/941 "probe ALL_PASS 447". Finding 22 itself omits the probe count (states only "14 FAILs preserved") — an omission, not a mismatch; no conflicting number appears anywhere.

D18 VERDICT: PASS
