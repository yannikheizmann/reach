# E22b — M006 probe re-run + cross-check audit

Date: 2026-11-19
Auditor: E22b mechanical audit chunk (subagent)
Repo: /Users/yannikheizmann/github/research
Scope: re-run `math/m006_corroboration.py` and `math/m006_straddle_check.py`,
verify against preserved outputs and the registered claims in
`math/notes/M006-query-hyperplane-complexity.md`.

---

## 1. math/m006_corroboration.py

- **Exit code:** 0 (note: full 952-net exact-arithmetic run takes >2 min;
  the default 120 s shell timeout was exceeded on the first attempt —
  the run was re-executed with a longer limit and completed normally).
- **Last line:** `M006 corroboration: 3808 checks, 0 fails -> CORROBORATED`
- **PASS count:** 1 verdict line (`... -> CORROBORATED`); 0 FAIL lines.
  Full output (5 lines):
  ```
  family A: done (1632 checks, 0 fails)
  family B: done (3264 checks, 0 fails)
  family C: done (3808 checks, 0 fails)
  |Q_net|_H distributions: {('A', 3): 357, ('A', 2): 51, ('B', 3): 357, ('B', 2): 51, ('C', 7): 119, ('C', 4): 17}
  M006 corroboration: 3808 checks, 0 fails -> CORROBORATED
  ```
  (Check counts are cumulative; totals: 952 nets = 408 A + 408 B + 136 C,
  4 checks/net = 3808 checks.)
- **Diff vs preserved `math/m006_corroboration.txt`:** IDENTICAL (byte-for-byte;
  `diff` reports no differences).
- **Registered claim (§5, "Machine corroboration (not evidence — the theorem
  is proved)", lines 215–224):**
  > "The exp-021 universe (952 nets, exact arithmetic) corroborates every
  > instance of the theorem's inequalities: for each net,
  > |hyperplanes(Q(N))| ≥ W (Corollary 3), the CELLS query set
  > (parent unit planes ∪ per-parent distinct form planes) has
  > ≥ W hyperplanes, and the REGION table size = #pieces =
  > #distinct terms (Prop 2a/2b equalities). Script:
  > math/m006_corroboration.py; output math/m006_corroboration.txt
  > (952/952, exact)."
- **Cross-check:** Fresh run covers 952 nets (matches "952/952"), 3808 checks
  with 0 fails (matches "exact" corroboration of all inequalities), and the
  |Q_net|_H distribution line matches the preserved output exactly.
  **Verdict: PASS** — fresh output matches registered claim and preserved
  byte-identical output.

## 2. math/m006_straddle_check.py

- **Exit code:** 0.
- **Last line:** `M006 §9 check: PASS`
- **PASS count:** 1 PASS line; 0 FAIL lines.
- **Diff vs preserved `math/m006_straddle_check.txt`:** IDENTICAL (byte-for-byte).
- **Registered claim (§9.2, "Correction to the §4 corollary", lines 429–448):**
  > "Machine-checked example (math/m006_straddle_check.py + .txt, exact,
  > ALL PASS): f = max(0, x₂, x₃) = σ(x₂) + σ(x₃ − σ(x₂)) on (x₂, x₃):
  > 3 pieces (terms 0, x₂, x₃; identity 264/264 generic samples), W = 3
  > (wall hyperplanes {x₂ = 0}, {x₃ = 0}, {x₂ = x₃}), but 6 realized
  > strict-sign patterns (the x₂-piece straddles {x₃ = 0}: patterns
  > (+,−,+) and (+,+,+); the x₃-piece straddles {x₂ = 0}; the 0-piece
  > straddles {x₂ = x₃}). A 4-leaf adaptive tree is exact (all 132 generic
  > samples; each leaf region inside one piece), beating the oblivious
  > 6-entry table on leaves, still using 3 = W distinct query hyperplanes."
- Also the status header (lines 13–14) registers:
  > "machine-checked example max(0, x₂, x₃): 3 pieces, W = 3, 6 oblivious
  > patterns, 4-leaf exact tree."
- **Cross-check:** Fresh run reports exactly the registered numbers:
  132 generic samples, 264/264 identity+tree checks 0 fails, 3 pieces
  (terms 0/x2/x3), 6 realized patterns vs 3 pieces, 6 > 3 straddle
  confirmed, 4 tree leaves, oblivious table 6. **Verdict: PASS** — fresh
  output matches registered claim and preserved byte-identical output.

## 3. §4 corollary cross-reference

The §4 corollary (lines 190–199, "REGION is hyperplane-optimal; leaf
counts — see §9.2") defers its leaf-count sentence to §9.2:
> "REGION's leaf count is its realized strict-sign pattern count, which
> equals #pieces(f) exactly when no piece straddles a wall hyperplane
> (true in every machine-checked family) and exceeds it in general —
> see §9.2 for the corrected statement and the machine-checked straddle
> example."
The straddle re-run corroborates exactly this §9.2-corrected statement
(6 patterns > 3 pieces; 4-leaf tree between #pieces 3 and oblivious 6).
**Verdict: PASS.**

## 4. Determinism

- `grep -inE 'random|seed|shuffle|time\(|datetime'` over both scripts:
  **no matches**.
- `m006_corroboration.py`: exact `Fraction` arithmetic; fixed parameter
  grids (WS/DS/NUS constants) and a fixed generic-sample grid
  (`vals = [(2*i+1)*M/9 for i in range(-4,4)]`); deterministic iteration
  order (`itertools.product`, sorted family loop).
- `m006_straddle_check.py`: exact `Fraction` arithmetic; fixed sample
  enumeration; no randomness.
- Both fresh outputs are byte-identical to the preserved `.txt` files,
  which is itself determinism evidence (reproducible across runs and
  time). **Verdict: PASS** — deterministic, no randomness.

Additionally observed: the §8(4) cosmetic fix (straddle docstring identity
corrected to σ(x₂)+σ(x₃−σ(x₂))) is in place in the current script header,
consistent with the registered correction note (lines 530–535: "code and
preserved outputs untouched").

---

## Summary table

| Item | Exit | Last line | PASS/verdict lines | Diff vs preserved | Verdict |
|---|---|---|---|---|---|
| m006_corroboration.py | 0 | `M006 corroboration: 3808 checks, 0 fails -> CORROBORATED` | 1 (CORROBORATED), 0 FAIL | IDENTICAL | PASS |
| m006_straddle_check.py | 0 | `M006 §9 check: PASS` | 1 PASS, 0 FAIL | IDENTICAL | PASS |
| Registered claims (§5, §9.2, §4-xref) | — | — | match fresh run | — | PASS |
| Determinism (no randomness) | — | — | — | — | PASS |

**E22b overall: PASS** — both scripts exit 0 with all-checks-pass verdicts,
outputs are byte-identical to the preserved registration, and every
registered count (952/952, 3808 checks, 264/264 identity, 132 samples,
3 pieces / W=3 / 6 patterns / 4 leaves / oblivious 6) is reproduced.
