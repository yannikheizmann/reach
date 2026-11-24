# E35 — Audit recompute of M007 §6.7 (λ18) family D3-floor laws

**VERDICT: PASS — 141/141 checks MATCH, 0 MISMATCH** (run-2; see run history).

## Provenance

- **Executor:** a fresh audit-recompute subagent context (independent; spawned 2026-11-19). No probe-file code was imported or read; the implementation in `e35_m007l18_recompute.py` was written from scratch from the audit brief plus a first-hand reading of the source block.
- **Source of law statements:** `math/notes/M007-wall-taxonomy.md`, §6.7, block "**(λ18) The (c2) VERTEX wrinkle machine-realized: family D3-floor...**", lines 4215–4360 (Parts A–D), read first-hand by this subagent before coding.
- **Method:** exact rational arithmetic (`fractions.Fraction`) everywhere; no floats; no randomness. Exact LP and dimension via vertex enumeration (all basic feasible solutions over d-row subsets, Gaussian elimination in Fractions). Boundedness handling: every `dim` region contains the six box rows (hence bounded, so empty ⟺ no BFS); LPs get artificial |x| ≤ 10^6 shells with a shell-touch assertion (never triggered; all real feasible coordinates are ≤ 64).
- **Registered F2 semantics implemented exactly as briefed:** forms (a1,a2,a3,c) = a·x + c with A = x1−x2, B = −x1−x2−4+t(x3+2), F = x3+2−t (constant 2−t); region M' = box ∩ {x3 ≥ −2+t}; vacuous entries (grad = 0 and const = 0) dropped; k = 0 pure evaluation with negative values kept and no domain check; k ≥ 1 box-domain rows in w; None on empty domain or no kept entries; pinned entries given twice (σ +1/−1).

## Run history (honest record)

- **Run-1** (preserved as `e35_m007l18_out-run1-BUGGED.txt`): crashed with a `TypeError` after 36 checks. **Bug:** my own logging helper `info()` was declared `info(label, got)` but called with a single pre-formatted string in the E35-1 witness block. This was a pure output-plumbing bug, not a math bug; the 36 checks that ran before the crash (all 20 frame checks + all 10 E35-1 root-s checks) already MATCHed with identical values to run-2. Fixed by making `got` optional; no computational code changed.
- **Run-2** (final, `e35_m007l18_out.txt`): completed — **141 checks passed, 0 failed, verdict PASS.**

## Per-law results (all values below are my computed values; every one matched the pre-registered table)

t-grid = (−1/2, −1/4, 0, 1/4, 1/2).

| law | quantity | computed | verdict |
|---|---|---|---|
| E35-1 | root s table | (0, 0, 0, 1/2, 1) | MATCH (all 5 t) |
| E35-1 | closed form | s = 2t (t>0), s = 0 (t≤0) | MATCH (all 5 t) |
| E35-2 | root dims | (0, 0, 1, 3, 3) | MATCH (all 5 t) |
| E35-3 | M' dims | (3, 3, 3, 3, 3) | MATCH (all 5 t) |
| E35-3 | ∇A × ∇B | (−t, −t, −2) at all five t | MATCH (all 5 t) |
| E35-4 | branch_A dims | (0, 0, 1, 2, 2) | MATCH (all 5 t) |
| E35-4 | branch_A margins | (0, 0, 0, 4/13, 4/7) | MATCH (all 5 t) |
| E35-4 | closed form | 4t/(3+t) at t ∈ {0, 1/4, 1/2} | MATCH |
| E35-5 | branch_B dims | (0, 0, 1, 1, 1) | MATCH (all 5 t) |
| E35-5 | branch_B margins | (0, 0, 2, 4/9, 4/5) | MATCH (all 5 t) |
| E35-5 | closed form | 4t/(2+t) at t ∈ {1/4, 1/2} | MATCH |
| E35-6 | branch_B census | x1+2, x2+2: vacuous (grad 0, const 0) at t = 0; kept-varying (grad = t/2 ≠ 0, const 0) at t ≠ 0 | MATCH (all 5 t, both entries) |
| E35-7 | N dims | (None, None, 0, 1, 1) | MATCH (all 5 t) |
| E35-7 | N margins | (None, None, 0, 1/48, 1/12) | MATCH (all 5 t) |
| E35-7 | closed form | t²/3 at t ∈ {1/4, 1/2} | MATCH |
| E35-8 | LEAF point identity | A(r) = B(r) = F(r) = 0 with r(t) = (−2+t²/2, −2+t²/2, −2+t); frame_ok true (all 5 t) | MATCH |
| E35-8 | LEAF dims | (None, None, 0, 0, 0) | MATCH (all 5 t) |
| E35-8 | LEAF margins | (−1/2, −1/4, 4, 1/32, 1/8) | MATCH (all 5 t); t = 0 value 4 arises exactly via triple vacuity of x1+2, x2+2, x3+2 (all dropped), leaving min(4,4,4) |
| E35-9 | leaf slacks at r(t) | x1+2 = x2+2 = t²/2, x3+2 = t | MATCH (all 5 t; negative-t included) |
| E35-10 | all-quiet-collapse at t ∈ {−1/2, −1/4} | s = 0, m_A = 0, m_B = 0, N dim = None, N margin = None, leaf margin = t | MATCH (all 12 checks) |
| E35-11 | slope identities | (s(1/4)−s(0))/(1/4) = 2; (mA(1/4)−mA(0))/(1/4) = 16/13; (mB(0)−mB(1/4))/(1/4) = 56/9; mN(1/4)/(1/4) = 1/12; (mL(0)−mL(1/4))/(1/4) = 127/8; (mL(0)−mL(−1/4))/(1/4) = 17; (mL(0)−mL(−1/2))/(1/2) = 9 | MATCH (all 7) |
| E35-12 | note Part B cross-check | see below | MATCH (all 20 checks) |

Additional checks (not separately law-numbered, all MATCH): frame_ok for branch_A, branch_B, N, LEAF at all five t (20 checks) — the note's Part C calls these load-bearing, and they hold. Informational witness verification (note l1): at t ∈ {1/4, 1/2} the witness (−2+2t, −2, 2) gives A = B = 2t, F > 0, inside the box.

## E35-12 — first-hand cross-check against the note's Part B (l1)–(l6)

I read the (λ18) block (lines 4215–4360) first-hand and compared the note's stated law values against my recomputed tables:

- **(l1)** note states s⁺ = 2t exactly, s⁻ ≡ 0, root dims (0, 0, 1, 3, 3) → my computed s table (0,0,0,1/2,1) and root dims (0,0,1,3,3) **agree**.
- **(l2)** note states branch_A dims (0,0,1,2,2), margins (0,0,0,4/13,4/7), closed form 4t/(3+t) → **agree**.
- **(l3)** note states branch_B dims (0,0,1,1,1), margins (0,0,2,4/9,4/5), closed form 4t/(2+t), census "x₁+2 = x₂+2 vacuous on the line at t = 0 only; varying at t ≠ 0" → **agree**.
- **(l4)** note states N dims (None,None,0,1,1), margins (None,None,0,1/48,1/12), closed form t²/3 → **agree**.
- **(l5)** note states LEAF dims (None,None,0,0,0), margins (−1/2,−1/4,4,1/32,1/8), triple vacuity at t = 0 with far-wall cap 4, up-side re-entry at orders (t²/2, t²/2, t) → **agree** (my E35-9 slack values reproduce the order split exactly).
- **(l6)** note states the all-quiet-collapse chain: s ≡ 0 → m_A ≡ 0 → m_B ≡ 0 → N EMPTY, leaf margin = t down-side → **agree** (my E35-10 checks).
- Slope constants quoted in the note's prose ("slope 2", "slopes 4/3 up", "56/9 at 1/4", "127/8 at 1/4", leaf "slope 1") all appear in my E35-11 recomputation with the same values.

**Prose/table discrepancies found: none.** The tables in the audit brief, the note's Part B prose, and my independent recomputation are mutually consistent.

## Independent observations

- The asymmetric root dim law (0,0,1,3,3) reproduces: down-side, B ≥ 0 forces x1 = x2 = −2 and (for t < 0) also x3 = −2, collapsing the nonneg locus to the single vertex; at t = 0 it is the box edge segment {(−2,−2)}×[−2,2] (dim 1).
- The inverted vacuity jump at branch_B (margin 2 at t = 0 vs 4t/(2+t) up) reproduces exactly through the registered semantics: at t = 0 both x1+2 and x2+2 are vacuous on the line (grad = t/2 = 0, const = 0) and are dropped, so the tent min(w, 4−w) peaks at 2; at t ≠ 0 they re-enter as varying entries.
- The leaf's t = 0 margin 4 arises only because all three co-vanishing slacks are vacuous and dropped; my k = 0 evaluator keeps the three far-wall constants 2−x1 = 2−x2 = 2−x3 = 4, giving 4 (the box width).
- The k = 0 leaf evaluation at t < 0 correctly returns the out-of-box negative value t (x3 = −2+t < −2 at r(t)), matching the "one-sided first-order sign-flip" law.

## Artifacts

- `audits/scratch-critic/e35_m007l18_recompute.py` — fresh self-contained implementation (exact Fractions; no probe imports).
- `audits/scratch-critic/e35_m007l18_out.txt` — run-2 output (final; 141/141 MATCH, PASS).
- `audits/scratch-critic/e35_m007l18_out-run1-BUGGED.txt` — preserved run-1 output (crashed on the `info()` logging-helper signature bug after 36 passing checks; no math affected; kept per the no-deletion rule).
