# E25 audit report — M007 re-run + cross-check

Date: 2026-11-19 · Repo: /Users/yannikheizmann/github/research · Scope: mechanical re-run of three M007 scripts + cross-check against `math/notes/M007-wall-taxonomy.md`.

All three scripts exited 0, ended with `RESULT: ALL PASS`, and — determinism check — each re-run output is **byte-identical** (`diff` clean) to the archived registered output cited in the note.

---

## 1. `math/m007_corroboration_v2.py` (run-2 re-run → /tmp/e25a.txt)

- Exit code: **0**
- Last line: **`RESULT: ALL PASS`**
- PASS lines (`grep -c PASS`): **10** (1 bracket check + 8 per-pattern mechanism checks + the RESULT line)
- Byte-identical to archived `math/m007_corroboration_v2-run2.txt` — yes (diff clean)

Registered claim (§8, note lines 2591–2594): "Run-2: ALL PASS … bracket sweep brackets exactly {−4,−2,0,2,4} (10 brackets, paired); 8/8 per-pattern mechanism checks PASS; 33/33 constancy-of-other-patterns checks PASS."

Cross-check:
- ALL PASS: **MATCH** (last line).
- Bracket walls exactly {−4,−2,0,2,4}, 10 brackets paired: **MATCH** (output line 1: "check 1 PASS: brackets pair up exactly at [Fraction(-4,1), Fraction(-2,1), Fraction(0,1), Fraction(2,1), Fraction(4,1)]").
- 8/8 per-pattern mechanism checks: **MATCH** (8 lines "… -> PASS", one per registered pattern/wall).
- "33/33 constancy-of-other-patterns checks": **MISMATCH** — the output contains **32** "constant at w=…" lines (w=−4: 7, w=−2: 6, w=0: 6, w=2: 6, w=4: 7; each pattern is skipped exactly at its own wall, 8 skips of 8×5=40 → 32). The archived run-2 file also has 32, so the note's "33/33" is a pre-existing prose off-by-one, not machinery drift.

**Item verdict: MATCH on the enumerated claims (ALL PASS, wall set {−4,−2,0,2,4}, 8/8 pattern checks); MISMATCH on the registered "33/33 constancy" count (actual 32).**

## 2. `math/m007_certificate_scanner_v3.py` (run-3 re-run → /tmp/e25b.txt)

- Exit code: **0**
- Last line: **`RESULT: ALL PASS`**
- PASS lines (`grep -c PASS`): **35**
- Byte-identical to archived `math/m007_certificate_scanner_v3-run3.txt` — yes (diff clean)

Registered claim (§8.5, note lines 2631–2639): run-3 ALL PASS; 8/8 lines; brackets exactly 2×walls everywhere (10, 6, 2, 2, 6, 6, 4, 8); P1 at all 22 walls; all 3 shadows class-constant with non-persisting certificates; all 11 predicted isolated shadowed Λ-points observed (predicted-missing empty); self-check 1200/1200; no corrections to the §7 hand table.

Cross-check:
- ALL PASS: **MATCH**.
- 8 registered lines: **MATCH** (L-P, L-B, L-C, L-D, L-E, L-F, L-G, L-I headers).
- Brackets 2×walls (10, 6, 2, 2, 6, 6, 4, 8): **MATCH** (per-line "brackets=N (expected N)" all PASS).
- 22 walls: **MATCH** (grep counts 22 "wall" lines: 5+3+1+1+3+3+2+4).
- 3 shadows, all class-constant with non-persisting certs: **MATCH** (L-B −6, L-E ½, L-G −1, each "class constant=True -> PASS").
- 11 isolated points observed, predicted-missing empty on every line: **MATCH** (P2 exception lists as registered; CORRECTIONS section: "(none)").
- Self-check 1200/1200: **MATCH** ("SELF-CHECK … PASS (1200 nets, 0 mismatches)").

**Item verdict: MATCH (all registered counts reproduce exactly).**

## 3. `math/m007_liveness_probe.py` (run-1 re-run → /tmp/e25c.txt)

- Exit code: **0**
- Last line: **`RESULT: ALL PASS`**
- PASS lines (`grep -c PASS`): **37** (36 event lines + the RESULT line)
- Byte-identical to archived `math/m007_liveness_probe-run1.txt` — yes (diff clean)

Registered claims (searching the note for "m007_liveness_probe"): §6.5 (lines 343–346): "liveness probe run-1, ALL PASS … **40 events** = the 22 run-3 walls + 3 shadows + 11 isolated points … Both gates pass at all **40 events**"; §8.6 (lines 2649–2654): "at every run-3 event (**22 walls, 3 shadows, 11 isolated points**) … Run-1 ALL PASS: every wall hosts ≥ 1 live certificate; no shadow or isolated point hosts any"; summary table (line 2735): "liveness probe run-1 ALL PASS, **40/40 events**".

Cross-check:
- ALL PASS: **MATCH**.
- Composition 22 walls / 3 shadows / 11 isolated: **MATCH** (output: "events probed: {'wall': 22, 'shadow': 3, 'isolated': 11}"; per-line tallies 5+3+1+1+3+3+2+4 walls, 3 shadows, 11 isolated).
- Every wall hosts ≥ 1 live cert; no shadow/isolated hosts any: **MATCH** (all 36 event lines PASS).
- Registered check count "40/40 events": **MISMATCH** — the probe evaluates **36** events (22+3+11 = 36), and 36 event PASS lines. The note's own decomposition (22 walls + 3 shadows + 11 isolated) sums to 36, contradicting its "40 events / 40/40" total; the archived run-1 output (byte-identical to this re-run) also reports 36. The "40" is a pre-existing arithmetic slip in the note prose, not machinery drift. (Minor related observation: the script docstring's pre-run Liv-2 prediction says "3 shadows / 12 isolated shadowed Λ-points" — 11 are probed, consistent with L-I's ν₂=−1 having been reclassified as a wall in scanner v3; the note's §8.5/§8.6 consistently register 11.)

**Item verdict: MATCH on ALL PASS and the registered composition counts (22/3/11); MISMATCH on the registered check count (40/40 events vs 36 actual).**

## 4. Determinism (step 6)

- Docstrings confirm exact-arithmetic design: corroboration v2 and scanner v3 header docstrings describe exact `Fraction` machinery with registered predictions recorded before the run; the liveness probe docstring ends "Exact Fractions; CPU-only. Output preserved verbatim."
- `grep` for `random|shuffle|sample(|randint|choice(|seed` across the three scripts: no code hits (no randomness anywhere).
- Empirical confirmation: all three re-runs are byte-identical to the archived registered outputs (`diff` clean for all three).

**Item verdict: MATCH — all three scripts are deterministic.**

---

## Overall verdict

No script errored (all exit 0, all `RESULT: ALL PASS`), all outputs reproduce the archived registered runs byte-for-byte, and the enumerated claims (wall set {−4,−2,0,2,4}, 8/8 pattern checks; scanner 8 lines / 22 walls / brackets 10,6,2,2,6,6,4,8 / 3 shadows / 1200-net self-check; probe composition 22 walls / 3 shadows / 11 isolated) all match. However, two registered counts in the note do not match the actual (deterministic) output:

1. §8 run-2: "33/33 constancy-of-other-patterns checks PASS" — actual constancy lines: **32**.
2. §6.5/summary liveness probe: "40 events / 40/40 events" — actual events: **36** (= the note's own 22+3+11).

Both discrepancies are internal to the note (its registered archived outputs show 32 and 36, identical to the re-runs), i.e. pre-existing prose arithmetic slips rather than machinery drift — but per the audit rule ("any count mismatches the registered claim ⇒ FAIL"), the verdict is **FAIL**. Suggested remediation: correct "33/33" → "32/32" in §8 and "40 events / 40/40" → "36 events / 36/36" in §6.5 and the summary table (or document what "40" was meant to count).
