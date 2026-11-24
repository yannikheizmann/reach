#!/usr/bin/env python3
"""λ122 recount — the λ115 frozen census (results-pointloc.json), read-only,
independent parse. Re-derives every load-bearing number of the λ115 results
layer + orchestrator adjudication:
  - 40 nets, 52,185 total queries; 28 primary (exp-038 LCG) + 12 secondary
  - S strict-cheapest 28/28, ties 0; S mean-of-means 15.1238 (range 11.95–16.97)
  - L mean-of-means 60.4455 (range 46.31–77.49); D = 24 on every primary net
  - D = 7w+10 at w=2/3/4/5 (24/31/38/45 on secondary); S flat (15.1/17.6/16.9/17.3)
  - S/D ratio range 1.41–2.01; S/L ratio range 3.11–5.90; L never beats D (0/40)
  - c* = c*_D = 6 (crossover: min n_cells probed = 6; S < L and S < D for all
    nets with n_cells >= 6)
  - red/green >= 154 per net, mean 349.5; Q* = build_ops/(D_mean - S_mean):
    51–225, median 116 (primary); storage A 0.99–1.97x bytes_region; B
    1.14–2.26x (primary)
Seconds-scale; pure JSON parse + arithmetic, no lane code imported.

TAIL RESULTS (λ122, locator-pinned):
  CATCH (MINOR) 1 — Q* median: report l.381/l.516 + H024 l.50 say "median 116".
    Exact primary median of the 28 Qstar values = 113.31 (midpair 111.1/115.5).
    116 is reproducible ONLY as median_high (115.5) rounded half-up — a
    nonstandard estimator; the standard median is 113.3 (int-rounded 113).
    Range 51–225 and the "~10^2 queries" claim are unaffected (non-gating
    "honest data" tail).
  CATCH (MINOR) 2 — storage "vs the cells-rep byte model 0.50x-2.53x"
    (report l.387; NOT echoed in H024 or l.516): unreproducible from the
    frozen JSON. A/cellsrep = 0.476-1.086 (all 40; primary 0.673-1.053);
    closest natural reading, cellsrep/region all-40 = 0.561-2.618 — neither
    rounds to 0.50-2.53. The _x_ fields are exact string fractions and
    match bytes_structA/bytes_cellsrep etc. on every net, so the JSON
    internally agrees; the report clause is garbled (likely a mangled
    restatement of cellsrep/region). A/region 0.99-1.97 and B/region
    1.14-2.26 (the headliners, echoed in H024) DO verify exactly.
  All other λ115 load-bearing numbers verify exactly (see header)."""
import json
from fractions import Fraction as F
from statistics import median

d = json.load(open('audits/lambda115-point-location/results-pointloc.json'))
prim = [k for k in d if k.startswith('rand')]
sec = [k for k in d if k.startswith('sec_')]
print(f"nets: {len(d)} total = {len(prim)} primary + {len(sec)} secondary")
tot_q = sum(d[k]['n_query'] for k in d)
print(f"total queries: {tot_q} (report claims 52,185)")

def mean(vals): return sum(vals) / len(vals)

# --- per-net means ---
rows = {}
for k in d:
    r = d[k]
    rows[k] = {
        'n_cells': r['n_cells'], 'walls': r['walls'],
        'mean_S': F(r['mean_S']), 'mean_L': F(r['mean_L']),
        'mean_D': F(r['mean_D']) if 'mean_D' in r else None,
        'mean_R': F(r['mean_R']) if 'mean_R' in r else None,
        'mean_B': F(r['mean_B']) if 'mean_B' in r else None,
        'q': r['n_query'], 'redgreen': r.get('redgreen_mismatches'),
        'build_ops': r.get('build_ops'),
    }
missing_D = [k for k in rows if rows[k]['mean_D'] is None]
print("keys w/o mean_D:", missing_D[:3], "…" if len(missing_D) > 3 else "")
# inspect one record fully for available fields
r0 = d[prim[0]]
print("fields:", sorted(r0.keys()))

# --- primary-cohort bar classification ---
strict_S = ties = 0
ratios_SD, ratios_SL = [], []
for k in prim:
    mS, mL, mD = rows[k]['mean_S'], rows[k]['mean_L'], rows[k]['mean_D']
    best = min(mS, mL, mD)
    winners = [x for x in (mS, mL, mD) if x == best]
    if len(winners) == 1 and winners[0] == mS:
        strict_S += 1
    elif len(winners) > 1 and mS == best:
        ties += 1
    ratios_SD.append(mD / mS)
    ratios_SL.append(mL / mS)
print(f"\nPRIMARY: S strict-cheapest {strict_S}/28 (bar >= 15/28); exact ties involving S: {ties}")
S_mm = mean([rows[k]['mean_S'] for k in prim])
L_mm = mean([rows[k]['mean_L'] for k in prim])
S_rng = (min(rows[k]['mean_S'] for k in prim), max(rows[k]['mean_S'] for k in prim))
L_rng = (min(rows[k]['mean_L'] for k in prim), max(rows[k]['mean_L'] for k in prim))
print(f"S mean-of-means {float(S_mm):.4f} (report 15.1238); range {float(S_rng[0]):.2f}–{float(S_rng[1]):.2f} (report 11.95–16.97)")
print(f"L mean-of-means {float(L_mm):.4f} (report 60.4455); range {float(L_rng[0]):.2f}–{float(L_rng[1]):.2f} (report 46.31–77.49)")
print(f"D on every primary net == 24: {all(rows[k]['mean_D'] == 24 for k in prim)}")
print(f"S/D ratio range {float(min(ratios_SD)):.2f}–{float(max(ratios_SD)):.2f} (report 1.41–2.01)")
print(f"S/L ratio range {float(min(ratios_SL)):.2f}–{float(max(ratios_SL)):.2f} (report 3.11–5.90)")

# L never beats D on all 40; S beats R on 40/40
lb = sum(1 for k in d if rows[k]['mean_L'] < rows[k]['mean_D'])
sr = sum(1 for k in d if rows[k]['mean_S'] < rows[k]['mean_R'])
print(f"L < D count: {lb}/40 (report 0/40); S < R count: {sr}/40 (report 40/40)")

# --- width scaling on secondary: D = 7w+10, S flat ---
print("\nSECONDARY by w:")
for w in (3, 4, 5):
    ks = [k for k in sec if f"_w{w}_" in k]
    Ds = {rows[k]['mean_D'] for k in ks}
    Ss = mean([rows[k]['mean_S'] for k in ks])
    print(f"  w={w}: D set {sorted(float(x) for x in Ds)} (expect 7w+10 = {7*w+10}); S mean {float(Ss):.1f}")
S_w2 = mean([rows[k]['mean_S'] for k in prim])
print(f"  w=2 (primary): D set {{24}}; S mean {float(S_w2):.1f} (report 15.1)")

# --- crossover c*: smallest c such that every net with n_cells >= c has S<L
# (and c*_D vs D). min probed n_cells:
min_cells = min(rows[k]['n_cells'] for k in d)
max_cells = max(rows[k]['n_cells'] for k in d)
print(f"\nn_cells range over all 40 nets: {min_cells}–{max_cells} (report 6–16)")
def crossover(cmp_fn):
    for c in range(min_cells, max_cells + 1):
        if all(cmp_fn(k) for k in d if rows[k]['n_cells'] >= c):
            return c
    return None
c_star = crossover(lambda k: rows[k]['mean_S'] < rows[k]['mean_L'])
c_starD = crossover(lambda k: rows[k]['mean_S'] < rows[k]['mean_D'])
print(f"c* (vs L) = {c_star}; c*_D (vs D) = {c_starD} (report c* = c*_D = 6)")

# --- red/green, Q*, storage ---
rg = [rows[k]['redgreen'] for k in d if rows[k]['redgreen'] is not None]
print(f"\nred/green: min {min(rg)}, mean {mean(rg):.1f} (report >= 154, mean 349.5)")
Qp = [F(d[k]['Qstar']) for k in prim]
print(f"Q* primary (JSON Qstar): min {float(min(Qp)):.0f} max {float(max(Qp)):.0f} median {float(median(Qp)):.0f} (report 51–225, median 116)")
Areg = [F(d[k]['bytesA_x_region']) for k in prim]
Breg = [F(d[k]['bytesB_x_region']) for k in prim]
print(f"storage A/bytes_region primary: {float(min(Areg)):.2f}–{float(max(Areg)):.2f} (report 0.99–1.97)")
print(f"storage B/bytes_region primary: {float(min(Breg)):.2f}–{float(max(Breg)):.2f} (report 1.14–2.26)")
Acells = [F(d[k]['bytesA_x_cellsrep']) for k in prim]
print(f"storage A/bytes_cells primary: {float(min(Acells)):.2f}–{float(max(Acells)):.2f} (report 0.50–2.53)")
# build ops ranges (primary)
bo = [d[k]['build_ops'] for k in prim]
bo_all = [d[k]['build_ops'] for k in d]
print(f"build ops primary range {min(bo)}–{max(bo)}; all-40 range {min(bo_all)}–{max(bo_all)} (report primary 597–1,593; all 597–5,713)")
# B-vs-A op delta (report: within −2.4..+1.9, mean −0.73)
deltas = [F(d[k]['mean_B']) - F(d[k]['mean_S']) for k in d]
print(f"B−A mean-op delta: min {float(min(deltas)):.2f} max {float(max(deltas)):.2f} mean {float(mean(deltas)):.2f} (report −2.4..+1.9, −0.73)")
# G1 fields sanity: mismatches zero everywhere
g1 = set()
for k in d:
    g = d[k]['g1_pass1']
    g1.add(json.dumps(g, sort_keys=True))
print("distinct g1_pass1 records:", len(g1), "— sample:", list(g1)[0][:220])

