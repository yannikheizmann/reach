#!/usr/bin/env python3
# H046-P3: the corpus-wide pocket census — all 36 trained + 9
# random corpus members, exact, on the committed P1 instrument
# with the P2 evaluation-agreement validation per net.
#
# Preregistered (hypotheses/H046-*.md, dated block):
#  population 45; aggregates: pocket incidence (primary, per
#  family + trained-vs-random delta), mean pockets per
#  multi-cell class (secondary), per-arch/per-task breakdowns
#  (tertiary). W: 0 eval mismatches AND decisive aggregate.
#  K: clean but ambiguous. X: any eval mismatch.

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

def rebuild_corpus():
    nets = {}
    for ti, task in enumerate(CEN.TASKS):
        X, y = CEN.make_task(task, 300, CEN.TASK_SEED[task])
        for ai, sizes in enumerate(CEN.ARCHS):
            for si in range(3):
                tag = f"{task}-a{ai}-s{si}"
                seed = 1000 + 100 * ti + 10 * ai + si
                Ws, bs = CEN.train_mlp(sizes, X, y, seed)
                nets[tag] = ("trained", task, ai,
                             CEN.rationalized_net(sizes, Ws, bs),
                             list(sizes))
    for ai, sizes in enumerate(CEN.ARCHS):
        for si in range(3):
            tag = f"rnd-a{ai}-s{si}"
            seed = 7000 + 10 * ai + si
            nets[tag] = ("random", "rnd", ai,
                         CEN.random_net(sizes, seed), list(sizes))
    return nets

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
    # adjacency + visibility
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
    law = (inv_part == cls_part)
    # pockets per class: a class with >1 invisible-component is
    # multi-pocket. Components counted per class:
    class_pockets = {}
    comp_of = {}
    for k, members in enumerate(inv_part):
        for i in members: comp_of[i] = k
    for s2, members in classes.items():
        comps_in_class = {comp_of[i] for i in members}
        class_pockets["|".join(map(str, s2))] = len(comps_in_class)
    profile = {
        "n_cells": n,
        "n_fp": len(classes),
        "max_class": max(len(v) for v in classes.values()),
        "law_pass": law,
        "n_multicell_classes": sum(1 for v in classes.values()
                                   if len(v) > 1),
        "n_pocketed_classes": sum(1 for v in class_pockets.values()
                                  if v > 1),
        "pockets_per_class": class_pockets,
        "total_pockets": sum(class_pockets.values()),
    }
    return profile, cells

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

def main():
    t0 = time.time()
    nets = rebuild_corpus()
    assert len(nets) == 45, len(nets)
    # smoke: one trained (pwl3-a0-s0) + one random (rnd-a0-s0):
    # eval agreement must hold before the fire
    for tag in ("pwl3-a0-s0", "rnd-a0-s0"):
        fam, task, ai, rpnet, sizes = nets[tag]
        net_t = to_p1_net(rpnet)
        cells = P1.enumerate_cells(net_t)
        mism, checked = eval_agreement(rpnet, net_t, cells)
        print("SMOKE %s: cells=%d eval=%d/%d" % (tag, len(cells),
                                                checked - mism, checked))
        if mism:
            print("SMOKE FAILED on " + tag); sys.exit(1)
    print("SMOKE CLEAN; firing the 45-net census")
    table = []
    n_eval_ok = 0
    for tag in sorted(nets):
        fam, task, ai, rpnet, sizes = nets[tag]
        net_t = to_p1_net(rpnet)
        prof, cells = pockets_and_profile(net_t)
        mism, checked = eval_agreement(rpnet, net_t, cells)
        prof.update({"tag": tag, "family": fam, "task": task,
                     "arch": ai, "sizes": sizes,
                     "eval_mismatches": mism,
                     "eval_checked": checked})
        if mism == 0: n_eval_ok += 1
        table.append(prof)
        print("%-12s %-7s cells=%3d fp=%2d maxcls=%2d law=%s "
              "pocketed_cls=%d total_pockets=%d eval=%d/%d"
              % (tag, fam, prof["n_cells"], prof["n_fp"],
                 prof["max_class"], "PASS" if prof["law_pass"] else "FAIL",
                 prof["n_pocketed_classes"], prof["total_pockets"],
                 checked - mism, checked))
    # preregistered aggregates
    def incidence(rows):
        return (sum(1 for r in rows if r["n_pocketed_classes"] > 0)
                / len(rows)) if rows else None
    tr = [r for r in table if r["family"] == "trained"]
    rd = [r for r in table if r["family"] == "random"]
    inc_tr, inc_rd = incidence(tr), incidence(rd)
    mc = [r for r in table if r["n_multicell_classes"] > 0]
    mean_pockets_multicell = (
        sum(r["total_pockets"] for r in mc)
        / sum(r["n_multicell_classes"] for r in mc)) if mc else None
    per_arch = {a: incidence([r for r in table if r["arch"] == a])
                for a in (0, 1, 2)}
    per_task = {t: incidence([r for r in table if r["task"] == t])
                for t in ("pwl3", "xor4", "fold", "bump")}
    print()
    print("AGGREGATES (preregistered):")
    print("  eval agreement: %d/45" % n_eval_ok)
    print("  pocket incidence trained: %s (%d/%d)"
          % (round(inc_tr, 3), sum(1 for r in tr
               if r["n_pocketed_classes"] > 0), len(tr)))
    print("  pocket incidence random:  %s (%d/%d)"
          % (round(inc_rd, 3), sum(1 for r in rd
               if r["n_pocketed_classes"] > 0), len(rd)))
    print("  trained-vs-random delta: %s"
          % round(inc_tr - inc_rd, 3))
    print("  mean pockets per multi-cell class: %s"
          % (round(mean_pockets_multicell, 3)
             if mean_pockets_multicell else "n/a"))
    print("  incidence per arch: %s"
          % {a: round(v, 3) for a, v in per_arch.items()})
    print("  incidence per task: %s"
          % {t: round(v, 3) for t, v in per_task.items()})
    out = {"fired": "2026-11-23", "probe": "H046-P3",
           "nets": table,
           "aggregates": {
               "n_eval_ok": n_eval_ok,
               "incidence_trained": inc_tr,
               "incidence_random": inc_rd,
               "delta": inc_tr - inc_rd,
               "mean_pockets_per_multicell_class": mean_pockets_multicell,
               "per_arch": per_arch, "per_task": per_task}}
    with open(os.path.join(HERE, "h046p3-results.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote results json; total %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
