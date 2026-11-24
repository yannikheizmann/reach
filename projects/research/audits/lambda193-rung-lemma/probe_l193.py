#!/usr/bin/env python3
# λ193 (unit 209) — W14-D RUNG-LEMMA executor: the scoped lower-bound lemma
# the λ187 firing opened (the register §2 W14-D object), attempted at the
# frozen L0 scope (skeleton §4 P1–P9, committed bec5c59 BEFORE this probe ran).
#
# Provenance (dated 2026-11-22; every copied block carries its source pin):
#   - lcg/make_net/net_n/deser/params_equal: COPIED VERBATIM from λ142
#     cca_dedup.py l.405-456 via λ187 probe_l187.py l.120-165 (importlib-free;
#     the pure-Fraction generator + serialize/compare idiom).
#   - flatten_params/junction_move_bytes: COPIED VERBATIM from λ142
#     cca_dedup.py l.500-535 via λ187 probe_l187.py l.167-190 (the frozen
#     CH-MIN convention; the UNADJUDICATED-FLAGGED λ142 table carried — the
#     budget constant's flag RESTATED at every use below).
#   - line_point/pc/ser/sigma/f_eval/kink_lines/box_lines/arrangement_vertices:
#     COPIED VERBATIM from λ109 atlas_census.py l.98-102, l.127-153, l.165-220
#     via λ187 probe_l187.py l.192-247 (the E3 engine).
#   - w_corner/wit_min/mismatches: COPIED VERBATIM from λ151 probe_l151.py
#     l.254-303 via λ187 probe_l187.py l.250-303 (the frozen λ151 family +
#     WIT-MIN byte conventions).
#   - input_relabel: COPIED VERBATIM from λ187 probe_l187.py l.543-551.
#   - ma1_medge + its interior (the footprint construction): COPIED VERBATIM
#     from λ187 probe_l187.py l.323-356 (§4 MA-1 + the _dedup/_in_box helpers).
#   - NEW λ193 code: the footprint enumeration + pairwise cover checks; the
#     SE-BL edge-restricted sub-family (skeleton P9 SP-1); the byte-min probe
#     (P9 SP-2); the register-parenthetical candidate aggregates (P5); the
#     F1 byte-exact asserts vs results-l187.json; the bar booleans.
#
# MACHINERY SCOPE (skeleton P6, binding): NO fd27/λ142-executor import; the
# certified-box machinery not touched (the M anchors byte-matched against the
# λ187 record instead); probe_pair87.py NEVER imported (pair-87 params are
# taken from the frozen JSON records only — results-l136.json F2 fields +
# the λ105 census, both byte-matched) → the λ136 five-step wrapper is NOT
# triggered; NO corpus re-run (skeleton P8: the B4 silence inherited from the
# adjudicated W-VERT decision-procedure pass; corpus constants byte-matched,
# never re-derived). probe_l187.py itself never imported (closed lane,
# read-only join).
#
# F1/F3 discipline: exact integer/Fraction arithmetic in EVERY bar-decision
# path; floats display-only over integer byte sums. Read-only outside this
# lane's outdir; frozen artifacts read-only.
#
# The persistent cost ledger (l193-cost.json) lives in OUTD (the wrapper
# re-run uses its OWN outdir — structural isolation).

import argparse, json, os, time
from fractions import Fraction as F
from itertools import combinations

ROOT = "/Users/yannikheizmann/github/research"
LANE = ROOT + "/audits/lambda193-rung-lemma"
L136REC = ROOT + "/audits/lambda136-pair87-anatomy/results-l136.json"
L187REC = ROOT + "/audits/lambda187-trajectory-witness/results-l187.json"
L109 = ROOT + "/audits/lambda109-gauge-orbit-atlas/results.json"
CENSUS = ROOT + "/audits/lambda105-census-base-rate/census-records.jsonl"

T0 = time.time()
def CPU(): return time.process_time()

parser = argparse.ArgumentParser()
parser.add_argument("--outdir", default=LANE,
                    help="this run's output directory (the wrapper re-run "
                         "uses its OWN — structural cost-ledger isolation)")
args = parser.parse_args()
OUTD = args.outdir
os.makedirs(OUTD, exist_ok=True)
COSTF = OUTD + "/l193-cost.json"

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

RESULTS = {"meta": {"date": "2026-11-22", "lane": "lambda193-rung-lemma"}}
def save():
    RESULTS["meta"]["seconds"] = time.time() - T0
    RESULTS["meta"]["cpu_seconds"] = CPU()
    tmp = OUTD + "/results-l193.json.tmp"
    with open(tmp, "w") as f:
        json.dump(RESULTS, f, default=str, indent=1, sort_keys=True)
    os.replace(tmp, OUTD + "/results-l193.json")

# ---- copied verbatim from λ142 cca_dedup.py l.405-456 (via λ187) ----
def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def make_net(g):
    def v(): return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    import json as _json
    class _Net:
        pass
    # NOTE: the λ142 generator materializes rp.Net objects; for THIS lane only
    # the parameter tuples matter (net_to_params), so the pure generator below
    # reproduces the 14 slots directly and the rp.Net construction is skipped
    # (skeleton P6: no fd27 import). The byte-anchored asserts compare the
    # FLATTENED 14-slot tuples against the stored chain steps.
    return {"W1": W1, "b1": b1, "W2": W2, "b2": b2, "outw": outw}

def net_n(seed, n):
    g = lcg(seed)
    net = None
    for i in range(1, n + 1):
        net = make_net(g)
    return net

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

def net_params(net):
    return (net["W1"], net["b1"], net["W2"], net["b2"], net["outw"])

# ---- copied verbatim from λ142 cca_dedup.py l.500-535 (CH-MIN) via λ187 ----
def flatten_params(p):
    W1, b1, W2, b2, outw = p
    flat = [x for r in W1 for x in r] + list(b1) \
         + [x for r in W2 for x in r] + list(b2) + list(outw)
    assert len(flat) == 14, len(flat)
    return flat

def junction_move_bytes(pB, pA):
    """CH-MIN serialization of the single-step move pB -> pA (no joiners).
    The λ142 CH-MIN convention — UNADJUDICATED-FLAGGED substrate; the budget
    constant below descends from it and carries the flag."""
    b = flatten_params(pB); a = flatten_params(pA)
    changed = [(i, a[i]) for i in range(14) if a[i] != b[i]]
    assert changed, "junction changes nothing"
    return sum(1 + len(str(v)) for _, v in changed) + (len(changed) - 1)

# ---- copied verbatim from λ109 atlas_census.py (via λ187) ----
def line_point(p1, p2):
    (a1, b1, c1), (a2, b2, c2) = p1, p2
    det = a1 * b2 - a2 * b1
    if det == 0: return None
    return ((b1 * c2 - b2 * c1) / det, (a2 * c1 - a1 * c2) / det)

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

def arrangement_vertices(lines, L):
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

# ---- copied verbatim from λ151 probe_l151.py l.254-303 (via λ187) ----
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

# ---- copied verbatim from λ187 probe_l187.py l.323-356 (§4 MA-1) ----
def _dedup(pts):
    seen = set(); out = []
    for p in pts:
        if p not in seen:
            seen.add(p); out.append(p)
    return out

def _in_box(pt, M):
    return abs(pt[0]) <= M and abs(pt[1]) <= M

def ma1_medge(pB, pA, M):
    """MA-1 M-EDGE (λ187 §4, VERBATIM): in-box intersections of the move's
    kink lines (kink(b) U kink(a), deduped as the move's footprint) with the
    4 box boundary lines, + the corner floor."""
    lines = list(dict.fromkeys(kink_lines(pB) + kink_lines(pA)))
    pts = []
    for ln in lines:
        for e in box_lines(M):
            pt = line_point(ln, e)
            if pt is not None and _in_box(pt, M):
                pts.append(pt)
    return _dedup(pts) + [p for p in w_corner(M) if p not in set(pts)]

def ma1_move_pts(pB, pA, M):
    """The move-anchored component of MA-1 (the skeleton §4 P2 footprint):
    the deduped in-box line-by-edge intersections, BEFORE the corner floor.
    Verbatim semantics of ma1_medge's interior (same iteration order)."""
    lines = list(dict.fromkeys(kink_lines(pB) + kink_lines(pA)))
    pts = []
    for ln in lines:
        for e in box_lines(M):
            pt = line_point(ln, e)
            if pt is not None and _in_box(pt, M):
                pts.append(pt)
    return lines, _dedup(pts)

# ---- copied verbatim from λ187 probe_l187.py l.543-551 ----
def input_relabel(p):
    W1, b1, W2, b2, outw = pc(p)
    W1s = [[r[1], r[0]] for r in W1]
    return tuple(deser(ser((W1s, b1, W2, b2, outw))))

# ---- NEW λ193: the SE-BL edge-restricted sub-family (skeleton P9 SP-1) ----
# EDGE CONVENTION (the λ109/λ151 line convention: the triple (a, b, c) is
# the line a*x + b*y + c = 0 — line_point solves that system; box_lines(L)
# therefore labels: (1,0,L): x + L = 0 = the LEFT edge; (-1,0,L): x = L =
# RIGHT; (0,1,L): y + L = 0 = the BOTTOM edge; (0,-1,L): y = L = TOP.
# ERRATUM (recorded never silent): the first registered attempt INVERTED
# this sign convention in the λ193 NEW edge labels (EDGE_OF mapped (0,1)->top
# etc.), which mislabeled the exit map and implemented SE-BL on the TOP+RIGHT
# pair — the exact complement of the class's load-bearing exits (0/10, a
# coherent but wrong-edge measurement); the copied machinery (ma1_medge,
# mismatches, wit_min, f_eval, the F1 byte-exact asserts) was UNAFFECTED
# (sign-label-free). Diagnosed at the results layer PRE-COMMIT from the
# load-bearing witness (17/16, -13/4) lying on y = -M; corrected here; the
# registered record re-run IN FULL (the λ185 defect-run-charge precedent).
EDGE_OF = {(F(1), F(0)): "left", (F(-1), F(0)): "right",
           (F(0), F(1)): "bottom", (F(0), F(-1)): "top"}
BOTTOM = (F(0), F(1))    # the box line (0,1,M): y + M = 0 (y = -M)
LEFT = (F(1), F(0))     # the box line (1,0,M): x + M = 0 (x = -M)

def se_bl(pB, pA, M, edges=(BOTTOM, LEFT)):
    """SE-BL (𝒟 member, skeleton P9 SP-1; divergence-blind public rule):
    the union kink lines' in-box intersections with the DECLARED edge set
    only, + the shared corner floor. Edge sub-selections are pure box
    geometry (B5)."""
    lines = list(dict.fromkeys(kink_lines(pB) + kink_lines(pA)))
    els = [(a, b, M) for (a, b) in edges]
    pts = []
    for ln in lines:
        for e in els:
            pt = line_point(ln, e)
            if pt is not None and _in_box(pt, M):
                pts.append(pt)
    return _dedup(pts) + [p for p in w_corner(M) if p not in set(pts)]

# =====================================================================
# PHASE 0 — substrate assembly + F1 byte-exact anchors (vs results-l187.json)
# =====================================================================
P(f"[t+{time.time()-T0:.1f}s] PHASE 0: substrate assembly + F1 anchors")
l187 = json.load(open(L187REC))
l109 = json.load(open(L109))
pairs = l109["pairs"]
chained = [q for q in pairs if q.get("chain")]
assert len(chained) == 70, len(chained)
assert all(q["l78_exactly_equal"] for q in chained)
from collections import Counter
tier_count = dict(Counter(q["chain_tier"] for q in chained))
assert tier_count == {"2": 38, "C": 31, "4": 1}, tier_count

# corpus CH-MIN constants: byte-matched against the λ187 record (P6/P8: NOT
# re-derived — no corpus pass; UNADJUDICATED-FLAGGED carried, skeleton §6)
assert l187["substrate"]["n_chains"] == 70
assert l187["substrate"]["ch_min"] == {"sum": 8386, "mean": "599/5"}
SUM_MIN, MEAN_MIN = 8386, F(599, 5)
PRIMARY_THRESHOLD = 4 * MEAN_MIN            # 2396/5 B per chain
P(f"CH-MIN constants byte-matched vs results-l187.json: sum {SUM_MIN} B, "
  f"mean {frac_str(MEAN_MIN)} (λ142 UNADJUDICATED-FLAGGED, carried); "
  f"PRIMARY threshold {frac_str(PRIMARY_THRESHOLD)} B/chain")

# pair-16 anchors (the λ187 pattern; NO certified_M recompute — the M anchor
# byte-matched vs the record per skeleton P6)
SEED_OF = {"frozen-sub": 20261120, "fresh": 20261122}
p16 = [q for q in chained if q["i"] == 16][0]
ch16 = p16["chain"]
rep16 = net_params(net_n(SEED_OF[p16["rep"][0]], p16["rep"][1]))
vs16 = net_params(net_n(SEED_OF[p16["vs"][0]], p16["vs"][1]))
assert params_equal(deser(ch16[0]["b"]), rep16), "pair-16 rep endpoint"
assert params_equal(deser(ch16[-1]["a"]), vs16), "pair-16 vs endpoint"
disc = [k for k in range(len(ch16) - 1)
        if not params_equal(deser(ch16[k]["a"]), deser(ch16[k + 1]["b"]))]
assert disc == [7], disc
A16 = deser(ch16[7]["a"]); B16 = deser(ch16[8]["b"])
assert not params_equal(A16, B16)
assert l187["substrate"]["pair16"]["M_rep"] == "15/4"
M16 = F(15, 4)
P(f"pair-16: endpoints byte-verified via the generator; sole discontinuity "
  f"junction 7→8; M_rep {frac_str(M16)} (byte-matched vs the λ187 record)")

# pair-87 anchors: census params byte-matched vs the λ136 F2 record
census = {}
for line in open(CENSUS):
    r = json.loads(line)
    census[r["net"]] = r
l136 = json.load(open(L136REC))["F2"]
p87_rep = tuple(deser(l136["census_params_rep"]))
p87_vs = tuple(deser(l136["census_params_vs"]))
assert json.loads(json.dumps(p87_rep, default=str)) == census[223]["params"], "pair-87 rep params"
assert json.loads(json.dumps(p87_vs, default=str)) == census[1705]["params"], "pair-87 vs params"
assert l187["substrate"]["pair87"] == {"M_rep": "6", "M_vs": "9/2",
                                        "census_byte_match": True,
                                        "sibling_f_identity_probe": 4}
p87_rep_s = input_relabel(p87_rep)
p87_vs_s = input_relabel(p87_vs)
for pt in [(F(1), F(-3)), (F(2), F(-5)), (F(-13, 4), F(-13, 4)), (F(0), F(0))]:
    assert f_eval(p87_rep_s, pt) == f_eval(p87_rep, (pt[1], pt[0])), pt
    assert f_eval(p87_vs_s, pt) == f_eval(p87_vs, (pt[1], pt[0])), pt
P("pair-87 params byte-matched (λ105 census = λ136 F2 record); input-relabel "
  "sibling f-identity probe 4/4")

LADDER = [F(13, 4), F(15, 4), F(4), F(9, 2), F(6)]
MEMBERS = {"p87": (p87_rep, p87_vs), "p87_swap": (p87_rep_s, p87_vs_s)}

# the class junctions' own move bytes (recomputed exactly; F2)
move_bytes = {"p87": junction_move_bytes(p87_rep, p87_vs),
              "p87_swap": junction_move_bytes(p87_rep_s, p87_vs_s)}
assert move_bytes == l187["budget"]["move_bytes"] == {"p87": 28, "p87_swap": 28}
BUDGET_CO = {m: 4 * move_bytes[m] for m in MEMBERS}   # 112 B per cell
assert all(BUDGET_CO[m] == 112 for m in MEMBERS)
P(f"move bytes recomputed: p87 {move_bytes['p87']} B, p87_swap "
  f"{move_bytes['p87_swap']} B (byte-matched vs the λ187 record); CO-REPORT "
  f"budget 4x = {BUDGET_CO['p87']} B per cell")

# F1: the MA-1 10-cell map reproduced byte-exactly (the record's own code path)
f1_cells_ok = True
ma1_cells_mine = {}
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        W = ma1_medge(pX, pY, M)
        cset = set(w_corner(M))
        k_move = sum(1 for p in W if p not in cset)
        mm, bad = mismatches(pX, pY, W)
        mm_move = sum(1 for (p, _, _) in bad if p not in cset)
        vals = [f_eval(pX, p) for p in W]
        wb = wit_min(W, vals)
        ma1_cells_mine[f"{mem}@{M}"] = {
            "k": len(W), "k_move": k_move, "mism": mm, "mism_move": mm_move,
            "catching": [[[str(c) for c in p], str(va), str(vb),
                          "corner" if p in cset else "move"]
                         for (p, va, vb) in bad],
            "wit_min": wb, "budget_co": BUDGET_CO[mem],
            "within_budget_co": wb <= BUDGET_CO[mem], "ma3_diag": None}
        rec = l187["families"]["MA1_MEDGE"]["cells"][f"{mem}@{M}"]
        if json.dumps(ma1_cells_mine[f"{mem}@{M}"], sort_keys=True, default=str) != \
           json.dumps(rec, sort_keys=True, default=str):
            f1_cells_ok = False
            P(f"F1 DIVERGENCE at MA-1 {mem}@{M}")
assert f1_cells_ok, "F1 KILL: MA-1 cells diverge from results-l187.json"
P("F1: the MA-1 10-cell map reproduced BYTE-EXACTLY vs results-l187.json "
  "(k=18, k_move=14, mism/mism_move, catching witnesses, wit_min 143-234, "
  "budget fields)")

# F1: the equality-box + corner anchors recomputed
eq_box = {}
for M in [F(2), F(3), F(13, 4)]:
    mv, _ = mismatches(p87_rep, p87_vs, w_vert(p87_rep, p87_vs, M))
    eq_box[str(M)] = (mv == 0)
assert eq_box == {"2": True, "3": True, "13/4": False}, eq_box
assert {k: v for k, v in l187["f1"]["equality_box"].items()} == \
       {"13/4": False, "2": True, "3": True}
corner_eq_6 = all(f_eval(p87_rep, p) == f_eval(p87_vs, p) for p in w_corner(F(6)))
corner_eq_6s = all(f_eval(p87_rep_s, p) == f_eval(p87_vs_s, p) for p in w_corner(F(6)))
assert corner_eq_6 and corner_eq_6s
assert l187["f1"]["corner_eq_M6"] == {"p87": True, "p87_swap": True}
# F1: the B3 pinned endpoint slot (family-independent; P7 — transferred)
b3_registered = {"k": l187["f1"]["battery_891_slot"]["k"],
                  "stale_mismatches": l187["f1"]["battery_891_slot"]["stale_mismatches"]}
assert b3_registered == {"k": 10, "stale_mismatches": 2}
P("F1: equality boxes (2,3 equal / 13/4 not), corner f-equality at M=6, and "
  "the B3 pinned slot (k=10, 2/10 stale) byte-matched vs the λ187 record")
RESULTS["f1"] = {"ma1_cells_byte_exact": f1_cells_ok,
                 "move_bytes": move_bytes,
                 "equality_box": eq_box, "corner_eq_M6": {"p87": corner_eq_6,
                                                          "p87_swap": corner_eq_6s},
                 "b3_pinned_slot_transferred": b3_registered,
                 "f1_failures": []}
save()

# =====================================================================
# PHASE 1 — THE 14-POINT FOOTPRINT (skeleton §4 P2): enumerated + frozen
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 1: the 14-point footprint enumeration")
footprint = {}
lines_inventory = {}
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        lines, mpts = ma1_move_pts(pX, pY, M)
        W = ma1_medge(pX, pY, M)
        assert W[:len(mpts)] == mpts and len(W) == len(mpts) + 4
        assert len(mpts) == 14 and len(W) == 18
        # pairwise distinctness (obligation (i-a), exact Fractions)
        assert len(set(mpts)) == 14
        for a, b in combinations(range(14), 2):
            assert mpts[a] != mpts[b]
        assert not (set(mpts) & set(w_corner(M)))
        # per-point structure: line, edge, values, load-bearing
        pts_rec = []
        for pt in mpts:
            ln_idx = None; edge = None
            for li, ln in enumerate(lines):
                for e in box_lines(M):
                    if line_point(ln, e) == pt:
                        ln_idx = li; edge = EDGE_OF[(e[0], e[1])]
            vr, vv = f_eval(pX, pt), f_eval(pY, pt)
            pts_rec.append({"pt": [str(pt[0]), str(pt[1])],
                            "line": ln_idx, "edge": edge,
                            "f_rep": str(vr), "f_vs": str(vv),
                            "load_bearing": vr != vv})
        footprint[f"{mem}@{M}"] = {"k_move": 14, "n_lines": len(lines), "pts": pts_rec}
        lines_inventory[f"{mem}@{M}"] = {
            "n_lines": len(lines),
            "lines": [[str(c) for c in ln] for ln in lines]}
        # the per-edge exit census
        ec = Counter(p_["edge"] for p_ in pts_rec)
        footprint[f"{mem}@{M}"]["exit_map"] = dict(ec)
        lb = [p_ for p_ in pts_rec if p_["load_bearing"]]
        footprint[f"{mem}@{M}"]["load_bearing_pts"] = lb
        footprint[f"{mem}@{M}"]["load_bearing_edges"] = sorted(set(p_["edge"] for p_ in lb))
assert all(footprint[f"{mem}@{M}"]["n_lines"] == footprint["p87@13/4"]["n_lines"]
           for mem in MEMBERS for M in LADDER)
N_LINES = footprint["p87@13/4"]["n_lines"]
P(f"the footprint frozen: k_move = 14 at ALL 10 cells; the union carries "
  f"{N_LINES} distinct kink lines; pairwise distinct (all C(14,2) checks per "
  f"cell PASS — obligation (i-a) independence half); corners disjoint from "
  f"the footprint at every cell")
for mem in MEMBERS:
    for M in LADDER:
        d = footprint[f"{mem}@{M}"]
        P(f"  {mem}@{M}: exit_map {d['exit_map']}; load-bearing "
          f"{len(d['load_bearing_pts'])} on edges {d['load_bearing_edges']}")
RESULTS["footprint"] = footprint
RESULTS["lines_inventory"] = {k: v for k, v in lines_inventory.items()}
save()

# =====================================================================
# PHASE 2 — OBLIGATION (i): the cover half + SP-1 (the SE-BL shortcut probe)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 2: obligation (i) cover half + SP-1 SE-BL")

# SP-1: the SE-BL family measured on the full battery surface (B1/B2/B4a/B5/B6
# recomputed; B3 the pinned slot (P7); B4b inherited (P8))
se_bl_cells = {}
ten_ten_se_bl = True
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        W = se_bl(pX, pY, M)
        cset = set(w_corner(M))
        k_move = sum(1 for p in W if p not in cset)
        mm, bad = mismatches(pX, pY, W)
        vals = [f_eval(pX, p) for p in W]
        wb = wit_min(W, vals)
        se_bl_cells[f"{mem}@{M}"] = {
            "k": len(W), "k_move": k_move, "mism": mm,
            "catching": [[[str(c) for c in p], str(va), str(vb),
                          "corner" if p in cset else "move"]
                         for (p, va, vb) in bad],
            "wit_min": wb, "budget_co": BUDGET_CO[mem],
            "within_budget_co": wb <= BUDGET_CO[mem]}
        if mm < 1:
            ten_ten_se_bl = False
k_moves_se_bl = sorted(set(d["k_move"] for d in se_bl_cells.values()))
k_below_14 = all(d["k_move"] < 14 for d in se_bl_cells.values())
P(f"SP-1 SE-BL: 10/10 = {ten_ten_se_bl}; k_move per cell "
  f"{k_moves_se_bl} (all < 14: {k_below_14})")
for key in sorted(se_bl_cells):
    d = se_bl_cells[key]
    P(f"  SE-BL {key}: k {d['k']} (move {d['k_move']}), mism {d['mism']}, "
      f"bytes {d['wit_min']} vs budget {d['budget_co']} -> "
      f"{'WITHIN' if d['within_budget_co'] else 'OVER'}")

# SE-BL battery: B2 pair-16 at 15/4 (recomputed)
W16 = se_bl(A16, B16, M16)
mm16, bad16 = mismatches(A16, B16, W16)
cset16 = set(w_corner(M16))
b2_se_bl = {"k": len(W16), "mism": mm16,
            "mism_move": sum(1 for (p, _, _) in bad16 if p not in cset16),
            "catching": [[[str(c) for c in p], "corner" if p in cset16 else "move"]
                         for (p, _, _) in bad16]}
# F1 cross-check: MA-1's own B2 recomputed == the record
W16m = ma1_medge(A16, B16, M16)
mm16m, bad16m = mismatches(A16, B16, W16m)
b2_ma1_mine = {"k": len(W16m), "mism": mm16m,
               "mism_move": sum(1 for (p, _, _) in bad16m if p not in cset16),
               "catching": [[[str(c) for c in p], "corner" if p in cset16 else "move"]
                            for (p, _, _) in bad16m]}
assert json.dumps(b2_ma1_mine, sort_keys=True, default=str) == \
       json.dumps(l187["families"]["MA1_MEDGE"]["b2_pair16"], sort_keys=True, default=str), \
       "F1 KILL: MA-1 pair-16 B2 diverges"
P(f"B2 pair-16 @15/4: MA-1 reproduced byte-exactly (k=8, mism=2, "
  f"corner-caught); SE-BL k={b2_se_bl['k']} mism={b2_se_bl['mism']} "
  f"(move {b2_se_bl['mism_move']})")

# B4(a): the equality boxes for SE-BL (recomputed)
b4a_se_bl = True
for mem, (pX, pY) in MEMBERS.items():
    for M in [F(2), F(3)]:
        mm, _ = mismatches(pX, pY, se_bl(pX, pY, M))
        if mm != 0:
            b4a_se_bl = False
P(f"B4(a) equality boxes M∈{{2,3}} for SE-BL: 0 mismatches = {b4a_se_bl}")

battery_se_bl = {
    "B1_ten_ten": ten_ten_se_bl,
    "B2_pair16": b2_se_bl,
    "B3_pinned_slot": b3_registered,       # family-independent (P7)
    "B4a_eq_boxes": b4a_se_bl,
    "B4b_corpus_silence": "INHERITED (P8: W-VERT the decision procedure; its "
                          "adjudicated B4 pass over all 826 steps certifies "
                          "every stored step f-equal on its whole admission "
                          "box; on an f-equal-on-box junction NO placement "
                          "can mismatch — holds for every family in 𝒟)",
    "B5_public": "STRUCTURAL (pure (stored nets, box) rule; edge set = box "
                 "geometry; divergence-blind)",
    "B6_exact": "STRUCTURAL (Fractions in every verdict path)"}
battery_clean_se_bl = (ten_ten_se_bl and mm16 >= 1 and b4a_se_bl)
sp1_blocks = (ten_ten_se_bl and k_below_14 and battery_clean_se_bl)
P(f"SP-1 VERDICT: SE-BL passes 10/10 with k_move < 14 at every cell and a "
  f"clean battery → the COVERING SHORTCUT {'EXISTS' if sp1_blocks else 'does NOT exist'}")

# the per-edge census (declared-class structure data, never a bar leg)
edge_census = {}
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        for name, e in (("bottom", BOTTOM), ("left", LEFT),
                         ("top", (F(0), F(-1))), ("right", (F(-1), F(0)))):
            W = se_bl(pX, pY, M, edges=(e,))
            mm, _ = mismatches(pX, pY, W)
            edge_census[f"{mem}@{M}:{name}"] = mm
RESULTS["erratum_edge_sign_defect"] = (
    "the first registered attempt inverted the box-line sign convention in "
    "the NEW l193 edge labels (EDGE_OF), mislabeling the exit map and "
    "implementing SE-BL on the top+right pair (the complement of the "
    "load-bearing exits; 0/10, coherent-but-wrong); the copied machinery and "
    "every F1 byte-exact assert were UNAFFECTED (sign-label-free); diagnosed "
    "pre-commit from the load-bearing witness (17/16, -13/4) on y = -M; "
    "corrected; the registered record re-run IN FULL (the l185 "
    "defect-run-charge precedent)")
RESULTS["obligation_i"] = {
    "i_a_independence": True,   # discharged in PHASE 1 (all pairwise checks)
    "i_b_cover_premise": (not sp1_blocks),
    "se_bl_cells": se_bl_cells,
    "battery_se_bl": battery_se_bl,
    "battery_clean_se_bl": battery_clean_se_bl,
    "sp1_covering_shortcut": sp1_blocks,
    "edge_census_mism": edge_census}
save()

# =====================================================================
# PHASE 3 — OBLIGATION (ii): the byte floor + SP-2 (the byte-min probe)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 3: obligation (ii) byte floor + SP-2")
per_wit_min = None; per_wit_argmin = None
catching_costs = []
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        lines, mpts = ma1_move_pts(pX, pY, M)
        for pt in mpts:
            v = f_eval(pX, pt)
            c_witmin = len(str(pt[0])) + len(str(pt[1])) + len(str(v)) + 2
            c_witmin_sep = c_witmin + 1              # with the ';' joiner share
            c_coord = len(str(pt[0])) + len(str(pt[1])) + 1 + 1
            c_tagged = 1 + len(str(pt[0])) + len(str(pt[1])) + len(str(v)) + 1
            cost = {"pt": [str(pt[0]), str(pt[1])], "v": str(v),
                    "witmin": c_witmin, "witmin_with_sep": c_witmin_sep,
                    "witcoord": c_coord, "addr_tagged": c_tagged}
            if per_wit_min is None or c_witmin < per_wit_min:
                per_wit_min = c_witmin; per_wit_argmin = cost
        for (pt, va, vb) in [(p_, f_eval(pX, p_), f_eval(pY, p_))
                              for p_ in mpts if f_eval(pX, p_) != f_eval(pY, p_)]:
            catching_costs.append(
                {"mem_box": f"{mem}@{M}", "pt": [str(pt[0]), str(pt[1])],
                 "cost_witmin": len(str(pt[0])) + len(str(pt[1])) + len(str(va)) + 2})
corner_min = None
for M in LADDER:
    for p in w_corner(M):
        c = len(str(p[0])) + len(str(p[1])) + 1 + 2   # min possible v = 1 char
        corner_min = c if corner_min is None else min(corner_min, c)
P(f"SP-2: the minimum per-witness cost over the 140 footprint witnesses: "
  f"WIT-MIN {per_wit_min} B (argmin {per_wit_argmin}); catching witnesses: "
  f"{[c['cost_witmin'] for c in catching_costs]}")
sp2_blocks = (per_wit_min < 28)
obligation_ii = (per_wit_min >= 28)
P(f"OBLIGATION (ii) VERDICT: {'LANDS' if obligation_ii else 'FAILS'} — the "
  f"declared encoding class 𝔈 admits a {per_wit_min}-B witness encoding "
  f"(< 28 B) → the BYTE-SIDE SHORTCUT {'EXISTS' if sp2_blocks else 'does NOT exist'}")
RESULTS["obligation_ii"] = {
    "min_per_witness_witmin": per_wit_min,
    "argmin": per_wit_argmin,
    "catching_witness_costs": catching_costs,
    "corner_floor_min_bound": corner_min,
    "declared_encoding_class": ["WIT-MIN (λ151 §4)", "WIT-COORD (λ151 §4)",
                                "CH-MIN-lineage address-tagged witness form"],
    "sp2_byte_shortcut": sp2_blocks, "obligation_ii_lands": obligation_ii}
save()

# =====================================================================
# PHASE 4 — the budget arithmetic (F2: both conventions) + P5 reconciliation
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 4: budget arithmetic + P5 reconciliation")
floor_bytes = {}
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        C = w_corner(M)
        vals = [f_eval(pX, p) for p in C]
        floor_bytes[f"{mem}@{M}"] = wit_min(C, vals)
headroom = {k: BUDGET_CO["p87"] - v for k, v in floor_bytes.items()}
sum_floor_p87 = sum(floor_bytes[f"p87@{M}"] for M in LADDER)
sum_floor_swap = sum(floor_bytes[f"p87_swap@{M}"] for M in LADDER)
sum_floor_all = sum(floor_bytes.values())
ma1_sum_p87 = sum(ma1_cells_mine[f"p87@{M}"]["wit_min"] for M in LADDER)
ma1_sum_all = sum(ma1_cells_mine[f"{mem}@{M}"]["wit_min"]
                  for mem in MEMBERS for M in LADDER)
se_bl_sum_all = sum(se_bl_cells[f"{mem}@{M}"]["wit_min"]
                    for mem in MEMBERS for M in LADDER)
P(f"per-cell corner floor (WIT-MIN, 4 corners): {floor_bytes}")
P(f"per-cell headroom (112 - floor): {headroom}")
P(f"P5 candidates: Σfloor(p87 ladder)={sum_floor_p87}; Σfloor(swap)="
  f"{sum_floor_swap}; Σfloor(10 cells)={sum_floor_all}; 4×112={4*112}; "
  f"16×28={16*28}; ΣMA-1(p87)={ma1_sum_p87}; ΣMA-1(10 cells)={ma1_sum_all}; "
  f"ΣSE-BL(10 cells)={se_bl_sum_all}")
P(f"F2 co-report: MA-1 OVER at every cell (wit_min "
  f"{sorted(set(ma1_cells_mine[k]['wit_min'] for k in ma1_cells_mine))} vs 112); "
  f"SE-BL within-budget cells: "
  f"{sum(1 for k in se_bl_cells if se_bl_cells[k]['within_budget_co'])}/10")
P(f"F2 PRIMARY (corpus constants byte-matched, UNADJUDICATED-FLAGGED): "
  f"threshold {frac_str(PRIMARY_THRESHOLD)} B/chain; MA-1's registered corpus "
  f"ratio {l187['families']['MA1_MEDGE']['corpus']['ratio_vs_chmin']} "
  f"(≈ {float(F(*map(int, l187['families']['MA1_MEDGE']['corpus']['ratio_vs_chmin'].split('/')))):.2f}×, "
  f"OVER); SE-BL's corpus price = the P8 NAMED RIDER (never claimed this lane)")
RESULTS["budget"] = {
    "move_bytes": move_bytes, "budget_co": 112,
    "primary_threshold": frac_str(PRIMARY_THRESHOLD),
    "primary_threshold_B": float(PRIMARY_THRESHOLD),
    "per_cell_floor_bytes": floor_bytes, "per_cell_headroom": headroom,
    "p5_candidates": {"sum_floor_p87_ladder": sum_floor_p87,
                     "sum_floor_swap_ladder": sum_floor_swap,
                     "sum_floor_all_10_cells": sum_floor_all,
                     "4x112": 4 * 112, "16x28": 16 * 28,
                     "sum_ma1_p87_ladder": ma1_sum_p87,
                     "sum_ma1_all_10_cells": ma1_sum_all,
                     "sum_se_bl_all_10_cells": se_bl_sum_all,
                     "lambda151_corpus_corner_ratio": "3703/1198"},
    "se_bl_within_budget_cells": sum(1 for k in se_bl_cells
                                     if se_bl_cells[k]["within_budget_co"]),
    "se_bl_within_budget_10_10": all(se_bl_cells[k]["within_budget_co"]
                                     for k in se_bl_cells)}
save()

# =====================================================================
# PHASE 5 — THE BAR READ (both ways, pre-committed §3)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 5: the bar read")
i_a = True                       # PHASE 1 (all pairwise checks passed)
i_b = (not sp1_blocks)           # the cover premise: refuted iff SP-1 fires
ii = obligation_ii
lemma_lands = (i_a and i_b and ii)
lemma_blocks = (sp1_blocks or sp2_blocks)
P(f"OBLIGATION (i-a) independence: {'LANDS' if i_a else 'FAILS'}")
i_b_msg = ("LANDS" if i_b else
           "FAILS — refuted by SP-1: a declared-family sub-selection covers "
           "only the load-bearing exits and passes 10/10 + battery with "
           "k_move < 14")
P(f"OBLIGATION (i-b) cover premise (non-evadability forces covering all 14): "
  f"{i_b_msg}")
P(f"OBLIGATION (ii) byte floor: "
  f"{'LANDS' if ii else 'FAILS — a < 28-B witness encoding exists inside 𝔈'}")
P(f"**BAR-LEMMA-LANDS: {'FIRES' if lemma_lands else 'does NOT fire'} "
  f"(requires BOTH (i) and (ii))**")
P(f"**BAR-LEMMA-BLOCKS: {'FIRES' if lemma_blocks else 'does NOT fire'} "
  f"(cover shortcut {sp1_blocks}; byte shortcut {sp2_blocks}) — the SHORTCUT "
  f"is the registrable datum**")
RESULTS["bars"] = {"lemma_lands": lemma_lands, "lemma_blocks": lemma_blocks,
                   "obligation_i_a": i_a, "obligation_i_b": i_b,
                   "obligation_ii": ii,
                   "sp1_covering_shortcut": sp1_blocks,
                   "sp2_byte_shortcut": sp2_blocks}
save()
cost_mark("registered-run" if OUTD == LANE else "wrapper-rerun", True)
P(f"\n[t+{time.time()-T0:.1f}s] λ193 registered stage complete")
