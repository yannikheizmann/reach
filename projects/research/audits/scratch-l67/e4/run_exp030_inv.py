#!/usr/bin/env python3
# run_exp030.py — FE-P2 "wall-carrier classification + arrangement-
# confinement out-of-sample"
# EXECUTES knowledge/frontiers/FE/PREREGISTRATION-FE-P2.md (frozen,
# commit e523c31, 2026-11-19, BEFORE this run).  First-hand executor
# per the prereg's registration disclosure; findings CANDIDATE pending
# λ67 (environment-blocked queue).
#
# IMPLEMENTATION PINS (operationalize prereg §3; deviations = dated
# layer, never silent):
#   PIN-A  Off-wall midpoints: gaps between consecutive predicted
#          walls, plus one outer gap per side bounded 6 beyond the
#          outermost predicted wall; ε = half the nearest-predicted-
#          wall distance; ε-direction +1 (as exp-029 PIN-1).
#   PIN-B  Crossing h = min(1/2, adjacent-gap/3) (adjacent gaps
#          measured to neighboring predicted walls, or the +6 outer
#          markers); crossings are clean by construction; in_int and
#          endpoint checks recorded anyway.
#   PIN-C  Union adjacency exactly as exp-029 FIX-2 (old-or-new
#          region x old-or-new line); strict counts recorded.
#   PIN-D  Moving-line set per parent: u1-line + the x-space z-row
#          creases at that parent from BOTH nets; a line is moving
#          iff the combined set has same (l1,l2) with different l3.
#   PIN-E  L_A carrier (A-wall adjudication) = the moving z-row
#          lines at parent (1,1) (prereg §1's parent-(1,1) crease);
#          changed entries at other parents at an A-wall crossing
#          are RECORDED FINDINGS and fail the clause honestly.
#   PIN-F  Bisection locator on any certified off-wall failure:
#          12 halving steps from the failing [delta0, delta0+eps],
#          bracket recorded, no further adjudication.
#   PIN-G  Calibrations ASSERT expected values (class-9 discipline).

import json
import os
import sys
import time
from fractions import Fraction as F

sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R  # frozen exp-029 machinery, verbatim imports

e2b = R.e2b
tropics = R.tropics
DIM2D = R.DIM2D
BBOX = R.BBOX
touches = R.touches
joint_cons = R.joint_cons
net_wnu = R.net_wnu
compare_nets = R.compare_nets
deep_path_data = R.deep_path_data
structure = R.structure
parse_bits = R.parse_bits
rref_solve = R.rref_solve

OUT = open("run-output.txt", "w", buffering=1)


def log(s):
    print(s)
    OUT.write(s + "\n")


# ---------------- calibration (PIN-G) ----------------
x, piv = rref_solve([[F(1), F(2)], [F(3), F(4)]], [F(5), F(11)])
assert x == [F(1), F(2)], f"rref_solve calibration failed: {x}"
assert DIM2D(BBOX) == 2, f"dim2d calibration failed: {DIM2D(BBOX)}"
log("CALIBRATION rref_solve OK; dim2d(box) = 2 (asserted)")

WS = [F(3), F(1, 2), F(-1, 2), F(-3)]
NUS = [F(1, 3), F(3), F(4), F(-1, 3)]
OUTER = F(6)


def predicted_walls(w, nu):
    ws = {2 * abs(w), -2 * abs(w)}
    if nu > 0:
        ws.add(2 * nu + 2 * abs(w))
    return sorted(ws)


def moving_lines(net, net_x, s):
    """(u1 lines included) all x-space crease lines at parent s from
    both nets, kept iff moving (same (l1,l2), different l3)."""
    w = net.layers[0][0][0][0]
    d, dx = net.layers[0][1][0], net_x.layers[0][1][0]
    lines = [(w, F(0), d), (w, F(0), dx)]
    for n in (net, net_x):
        p = deep_path_data(n)
        if (p["key1"], s) in p["levels"][0]["trans"]:
            k2 = p["levels"][0]["trans"][(p["key1"], s)]
            M, v = p["levels"][1]["sigmas"][k2]
            for row, b in zip(M, v):
                lines.append((row[0], row[1], b))
    uniq = sorted(set(lines))
    return [l for l in uniq
            if any(l[:2] == m[:2] and l[2] != m[2] for m in uniq)]


def changed_entries(net, net_x, cmp2, stA):
    out = []
    for (sd, a, b) in cmp2["combinatorial"]["changed_dims1"]:
        out.append(("dims1", parse_bits(sd), None))
    for (sd, td, a, b) in cmp2["combinatorial"]["changed_paths"]:
        out.append(("path", parse_bits(sd), parse_bits(td)))
    if cmp2["combinatorial"]["fd_changed"]:
        for (s, t) in set(stA["fd"]) ^ set(cmp2["stB"]["fd"]):
            out.append(("fd", s, t))
    return out


def region_cons(kind, s, t, net, net_x, pd, pd_x):
    if kind == "dims1":
        return (e2b.unit_cons_from_state(
                    tropics.net_sigma1(net), s) + BBOX,
                e2b.unit_cons_from_state(
                    tropics.net_sigma1(net_x), s) + BBOX)
    return (joint_cons(net, s, t, pd), joint_cons(net_x, s, t, pd_x))


def adjacent(olds, news, lines):
    return any(touches(c, l) for c in (olds, news) if c
               for l in lines)


records = []
findings = []
t0 = time.time()

log("\n--- FE-P2 out-of-sample census (16 combos) ---")
for w in WS:
    for nu in NUS:
        name = f"fresh(w={w},nu={nu})"
        walls = predicted_walls(w, nu)
        bounds = [walls[0] - OUTER] + walls + [walls[-1] + OUTER]
        mids = [(bounds[i] + bounds[i + 1]) / 2
                for i in range(len(bounds) - 1)]
        rec = {"member": name, "walls": [str(x) for x in walls],
               "offwall": [], "crossings": []}

        # ---- off-wall certified runs (PIN-A) ----
        for m in mids:
            eps = min(abs(m - x) for x in walls) / 2
            na = net_wnu(w, m, nu)
            nb = net_wnu(w, m + eps, nu)
            cmp1 = compare_nets(na, nb)
            entry = {"delta0": str(m), "eps": str(eps),
                     "i_empty": cmp1["i_empty"]}
            if not cmp1["i_empty"]:
                findings.append(
                    f"{name}: certified off-wall eps={eps} at "
                    f"delta={m} produced combinatorial change — "
                    f"WALL FORMULA INCOMPLETE OUT-OF-SAMPLE "
                    f"(RECORDED FINDING); bisecting")
                lo, hi = m, m + eps
                for _ in range(12):
                    mid = (lo + hi) / 2
                    if compare_nets(net_wnu(w, lo, nu),
                                    net_wnu(w, mid, nu))["i_empty"]:
                        lo = mid
                    else:
                        hi = mid
                entry["bisect_bracket"] = [str(lo), str(hi)]
                findings.append(
                    f"{name}: unpinned wall localized in "
                    f"({lo}, {hi}) (bracket, not adjudicated)")
            rec["offwall"].append(entry)

        # ---- crossing runs (PIN-B) ----
        for wl in walls:
            left = max([b for b in bounds if b < wl])
            right = min([b for b in bounds if b > wl])
            h = min(F(1, 2), (wl - left) / 3, (right - wl) / 3)
            d1, d2 = wl - h, wl + h
            na, nb = net_wnu(w, d1, nu), net_wnu(w, d2, nu)
            cmp2 = compare_nets(na, nb)
            stA = structure(na)
            pd, pd_x = deep_path_data(na), deep_path_data(nb)
            u1_lines = [(w, F(0), d1), (w, F(0), d2)]
            changed = changed_entries(na, nb, cmp2, stA)
            is_a_wall = (nu > 0 and wl == 2 * nu + 2 * abs(w))
            la_lines = [l for l in moving_lines(na, nb, (1, 1))
                        if l[:2] != (w, F(0))] if is_a_wall \
                else None
            ent = {"wall": str(wl), "type": "A" if is_a_wall else "U",
                   "delta_from": str(d1), "delta_to": str(d2),
                   "i_empty": cmp2["i_empty"],
                   "n_changed": len(changed), "bad": [],
                   "bad_strict": [], "a_bad": [], "u_bad": [],
                   "conf_bad": []}
            if not cmp2["i_empty"]:
                findings.append(
                    f"{name}: predicted wall {wl} crossing produced "
                    f"NO change (predicted-wall miss)")
            for (kind, s, t) in changed:
                olds, news = region_cons(kind, s, t, na, nb, pd, pd_x)
                u_adj = adjacent(olds, news, u1_lines)
                strict_u = bool(olds) and any(
                    touches(olds, l) for l in u1_lines)
                mov = moving_lines(na, nb, s)
                conf = adjacent(olds, news, mov)
                if not u_adj:
                    ent["bad"].append([kind, str(s), str(t)])
                if not strict_u:
                    ent["bad_strict"].append([kind, str(s), str(t)])
                if not conf:
                    ent["conf_bad"].append([kind, str(s), str(t)])
                if is_a_wall:
                    other_parent = (s != (1, 1))
                    la_adj = adjacent(olds, news, la_lines) \
                        if not other_parent else False
                    if not la_adj or u_adj or other_parent:
                        ent["a_bad"].append([kind, str(s), str(t),
                                             f"parent={s}"])
                        if other_parent:
                            findings.append(
                                f"{name}: A-wall crossing changed an "
                                f"entry at parent {s} != (1,1) "
                                f"(RECORDED FINDING)")
                        elif u_adj:
                            findings.append(
                                f"{name}: A-wall crossing changed a "
                                f"u1-ADJACENT entry (carrier-"
                                f"specificity FAIL) (RECORDED "
                                f"FINDING)")
                        else:
                            findings.append(
                                f"{name}: A-wall crossing changed a "
                                f"non-L_A-adjacent entry (RECORDED "
                                f"FINDING)")
                else:
                    if not u_adj:
                        ent["u_bad"].append([kind, str(s), str(t)])
                        findings.append(
                            f"{name}: U-wall crossing changed a "
                            f"non-u1-adjacent entry {kind} {s} "
                            f"(RECORDED FINDING)")
            rec["crossings"].append(ent)
        records.append(rec)
        log(f"  {name}: walls={rec['walls']} "
            f"offwall={len(rec['offwall'])} runs "
            f"crossings={len(rec['crossings'])} "
            f"({time.time()-t0:.0f}s)")

# ---------------- adjudication ----------------
log("\n" + "=" * 70)
log("ADJUDICATION (pre-registered criteria, prereg FE-P2 §4)")
log("=" * 70)
n_off = sum(len(r["offwall"]) for r in records)
n_off_fail = sum(1 for r in records for e in r["offwall"]
                 if not e["i_empty"])
log(f"P-FE2-1a: certified off-wall runs {n_off}, failures "
    f"{n_off_fail} (predicted 0)")
n_cross = sum(len(r["crossings"]) for r in records)
n_cross_fire = sum(1 for r in records for e in r["crossings"]
                   if not e["i_empty"])
log(f"P-FE2-1a: wall crossings {n_cross}, fired {n_cross_fire} "
    f"(predicted all)")
u_total = sum(e["n_changed"] for r in records for e in
              r["crossings"] if e["type"] == "U")
u_bad = sum(len(e["u_bad"]) for r in records for e in
            r["crossings"] if e["type"] == "U")
log(f"P-FE2-1b U-walls: changed entries {u_total}, "
    f"non-u1-adjacent {u_bad} (predicted 0)")
a_total = sum(e["n_changed"] for r in records for e in
              r["crossings"] if e["type"] == "A")
a_bad = sum(len(e["a_bad"]) for r in records for e in
            r["crossings"] if e["type"] == "A")
log(f"P-FE2-1b A-walls: changed entries {a_total}, carrier-"
    f"failures {a_bad} (predicted 0)")
conf_total = sum(e["n_changed"] for r in records for e in
                 r["crossings"])
conf_bad = sum(len(e["conf_bad"]) for r in records for e in
               r["crossings"])
log(f"P-FE2-2 arrangement-confinement: changed entries "
    f"{conf_total}, failures {conf_bad} (predicted 0)")

if findings:
    log(f"\nRECORDED FINDINGS ({len(findings)}):")
    for f in findings:
        log(f"  * {f} (RECORDED FINDING)")
else:
    log("\nNO findings — all pre-registered predictions hold "
        "out-of-sample.")

json.dump({"records": records, "findings": findings},
          open("results-e030.json", "w"), indent=1)
log(f"\nwrote results-e030.json; total {time.time()-t0:.0f}s")
OUT.close()
