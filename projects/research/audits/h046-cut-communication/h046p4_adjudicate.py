#!/usr/bin/env python3
# H046-P4 adjudication: first-hand mechanism extraction for the
# k1=2 counterexamples (book the machine-verified counterexample
# + its mechanism, per the preregistered K-land bar). Read-only
# w.r.t. the battery results; re-derives two counterexamples.

import os, sys, json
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

def dissect(tag, rpnet):
    net_t = to_p1_net(rpnet)
    cells = P1.enumerate_cells(net_t)
    n = len(cells)
    classes = {}
    for i, c in enumerate(cells):
        classes.setdefault(c["s2"], []).append(i)
    # adjacency with wall-piece visibility
    adj = []
    for i in range(n):
        for j in range(i + 1, n):
            A, B = cells[i]["poly"], cells[j]["poly"]
            seg = None
            for a in range(len(A)):
                p1, q1 = A[a], A[(a + 1) % len(A)]
                for b in range(len(B)):
                    p2, q2 = B[b], B[(b + 1) % len(B)]
                    if P1.segs_overlap(p1, q1, p2, q2):
                        seg = (p1, q1); break
                if seg: break
            if seg:
                fs1 = [t for t in range(len(cells[i]["s1"]))
                       if cells[i]["s1"][t] != cells[j]["s1"][t]]
                fs2 = [t for t in range(len(cells[i]["s2"]))
                       if cells[i]["s2"][t] != cells[j]["s2"][t]]
                adj.append((i, j, fs1, fs2, seg))
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for (i, j, fs1, fs2, seg) in adj:
        if not fs2:
            a, b = find(i), find(j)
            if a != b: parent[a] = b
    comps = {}
    for i in range(n): comps.setdefault(find(i), []).append(i)
    print("=== %s  sizes=%s  n_cells=%d ===" % (tag, rpnet.sizes, n))
    W1, b1 = net_t[1][0]
    W2, b2 = net_t[1][1]
    print("  W1 rows (layer-1 walls):")
    for r in range(len(W1)):
        print("    a_%d = %s . (x,y) + %s" % (r, W1[r], b1[r]))
    print("  W2 rows (layer-2 forms):")
    for r in range(len(W2)):
        print("    g_%d = %s . relu(a) + %s" % (r, W2[r], b2[r]))
    for c in cells:
        print("  cell %d: s1=%s s2=%s poly=%s"
              % (c["idx"] if "idx" in c else -1, c["s1"], c["s2"],
                 [(str(p[0])[:7], str(p[1])[:7]) for p in c["poly"]]))
    print("  adjacency (i, j, flipped_s1, flipped_s2):")
    for (i, j, fs1, fs2, seg) in adj:
        print("    %d-%d s1flip=%s s2flip=%s" % (i, j, fs1, fs2))
    print("  s2-classes: %s"
          % {tuple(k): v for k, v in
             [(tuple(json.loads(json.dumps(list(k)))), v)
              for k, v in classes.items()]})
    print("  invisible-components: %s" % list(comps.values()))
    # the pocketed class detail
    for s2, members in classes.items():
        cin = {find(i) for i in members}
        if len(cin) > 1:
            print("  POCKETED class s2=%s cells=%s components=%s"
                  % (list(s2), members,
                     {c: [i for i in members if find(i) == c]
                      for c in cin}))
    # eval agreement on this net (re-check)
    import h046p4_probe as P4
    m, ck = P4.eval_agreement(rpnet, net_t, cells)
    print("  eval agreement: %d/%d" % (ck - m, ck))
    print()

if __name__ == "__main__":
    # counterexample 1: random [2,2,4,1] seed 43044 (arm C, ci=3)
    dissect("rnd-[2,2,4,1]-s44", CEN.random_net([2, 2, 4, 1], 43044))
    # counterexample 2: trained bump k1=2 seed 30000+100+8 (arm A)
    X, y = CEN.make_task("bump", 300, CEN.TASK_SEED["bump"])
    Ws, bs = CEN.train_mlp([2, 2, 3, 1], X, y, 30108)
    dissect("bump-k1z2-s8 (trained)", CEN.rationalized_net([2, 2, 3, 1],
                                                           Ws, bs))
