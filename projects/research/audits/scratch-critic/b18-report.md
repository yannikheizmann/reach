# B18 — audit of the independent recompute script (e18-recompute.py)

## Commands run
- Full read of `audits/scratch-critic/e18-recompute.py` (175 lines) + exp-018 README (§2.2, §4, §5, §9).
- Traced the complete import chain of everything the script loads, incl. dynamic `importlib` loads in e13/e16/e15/e7/e4/e3/e2b.
- `cd audits/scratch-critic && python3 e18-recompute.py` → PASS; output byte-identical to preserved `e18-recompute-output.txt`.
- Extra check of mine: six wall *identities* vs results.json (script only counts them) — all 6 MATCH.

## Independence verdict (step 1) — TRUE
Direct imports: `run_pilot` (Net + `forward` only), `run_exp013` (`net_wnu`, WS/DS/NUS), `run_exp016` (NETS), `json`, stdlib. Transitive closure adds `run_exp007/004/003/002b/015` + numpy (loaded by e13/e16 at module level) — but **neither exp-018's reps.py nor exp-017's tropics.py appears anywhere in the closure**; the only "reps/tropics" string is the docstring. Pieces/walls derive solely from 17×17 exact net evaluations.

## Method & formulas (step 2) — match
Per-cell affine form interpolated exactly from 3 corners with a 4th-corner exactness gate; pieces = 4-connected equal-form components; walls = canonicalized (first-nonzero coefficient positive, matching §2.2) zero-sets of form differences across shared cell edges. `ops = 5W+5` and `bytes = 16·3·(P+W)+2^W+8` == §2.2 (`5·W+5`; `16·(d+1)(P+W)+2^W+8`, d=2); compared per net to §4 expectations AND results.json's `ops_region`/`bytes_region`. Check count: 6·6+408·8+1 = 3301 ✓.

Caveats (verified non-biting): (a) P counts distinct *forms* (deduped across components) — equals component count here since every form class is one convex region (halfplane/quadrant); passing P-vs-registered checks confirm. (b) The 4-corner gate is not sufficient for cell-affineness in general: e.g. f = max(0,x₂) on a cell straddling x₂ = 0 with the kink mid-edge has co-affine corners (0,0,t,t lie on g = y/2+1/8 — evasion verified concretely). Inapplicable here (walls sit on grid lines; 0 straddles) and would corrupt P/W → loud FAIL, not silent pass. (c) `bytes_net` for the P-B win test comes from results.json (trivial 16·#p+16, matches §4.4), not recomputed.

## Re-run outcome (step 3) — PASS
`INDEPENDENT_RECOMPUTE_PASS`, `checks: 3301  fails: 0`, `family: 408/408 storage wins`; six forms printed == §4.2 verbatim (incl. D1≡D2≡D3 term sets).

## Blind-spot analysis (step 4)
Grid-only blind spots in principle: (i) structure outside [−4,4]² (machinery covers via certified boxes M ∈ [2,23]); (ii) a wall slicing a cell interior that evades the 4-corner gate (above). Bound argument — the functions are globally identifiable by hand from the constructors:
- Family (408): rows z₁,z₂ of `net_wnu` are the identical form σ(u₁)−νσ(u₂); outw (1,−1,1) cancels them exactly ⇒ **f = σ(x₂) for all x ∈ ℝ²**: one wall {x₂=0}, two halfplane pieces.
- Six: f = σ(σ(x₁+c)+σ(x₂+e)) (c,e = (1,1),(0,0),(3,1)) or 1 (D5). z₂ = σ(u₁)+σ(u₂) ≥ 0 always; {z₂=0} is the corner quadrant {x₁≤−c,x₂≤−e} where f ≡ 0 (affine, no internal wall); mixed quadrants force z₂ > 0 ⇒ exactly 4 quadrant pieces, walls exactly {x₁=−c},{x₂=−e}.
So every wall of all 414 nets lies on coordinates ∈ {0,−1,−3} — all on the ½-step grid lines of [−4,4]² ⇒ no wall enters any cell interior (0 straddles observed). Every piece is an unbounded intersection of halfplanes containing full grid cells (tightest: D4's corner {x₁≤−3,x₂≤−1}, ≥ 2 cells clearance) ⇒ nothing thinner than a cell, nothing wholly outside the box. Pieces meet along dim-1 wall segments (never points); equal forms never occur across a wall, so 4-connectivity cannot merge distinct pieces. The grid-recovered object equals the global object; region outside the box adds nothing. No demonstrable miss.

## Verdict
Independence genuine (no reps.py/tropics.py in the import closure), method and formulas match §2.2, re-run reproduces exactly (3301/0, 408/408, six wall identities verified), no blind spot bites in this universe.

B18 VERDICT: PASS
