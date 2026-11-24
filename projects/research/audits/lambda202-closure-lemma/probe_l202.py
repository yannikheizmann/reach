#!/usr/bin/env python3
# λ202 (unit 218) — W15-D CLOSURE-LEMMA executor: λ193's 5-B witness upgraded
# to a sliver-closure-scoped lower-bound lemma (the AMENDED wave-15 register
# §2 W15-D + §A5 S7/N3 object, attempted at the frozen L0 scope — skeleton
# report.md §1–§9, committed d03f579 BEFORE this probe ran).
#
# Provenance (dated 2026-11-22; every copied block carries its source pin):
#   - lcg/make_net/net_n/deser/params_equal: COPIED VERBATIM from λ142
#     cca_dedup.py l.405-456 via λ187 probe_l187.py l.120-165 via λ193
#     probe_l193.py l.96-140 (importlib-free; the pure-Fraction generator).
#   - flatten_params/junction_move_bytes: COPIED VERBATIM from λ142
#     cca_dedup.py l.500-535 via λ187/λ193 (the frozen CH-MIN convention;
#     the UNADJUDICATED-FLAGGED λ142 table carried — the N5 note binding:
#     the flag attaches to the byte-convention FAMILY, never to the 5-B
#     constant, which is λ151 WIT-MIN-descended and adjudicated).
#   - line_point/pc/ser/sigma/f_eval/kink_lines/box_lines/arrangement_vertices:
#     COPIED VERBATIM from λ109 atlas_census.py l.98-220 via λ187/λ193 —
#     THE CLOSURE-ENUMERATION ENGINE (the §4 scope pin: the closure's
#     witness-point scope per cell = arrangement_vertices(union kink lines,
#     M), the λ151 W-VERT witness set, enumerable in λ193's own runs).
#   - w_corner/w_vert/wit_min/mismatches: COPIED VERBATIM from λ151
#     probe_l151.py l.254-303 via λ187/λ193 (the frozen λ151 family +
#     WIT-MIN byte conventions — the 5-B constant's own convention).
#   - input_relabel: COPIED VERBATIM from λ187 probe_l187.py l.543-551.
#   - ma1_medge/ma1_move_pts: COPIED VERBATIM from λ187 l.323-356 via λ193
#     l.246-281 (the 14-point footprint — the λ193-registered enumeration
#     whose scope-inclusion this probe asserts).
#   - NEW λ202 code: the closure-scope enumeration with per-point class
#     tags (exit/interior/corner); the per-witness-point B statistic over
#     the full closure scope; the B distribution; the 300-CPU-s hard-stop
#     guard + SCOPE-LABEL discipline; the F1 byte-exact anchors vs
#     results-l193.json; the bar booleans (a)/(b)/(c).
#
# MACHINERY SCOPE (skeleton P3, binding): NO fd27/λ142-executor import;
# probe_l193.py itself NEVER imported (closed lane, read-only join — its
# RECORD results-l193.json is the F1 anchor; asserted at run end);
# probe_pair87.py NEVER imported (pair-87 params from the frozen JSON
# records only — the λ136 F2 + λ105 census, both byte-matched) → the λ136
# five-step wrapper NOT triggered; NO corpus re-run.
#
# F1/F3 discipline: exact integer/Fraction arithmetic in EVERY bar-decision
# path; floats display-only over integer byte sums. Read-only outside this
# lane's outdir; frozen artifacts read-only.
#
# The persistent cost ledger (l202-cost.json) lives in OUTD (the wrapper
# re-run uses its OWN outdir — structural cost-ledger isolation).

import argparse, json, os, time
from fractions import Fraction as F
from itertools import combinations
from collections import Counter

ROOT = "/Users/yannikheizmann/github/research"
LANE = ROOT + "/audits/lambda202-closure-lemma"
L136REC = ROOT + "/audits/lambda136-pair87-anatomy/results-l136.json"
L193REC = ROOT + "/audits/lambda193-rung-lemma/results-l193.json"
L187REC = ROOT + "/audits/lambda187-trajectory-witness/results-l187.json"
L109 = ROOT + "/audits/lambda109-gauge-orbit-atlas/results.json"
CENSUS = ROOT + "/audits/lambda105-census-base-rate/census-records.jsonl"

T0 = time.time()
def CPU(): return time.process_time()

HARD_STOP_CPU_S = 300          # the frozen hard stop (skeleton §2/§5)

parser = argparse.ArgumentParser()
parser.add_argument("--outdir", default=LANE,
                    help="this run's output directory (the wrapper re-run "
                         "uses its OWN — structural cost-ledger isolation)")
args = parser.parse_args()
OUTD = args.outdir
os.makedirs(OUTD, exist_ok=True)
COSTF = OUTD + "/l202-cost.json"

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

RESULTS = {"meta": {"date": "2026-11-22", "lane": "lambda202-closure-lemma"}}
def save():
    RESULTS["meta"]["seconds"] = time.time() - T0
    RESULTS["meta"]["cpu_seconds"] = CPU()
    tmp = OUTD + "/results-l202.json.tmp"
    with open(tmp, "w") as f:
        json.dump(RESULTS, f, default=str, indent=1, sort_keys=True)
    os.replace(tmp, OUTD + "/results-l202.json")

# ---- copied verbatim from λ142 cca_dedup.py l.405-456 (via λ187/λ193) ----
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
    class _Net:
        pass
    # NOTE (the λ193 idiom): only the parameter tuples matter here; the
    # rp.Net construction is skipped (no fd27 import); the byte-anchored
    # asserts compare the FLATTENED 14-slot tuples against stored records.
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

# ---- copied verbatim from λ142 cca_dedup.py l.500-535 (CH-MIN) via λ187/λ193 ----
def flatten_params(p):
    W1, b1, W2, b2, outw = p
    flat = [x for r in W1 for x in r] + list(b1) \
         + [x for r in W2 for x in r] + list(b2) + list(outw)
    assert len(flat) == 14, len(flat)
    return flat

def junction_move_bytes(pB, pA):
    """CH-MIN serialization of the single-step move pB -> pA (no joiners).
    The λ142 CH-MIN convention — UNADJUDICATED-FLAGGED substrate (the N5
    note: the flag attaches to the convention family, never to the 5-B
    constant, which is λ151 WIT-MIN-descended and adjudicated)."""
    b = flatten_params(pB); a = flatten_params(pA)
    changed = [(i, a[i]) for i in range(14) if a[i] != b[i]]
    assert changed, "junction changes nothing"
    return sum(1 + len(str(v)) for _, v in changed) + (len(changed) - 1)

# ---- copied verbatim from λ109 atlas_census.py (via λ187/λ193) ----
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

# ---- copied verbatim from λ151 probe_l151.py l.254-303 (via λ187/λ193) ----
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

# ---- copied verbatim from λ187 l.543-551 (via λ193) ----
def input_relabel(p):
    W1, b1, W2, b2, outw = pc(p)
    W1s = [[r[1], r[0]] for r in W1]
    return tuple(deser(ser((W1s, b1, W2, b2, outw))))

# ---- copied verbatim from λ187 l.323-356 (via λ193 l.246-281) ----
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
    """The move-anchored component of MA-1 (the λ193 §4 P2 footprint):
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

# ---- NEW λ202: the closure-scope enumeration (skeleton §4, FROZEN) ----
# EDGE CONVENTION (λ193's corrected labels, copied with the erratum note):
# the line triple (a, b, c) is a*x + b*y + c = 0; box_lines(L) labels:
# (1,0,L): x = -L LEFT; (-1,0,L): x = L RIGHT; (0,1,L): y = -L BOTTOM;
# (0,-1,L): y = L TOP. (λ193's first attempt inverted this — the erratum
# is on the λ193 record; the corrected convention is copied here.)
EDGE_OF = {(F(1), F(0)): "left", (F(-1), F(0)): "right",
           (F(0), F(1)): "bottom", (F(0), F(-1)): "top"}

def union_lines_of(pX, pY):
    return list(dict.fromkeys(kink_lines(pX) + kink_lines(pY)))

def closure_scope(pX, pY, M):
    """THE CLOSURE SCOPE (skeleton §4 pin, FROZEN): the vertex set of the
    arrangement of the deduped union kink lines TOGETHER WITH the 4 box
    boundary lines, restricted to the box — exactly the λ151 W-VERT
    witness set w_vert(pX, pY, M) (the machinery λ193 itself ran). Returns
    (scope_points, union_lines)."""
    lines = union_lines_of(pX, pY)
    return arrangement_vertices(lines, M), lines

def point_tag(pt, M):
    """Per-point class tag (skeleton §4): 'corner' (a box corner), 'exit'
    (on a box boundary line + a union kink line), 'interior' (in-box, on
    two union kink lines, no boundary line). Exact Fractions."""
    if pt in set(w_corner(M)):
        return "corner"
    if abs(pt[0]) == M or abs(pt[1]) == M:
        return "exit"
    return "interior"

def b_cost(pt, v):
    """The FROZEN B statistic (skeleton §3): the λ151 WIT-MIN per-witness-
    point serialization cost WITHOUT separator — len(str(Fraction(x))) +
    len(str(Fraction(y))) + len(str(Fraction(v))) + 2 (the two commas).
    The 5-B constant is λ151 WIT-MIN-descended, ADJUDICATED (the register's
    N5 note); the λ142 CH-MIN UNADJUDICATED flag attaches to the byte-
    convention family, never this constant."""
    return len(str(pt[0])) + len(str(pt[1])) + len(str(v)) + 2

# =====================================================================
# PHASE 0 — substrate assembly + F1 byte-exact anchors (vs results-l193.json)
# =====================================================================
P(f"[t+{time.time()-T0:.1f}s] PHASE 0: substrate assembly + F1 anchors")
l193 = json.load(open(L193REC))
l187 = json.load(open(L187REC))
l109 = json.load(open(L109))
pairs = l109["pairs"]
chained = [q for q in pairs if q.get("chain")]
assert len(chained) == 70, len(chained)
assert all(q["l78_exactly_equal"] for q in chained)
tier_count = dict(Counter(q["chain_tier"] for q in chained))
assert tier_count == {"2": 38, "C": 31, "4": 1}, tier_count

# corpus CH-MIN constants: byte-matched against the λ187 record (never
# re-derived — no corpus pass; UNADJUDICATED-FLAGGED family, N5 note carried)
assert l187["substrate"]["ch_min"] == {"sum": 8386, "mean": "599/5"}

# pair-87 anchors: census params byte-matched vs the λ136 F2 record + λ105 census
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

# the class junctions' own move bytes (recomputed exactly; F2 both-conventions)
move_bytes = {"p87": junction_move_bytes(p87_rep, p87_vs),
              "p87_swap": junction_move_bytes(p87_rep_s, p87_vs_s)}
assert move_bytes == l187["budget"]["move_bytes"] == {"p87": 28, "p87_swap": 28}
assert move_bytes == {"p87": 28, "p87_swap": 28}
P(f"move bytes recomputed: p87 {move_bytes['p87']} B, p87_swap "
  f"{move_bytes['p87_swap']} B (byte-matched vs the λ187 record; CH-MIN "
  f"UNADJUDICATED-FLAGGED family, N5 note carried)")

# F1 anchor (i): the λ193 10-cell FOOTPRINT reproduced byte-exactly from the
# copied machinery (the λ193 record's own footprint field — pts/edges/f-values)
f1_failures = []
footprint_mine = {}
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        lines, mpts = ma1_move_pts(pX, pY, M)
        assert len(mpts) == 14 and len(set(mpts)) == 14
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
        rec = l193["footprint"][f"{mem}@{M}"]
        if json.dumps(pts_rec, sort_keys=True, default=str) != \
           json.dumps(rec["pts"], sort_keys=True, default=str):
            f1_failures.append(f"footprint pts {mem}@{M}")
        if rec["k_move"] != 14 or len(lines) != rec["n_lines"]:
            f1_failures.append(f"footprint shape {mem}@{M}")
        footprint_mine[f"{mem}@{M}"] = {"pts": pts_rec, "lines": lines}
P(f"F1 (i): the λ193 10-cell footprint (140 points, k_move=14, edges, "
  f"f-values) reproduced from the copied machinery — "
  f"{'BYTE-EXACT' if not f1_failures else 'DIVERGED ' + str(f1_failures)}")

# F1 anchor (ii): the lines_inventory (n_lines = 9 + the line triples)
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        lines = footprint_mine[f"{mem}@{M}"]["lines"]
        rec = l193["lines_inventory"][f"{mem}@{M}"]
        mine = {"n_lines": len(lines),
                "lines": [[str(c) for c in ln] for ln in lines]}
        if json.dumps(mine, sort_keys=True) != json.dumps(rec, sort_keys=True):
            f1_failures.append(f"lines_inventory {mem}@{M}")
P(f"F1 (ii): the lines_inventory (9 union kink lines per cell) byte-exact"
  f"{'' if not [x for x in f1_failures if 'lines' in x] else ' DIVERGED'}")

# F1 anchor (iii): the λ193 SP-2 argmin block recomputed over the 140
per_wit_min = None; per_wit_argmin = None
catching_costs = []
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        _, mpts = ma1_move_pts(pX, pY, M)
        for pt in mpts:
            v = f_eval(pX, pt)
            c_witmin = b_cost(pt, v)
            c_witmin_sep = c_witmin + 1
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
                 "cost_witmin": b_cost(pt, va)})
sp2 = l193["obligation_ii"]
if not (per_wit_min == sp2["min_per_witness_witmin"] == 5
        and json.dumps(per_wit_argmin, sort_keys=True) ==
            json.dumps(sp2["argmin"], sort_keys=True)
        and json.dumps(catching_costs, sort_keys=True, default=str) ==
            json.dumps(sp2["catching_witness_costs"], sort_keys=True, default=str)):
    f1_failures.append("sp2 argmin block")
P(f"F1 (iii): the λ193 SP-2 block recomputed over the 140 — min "
  f"{per_wit_min} B at {per_wit_argmin['pt']} v={per_wit_argmin['v']} "
  f"(with sep {per_wit_argmin['witmin_with_sep']} B), catching costs 8–13 B "
  f"— {'BYTE-EXACT' if 'sp2 argmin block' not in f1_failures else 'DIVERGED'}")
assert not f1_failures, f"F1 KILL: divergence vs results-l193.json: {f1_failures}"
RESULTS["f1"] = {"footprint_140_byte_exact": True,
                "lines_inventory_byte_exact": True,
                "sp2_argmin_byte_exact": True,
                "move_bytes": move_bytes,
                "pair87_census_byte_match": True,
                "relabel_probe_4_of_4": True,
                "f1_failures": []}
save()

# =====================================================================
# PHASE 1 — THE CLOSURE-SCOPE ENUMERATION (skeleton §4; the hard-stop guard)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 1: the closure-scope enumeration "
  f"(hard stop {HARD_STOP_CPU_S} CPU-s)")
closure = {}
scope_all = []           # every (cell, point) pair — per-point records
hard_stop_hit = False
enum_cpu_start = CPU()
completed_cells = []
for mem, (pX, pY) in MEMBERS.items():
    for M in LADDER:
        if CPU() - enum_cpu_start > HARD_STOP_CPU_S:
            hard_stop_hit = True
            P(f"HARD STOP HIT at CPU {CPU() - enum_cpu_start:.1f}s before "
              f"cell {mem}@{M} — PARTIAL SCOPE, the SCOPE LABEL is mandatory")
            break
        key = f"{mem}@{M}"
        scope_pts, ulines = closure_scope(pX, pY, M)
        corners = set(w_corner(M))
        # coherence: the 14-point λ193 footprint ⊆ the closure scope (P4/§4)
        _, mpts = ma1_move_pts(pX, pY, M)
        assert set(mpts) <= set(scope_pts), f"footprint not in scope at {key}"
        pts_rec = []
        for pt in scope_pts:
            tag = point_tag(pt, M)
            v_rep, v_vs = f_eval(pX, pt), f_eval(pY, pt)
            B = b_cost(pt, v_rep)
            rec = {"pt": [str(pt[0]), str(pt[1])], "tag": tag,
                   "v_rep": str(v_rep), "v_vs": str(v_vs),
                   "B": B, "B_sep": B + 1,
                   "B_vs_value": b_cost(pt, v_vs),
                   "witcoord": len(str(pt[0])) + len(str(pt[1])) + 2,
                   "addr_tagged": 1 + len(str(pt[0])) + len(str(pt[1]))
                                  + len(str(v_rep)) + 1,
                   "load_bearing": v_rep != v_vs}
            pts_rec.append(rec)
            scope_all.append({"cell": key, **rec})
        tag_c = Counter(r["tag"] for r in pts_rec)
        closure[key] = {
            "n_scope": len(scope_pts), "n_exit": tag_c.get("exit", 0),
            "n_interior": tag_c.get("interior", 0),
            "n_corner": tag_c.get("corner", 0),
            "n_union_lines": len(ulines),
            "footprint_subset_asserted": True,
            "min_B": min(r["B"] for r in pts_rec),
            "pts": pts_rec}
        completed_cells.append(key)
        P(f"  {key}: scope {len(scope_pts)} (exit {tag_c.get('exit', 0)} / "
          f"interior {tag_c.get('interior', 0)} / corner {tag_c.get('corner', 0)}); "
          f"min B {closure[key]['min_B']}")
    if hard_stop_hit:
        break
enum_cpu = CPU() - enum_cpu_start
scope_label = ("PARTIAL-SCOPE-300s:" + ",".join(completed_cells)
               if hard_stop_hit else None)
P(f"the enumeration COMPLETE over {len(completed_cells)} cells in "
  f"{enum_cpu:.3f} CPU-s" if not hard_stop_hit else
  f"the enumeration PARTIAL ({scope_label}) at {enum_cpu:.3f} CPU-s")

# =====================================================================
# PHASE 2 — THE BAR READ (skeleton §3, pre-committed; both ways)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 2: the bar read")
all_B = [r["B"] for r in scope_all]
n_scope_total = len(scope_all)
distinct_pts = len(set(tuple(r["pt"]) for r in scope_all))
hist = dict(sorted(Counter(all_B).items()))
hist_by_tag = {t: dict(sorted(Counter(r["B"] for r in scope_all
                                      if r["tag"] == t).items()))
               for t in ("exit", "interior", "corner")}
min_B = min(all_B)
five_B_pts = [r for r in scope_all if r["B"] == 5]
# the λ193 witness reproduction: (1, 4), v "0", cell p87@4, in scope at B=5
witness_cell = "p87@4"
witness_pt = ["1", "4"]
repro = [r for r in scope_all if r["cell"] == witness_cell
         and r["pt"] == witness_pt]
witness_reproduces = (len(repro) == 1 and repro[0]["v_rep"] == "0"
                     and repro[0]["B"] == 5)
P(f"scope: {n_scope_total} in-scope witness points over "
  f"{len(completed_cells)} cells ({distinct_pts} distinct coordinates); "
  f"B distribution {hist}")
P(f"B by tag: exit {hist_by_tag['exit']}; interior {hist_by_tag['interior']}; "
  f"corner {hist_by_tag['corner']}")

bar_a = (min_B >= 5)                    # every in-scope witness point ≥ 5 B
bar_b = (len(five_B_pts) >= 1 and witness_reproduces)   # ≥ 1 at exactly 5
bar_c = (not hard_stop_hit) and (enum_cpu <= HARD_STOP_CPU_S)
lemma_lands = bar_a and bar_b and bar_c
b_msg = ("FIRES (" + str(len(five_B_pts)) + " points at 5 B; the witness "
         "(1, 4) v=0 reproduces at p87@4)" if bar_b else "DOES NOT FIRE")
P(f"(a) every in-scope witness point B >= 5: "
  f"{'FIRES (min = ' + str(min_B) + ')' if bar_a else 'DOES NOT FIRE'}")
P(f"(b) >= 1 witness point at exactly B = 5 + the λ193 witness reproduces "
  f"in-scope: {b_msg}")
P(f"(c) enumeration completed within the 300-CPU-s hard stop: "
  f"{'FIRES (' + f'{enum_cpu:.3f}' + ' CPU-s)' if bar_c else 'DOES NOT FIRE'}")
P(f"**THE CLOSURE-LEMMA {'LANDS' if lemma_lands else 'DOES NOT LAND'} "
  f"(all three clauses) — scope-labeled"
  f"{': ' + scope_label if scope_label else ': FULL (10 cells)'}**")

# F2 co-reads (both ways, exact): the vs-side value convention + with-separator
min_B_vs_value = min(r["B_vs_value"] for r in scope_all)
min_B_sep = min(r["B_sep"] for r in scope_all)
five_B_vs_pts = sum(1 for r in scope_all if r["B_vs_value"] == 5)
P(f"F2 co-reads: vs-side value convention min {min_B_vs_value} B "
  f"({five_B_vs_pts} points at 5); with-separator floor {min_B_sep} B "
  f"(the λ193 serialization pin: 6 B with separator)")

RESULTS["closure"] = closure
RESULTS["scope"] = {
    "completed_cells": completed_cells, "n_scope_total": n_scope_total,
    "distinct_coordinate_points": distinct_pts,
    "b_distribution": hist, "b_distribution_by_tag": hist_by_tag,
    "min_B": min_B, "per_cell_min_B": {k: closure[k]["min_B"]
                                       for k in closure},
    "five_B_points": [{"cell": r["cell"], "pt": r["pt"], "tag": r["tag"],
                        "v_rep": r["v_rep"]} for r in five_B_pts],
    "n_five_B": len(five_B_pts),
    "enumerate_cpu_s": round(enum_cpu, 3),
    "hard_stop_hit": hard_stop_hit, "scope_label": scope_label,
    "candidate_pair_ceiling_per_cell": 78, "estimate_at_freeze":
    "280-430 points (point estimate 350); ceiling 780 raw candidates "
    "(skeleton §4, recorded BEFORE the run)"}
RESULTS["bars"] = {
    "bar_a_all_points_ge_5": bar_a, "bar_b_tightness_5_attained": bar_b,
    "bar_b_witness_reproduces": witness_reproduces,
    "witness_reproduction_cell": witness_cell if witness_reproduces else None,
    "bar_c_completed_within_300s": bar_c, "lemma_lands": lemma_lands,
    "f2_co_reads": {"min_B_vs_value": min_B_vs_value,
                    "n_points_at_5_vs_value": five_B_vs_pts,
                    "min_B_with_separator": min_B_sep}}
save()

# machinery-scope asserts (P3, binding; never silently skipped)
import sys
assert "probe_l193" not in sys.modules, "probe_l193.py must never be imported"
assert "probe_l187" not in sys.modules, "probe_l187.py must never be imported"
assert "probe_pair87" not in sys.modules, "probe_pair87.py must never be imported"
P("machinery-scope asserts PASS: no closed-lane probe imported (λ193/λ187/"
  "pair87 absent from sys.modules); no fd27; no corpus re-run")
cost_mark("registered-run" if OUTD == LANE else "wrapper-rerun", True)
P(f"\n[t+{time.time()-T0:.1f}s] λ202 registered stage complete — "
  f"THE CLOSURE-LEMMA {'LANDS' if lemma_lands else 'DOES NOT LAND'}")
