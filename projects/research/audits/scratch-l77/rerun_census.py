#!/usr/bin/env python3
# λ77 INDEPENDENT census rerun — exp-040 / FE-P3 second hand.
# Re-derives the closed-form moving set from the README/prereg STATEMENT
# (not by copying run_exp040.py's code), rebuilds the universe, re-applies
# PIN-3a, re-runs the full symmetric census + robustness layers + base
# rates, and compares EVERYTHING against the stored results-e040.json.
# Deterministic, exact Fractions, single-threaded, serial.
import importlib.util, json, os, time
from collections import Counter, defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
E040 = os.path.join(ROOT, "experiments/exp-040-arrangement-confinement-closedform")
EXP029 = os.path.join(ROOT, "experiments/exp-029-terminal-sheaf-census")
OUT = open(os.path.join(HERE, "rerun-output.txt"), "w", buffering=1)

def log(s):
    OUT.write(s + "\n")

spec = importlib.util.spec_from_file_location(
    "run_exp029", os.path.join(
        EXP029 + "/run_exp029.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
log("machinery loaded (exp-029 frozen imports)")

# ---- my own closed-form moving set, derived from the registered
# statement: u1-lines w·x1+δ=0 (one per net) + z-row kink lines
# (W1 diag(s) W0)x + W1 diag(s) b0 = 0 (one per z-row per net at parent s);
# moving = every emitted line whose NORMAL (l1,l2) is shared by at least
# one other emitted line at a DIFFERENT offset l3.
def closed_moving(net, net_x, s):
    cand = []
    for n in (net, net_x):
        (W0, b0) = n.layers[0]
        W1 = n.layers[1][0]
        # u1-line: first row of the first layer's affine part
        cand.append((W0[0][0], F(0), b0[0]))
        # z-row kink lines: row i of W1 applied to diag(s)∘(W0 x + b0)
        for i in range(len(W1)):
            a1 = sum(W1[i][j] * s[j] * W0[j][0] for j in range(len(s)))
            a2 = sum(W1[i][j] * s[j] * W0[j][1] for j in range(len(s)))
            b = sum(W1[i][j] * s[j] * b0[j] for j in range(len(s)))
            cand.append((a1, a2, b))
    by_norm = defaultdict(set)
    for l in cand:
        by_norm[l[:2]].add(l[2])
    mov = set()
    for l in cand:
        offs = by_norm[l[:2]]
        if any(o != l[2] for o in offs):
            mov.add(l)
    return sorted(mov)

# ---- my own deep_path-derived moving set (circularity monitor logic,
# reimplemented: u1 lines of both nets + z-row lines from the deep-path
# trans map at parent s, normal-shared-different-offset filter)
def deep_moving(net, net_x, s):
    cand = []
    for n in (net, net_x):
        cand.append((n.layers[0][0][0][0], F(0), n.layers[0][1][0]))
        p = R.deep_path_data(n)
        if (p["key1"], s) in p["levels"][0]["trans"]:
            k2 = p["levels"][0]["trans"][(p["key1"], s)]
            M, v = p["levels"][1]["sigmas"][k2]
            for row, b in zip(M, v):
                cand.append((row[0], row[1], b))
    by_norm = defaultdict(set)
    for l in cand:
        by_norm[l[:2]].add(l[2])
    return sorted(l for l in set(cand)
                  if any(o != l[2] for o in by_norm[l[:2]]))

# ---- universe (prereg §2, PIN-2a redraw rule replicated)
def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

res29 = json.load(open(os.path.join(
    EXP029 + "/results-e029.json")))
fam_wnu = set()
for r in res29["records"]:
    m = r["member"]
    if m.startswith("fam"):
        body = m.strip("fam()")
        p = [q.strip() for q in body.split(",")]
        fam_wnu.add((F(p[0].split("=")[1]), F(p[2].split("=")[1])))
combos30 = {(w, nu) for w in [F(3), F(1, 2), F(-1, 2), F(-3)]
            for nu in [F(1, 3), F(3), F(4), F(-1, 3)]}
log(f"exp-029 fam (w,nu) pairs: {len(fam_wnu)}; exp-030 combos: {len(combos30)}")

def predicted_walls(w, nu):
    ws = {2 * abs(w), -2 * abs(w)}
    if nu > 0:
        ws.add(2 * nu + 2 * abs(w))
    return sorted(ws)

members = []
redraws = []
for k in range(1, 41):
    g = lcg(1000 * k + 80009)
    def v():
        return F(next(g) % 25 - 12, 6)
    def nz():
        x = v()
        while x == 0:
            x = v()
        return x
    w, nu = nz(), nz()
    n_redraw = 0
    while (w, nu) in fam_wnu or (w, nu) in combos30:
        n_redraw += 1
        w, nu = nz(), nz()
    if n_redraw:
        redraws.append((k, n_redraw))
    walls = predicted_walls(w, nu)
    bounds = [walls[0] - 6] + walls + [walls[-1] + 6]
    for i in range(len(bounds) - 1):
        members.append((k, w, nu, (bounds[i] + bounds[i + 1]) / 2, walls))
log(f"redraws (PIN-2a): {redraws}")
log(f"universe: {len(members)} member crossings over "
    f"{len(set((m[1], m[2]) for m in members))} fresh pairs")
allpairs = set((m[1], m[2]) for m in members)
assert not (allpairs & fam_wnu) and not (allpairs & combos30), "FRESHNESS FAIL"

# ---- PIN-3a filter, with classification of each exclusion
clean, boundary = [], []
for (k, w, nu, d, walls) in members:
    dmin = min(abs(d - x) for x in walls)
    xstar = max(x for x in walls if abs(d - x) == dmin)
    dcross = d + (1 if xstar > d else -1) * 2 * dmin
    in_int = [x for x in walls if min(d, dcross) < x < max(d, dcross)]
    on_wall = dcross in walls
    if len(in_int) != 1 or on_wall:
        boundary.append({"k": k, "w": str(w), "nu": str(nu),
                         "delta": str(d), "delta_cross": str(dcross),
                         "walls_in_interval": [str(x) for x in in_int],
                         "endpoint_on_wall": on_wall})
    else:
        clean.append((k, w, nu, d, dcross, walls))
log(f"clean: {len(clean)}, boundary artifacts: {len(boundary)}")
bclass = Counter(("tie_overshoot" if b["endpoint_on_wall"] else
                  "clustered_multiwall" if len(b["walls_in_interval"]) != 1
                  else "other") for b in boundary)
log(f"boundary classification: {dict(bclass)}")
for b in boundary:
    if not b["endpoint_on_wall"] and len(b["walls_in_interval"]) == 1:
        log(f"  UNCLASSIFIED ARTIFACT: {b}")

stored = json.load(open(os.path.join(E040, "results-e040.json")))
log(f"stored boundary == mine: {stored['boundary_artifacts'] == boundary}")

# ---- the census (§4) + robustness (v) + base rates (vi)
t0 = time.time()
n_dims = n_paths = n_aonly = n_bonly = n_fd = 0
p_dims = p_paths = p_aonly = p_bonly = p_fd = 0
n_unch_p = p_unch_p = n_unch_d = p_unch_d = 0
falsifiers = []
mismatch = 0
superset_fail = []
deep_pass_total = 0
deep_changed_total = 0
attrib = Counter()
my_records = []

def regions(kind, s, t, net, net_x, pd, pd_x):
    if kind == "dims1":
        olds = R.e2b.unit_cons_from_state(R.tropics.net_sigma1(net), s) + R.BBOX
        news = R.e2b.unit_cons_from_state(R.tropics.net_sigma1(net_x), s) + R.BBOX
    else:
        olds, news = R.joint_cons(net, s, t, pd), R.joint_cons(net_x, s, t, pd_x)
    return olds, news

def adjacent(olds, news, mov):
    for c in (olds, news):
        if c and any(R.touches(c, l) for l in mov):
            return True
    return False

def attribution(olds, news, mov):
    u1 = adjacent(olds, news, [l for l in mov if l[1] == 0])
    zr = adjacent(olds, news, [l for l in mov if l[1] != 0])
    return ("u1" if u1 and not zr else "zrow" if zr and not u1
            else "both" if u1 and zr else "NEITHER")

for (k, w, nu, d, dcross, walls) in clean:
    net, net_x = R.net_wnu(w, d, nu), R.net_wnu(w, dcross, nu)
    pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)
    stA = {"dims1": pd["dims1"],
           "paths": {kk: v["dim"] for kk, v in pd["paths"].items()}}
    stA["fd"] = {kk for kk, dim in stA["paths"].items()
                 if stA["dims1"][kk[0]] == 2 and dim == 2}
    stB = {"dims1": pd_x["dims1"],
           "paths": {kk: v["dim"] for kk, v in pd_x["paths"].items()}}
    stB["fd"] = {kk for kk, dim in stB["paths"].items()
                 if stB["dims1"][kk[0]] == 2 and dim == 2}
    ch_dims = [s for s in stA["dims1"] if stA["dims1"][s] != stB["dims1"].get(s)]
    a_changed = [(s, t) for (s, t) in stA["paths"]
                 if stA["paths"][(s, t)] != stB["paths"].get((s, t))]
    b_only = [(s, t) for (s, t) in stB["paths"] if (s, t) not in stA["paths"]]
    ch_fd = set(stA["fd"]) ^ set(stB["fd"])
    rec = {"k": k, "w": str(w), "nu": str(nu), "delta": str(d),
           "delta_cross": str(dcross), "walls": [str(x) for x in walls],
           "changed": []}
    def exam(kind, s, t, olds, news):
        global mismatch, deep_pass_total, deep_changed_total
        mov = closed_moving(net, net_x, s)
        dmov = deep_moving(net, net_x, s)
        if set(mov) != set(dmov):
            mismatch += 1
            if not set(dmov) <= set(mov):
                superset_fail.append((k, s, t, kind))
        ok = adjacent(olds, news, mov)
        dok = adjacent(olds, news, dmov)
        deep_changed_total += 1
        deep_pass_total += dok
        attrib[attribution(olds, news, mov)] += 1
        ent = {"kind": kind, "s": list(s),
               "t": (list(t) if t is not None and kind != "dims1" else None),
               "pass": ok, "moving": [str(l) for l in mov]}
        if not ok:
            falsifiers.append((k, w, nu, d, dcross, ent))
        rec["changed"].append(ent)
        return ok
    for s in ch_dims:
        n_dims += 1
        olds, news = regions("dims1", s, None, net, net_x, pd, pd_x)
        p_dims += exam("dims1", s, None, olds, news)
    for (s, t) in a_changed:
        only_a = (s, t) not in stB["paths"]
        if only_a:
            n_aonly += 1
        n_paths += 1
        olds, news = regions("path", s, t, net, net_x, pd, pd_x)
        if only_a:
            news = None
        ok = exam("aonly" if only_a else "path", s, t, olds, news)
        p_paths += ok
        p_aonly += ok if only_a else 0
    for (s, t) in b_only:
        n_bonly += 1
        olds, news = regions("path", s, t, net, net_x, pd, pd_x)
        p_bonly += exam("bonly", s, t, None, news)
    for (s, t) in ch_fd:
        n_fd += 1
        olds, news = regions("path", s, t, net, net_x, pd, pd_x)
        p_fd += exam("fd", s, t, olds, news)
    for (s, t), dim in stA["paths"].items():
        if (s, t) in stB["paths"] and stB["paths"][(s, t)] == dim \
                and (s, t) not in ch_fd:
            n_unch_p += 1
            mov = closed_moving(net, net_x, s)
            olds, _ = regions("path", s, t, net, net_x, pd, pd_x)
            p_unch_p += adjacent(olds, None, mov)
    for s, dim in stA["dims1"].items():
        if stB["dims1"].get(s) == dim and dim is not None:
            n_unch_d += 1
            mov = closed_moving(net, net_x, s)
            olds, news = regions("dims1", s, None, net, net_x, pd, pd_x)
            p_unch_d += adjacent(olds, news, mov)
    my_records.append(rec)
    if len(my_records) % 25 == 0:
        log(f"  ... {len(my_records)}/{len(clean)} records "
            f"({time.time() - t0:.0f}s, {len(falsifiers)} falsifiers)")

tot = n_dims + n_paths + n_bonly + n_fd
ptot = p_dims + p_paths + p_bonly + p_fd
log("")
log(f"RERUN census: clean {len(clean)}, boundary {len(boundary)}")
log(f"changed total {tot}, pass {ptot}")
log(f"  dims1 {p_dims}/{n_dims} | paths {p_paths}/{n_paths} "
    f"(A-only {p_aonly}/{n_aonly}) | B-only {p_bonly}/{n_bonly} "
    f"| fd {p_fd}/{n_fd}")
log(f"falsifiers: {len(falsifiers)}")
log(f"closed!=deep mismatches: {mismatch}/{tot}; "
    f"NOT-superset failures: {len(superset_fail)}")
log(f"SMALLER-DEEP-SET test: {deep_pass_total}/{deep_changed_total}")
log(f"attribution: {dict(attrib)}")
log(f"BASE RATES: unchanged paths {p_unch_p}/{n_unch_p} = "
    f"{p_unch_p / max(1, n_unch_p):.4f}; dims1 {p_unch_d}/{n_unch_d} = "
    f"{p_unch_d / max(1, n_unch_d):.4f}")
log(f"elapsed {time.time() - t0:.0f}s")

# ---- full comparison against the stored record
srec = stored["clean_records"]
log(f"record count match: {len(srec) == len(my_records)}")
diffs = 0
for a, b in zip(srec, my_records):
    ka = (a["k"], a["w"], a["nu"], a["delta"], a["delta_cross"])
    kb = (b["k"], b["w"], b["nu"], b["delta"], b["delta_cross"])
    if ka != kb:
        diffs += 1
        log(f"  KEY DIFF: stored {ka} vs mine {kb}")
    if len(a["changed"]) != len(b["changed"]):
        diffs += 1
        log(f"  CHANGED-LEN DIFF at k={a['k']}")
        continue
    for ea, eb in zip(a["changed"], b["changed"]):
        if (ea["kind"], tuple(ea["s"]), ea["t"], ea["pass"],
                sorted(ea["moving"])) != \
           (eb["kind"], tuple(eb["s"]), eb["t"], eb["pass"],
                sorted(eb["moving"])):
            diffs += 1
            log(f"  ENTRY DIFF at k={a['k']}: stored {ea} vs mine {eb}")
            break
log(f"per-record/per-entry diffs vs stored results-e040.json: {diffs}")
log("DONE")
