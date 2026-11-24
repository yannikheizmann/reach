#!/usr/bin/env python3
# H046-P4: the k1 <= 2 falsification battery — can a fingerprint
# class split into pockets with at most TWO first-layer units?
#
# Preregistered (hypotheses/H046-*.md, dated block): arms A
# (trained k1=2, fold/bump x 100 seeds), B (trained power check,
# k1 in {3,4} x fold/bump x 50), C (random k1 <= 2: [2,1,4,1],
# [2,1,8,1] x50; [2,2,{3,4,6,8},1] x100; [2,2,12,1] x40), D
# (random power check k1 >= 3: [2,{3,4},{2,8},1] x100).
# K-land: >=1 pocketed k1<=2 net -> lemma FALSE (book the
# counterexample + mechanism). W: 0 pocketed k1<=2 AND >=1 in
# arm B -> strong falsification fence (conjecture with fence).
# AMBIGUOUS: 0 pocketed k1<=2 and none in B. X: any eval
# mismatch. Positive control in smoke: tr-bump-a1-s0 (corpus
# seed 1310) MUST be re-detected pocketed; pencil law PASS.

import os, sys, json, time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P1 = _load("h046_p1", os.path.join(HERE, "h046_probe.py"))
CEN = _load("census", os.path.join(ROOT, "experiments",
                                   "exp-024-trained-net-scale-probe",
                                   "census.py"))

def to_p1_net(net):
    return (list(net.sizes), [(W, b) for (W, b) in net.layers])

def region_term(net_t, cell):
    s1, s2 = cell["s1"], cell["s2"]
    pre2 = P1.pre_affines(net_t, 2, s1)
    W3, b3 = net_t[1][2]
    a = sum(W3[0][j] * pre2[j][0] if s2[j] else 0 for j in range(len(s2)))
    b = sum(W3[0][j] * pre2[j][1] if s2[j] else 0 for j in range(len(s2)))
    c = (b3[0] + sum(W3[0][j] * pre2[j][2] if s2[j] else 0
                     for j in range(len(s2))))
    return (a, b, c)

def interior_probes(poly, k=4):
    n = len(poly)
    return [tuple(sum(poly[(i + m) % n][c] for m in range(3)) / 3
                  for c in (0, 1)) for i in range(min(k, n))]

def pockets_and_profile(net_t):
    cells = P1.enumerate_cells(net_t)
    n = len(cells)
    classes = {}
    for i, c in enumerate(cells):
        classes.setdefault(c["s2"], []).append(i)
    adj = []
    for i in range(n):
        for j in range(i + 1, n):
            A, B = cells[i]["poly"], cells[j]["poly"]
            shared = False
            for a in range(len(A)):
                p1, q1 = A[a], A[(a + 1) % len(A)]
                for b in range(len(B)):
                    p2, q2 = B[b], B[(b + 1) % len(B)]
                    if P1.segs_overlap(p1, q1, p2, q2):
                        shared = True; break
                if shared: break
            if shared:
                fs2 = [t for t in range(len(cells[i]["s2"]))
                       if cells[i]["s2"][t] != cells[j]["s2"][t]]
                adj.append((i, j, len(fs2) > 0))
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for (i, j, vis) in adj:
        if not vis:
            a, b = find(i), find(j)
            if a != b: parent[a] = b
    comps = {}
    for i in range(n): comps.setdefault(find(i), []).append(i)
    inv_part = sorted(sorted(v) for v in comps.values())
    cls_part = sorted(sorted(v) for v in classes.values())
    comp_of = {}
    for k, members in enumerate(inv_part):
        for i in members: comp_of[i] = k
    class_pockets = {}
    for s2, members in classes.items():
        comps_in_class = {comp_of[i] for i in members}
        class_pockets["|".join(map(str, s2))] = len(comps_in_class)
    return {"n_cells": n, "n_fp": len(classes),
            "max_class": max(len(v) for v in classes.values()),
            "law_pass": (inv_part == cls_part),
            "n_pocketed_classes": sum(1 for v in class_pockets.values()
                                      if v > 1),
            "total_pockets": sum(class_pockets.values()),
            "pockets_per_class": class_pockets}, cells

def eval_agreement(rpnet, net_t, cells):
    mism = 0; checked = 0
    for cell in cells:
        term = region_term(net_t, cell)
        for pt in interior_probes(cell["poly"]):
            got = term[0] * pt[0] + term[1] * pt[1] + term[2]
            want = CEN.R.net_eval(rpnet, pt)
            checked += 1
            if got != want: mism += 1
    return mism, checked

def trained_net(task, sizes, seed):
    X, y = CEN.make_task(task, 300, CEN.TASK_SEED[task])
    Ws, bs = CEN.train_mlp(sizes, X, y, seed)
    return CEN.rationalized_net(sizes, Ws, bs)

def build_arms():
    arms = []
    # Arm A: trained k1=2, fold/bump, 100 seeds each
    for bti, task in ((0, "fold"), (1, "bump")):
        for si in range(100):
            seed = 30000 + 100 * bti + si
            arms.append(("A", f"{task}-k1z2-s{si}", task, 2,
                         trained_net(task, [2, 2, 3, 1], seed)))
    # Arm B: trained power check, k1 in {3,4}, fold/bump, 50 seeds
    for ai, sizes in ((0, [2, 3, 2, 1]), (1, [2, 4, 2, 1])):
        for bti, task in ((0, "fold"), (1, "bump")):
            for si in range(50):
                seed = 32000 + 100 * ai + 10 * bti + si
                arms.append(("B", f"{task}-k1{sizes[1]}-s{si}", task,
                             sizes[1],
                             trained_net(task, sizes, seed)))
    # Arm C: random k1 <= 2
    C_ARCHS = [([2, 1, 4, 1], 50), ([2, 1, 8, 1], 50),
               ([2, 2, 3, 1], 100), ([2, 2, 4, 1], 100),
               ([2, 2, 6, 1], 100), ([2, 2, 8, 1], 100),
               ([2, 2, 12, 1], 40)]
    for ci, (sizes, nseed) in enumerate(C_ARCHS):
        for si in range(nseed):
            seed = 40000 + 1000 * ci + si
            arms.append(("C", f"rnd-{sizes}-s{si}", "rnd", sizes[1],
                         CEN.random_net(sizes, seed)))
    # Arm D: random power check, k1 >= 3
    D_ARCHS = [[2, 3, 2, 1], [2, 3, 8, 1], [2, 4, 2, 1], [2, 4, 8, 1]]
    for ci, sizes in enumerate(D_ARCHS):
        for si in range(100):
            seed = 50000 + 1000 * ci + si
            arms.append(("D", f"rnd-{sizes}-s{si}", "rnd", sizes[1],
                         CEN.random_net(sizes, seed)))
    return arms

def main():
    t0 = time.time()
    # ---- SMOKE (before the fire) ----
    pencil_t = P1.net_pencil()  # already the P1 tuple convention
    prof, cells = pockets_and_profile(pencil_t)
    assert prof["law_pass"], "smoke: pencil law must PASS"
    assert prof["n_pocketed_classes"] == 0, "smoke: pencil pocket-free"
    print("SMOKE pencil: cells=%d law=PASS pocket_free" % prof["n_cells"])
    # positive control: the P2 counterexample MUST be pocketed
    a1 = trained_net("bump", [2, 3, 2, 1], 1310)
    prof1, cells1 = pockets_and_profile(to_p1_net(a1))
    m1, c1 = eval_agreement(a1, to_p1_net(a1), cells1)
    print("SMOKE tr-bump-a1-s0: cells=%d pocketed_cls=%d eval=%d/%d"
          % (prof1["n_cells"], prof1["n_pocketed_classes"],
             c1 - m1, c1))
    assert prof1["n_pocketed_classes"] >= 1, \
        "smoke: a1 positive control must show a pocket"
    assert m1 == 0
    # fresh random nets: eval clean
    for sizes, seed in (([2, 2, 4, 1], 40003), ([2, 3, 8, 1], 50007)):
        rn = CEN.random_net(sizes, seed)
        profx, cellsx = pockets_and_profile(to_p1_net(rn))
        mx, cx = eval_agreement(rn, to_p1_net(rn), cellsx)
        print("SMOKE rnd-%s: cells=%d eval=%d/%d"
              % (sizes, profx["n_cells"], cx - mx, cx))
        assert mx == 0
    print("SMOKE CLEAN; firing the preregistered arms")
    # ---- FIRE ----
    arms = build_arms()
    rows = []
    n_eval_ok = 0
    pocketed = []
    for (arm, tag, task, k1, rpnet) in arms:
        net_t = to_p1_net(rpnet)
        prof, cells = pockets_and_profile(net_t)
        mism, checked = eval_agreement(rpnet, net_t, cells)
        if mism == 0: n_eval_ok += 1
        else:
            print("X-PROTOCOL: eval mismatch on %s (%d/%d)"
                  % (tag, checked - mism, checked))
            sys.exit(2)
        row = {"arm": arm, "tag": tag, "task": task, "k1": k1,
               "sizes": rpnet.sizes, **prof,
               "eval_checked": checked}
        rows.append(row)
        if prof["n_pocketed_classes"] > 0:
            pocketed.append(row)
        if (len(rows) % 100 == 0) or prof["n_pocketed_classes"] > 0:
            print("%-5s %-16s k1=%d cells=%3d fp=%2d pocketed_cls=%d"
                  % (arm, tag, k1, prof["n_cells"], prof["n_fp"],
                     prof["n_pocketed_classes"]))
    # ---- PREREGISTERED AGGREGATES ----
    def inc(rows_):
        return (sum(1 for r in rows_ if r["n_pocketed_classes"] > 0)
                / len(rows_)) if rows_ else None
    agg = {}
    for arm in ("A", "B", "C", "D"):
        agg[arm] = inc([r for r in rows if r["arm"] == arm])
    agg["C_k1_1"] = inc([r for r in rows
                         if r["arm"] == "C" and r["k1"] == 1])
    agg["C_k1_2"] = inc([r for r in rows
                         if r["arm"] == "C" and r["k1"] == 2])
    for arch in ("[2, 2, 3, 1]", "[2, 2, 4, 1]", "[2, 2, 6, 1]",
                 "[2, 2, 8, 1]", "[2, 2, 12, 1]"):
        agg["C_" + arch] = inc([r for r in rows
                                if r["arm"] == "C"
                                and str(r["sizes"]) == arch])
    for k1 in (3, 4):
        agg["B_k1_%d" % k1] = inc([r for r in rows
                                   if r["arm"] == "B" and r["k1"] == k1])
        agg["D_k1_%d" % k1] = inc([r for r in rows
                                   if r["arm"] == "D" and r["k1"] == k1])
    print()
    print("AGGREGATES (preregistered): n_nets=%d eval_ok=%d/%d"
          % (len(rows), n_eval_ok, len(rows)))
    for k in sorted(agg):
        v = agg[k]
        print("  incidence %s: %s" % (k, round(v, 4) if v is not None
                                     else "n/a"))
    print("  pocketed nets: %d" % len(pocketed))
    for r in pocketed:
        print("    %s %s k1=%d cells=%d pocketed_cls=%d"
              % (r["arm"], r["tag"], r["k1"], r["n_cells"],
                 r["n_pocketed_classes"]))
    out = {"fired": "2026-11-23", "probe": "H046-P4",
           "rows": rows, "aggregates": agg,
           "n_eval_ok": n_eval_ok}
    with open(os.path.join(HERE, "h046p4-results.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote results json; total %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
