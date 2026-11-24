#!/usr/bin/env python3
# λ199 (unit 215) — W15-B SE-BL-CORPUS-PRICE executor: SE-BL's corpus-side
# per-cell WIT-MIN price over the λ109 junction-step corpus (the 826 stored
# junction steps at their ADMISSION boxes).
#
# THE WRITE-FIRST MANDATE IS DISCHARGED: the frozen skeleton in
# audits/lambda199-sebl-corpus-price/report.md was committed (9d3b9bf) and
# PUSHED BEFORE this probe ran. The bars are frozen VERBATIM there (§2);
# the freeze-time pins + the M=6 dated discrepancy note + the two declared
# readings are frozen at §3; the F1 anchors at §5; the riders at §6.
#
# Provenance (dated 2026-11-22; every copied block carries its source pin):
#   - deser/params_equal/pc/ser/sigma/f_eval/kink_lines/box_lines/line_point/
#     arrangement_vertices/w_corner/wit_min/mismatches/_dedup/_in_box/
#     input_relabel/EDGE constants/se_bl: COPIED VERBATIM from λ193
#     probe_l193.py l.124-321 (its own provenance chain: λ109/λ151/λ142 via
#     λ187; the λ193-dated edge-sign erratum's CORRECTED convention carried).
#   - _load/mk_net/certified_M: COPIED VERBATIM from λ187 probe_l187.py
#     l.105-113, l.209-228 (the fd27 read-only importlib-direct route; the
#     λ109 atlas_census.py certified_box lineage; cached per net).
#   - step_box (tier 2 -> 2; tier 4 -> 4; tier C -> certified_M(before-net))
#     + the chained enumeration: COPIED VERBATIM from λ187 probe_l187.py
#     l.497-506, l.708-713 (the λ151/λ187 corpus-battery convention,
#     byte-matched lineage).
#   - NEW λ199 code: the corpus SE-BL pass, the both-ways bar read, the
#     per-chain PRIMARY co-read, the medians, the per-M stats, the F1
#     anchor asserts. Every verdict re-derived by the copied code or by NEW
#     code below.
#
# F1/F3 discipline: exact integer/Fraction arithmetic in EVERY bar-decision
# path; floats appear ONLY in display means over integer byte sums and
# timing records. probe_l193.py/probe_l187.py NEVER imported (closed lanes,
# read-only joins at the JSON-record level only); probe_pair87.py NEVER
# imported (asserted at run end). Read-only outside this lane's outdir;
# frozen artifacts read-only. NO net builds anywhere in this route: the
# stored b/a tuples are deserialized; certified_M evaluates the frozen
# certified-box machinery on stored parameters (the read-only lineage route).
#
# The persistent cost ledger (l199-cost.json) lives in OUTD (the wrapper
# re-run uses its OWN outdir — structural cost-ledger isolation, §8).

import argparse, hashlib, importlib.util, json, os, sys, time
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
LANE = ROOT + "/audits/lambda199-sebl-corpus-price"
L109 = ROOT + "/audits/lambda109-gauge-orbit-atlas/results.json"
L136REC = ROOT + "/audits/lambda136-pair87-anatomy/results-l136.json"
L151REC = ROOT + "/audits/lambda151-chain-witness/results-l151.json"
L187REC = ROOT + "/audits/lambda187-trajectory-witness/results-l187.json"
L193REC = ROOT + "/audits/lambda193-rung-lemma/results-l193.json"

T0 = time.time()
def CPU(): return time.process_time()

parser = argparse.ArgumentParser()
parser.add_argument("--outdir", default=LANE,
                    help="this run's output directory (the wrapper re-run "
                         "uses its OWN — structural cost-ledger isolation)")
args = parser.parse_args()
OUTD = args.outdir
os.makedirs(OUTD, exist_ok=True)
COSTF = OUTD + "/l199-cost.json"

def cost_mark(stage, done=False):
    entry = {"stage": stage, "cpu_s": round(CPU(), 3),
             "wall_s": round(time.time() - T0, 3), "done": done}
    with open(COSTF + ".tmp", "w") as f:
        json.dump({"runs": [entry]}, f)
    os.replace(COSTF + ".tmp", COSTF)

cost_mark("registered-run" if OUTD == LANE else "wrapper-rerun", False)

out_lines = []
def P(*a):
    s = " ".join(str(x) for x in a)
    out_lines.append(s)
    print(s, flush=True)

def frac_str(q):
    return f"{q.numerator}/{q.denominator}"

RESULTS = {"meta": {"date": "2026-11-22", "lane": "lambda199-sebl-corpus-price"}}
def save():
    RESULTS["meta"]["seconds"] = time.time() - T0
    RESULTS["meta"]["cpu_seconds"] = CPU()
    tmp = OUTD + "/results-l199.json.tmp"
    with open(tmp, "w") as f:
        json.dump(RESULTS, f, default=str, indent=1, sort_keys=True)
    os.replace(tmp, OUTD + "/results-l199.json")

# ---- copied verbatim from λ187 probe_l187.py l.105-113 (_load) ----
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

fd27 = _load("fd27_l199", ROOT + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
tropics = fd27.reps.tropics
P(f"[t+{time.time()-T0:.1f}s] fd27 machinery loaded read-only (rp/tropics)")

# ---- copied verbatim from λ193 probe_l193.py l.124-321 (machinery) ----
def deser(s):
    def conv(o):
        if isinstance(o, list):
            return [conv(x) for x in o]
        return F(o)
    return tuple(conv(json.loads(s)))

def params_equal(p1, p2):
    if isinstance(p1, list) or isinstance(p2, list):
        return (isinstance(p1, list) and isinstance(p2, list)
                and len(p1) == len(p2)
                and all(params_equal(a, b) for a, b in zip(p1, p2)))
    if isinstance(p1, tuple) or isinstance(p2, tuple):
        return (isinstance(p1, tuple) and isinstance(p2, tuple)
                and len(p1) == len(p2)
                and all(params_equal(a, b) for a, b in zip(p1, p2)))
    return p1 == p2

def pc(p):
    W1, b1, W2, b2, outw = p
    return [[[x for x in r] for r in W1], [x for x in b1],
            [[x for x in r] for r in W2], [x for x in b2], [x for x in outw]]

def ser(p):
    return json.dumps([list(x) if not isinstance(x, list) else x for x in p], default=str)

def sigma(z):
    return z if z > 0 else F(0)

def f_eval(p, x):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[i][0] * x[0] + W1[i][1] * x[1] + b1[i]) for i in range(2)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]

def kink_lines(p):
    W1, b1, W2, b2, outw = p
    lines = []
    for i in range(2):
        a1, a2 = W1[i]
        if (a1, a2) != (0, 0):
            lines.append((a1, a2, b1[i]))
    for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
        for j in range(2):
            ae0 = ae1 = F(0)
            c = b2[j]
            for i in range(2):
                if s[i]:
                    ae0 += W2[j][i] * W1[i][0]
                    ae1 += W2[j][i] * W1[i][1]
                    c += W2[j][i] * b1[i]
            if (ae0, ae1) != (0, 0):
                lines.append((ae0, ae1, c))
    return lines

def box_lines(L):
    return [(F(1), F(0), L), (F(-1), F(0), L),
            (F(0), F(1), L), (F(0), F(-1), L)]

def line_point(p1, p2):
    (a1, b1, c1), (a2, b2, c2) = p1, p2
    det = a1 * b2 - a2 * b1
    if det == 0: return None
    return ((b1 * c2 - b2 * c1) / det, (a2 * c1 - a1 * c2) / det)

def arrangement_vertices(lines, L):
    from itertools import combinations
    pts = []
    seen = set()
    all_lines = list(lines) + box_lines(L)
    for a, b in combinations(all_lines, 2):
        pt = line_point(a, b)
        if pt is None:
            continue
        if abs(pt[0]) > L or abs(pt[1]) > L:
            continue
        if pt in seen:
            continue
        seen.add(pt)
        pts.append(pt)
    return pts

def w_corner(M):
    return [(M, M), (M, -M), (-M, M), (-M, -M)]

def w_vert(pA, pB, M):
    return arrangement_vertices(kink_lines(pA) + kink_lines(pB), M)

def wit_min(W, vals):
    k = len(W)
    total = sum(len(str(x)) + len(str(y)) + len(str(v))
                for (x, y), v in zip(W, vals)) + 2 * k
    if k > 1:
        total += k - 1
    return total

def mismatches(pA, pB, W):
    bad = [(p, f_eval(pA, p), f_eval(pB, p)) for p in W
           if f_eval(pA, p) != f_eval(pB, p)]
    return len(bad), bad

def _dedup(pts):
    seen = set(); out = []
    for p in pts:
        if p not in seen:
            seen.add(p); out.append(p)
    return out

def _in_box(pt, M):
    return abs(pt[0]) <= M and abs(pt[1]) <= M

def input_relabel(p):
    W1, b1, W2, b2, outw = pc(p)
    W1s = [[r[1], r[0]] for r in W1]
    return tuple(deser(ser((W1s, b1, W2, b2, outw))))

BOTTOM = (F(0), F(1))    # the box line (0,1,M): y + M = 0 (y = -M)  [λ193 CORRECTED]
LEFT = (F(1), F(0))      # the box line (1,0,M): x + M = 0 (x = -M)  [λ193 CORRECTED]

def se_bl(pB, pA, M, edges=(BOTTOM, LEFT)):
    """SE-BL (𝒟 member, λ193 skeleton P9 SP-1; divergence-blind public rule):
    the union kink lines' in-box intersections with the DECLARED edge set
    only, + the shared corner floor. Edge sub-selections are pure box
    geometry (B5). COPIED VERBATIM from probe_l193.py l.308-321."""
    lines = list(dict.fromkeys(kink_lines(pB) + kink_lines(pA)))
    els = [(a, b, M) for (a, b) in edges]
    pts = []
    for ln in lines:
        for e in els:
            pt = line_point(ln, e)
            if pt is not None and _in_box(pt, M):
                pts.append(pt)
    return _dedup(pts) + [p for p in w_corner(M) if p not in set(pts)]

# ---- copied verbatim from λ187 probe_l187.py l.209-228 (mk_net/certified_M) ----
def mk_net(p):
    W1, b1, W2, b2, outw = pc(p)
    return rp.Net([2, 2, 2, 1],
                  [(([[F(x) for x in r] for r in W1], [F(x) for x in b1])),
                   (([[F(x) for x in r] for r in W2], [F(x) for x in b2])),
                   (([[F(x) for x in outw]], [F(0)]))])

_Mc_cache = {}
def certified_M(p):
    s = ser(p)
    if s not in _Mc_cache:
        _Mc_cache[s] = tropics.certified_box(mk_net(p))[1]
    return _Mc_cache[s]

# ---- copied verbatim from λ187 probe_l187.py l.708-713 (step_box) ----
def step_box(q, pB):
    t = q["chain_tier"]
    if t == "2": return F(2)
    if t == "4": return F(4)
    if t == "C": return certified_M(pB)
    raise ValueError(t)

# =====================================================================
# PHASE 0 — substrate load + F1 byte-exact anchors (any divergence KILLs)
# =====================================================================
P(f"[t+{time.time()-T0:.1f}s] PHASE 0: substrate + F1 anchors")

l109 = json.load(open(L109))
l136 = json.load(open(L136REC))["F2"]
l151 = json.load(open(L151REC))
l187 = json.load(open(L187REC))
l193 = json.load(open(L193REC))

pairs = l109["pairs"]
chained = [q for q in pairs if q.get("chain")]
from collections import Counter
tier_count = dict(Counter(q["chain_tier"] for q in chained))

# F1-a: the corpus shape anchors (λ187/λ193-verified constants)
f1 = {}
assert len(chained) == 70, len(chained)
assert tier_count == {"2": 38, "C": 31, "4": 1}, tier_count
assert all(q["l78_exactly_equal"] for q in chained)
f1["chained_70"] = True
f1["tiers"] = tier_count

# F1-b: CH-MIN constants byte-matched vs the λ187 record (P6/P8 idiom:
# NOT re-derived — no corpus CH-MIN pass; UNADJUDICATED-FLAGGED carried)
assert l187["substrate"]["ch_min"] == {"sum": 8386, "mean": "599/5"}
SUM_MIN, MEAN_MIN = 8386, F(599, 5)
PRIMARY_THRESHOLD = 4 * MEAN_MIN            # 2396/5 B per chain
f1["ch_min_constants_bytematch"] = True
P(f"CH-MIN constants byte-matched vs results-l187.json: sum {SUM_MIN} B, "
  f"mean {frac_str(MEAN_MIN)} (λ142 UNADJUDICATED-FLAGGED, carried); "
  f"PRIMARY threshold {frac_str(PRIMARY_THRESHOLD)} B/chain")

# F1-c: the λ193 SE-BL 10-cell table reproduced BYTE-EXACTLY (this lane's
# copied se_bl/wit_min/mismatches machinery vs the registered record)
p87_rep = tuple(deser(l136["census_params_rep"]))
p87_vs = tuple(deser(l136["census_params_vs"]))
p87_rep_s = input_relabel(p87_rep)
p87_vs_s = input_relabel(p87_vs)
LADDER = [F(13, 4), F(15, 4), F(4), F(9, 2), F(6)]
MEMBERS = {"p87": (p87_rep, p87_vs), "p87_swap": (p87_rep_s, p87_vs_s)}
se_bl_cells_mine = {}
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        W = se_bl(pX, pY, M)
        cset = set(w_corner(M))
        k_move = sum(1 for p in W if p not in cset)
        mm, bad = mismatches(pX, pY, W)
        vals = [f_eval(pX, p) for p in W]
        wb = wit_min(W, vals)
        se_bl_cells_mine[f"{mem}@{M}"] = {
            "k": len(W), "k_move": k_move, "mism": mm,
            "catching": [[[str(c) for c in p], str(va), str(vb),
                          "corner" if p in cset else "move"]
                         for (p, va, vb) in bad],
            "wit_min": wb, "budget_co": 112,
            "within_budget_co": wb <= 112}
ref_cells = l193["obligation_i"]["se_bl_cells"]
assert set(se_bl_cells_mine) == set(ref_cells), "F1 KILL: cell key set"
cell_mism = [k for k in se_bl_cells_mine if se_bl_cells_mine[k] != ref_cells[k]]
assert cell_mism == [], ("F1 KILL: se_bl_cells diverge", cell_mism)
f1["se_bl_cells_bytematch"] = True
wit_range = sorted(set(ref_cells[k]["wit_min"] for k in ref_cells))
P(f"F1-c: the λ193 SE-BL 10-cell table reproduced BYTE-EXACTLY "
  f"(wit_min range {wit_range[0]}–{wit_range[-1]} B; the machinery is "
  f"verified identical before any corpus arithmetic)")

# F1-d: the per-step box census byte-matched vs the λ151 registered boxes
# arrays (70/70 rows — the skeleton §3 pin re-asserted in the registered run)
rows151 = l151["l1"]["rows"]
assert len(rows151) == 70
box_mism_rows = 0
all_boxes_mine = []
for row in rows151:
    q = [x for x in chained if x["i"] == row["pair"]][0]
    mine = [str(step_box(q, deser(st["b"]))) for st in q["chain"]]
    if mine != row["boxes"]:
        box_mism_rows += 1
    all_boxes_mine.extend(mine)
assert box_mism_rows == 0, ("F1 KILL: box census diverges", box_mism_rows)
f1["box_census_bytematch_rows"] = f"70/70"
P(f"F1-d: per-step box census byte-matched vs the λ151 registered boxes "
  f"arrays 70/70 rows / {len(all_boxes_mine)} steps")

# F1-e: the λ151 L1 aggregate anchors (k_vert stats over the same route)
kv = []
for q in chained:
    for st in q["chain"]:
        pB = deser(st["b"]); pA = deser(st["a"])
        M = step_box(q, pB)
        kv.append(len(w_vert(pA, pB, M)))
assert (min(kv), sum(kv), max(kv)) == (4, 7730, 18), (min(kv), sum(kv), max(kv))
assert l151["l1"]["n_steps"] == len(kv) == 826
f1["l1_k_vert_stats"] = {"min": 4, "sum": 7730, "max": 18}
P(f"F1-e: λ151 L1 anchors reproduced (n_steps 826; k_vert min/sum/max "
  f"4/7730/18)")
RESULTS["f1"] = f1
save()

# =====================================================================
# PHASE 1 — THE REGISTERED CORPUS PASS: SE-BL per-cell WIT-MIN price over
# the 826 stored junction steps at their ADMISSION boxes (skeleton §2/§8)
# =====================================================================
P(f"[t+{time.time()-T0:.1f}s] PHASE 1: the corpus SE-BL pass (826 cells)")

BUDGET = 112            # the λ193 pin: 4 x 28 B co-report budget per cell
cells = []
M_census = Counter()
for q in chained:
    for si, st in enumerate(q["chain"]):
        pB = deser(st["b"]); pA = deser(st["a"])
        M = step_box(q, pB)
        W = se_bl(pB, pA, M)
        cset = set(w_corner(M))
        k_move = sum(1 for p in W if p not in cset)
        mm, _ = mismatches(pB, pA, W)
        vals = [f_eval(pB, p) for p in W]
        wb = wit_min(W, vals)
        cells.append({"pair": q["i"], "step": si, "tier": q["chain_tier"],
                      "move": st["t"], "M": str(M), "k": len(W),
                      "k_move": k_move, "mism": mm, "wit_min": wb,
                      "over_112": wb > BUDGET})
        M_census[str(M)] += 1
assert len(cells) == 826, len(cells)
P(f"corpus pass complete: {len(cells)} cells; "
  f"wit_min min/max {min(c['wit_min'] for c in cells)}/"
  f"{max(c['wit_min'] for c in cells)} B; "
  f"cells > 112 B: {sum(1 for c in cells if c['over_112'])}")

# the M census re-asserted (the skeleton §3 pin, in-run)
assert dict(M_census) == {"2": 484, "5/2": 11, "11/4": 3, "3": 51, "13/4": 2,
                          "7/2": 1, "11/3": 1, "15/4": 37, "4": 106, "9/2": 31,
                          "5": 26, "16/3": 6, "23/4": 1, "6": 24, "25/4": 2,
                          "13/2": 2, "7": 9, "23/3": 2, "9": 1, "19/2": 1,
                          "11": 25}, dict(M_census)

# =====================================================================
# PHASE 2 — THE BAR READ BOTH WAYS + the report-only items (skeleton §3/§8)
# =====================================================================
P(f"[t+{time.time()-T0:.1f}s] PHASE 2: the both-ways bar read + report-only")

def median_int(xs):
    xs = sorted(xs)
    n = len(xs)
    if n % 2:
        return F(xs[n // 2])
    return F(xs[n // 2 - 1] + xs[n // 2], 2)

m6_cells = [c for c in cells if c["M"] == "6"]
non_m6 = [c for c in cells if c["M"] != "6"]
assert len(m6_cells) == 24 and len(non_m6) == 802

def bar_read(cs, label):
    over = [c for c in cs if c["over_112"]]
    return {
        "reading": label,
        "n_cells": len(cs),
        "max_wit_min": max(c["wit_min"] for c in cs),
        "min_wit_min": min(c["wit_min"] for c in cs),
        "median_wit_min": frac_str(median_int([c["wit_min"] for c in cs])),
        "mean_wit_min": frac_str(F(sum(c["wit_min"] for c in cs), len(cs))),
        "n_over_112": len(over),
        "fires": len(over) > 0,
        "over_cells": [{"pair": c["pair"], "step": c["step"], "M": c["M"],
                        "wit_min": c["wit_min"], "k": c["k"],
                        "k_move": c["k_move"]} for c in over],
    }

bar1 = bar_read(cells, "READING-1 (as-stored governs: all 826 stored cells, "
                       "the 24 M=6 cells included)")
bar2 = bar_read(non_m6, "READING-2 (the drop governs: the 802 non-M=6 "
                        "stored cells bind; the 24 M=6 cells report-only)")
P(f"BAR READING-1 (all 826 stored cells): max {bar1['max_wit_min']} B, "
  f"median {bar1['median_wit_min']} B, over-112 {bar1['n_over_112']} -> "
  f"{'FIRES' if bar1['fires'] else 'DOES NOT FIRE'}")
P(f"BAR READING-2 (802 non-M=6 cells): max {bar2['max_wit_min']} B, "
  f"median {bar2['median_wit_min']} B, over-112 {bar2['n_over_112']} -> "
  f"{'FIRES' if bar2['fires'] else 'DOES NOT FIRE'}")
P(f"readings agree: {bar1['fires'] == bar2['fires']}")
P(f"M=6 cells (report-only under READING-2, binding under READING-1): "
  f"min/max {min(c['wit_min'] for c in m6_cells)}/"
  f"{max(c['wit_min'] for c in m6_cells)} B; over-112 "
  f"{sum(1 for c in m6_cells if c['over_112'])}/24")

# per-M stats (the reachable-M price profile)
per_M = {}
for m in sorted(set(c["M"] for c in cells), key=lambda s: F(s)):
    cs = [c for c in cells if c["M"] == m]
    per_M[m] = {"n": len(cs),
                "min": min(c["wit_min"] for c in cs),
                "max": max(c["wit_min"] for c in cs),
                "median": frac_str(median_int([c["wit_min"] for c in cs])),
                "n_over_112": sum(1 for c in cs if c["over_112"]),
                "k_move_min": min(c["k_move"] for c in cs),
                "k_move_max": max(c["k_move"] for c in cs)}
P("per-M price profile (M: n, min–max B, over-112):")
for m in per_M:
    d = per_M[m]
    P(f"  M={m}: n {d['n']}, {d['min']}–{d['max']} B (median {d['median']}), "
      f"over-112 {d['n_over_112']}, k_move {d['k_move_min']}–{d['k_move_max']}")

# the per-chain PRIMARY co-read (the λ187 fam_corpus idiom; REPORT-ONLY;
# λ142 CH-MIN UNADJUDICATED-FLAGGED carried; the drift falsifier stated)
chain_sums = []
ci = 0
for q in chained:
    s = 0
    n_st = len(q["chain"])
    for c in cells[ci:ci + n_st]:
        s += c["wit_min"]
    assert all(cc["pair"] == q["i"] for cc in cells[ci:ci + n_st])
    ci += n_st
    chain_sums.append(s)
assert ci == 826
corpus_sum = sum(chain_sums)
mean_chain = F(corpus_sum, 70)
primary = {
    "corpus_sum_B": corpus_sum,
    "mean_per_chain_B": frac_str(mean_chain),
    "mean_per_chain_display": float(mean_chain),
    "ratio_vs_chmin_sum": frac_str(F(corpus_sum, SUM_MIN)),
    "primary_threshold_B": frac_str(PRIMARY_THRESHOLD),
    "mean_within_primary": mean_chain <= PRIMARY_THRESHOLD,
    "chains_within_primary": sum(1 for s in chain_sums
                                 if F(s) <= PRIMARY_THRESHOLD),
    "chain_sum_min": min(chain_sums), "chain_sum_max": max(chain_sums),
    "rider": "λ142 CH-MIN UNADJUDATED-FLAGGED (the 599/5 mean and the "
             "2396/5 threshold descend from the λ142 CH-MIN table; the "
             "verdict is stated under the pinned convention ONLY)",
    "drift_falsifier": "any drift between the WIT-MIN per-cell read and "
                       "this CH-MIN-lineage per-chain co-read is a "
                       "comparability failure — reported, never absorbed; "
                       "the two conventions measure DIFFERENT serializations "
                       "(witness placements vs chain-step diffs) and are "
                       "co-reported, never equated",
}
P(f"PRIMARY co-read (REPORT-ONLY): corpus sum {corpus_sum} B; mean "
  f"{frac_str(mean_chain)} ≈ {float(mean_chain):.2f} B/chain vs threshold "
  f"{frac_str(PRIMARY_THRESHOLD)} ≈ {float(PRIMARY_THRESHOLD):.1f} B/chain "
  f"(λ142 UNADJUDICATED-FLAGGED); ratio vs CH-MIN sum "
  f"{frac_str(F(corpus_sum, SUM_MIN))} ≈ {float(F(corpus_sum, SUM_MIN)):.4f}x; "
  f"chains within {sum(1 for s in chain_sums if F(s) <= PRIMARY_THRESHOLD)}/70")

# the corpus-mismatch column (report-only completeness datum)
corpus_mism = sum(c["mism"] for c in cells)
P(f"corpus mismatch column (report-only): SE-BL corpus mismatches "
  f"{corpus_mism} over 826 cells (the λ193 10/10 class datum's corpus "
  f"analog; B4b silence inherited per λ193 P8 — every stored step is "
  f"f-equal on its whole admission box, so 0 expected)")

# surprises (declared detection: any cell whose price exceeds the λ193
# observed band 87–150 B/cell, or k_move >= 14, recorded never silent)
surprises = {
    "cells_outside_l193_band": [{"pair": c["pair"], "step": c["step"],
                                 "M": c["M"], "wit_min": c["wit_min"]}
                                for c in cells if not (87 <= c["wit_min"] <= 150)],
    "cells_k_move_ge_14": sum(1 for c in cells if c["k_move"] >= 14),
    "cells_mism_gt_0": sum(1 for c in cells if c["mism"] > 0),
}
P(f"surprises: {len(surprises['cells_outside_l193_band'])} cells outside "
  f"the λ193 band 87–150 B; k_move ≥ 14 on {surprises['cells_k_move_ge_14']} "
  f"cells; mism > 0 on {surprises['cells_mism_gt_0']} cells")

RESULTS["pins"] = {
    "cell_count": 826,
    "chained_pairs": 70,
    "tiers": tier_count,
    "M_census": dict(sorted(M_census.items(), key=lambda kv: F(kv[0]))),
    "median_M": "2",
    "m6_cells": 24,
    "m6_pairs": sorted(set(c["pair"] for c in m6_cells)),
    "discrepancy_note": "the amendment's 'M=6 arm DROPPED as unreachable' "
                        "premise is measured FALSE on the λ109 substrate "
                        "(24 stored cells at M=6, byte-verified vs the λ151 "
                        "registered boxes arrays); skeleton §3 dated note",
}
RESULTS["cells"] = cells
RESULTS["bar"] = {"reading_1": bar1, "reading_2": bar2,
                  "readings_agree": bar1["fires"] == bar2["fires"],
                  "budget_B": BUDGET}
RESULTS["per_M"] = per_M
RESULTS["m6_report_only"] = {
    "cells": [{"pair": c["pair"], "step": c["step"], "M": c["M"],
               "wit_min": c["wit_min"], "k": c["k"], "k_move": c["k_move"],
               "mism": c["mism"]} for c in m6_cells],
    "note": "M=6 corpus datum (contra the amendment's premise); promoting "
            "into any binding clause requires its own dated register "
            "surface per the amendment's own clause — this layer records "
            "the datum, creates no surface",
}
RESULTS["primary_coread"] = primary
RESULTS["corpus_mismatches"] = corpus_mism
RESULTS["surprises"] = surprises
save()

# hygiene assertions at run end
for mod in list(sys.modules):
    assert "probe_l193" not in mod and "probe_l187" not in mod \
        and "probe_pair87" not in mod, mod
cost_mark("registered-run" if OUTD == LANE else "wrapper-rerun", True)
with open(OUTD + "/run-output-l199.txt", "w") as f:
    f.write("\n".join(out_lines) + "\n")
P(f"[t+{time.time()-T0:.1f}s] DONE — results-l199.json + l199-cost.json "
  f"written to {OUTD}; cpu {CPU():.3f}s")
