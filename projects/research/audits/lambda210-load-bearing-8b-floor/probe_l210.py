#!/usr/bin/env python3
# λ210 (unit 226) — W16-B LOAD-BEARING-8B-FLOOR executor: λ202's
# load-bearing-restricted rung registered + the ≥ 8-half structural-provenance
# derivation checked (the exit-trace lemma, DECLARED at the skeleton §3 BEFORE
# this probe existed — commit aa1644d; the outcome-determination rule frozen
# at skeleton §3.3, never shopped here).
#
# Provenance (dated 2026-11-22; every copied block carries its source pin):
#   - lcg/make_net/net_n/deser/params_equal/net_params: COPIED VERBATIM from
#     λ142 cca_dedup.py l.405-456 via λ187 via λ193 via λ202 probe_l202.py
#     l.102-147 (sha 2fe09e0e… — pinned at the skeleton §0).
#   - flatten_params/junction_move_bytes: COPIED VERBATIM from λ142
#     cca_dedup.py l.500-535 via the same chain (λ202 l.149-165; the frozen
#     CH-MIN convention; the UNADJUDICATED-FLAGGED λ142 table carried — the
#     N5 note binding: the flag attaches to the byte-convention FAMILY,
#     never to the 8-B constant, which is λ151 WIT-MIN-descended and
#     λ193→λ202-adjudicated, byte-identical to the catching-witness costs).
#   - line_point/pc/ser/sigma/f_eval/kink_lines/box_lines/arrangement_vertices:
#     COPIED VERBATIM from λ109 atlas_census.py via the same chain (λ202
#     l.167-229 — the closure-enumeration engine, the λ202 §4 scope pin).
#   - w_corner/b_cost semantics: COPIED from λ151 probe_l151.py l.254-303 via
#     the same chain (λ202 l.231-244, 325-332 — the frozen WIT-MIN statistic).
#   - input_relabel: COPIED VERBATIM from λ187 l.543-551 via λ202 l.251-255.
#   - union_lines_of/closure_scope/point_tag: COPIED from λ202 probe_l202.py
#     l.303-323 (the λ202 lane's own additions; closed lane, READ-ONLY join —
#     probe_l202.py itself NEVER imported, asserted at run end).
#   - NEW λ210 code: the P4 KILL anchors (the FULL 290-point closure
#     reproduction byte-exact vs results-l202.json + the N5 catching-cost
#     byte-identity vs results-l193.json); the symbolic exit-trace-lemma
#     check (skeleton §3.2, exact Fractions); the closed-form B(M) check;
#     the ≥ 8 string-length arithmetic; the outcome booleans per skeleton
#     §3.3; the per-point LB table (the deliverable); the bar booleans;
#     the 120-CPU-s hard-stop guard; the cost ledger.
#
# MACHINERY SCOPE (skeleton P3, binding): NO fd27/λ142-executor import;
# probe_l202.py/probe_l193.py/probe_pair87.py/l78-*.py NEVER imported (closed
# lanes, read-only joins — their RECORDS are the KILL anchors; asserted at
# run end); NO corpus re-run.
#
# F1/F3 discipline: exact integer/Fraction arithmetic in EVERY bar-decision
# path; floats display-only over integer byte sums. Read-only outside this
# lane's outdir; frozen artifacts read-only.
#
# The persistent cost ledger (l210-cost.json) lives in OUTD (the wrapper
# re-run uses its OWN outdir — structural cost-ledger isolation).

import argparse, json, os, time
from fractions import Fraction as F
from itertools import combinations
from collections import Counter

ROOT = "/Users/yannikheizmann/github/research"
LANE = ROOT + "/audits/lambda210-load-bearing-8b-floor"
L202REC = ROOT + "/audits/lambda202-closure-lemma/results-l202.json"
L193REC = ROOT + "/audits/lambda193-rung-lemma/results-l193.json"
L136REC = ROOT + "/audits/lambda136-pair87-anatomy/results-l136.json"
CENSUS = ROOT + "/audits/lambda105-census-base-rate/census-records.jsonl"

T0 = time.time()
def CPU(): return time.process_time()

HARD_STOP_CPU_S = 120          # the frozen hard stop (register l.19, skeleton §4/P5)

parser = argparse.ArgumentParser()
parser.add_argument("--outdir", default=LANE,
                    help="this run's output directory (the wrapper re-run "
                         "uses its OWN — structural cost-ledger isolation)")
args = parser.parse_args()
OUTD = args.outdir
os.makedirs(OUTD, exist_ok=True)
COSTF = OUTD + "/l210-cost.json"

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

RESULTS = {"meta": {"date": "2026-11-22", "lane": "lambda210-load-bearing-8b-floor"}}
def save():
    RESULTS["meta"]["seconds"] = time.time() - T0
    RESULTS["meta"]["cpu_seconds"] = CPU()
    tmp = OUTD + "/results-l210.json.tmp"
    with open(tmp, "w") as f:
        json.dump(RESULTS, f, default=str, indent=1, sort_keys=True)
    os.replace(tmp, OUTD + "/results-l210.json")

# ---- copied verbatim from λ142 cca_dedup.py l.405-456 (via λ187/λ193/λ202) ----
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

# ---- copied verbatim from λ142 cca_dedup.py l.500-535 (CH-MIN) via λ202 ----
def flatten_params(p):
    W1, b1, W2, b2, outw = p
    flat = [x for r in W1 for x in r] + list(b1) \
         + [x for r in W2 for x in r] + list(b2) + list(outw)
    assert len(flat) == 14, len(flat)
    return flat

def junction_move_bytes(pB, pA):
    """CH-MIN serialization of the single-step move pB -> pA (no joiners).
    The λ142 CH-MIN convention — UNADJUDICATED-FLAGGED substrate (the N5
    note: the flag attaches to the convention family, never to the 8-B
    constant, which is λ151 WIT-MIN-descended and λ193→λ202-adjudicated)."""
    b = flatten_params(pB); a = flatten_params(pA)
    changed = [(i, a[i]) for i in range(14) if a[i] != b[i]]
    assert changed, "junction changes nothing"
    return sum(1 + len(str(v)) for _, v in changed) + (len(changed) - 1)

# ---- copied verbatim from λ109 atlas_census.py (via λ187/λ193/λ202) ----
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

# ---- copied from λ151 probe_l151.py l.254-303 via λ202 (the WIT-MIN family) ----
def w_corner(M):
    return [(M, M), (M, -M), (-M, M), (-M, -M)]

def b_cost(pt, v):
    """The FROZEN B statistic (λ202 §3, carried): the λ151 WIT-MIN
    per-witness-point serialization cost WITHOUT separator —
    len(str(Fraction(x))) + len(str(Fraction(y))) + len(str(Fraction(v))) + 2
    (the two commas). The 8-B constant is λ151 WIT-MIN-descended,
    λ193→λ202-ADJUDICATED (the N5 note); the λ142 CH-MIN UNADJUDICATED flag
    attaches to the byte-convention family, never this constant."""
    return len(str(pt[0])) + len(str(pt[1])) + len(str(v)) + 2

# ---- copied verbatim from λ187 l.543-551 (via λ202) ----
def input_relabel(p):
    W1, b1, W2, b2, outw = pc(p)
    W1s = [[r[1], r[0]] for r in W1]
    return tuple(deser(ser((W1s, b1, W2, b2, outw))))

# ---- copied from λ202 probe_l202.py l.303-323 (the closure-scope pin) ----
def union_lines_of(pX, pY):
    return list(dict.fromkeys(kink_lines(pX) + kink_lines(pY)))

def closure_scope(pX, pY, M):
    """THE CLOSURE SCOPE (the λ202 §4 pin, carried unchanged): the vertex
    set of the arrangement of the deduped union kink lines TOGETHER WITH
    the 4 box boundary lines, restricted to the box — exactly the λ151
    W-VERT witness set. Returns (scope_points, union_lines)."""
    lines = union_lines_of(pX, pY)
    return arrangement_vertices(lines, M), lines

def point_tag(pt, M):
    if pt in set(w_corner(M)):
        return "corner"
    if abs(pt[0]) == M or abs(pt[1]) == M:
        return "exit"
    return "interior"

# =====================================================================
# PHASE 0 — substrate assembly + THE P4 KILL ANCHORS (vs results-l202.json,
#           the frozen record; + the N5 byte-identity vs results-l193.json)
# =====================================================================
P(f"[t+{time.time()-T0:.1f}s] PHASE 0: substrate assembly + the KILL anchors")
l202 = json.load(open(L202REC))
l193 = json.load(open(L193REC))

census = {}
for line in open(CENSUS):
    r = json.loads(line)
    census[r["net"]] = r
l136 = json.load(open(L136REC))["F2"]
p87_rep = tuple(deser(l136["census_params_rep"]))
p87_vs = tuple(deser(l136["census_params_vs"]))
assert json.loads(json.dumps(p87_rep, default=str)) == census[223]["params"], "pair-87 rep params"
assert json.loads(json.dumps(p87_vs, default=str)) == census[1705]["params"], "pair-87 vs params"
p87_rep_s = input_relabel(p87_rep)
p87_vs_s = input_relabel(p87_vs)
for pt in [(F(1), F(-3)), (F(2), F(-5)), (F(-13, 4), F(-13, 4)), (F(0), F(0))]:
    assert f_eval(p87_rep_s, pt) == f_eval(p87_rep, (pt[1], pt[0])), pt
    assert f_eval(p87_vs_s, pt) == f_eval(p87_vs, (pt[1], pt[0])), pt
P("pair-87 params byte-matched (λ105 census = λ136 F2 record); input-relabel "
  "sibling f-identity probe 4/4")

LADDER = [F(13, 4), F(15, 4), F(4), F(9, 2), F(6)]
MEMBERS = {"p87": (p87_rep, p87_vs), "p87_swap": (p87_rep_s, p87_vs_s)}

move_bytes = {"p87": junction_move_bytes(p87_rep, p87_vs),
              "p87_swap": junction_move_bytes(p87_rep_s, p87_vs_s)}
assert move_bytes == {"p87": 28, "p87_swap": 28}, move_bytes
P("move bytes recomputed: p87 28 B, p87_swap 28 B (CH-MIN UNADJUDICATED-"
  "FLAGGED family; the N5 note carried: the 8-B constant λ151-WIT-MIN-"
  "descended, λ193→λ202-adjudicated)")

# THE KILL ANCHORS (P4): the FULL 290-point closure reproduction, byte-exact
kill_failures = []
scope_all = []
per_cell = {}
enum_cpu_start = CPU()
hard_stop_hit = False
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
        mine_cell = {
            "n_scope": len(scope_pts), "n_exit": tag_c.get("exit", 0),
            "n_interior": tag_c.get("interior", 0),
            "n_corner": tag_c.get("corner", 0),
            "n_union_lines": len(ulines),
            "min_B": min(r["B"] for r in pts_rec)}
        rec_cell = l202["closure"][key]
        if json.dumps(pts_rec, sort_keys=True, default=str) != \
           json.dumps(rec_cell["pts"], sort_keys=True, default=str):
            kill_failures.append(f"closure pts {key}")
        for k in mine_cell:
            if mine_cell[k] != rec_cell[k]:
                kill_failures.append(f"cell block {key}.{k}")
        per_cell[key] = {"mine": mine_cell, "pts": pts_rec}
        completed_cells.append(key)
        P(f"  {key}: scope {len(scope_pts)} reproduced "
          f"{'BYTE-EXACT' if not kill_failures or key not in str(kill_failures) else 'DIVERGED'}")
    if hard_stop_hit:
        break
enum_cpu = CPU() - enum_cpu_start
scope_label = ("PARTIAL-SCOPE-120s:" + ",".join(completed_cells)
               if hard_stop_hit else None)

# scope-level KILL anchors: totals + distributions + the LB census
n_scope_total = len(scope_all)
lb_all = [r for r in scope_all if r["load_bearing"]]
lb_multiset = dict(sorted(Counter(r["B"] for r in lb_all).items()))
scope_checks = {
    "n_scope_total": (n_scope_total == l202["scope"]["n_scope_total"] == 290),
    "distinct_coordinate_points": (len(set(tuple(r["pt"]) for r in scope_all))
                                   == l202["scope"]["distinct_coordinate_points"]),
    "b_distribution": (dict(sorted(Counter(r["B"] for r in scope_all).items()))
                       == {int(k): v for k, v in l202["scope"]["b_distribution"].items()}),
    "n_lb": (len(lb_all) == 10),
    "lb_b_multiset": (lb_multiset == {8: 4, 11: 2, 13: 4}),
    "completed_cells": (completed_cells == l202["scope"]["completed_cells"]),
}
for name, ok in scope_checks.items():
    if not ok:
        kill_failures.append(f"scope {name}")
P(f"scope anchors: 290 points / {len(lb_all)} LB / LB B multiset "
  f"{ {k: v for k, v in sorted(lb_multiset.items())} } — "
  f"{'ALL EXACT' if not kill_failures else 'KILL: ' + str(kill_failures)}")

# the N5 byte-identity anchor: the LB table's B values == λ193's
# catching_witness_costs (same MEMBERS×LADDER iteration order)
catching_mine = [{"mem_box": r["cell"], "pt": r["pt"], "cost_witmin": r["B"]}
                 for r in lb_all]
n5_identical = json.dumps(catching_mine, sort_keys=True, default=str) == \
    json.dumps(l193["obligation_ii"]["catching_witness_costs"],
               sort_keys=True, default=str)
if not n5_identical:
    kill_failures.append("N5 catching-cost byte-identity")

KILL_FIRED = bool(kill_failures)
RESULTS["kill_anchors"] = {
    "kill_fired": KILL_FIRED,
    "kill_failures": kill_failures,
    "closure_290_points_byte_exact": ("closure pts" not in str(kill_failures)),
    "per_cell_blocks_byte_exact": ("cell block" not in str(kill_failures)),
    "n_total": n_scope_total, "n_lb": len(lb_all),
    "lb_b_multiset": lb_multiset,
    "scope_checks": {k: bool(v) for k, v in scope_checks.items()},
    "n5_catching_costs_byte_identical": n5_identical,
    "pair87_census_byte_match": True,
    "relabel_probe_4_of_4": True,
    "move_bytes": move_bytes,
    "hard_stop_hit": hard_stop_hit,
    "scope_label": scope_label,
    "enum_cpu_s": round(enum_cpu, 4),
}
save()
assert not KILL_FIRED, f"KILL: divergence vs the frozen records: {kill_failures}"
P(f"PHASE 0 COMPLETE: the FULL 290-point closure reproduced BYTE-EXACT; "
  f"10 LB; the B multiset {{8:4, 11:2, 13:4}}; the N5 catching-cost identity "
  f"BYTE-IDENTICAL — NO KILL")

# =====================================================================
# PHASE 1 — THE DECLARED DERIVATION CHECK (skeleton §3.2/§3.3; symbolic,
#           exact Fractions; the outcome per the FROZEN determination rule)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 1: the exit-trace-lemma check (declared "
  f"at skeleton §3 BEFORE this probe existed)")

def composite_line(p, j, s):
    """The (s, j) composite kink line from params (the λ109 kink_lines
    arithmetic, single-line form) — exact Fractions."""
    W1, b1, W2, b2, outw = p
    ae0 = ae1 = F(0); c = b2[j]
    for i in range(2):
        if s[i]:
            ae0 += W2[j][i] * W1[i][0]
            ae1 += W2[j][i] * W1[i][1]
            c += W2[j][i] * b1[i]
    return (ae0, ae1, c)

L_star_rep = composite_line(p87_rep, 0, (1, 1))
L_star_swap = composite_line(p87_rep_s, 0, (1, 1))
assert L_star_rep == (F(-4), F(-1), F(1)), L_star_rep
assert L_star_swap == (F(-1), F(-4), F(1)), L_star_swap
union_all = union_lines_of(p87_rep, p87_vs)
union_all_s = union_lines_of(p87_rep_s, p87_vs_s)
assert L_star_rep in union_all and L_star_swap in union_all_s
P(f"L* identified: rep (−4,−1,1) [−4x − y + 1 = 0]; swap (−1,−4,1) — both "
  f"in the union inventories, as declared at skeleton §3.2")

def trace_check(mem, M):
    """The symbolic exit-trace check at one cell (skeleton §3.2), exact
    Fractions. Returns the per-cell trace record; asserts every identity."""
    pX, pY = MEMBERS[mem]
    x = (M + 1) / 4 if mem == "p87" else F(-M)
    y = F(-M) if mem == "p87" else (M + 1) / 4
    Ls = L_star_rep if mem == "p87" else L_star_swap
    # (b) the on-L* identity, exact
    on_line = (Ls[0] * x + Ls[1] * y + Ls[2] == 0)
    assert on_line, (mem, M)
    # (c) the forced values, symbolic in M (skeleton §3.2(2)), exact
    W1, b1, W2, b2, outw = pX
    h0p = W1[0][0] * x + W1[0][1] * y + b1[0]
    h1p = W1[1][0] * x + W1[1][1] * y + b1[1]
    assert h0p == (M - 1) / 2 and h0p > 0, (mem, M, h0p)
    assert h1p == (M - 3) / 2 and h1p > 0, (mem, M, h1p)
    g0p = W2[0][0] * sigma(h0p) + W2[0][1] * sigma(h1p) + b2[0]
    g1p = W2[1][0] * sigma(h0p) + W2[1][1] * sigma(h1p) + b2[1]
    assert g0p == 0, (mem, M, g0p)                    # ON L*: pre-activation identically 0
    assert g1p == 2 - M and g1p < 0, (mem, M, g1p)
    f_rep = outw[0] * sigma(g0p) + outw[1] * sigma(g1p)
    assert f_rep == 0, (mem, M, f_rep)
    Wv1, bv1, Wv2, bv2, outwv = pY
    h0vp = Wv1[0][0] * x + Wv1[0][1] * y + bv1[0]
    h1vp = Wv1[1][0] * x + Wv1[1][1] * y + bv1[1]
    assert h0vp == (M + 1) / 2 and h0vp > 0, (mem, M, h0vp)
    assert h1vp == 2 and h1vp > 0, (mem, M, h1vp)
    g0vp = Wv2[0][0] * sigma(h0vp) + Wv2[0][1] * sigma(h1vp) + bv2[0]
    g1vp = Wv2[1][0] * sigma(h0vp) + Wv2[1][1] * sigma(h1vp) + bv2[1]
    assert g0vp == -3 and g0vp < 0, (mem, M, g0vp)
    assert g1vp == M - 3 and g1vp > 0, (mem, M, g1vp)
    f_vs = outwv[0] * sigma(g0vp) + outwv[1] * sigma(g1vp)
    assert f_vs == M - 3 and f_vs != 0, (mem, M, f_vs)
    # machine corroboration at the trace point itself
    assert f_eval(pX, (x, y)) == 0 and f_eval(pY, (x, y)) == M - 3
    # (d) the closed-form B(M) (skeleton §3.2(4))
    pred_B = len(str((M + 1) / 4)) + len(str(M)) + 4
    # (e) the ≥ 8 string-length arithmetic (skeleton §3.2(5))
    len_x, len_y, len_v = len(str(x)), len(str(y)), len(str(f_rep))
    assert ((M + 1) / 4).denominator != 1, (mem, M)   # (M+1)/4 ∉ ℤ on the ladder
    assert len(str((M + 1) / 4)) >= 3 and len(str(y)) >= 2, (mem, M)
    return {"cell": f"{mem}@{M}", "pred_pt": [str(x), str(y)],
            "on_L_star": bool(on_line),
            "closed_form_identities": {
                "h0_pre": str(h0p), "h1_pre": str(h1p),
                "g0_pre": str(g0p), "g1_pre": str(g1p), "f_rep": str(f_rep),
                "h0v_pre": str(h0vp), "h1v_pre": str(h1vp),
                "g0v_pre": str(g0vp), "g1v_pre": str(g1vp), "f_vs": str(f_vs)},
            "pred_B_closed_form": pred_B,
            "string_lengths": {"len_x": len_x, "len_y": len_y, "len_v": len_v,
                               "sum_ge8": bool(len_x + len_y + len_v + 2 >= 8)}}

trace_records = []
trace_ok = True
for mem in MEMBERS:
    for M in LADDER:
        tr = trace_check(mem, M)
        key = f"{mem}@{M}"
        # (b) the enumerated LB point == the trace point
        lbs_here = [r for r in per_cell[key]["pts"] if r["load_bearing"]]
        assert len(lbs_here) == 1, (key, len(lbs_here))
        lb_pt = lbs_here[0]["pt"]
        if lb_pt != tr["pred_pt"]:
            trace_ok = False
            P(f"  TRACE MISMATCH at {key}: enumerated {lb_pt} vs pred {tr['pred_pt']}")
        # (c) the record's own values agree with the forced values
        if lbs_here[0]["v_rep"] != "0" or lbs_here[0]["v_vs"] != str(M - 3):
            trace_ok = False
            P(f"  VALUE MISMATCH at {key}")
        # (d) the closed form == the measured B
        if tr["pred_B_closed_form"] != lbs_here[0]["B"]:
            trace_ok = False
            P(f"  B CLOSED-FORM MISMATCH at {key}: "
              f"{tr['pred_B_closed_form']} vs {lbs_here[0]['B']}")
        tr.update({"enumerated_pt": lb_pt, "measured_B": lbs_here[0]["B"],
                   "trace_match": bool(lb_pt == tr["pred_pt"]
                                       and lbs_here[0]["v_rep"] == "0"
                                       and lbs_here[0]["v_vs"] == str(M - 3)
                                       and tr["pred_B_closed_form"] == lbs_here[0]["B"])})
        trace_records.append(tr)
        P(f"  {key}: trace {tr['pred_pt']} == enumerated {lb_pt}; "
          f"v_rep 0 / v_vs {M-3} FORCED; closed-form B {tr['pred_B_closed_form']} "
          f"== measured {lbs_here[0]['B']} — "
          f"{'MATCH' if tr['trace_match'] else 'MISMATCH'}")

# the exhaustion half is certified by the KILL anchors (PHASE 0: exactly 10
# LB points at exactly the trace coordinates — the REGISTRATION statement).
# the equality analysis (skeleton §3.2(5)): B = 8 iff M ∈ {4, 6}
n_at_8 = [r for r in lb_all if r["B"] == 8]
cells_at_8 = sorted(r["cell"] for r in n_at_8)
assert cells_at_8 == ["p87@4", "p87@6", "p87_swap@4", "p87_swap@6"], cells_at_8
for M in LADDER:
    bM = len(str((M + 1) / 4)) + len(str(M)) + 4
    assert (bM == 8) == (M in (F(4), F(6))), (M, bM)

outcome_string_length_class = False       # REFUSED by the skeleton §3.1 argument
outcome_divergence_class = bool(trace_ok and not KILL_FIRED)
outcome_neither_closes = not (outcome_string_length_class or outcome_divergence_class)
P(f"THE OUTCOME PER THE FROZEN RULE (skeleton §3.3): "
  f"string-length-class REFUSED; divergence-class "
  f"{'CLOSES' if outcome_divergence_class else 'FAILS'}; "
  f"NEITHER-CLOSES {'fires' if outcome_neither_closes else 'does not fire'}")

RESULTS["derivation"] = {
    "outcome_string_length_class": outcome_string_length_class,
    "outcome_string_length_class_refusal":
        "the load-bearing predicate constrains the value pair (v_rep != v_vs), "
        "never string lengths; a hypothetical LB witness (2,3) with v_rep '5' "
        "costs 5 B; the λ202 >= 5 idiom cannot strengthen to the LB class "
        "(skeleton §3.1, a proof-level refusal, never a measurement)",
    "outcome_divergence_class": outcome_divergence_class,
    "outcome_neither_closes": outcome_neither_closes,
    "determination_rule": "skeleton §3.3, frozen at commit aa1644d BEFORE the run",
    "exit_trace_lemma": {
        "L_star_rep": [str(c) for c in L_star_rep],
        "L_star_swap": [str(c) for c in L_star_swap],
        "L_star_provenance": "the rep-net composite kink line of second-layer "
                             "unit j=0 under mask s=(1,1) (skeleton §3.2)",
        "trace_records": trace_records,
        "all_trace_matches": bool(all(r["trace_match"] for r in trace_records)),
        "exhaustion_half": "certified by the KILL anchors (PHASE 0: exactly "
                           "10 LB points at exactly the trace coordinates — "
                           "the REGISTRATION statement, decided by the frozen "
                           "record, never hidden)",
        "equality_analysis": {"B_equals_8_iff": ["4", "6"],
                               "cells_at_8": cells_at_8, "n_at_8": len(n_at_8)},
        "honest_scoping": "the 8 constant is divergence × ladder × serialization: "
                          "the closed form B(M) = len(str((M+1)/4)) + len(str(M)) "
                          "+ 4 gives B=6 at the hypothetical off-ladder box M=7 "
                          "(≡3 mod 4); the divergence alone forces >= 6 over "
                          "boxes M>3, never >= 8; the ladder's exclusion of "
                          "M≡3 (mod 4) integer boxes supplies the final +2 "
                          "(skeleton §3.2(6), the CRITIC PIN — never oversold)"},
}
save()

# =====================================================================
# PHASE 2 — THE BAR READ (skeleton §4, pre-committed; both ways) + the
#           per-point LB table (THE DELIVERABLE)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 2: the bar read + the deliverable table")
lb_table = []
for r in lb_all:
    tr = next(t for t in trace_records if t["cell"] == r["cell"])
    lb_table.append({"cell": r["cell"], "pt": r["pt"], "tag": r["tag"],
                     "v_rep": r["v_rep"], "v_vs": r["v_vs"], "B": r["B"],
                     "B_sep": r["B_sep"], "B_vs_value": r["B_vs_value"],
                     "witcoord": r["witcoord"], "addr_tagged": r["addr_tagged"],
                     "on_trace": tr["trace_match"]})
lb_B = [r["B"] for r in lb_all]
min_lb_B = min(lb_B)

bar_a = (min_lb_B >= 8)                     # every LB point >= 8 B
bar_b = (len(n_at_8) >= 1)                  # >= 1 LB point at exactly 8
bar_c = (not hard_stop_hit) and (enum_cpu <= HARD_STOP_CPU_S)
rung_lands = bar_a and bar_b and bar_c and outcome_divergence_class

# F2 co-reads (both value conventions + both serialization reads, exact)
f2 = {"min_lb_B_with_separator": min(r["B_sep"] for r in lb_all),
      "min_lb_B_vs_value": min(r["B_vs_value"] for r in lb_all),
      "note": "the frozen statistic (rep-side value, without separator) "
              "governs; co-reads reported, never adjudicated by preference"}

RESULTS["bars"] = {
    "bar_a_all_lb_ge_8": bar_a, "min_lb_B": min_lb_B,
    "bar_b_tightness_8_attained": bar_b, "n_at_8": len(n_at_8),
    "bar_c_within_120s": bar_c, "enum_cpu_s": round(enum_cpu, 4),
    "hard_stop_hit": hard_stop_hit, "scope_label": scope_label,
    "rung_lands": rung_lands,
}
RESULTS["lb_table"] = lb_table
RESULTS["f2_co_reads"] = f2
save()

# =====================================================================
# PHASE 3 — the machinery-scope asserts + the cost ledger close
# =====================================================================
import sys
for bad in ("probe_l202", "probe_l193", "probe_pair87", "probe_l187",
            "l78-fg-p1", "l78_fg_p1"):
    assert bad not in sys.modules, f"machinery-scope violation: {bad}"
P("machinery-scope asserts PASS: probe_l202/probe_l193/probe_pair87/"
  "l78-* never imported; no fd27; no corpus re-run")

cost_mark("registered-run" if OUTD == LANE else "wrapper-rerun", True)
P(f"\nDONE: bars a={bar_a} b={bar_b} c={bar_c}; outcome divergence-class="
  f"{outcome_divergence_class}; rung_lands={rung_lands}; "
  f"enum {enum_cpu:.4f} CPU-s of the 120-CPU-s hard stop")

with open(OUTD + "/run-output-l210.txt", "w") as f:
    f.write("\n".join(out_lines) + "\n")
