#!/usr/bin/env python3
# run_exp040.py — FE-P3: the arrangement-confinement law in its
# REFUTABLE CLOSED FORM, on a FRESH pinned universe.
# EXECUTES experiments/exp-040-arrangement-confinement-closedform/
# PREREGISTRATION-FE-P3.md (frozen, commit c84e863 + PIN-3a dated
# layer 5d40bc0, 2026-11-20). Executor: first hand (prereg committed
# before this run; two-hands rule binds at registration — findings
# CANDIDATE pending the second hand).
#
# IMPLEMENTATION PINS (recorded BEFORE the run; frozen prereg intact):
#   PIN-2a  Freshness collisions: k=8's first draw hit an exp-030
#           combo ((−1/2, 1/3)) and the §2 assertion fired as designed.
#           Handling rule (deterministic, recorded before ANY census
#           data exists — the first run crashed in universe
#           construction with 0 records computed): on collision,
#           redraw BOTH w and ν from the same per-k LCG stream
#           (nonzero rule as §2) until the pair is fresh; every
#           collision is logged to the output. This operationalizes
#           §2's assertion (which pins the freshness GUARANTEE) without
#           altering it.
#   PIN-3a  Clean-crossing filter applied explicitly (see the dated
#           layer on the prereg): open interval (δ, dcross) contains
#           EXACTLY one registered wall, dcross off-wall; excluded
#           records preserved as boundary_artifacts.
#   PIN-7a  Cache audit: NO module-level net-keyed caches exist in the
#           imported machinery (deep_path_data recomputes per call;
#           verified by source inspection of exp-007's deep_path_data
#           and exp-003's build_dadd_full — no memo dicts). The
#           class-10 guardrail is therefore satisfied vacuously;
#           recorded here so the second hand can re-check.
#   PIN-7b  The closed-form moving set is `closed_lines` VERBATIM from
#           audits/scratch-l66b/audit67_census.py (the adjudicated
#           second hand's function). The deep_path-derived
#           `moving_lines_deep` is computed ONLY as the circularity
#           monitor (§5), never as the prediction.
import importlib.util, json, os, time
from collections import Counter
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

OUTP = open(os.path.join(HERE, "run-output.txt"), "w", buffering=1)


def log(s):
    OUTP.write(s + "\n")
    print(s)


# ---------------- frozen machinery (exp-029 verbatim imports) --------
spec = importlib.util.spec_from_file_location(
    "run_exp029", os.path.join(
        ROOT, "exp-029-terminal-sheaf-census/run_exp029.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
e2b, tropics, BBOX = R.e2b, R.tropics, R.BBOX
net_wnu = R.net_wnu
log("machinery loaded (exp-029 frozen imports)")


# ---------------- closed form (VERBATIM the adjudicated restatement) --
def closed_lines(net, net_x, s):
    """Closed-form moving set from NET PARAMETERS ONLY (no
    deep_path_data): u1 kink lines + z-row kink lines at parent s,
    each net in its own parameters. Verbatim audit67_census.py."""
    W0, b0 = net.layers[0]
    W0x, b0x = net_x.layers[0]
    W1, _ = net.layers[1]
    lines = []
    for (W0_, b0_) in ((W0, b0), (W0x, b0x)):
        lines.append((W0_[0][0], F(0), b0_[0]))           # u1-line
        M = [[sum(W1[i][j] * s[j] * W0_[j][k] for j in range(2))
              for k in range(2)] for i in range(len(W1))]
        v = [sum(W1[i][j] * s[j] * b0_[j] for j in range(2))
             for i in range(len(W1))]
        for row, b in zip(M, v):
            lines.append((row[0], row[1], b))
    uniq = sorted(set(lines))
    return [l for l in uniq
            if any(l[:2] == m[:2] and l[2] != m[2] for m in uniq)]


def moving_lines_deep(net, net_x, s):
    """deep_path-derived moving set — CIRCULARITY MONITOR ONLY (§5)."""
    w = net.layers[0][0][0][0]
    d, dx = net.layers[0][1][0], net_x.layers[0][1][0]
    lines = [(w, F(0), d), (w, F(0), dx)]
    for n in (net, net_x):
        p = R.deep_path_data(n)
        if (p["key1"], s) in p["levels"][0]["trans"]:
            k2 = p["levels"][0]["trans"][(p["key1"], s)]
            M, v = p["levels"][1]["sigmas"][k2]
            for row, b in zip(M, v):
                lines.append((row[0], row[1], b))
    uniq = sorted(set(lines))
    return [l for l in uniq
            if any(l[:2] == m[:2] and l[2] != m[2] for m in uniq)]


def predicted_walls(w, nu):
    """The registered Wall Law F-33.1 — defines the moves (not tested)."""
    ws = {2 * abs(w), -2 * abs(w)}
    if nu > 0:
        ws.add(2 * nu + 2 * abs(w))
    return sorted(ws)


def regions(kind, s, t, net, net_x, pd, pd_x):
    """Test objects (the entry's regions), frozen machinery verbatim."""
    if kind == "dims1":
        olds = e2b.unit_cons_from_state(tropics.net_sigma1(net), s) + BBOX
        news = e2b.unit_cons_from_state(
            tropics.net_sigma1(net_x), s) + BBOX
    else:
        olds = R.joint_cons(net, s, t, pd)
        news = R.joint_cons(net_x, s, t, pd_x)
    return olds, news


def adjacent(olds, news, lines):
    return any(R.touches(c, l) for c in (olds, news) if c
               for l in lines)


# ---------------- fresh universe (§2, pinned LCG) --------------------
def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


res29 = json.load(open(os.path.join(
    ROOT, "exp-029-terminal-sheaf-census/results-e029.json")))
fam_wnu = set()
for r in res29["records"]:
    m = r["member"]
    if m.startswith("fam"):
        body = m.strip("fam()")
        p = [q.strip() for q in body.split(",")]
        fam_wnu.add((F(p[0].split("=")[1]), F(p[2].split("=")[1])))
log(f"exp-029 fam (w,nu) pairs: {len(fam_wnu)}")
combos30 = {(w, nu) for w in [F(3), F(1, 2), F(-1, 2), F(-3)]
            for nu in [F(1, 3), F(3), F(4), F(-1, 3)]}

members = []
for k in range(1, 41):
    g = lcg(1000 * k + 80009)

    def v():
        return F(next(g) % 25 - 12, 6)

    w = v()
    while w == 0:
        w = v()
    nu = v()
    while nu == 0:
        nu = v()
    n_redraw = 0
    while (w, nu) in fam_wnu or (w, nu) in combos30:
        n_redraw += 1
        w = v()
        while w == 0:
            w = v()
        nu = v()
        while nu == 0:
            nu = v()
    if n_redraw:
        log(f"k={k}: {n_redraw} freshness redraw(s) (PIN-2a)")
    walls = predicted_walls(w, nu)
    bounds = [walls[0] - 6] + walls + [walls[-1] + 6]
    mids = [(bounds[i] + bounds[i + 1]) / 2
            for i in range(len(bounds) - 1)]
    for d in mids:
        members.append((k, w, nu, d, walls))
log(f"universe: {len(members)} member crossings over "
    f"{len(set((m[1], m[2]) for m in members))} fresh (w,nu) pairs "
    f"(seeds 1000k+80009, k=1..40)")

# ---------------- the census (§3 + PIN-3a, §4, §5, §6) ----------------
t0 = time.time()
n_clean = n_boundary = 0
n_dims = n_dims_pass = 0
n_paths = n_paths_pass = 0
n_aonly = n_aonly_pass = n_bonly = n_bonly_pass = 0
n_fd = n_fd_pass = 0
n_unch_paths = n_unch_paths_pass = 0
n_unch_dims = n_unch_dims_pass = 0
n_circ_mismatch = 0
pos_hist, geo_hist = Counter(), Counter()
carried = Counter()
parent_kind = Counter()
falsifiers = []
boundary_artifacts = []
clean_records = []


def exam(kind, s, t, olds, news, net, net_x, rec):
    """One changed entry: closed-form prediction + adjacency + stats.
    Returns ok."""
    global n_circ_mismatch
    mov = closed_lines(net, net_x, s)
    if set(mov) != set(moving_lines_deep(net, net_x, s)):
        n_circ_mismatch += 1
    ok = adjacent(olds, news, mov)
    pos_hist[len(mov)] += 1
    geo_hist[len({(l[0], l[1]) for l in mov})] += 1
    parent_kind["s0active" if s[0] == 1 else "s0inactive"] += 1
    u1 = adjacent(olds, news, [l for l in mov if l[1] == 0])
    zr = adjacent(olds, news, [l for l in mov if l[1] != 0])
    carried["u1" if u1 and not zr else
            "zrow" if zr and not u1 else
            "both" if u1 and zr else "NEITHER"] += 1
    ent = {"kind": kind, "s": list(s),
           "t": (list(t) if t is not None and kind != "dims1" else None),
           "pass": ok,
           "moving": [str(l) for l in mov]}
    if not ok:
        falsifiers.append({"k": rec["k"], "w": rec["w"],
                           "nu": rec["nu"], "delta": rec["delta"],
                           "delta_cross": rec["delta_cross"],
                           "entry": ent,
                           "olds": [str(c) for c in olds] if olds else None,
                           "news": [str(c) for c in news] if news else None})
    rec["changed"].append(ent)
    return ok


for (k, w, nu, d, walls) in members:
    dmin = min(abs(d - x) for x in walls)
    xstar = max(x for x in walls if abs(d - x) == dmin)
    dcross = d + (1 if xstar > d else -1) * 2 * dmin
    in_int = [x for x in walls if min(d, dcross) < x < max(d, dcross)]
    on_wall = dcross in walls
    if len(in_int) != 1 or on_wall:
        n_boundary += 1
        boundary_artifacts.append(
            {"k": k, "w": str(w), "nu": str(nu), "delta": str(d),
             "delta_cross": str(dcross),
             "walls_in_interval": [str(x) for x in in_int],
             "endpoint_on_wall": on_wall})
        continue
    n_clean += 1
    net, net_x = net_wnu(w, d, nu), net_wnu(w, dcross, nu)
    pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)
    stA = {"dims1": pd["dims1"],
           "paths": {kk: v["dim"] for kk, v in pd["paths"].items()}}
    stA["fd"] = {kk for kk, dim in stA["paths"].items()
                 if stA["dims1"][kk[0]] == 2 and dim == 2}
    stB = {"dims1": pd_x["dims1"],
           "paths": {kk: v["dim"] for kk, v in pd_x["paths"].items()}}
    stB["fd"] = {kk for kk, dim in stB["paths"].items()
                 if stB["dims1"][kk[0]] == 2 and dim == 2}
    ch_dims = [s for s in stA["dims1"]
               if stA["dims1"][s] != stB["dims1"].get(s)]
    a_changed = [(s, t) for (s, t) in stA["paths"]
                 if stA["paths"][(s, t)] != stB["paths"].get((s, t))]
    b_only = [(s, t) for (s, t) in stB["paths"]
              if (s, t) not in stA["paths"]]
    ch_fd = set(stA["fd"]) ^ set(stB["fd"])
    rec = {"k": k, "w": str(w), "nu": str(nu), "delta": str(d),
           "delta_cross": str(dcross), "walls": [str(x) for x in walls],
           "changed": []}
    # ---- dims1 (symmetric)
    for s in ch_dims:
        n_dims += 1
        olds, news = regions("dims1", s, None, net, net_x, pd, pd_x)
        n_dims_pass += exam("dims1", s, None, olds, news, net, net_x, rec)
    # ---- paths: A-side changed (incl. A-only) + B-only (symmetric)
    for (s, t) in a_changed:
        only_a = (s, t) not in stB["paths"]
        if only_a:
            n_aonly += 1
        n_paths += 1
        olds, news = regions("path", s, t, net, net_x, pd, pd_x)
        if only_a:
            news = None
        ok = exam(("aonly" if only_a else "path"), s, t,
                  olds, news, net, net_x, rec)
        n_paths_pass += ok
        n_aonly_pass += ok if only_a else 0
    for (s, t) in b_only:
        n_bonly += 1
        olds, news = regions("path", s, t, net, net_x, pd, pd_x)
        ok = exam("bonly", s, t, None, news, net, net_x, rec)
        n_bonly_pass += ok
    # ---- fd
    for (s, t) in ch_fd:
        n_fd += 1
        olds, news = regions("path", s, t, net, net_x, pd, pd_x)
        n_fd_pass += exam("fd", s, t, olds, news, net, net_x, rec)
    # ---- controls: unchanged entries under the same test (§5)
    for (s, t), dim in stA["paths"].items():
        if (s, t) in stB["paths"] and stB["paths"][(s, t)] == dim \
                and (s, t) not in ch_fd:
            n_unch_paths += 1
            mov = closed_lines(net, net_x, s)
            olds, _ = regions("path", s, t, net, net_x, pd, pd_x)
            n_unch_paths_pass += adjacent(olds, None, mov)
    for s, dim in stA["dims1"].items():
        if stB["dims1"].get(s) == dim and dim is not None:
            n_unch_dims += 1
            mov = closed_lines(net, net_x, s)
            olds, news = regions("dims1", s, None, net, net_x, pd, pd_x)
            n_unch_dims_pass += adjacent(olds, news, mov)
    clean_records.append(rec)
    if (n_clean % 20) == 0:
        log(f"  ... {n_clean} clean crossings ({time.time() - t0:.0f}s,"
            f" {len(falsifiers)} falsifiers)")

# ---------------- §6 verdict ----------------------------------------
n_changed_total = n_dims + n_paths + n_bonly + n_fd
n_pass_total = n_dims_pass + n_paths_pass + n_bonly_pass + n_fd_pass
log("")
log(f"clean crossings: {n_clean} (boundary artifacts: {n_boundary})")
log(f"CHANGED entries (symmetric census, incl. B-only): "
    f"{n_changed_total}, pass {n_pass_total}")
log(f"  dims1: {n_dims_pass}/{n_dims} | paths(A-side incl. A-only): "
    f"{n_paths_pass}/{n_paths} (A-only: {n_aonly_pass}/{n_aonly})"
    f" | B-only: {n_bonly_pass}/{n_bonly} | fd: {n_fd_pass}/{n_fd}")
log(f"falsifiers: {len(falsifiers)}")
log(f"moving-line POSITIONS per changed entry: {dict(pos_hist)}")
log(f"moving-line distinct NORMALS per changed entry: {dict(geo_hist)}")
log(f"changed entries by parent kind: {dict(parent_kind)}")
log(f"pass carried by: {dict(carried)}")
log(f"CIRCULARITY monitor: closed-form != deep_path moving sets: "
    f"{n_circ_mismatch}/{n_changed_total}")
log(f"CONTROL unchanged path entries: pass {n_unch_paths_pass}"
    f"/{n_unch_paths} = {n_unch_paths_pass / max(1, n_unch_paths):.4f}")
log(f"CONTROL unchanged dims1 entries: pass {n_unch_dims_pass}"
    f"/{n_unch_dims} = {n_unch_dims_pass / max(1, n_unch_dims):.4f}")

verdict = ("REFUTED at this scope" if falsifiers else
           "CONFIRMED at this fresh universe (0 falsifiers over the "
           "full symmetric census; closed-form prediction; "
           "out-of-cohort)")
log(f"\nVERDICT (§6 PRIMARY): {verdict}")

results = {
    "prereg": "PREREGISTRATION-FE-P3.md (c84e863 + PIN-3a 5d40bc0)",
    "universe": {"members": len(members), "clean": n_clean,
                 "boundary_artifacts": n_boundary,
                 "fresh_pairs": len(set((m[1], m[2])
                                        for m in members))},
    "census": {
        "changed_total": n_changed_total, "pass_total": n_pass_total,
        "dims1": [n_dims_pass, n_dims],
        "paths_a_side": [n_paths_pass, n_paths],
        "a_only": [n_aonly_pass, n_aonly],
        "b_only": [n_bonly_pass, n_bonly],
        "fd": [n_fd_pass, n_fd]},
    "falsifier_count": len(falsifiers),
    "falsifiers": falsifiers,
    "controls": {
        "unchanged_paths": [n_unch_paths_pass, n_unch_paths],
        "unchanged_dims1": [n_unch_dims_pass, n_unch_dims]},
    "attribution": dict(carried),
    "moving_positions_hist": {str(k): v for k, v in pos_hist.items()},
    "moving_normals_hist": {str(k): v for k, v in geo_hist.items()},
    "parent_kind": dict(parent_kind),
    "circularity_mismatches": n_circ_mismatch,
    "boundary_artifacts": boundary_artifacts,
    "clean_records": clean_records,
    "verdict": verdict,
    "elapsed_seconds": time.time() - t0,
}
with open(os.path.join(HERE, "results-e040.json"), "w") as fh:
    json.dump(results, fh, indent=1, default=str)
log(f"results written ({time.time() - t0:.0f}s total)")
