#!/usr/bin/env python3
# H046-P6 adjudication: first-hand dissection of the BOX=100
# pocket survivors (the K-land counterexamples). Read-only
# w.r.t. the battery; re-derives three survivors and prints
# walls (parallelity!), the pocketed class, its cells,
# adjacency among them, and eval agreement.

import os, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))

import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P4 = _load("h046_p4", os.path.join(HERE, "h046p4_probe.py"))
P1 = P4.P1
CEN = P4.CEN

def dissect(tag, rpnet, box=100):
    P1.BOX = box
    net_t = P4.to_p1_net(rpnet)
    cells = P1.enumerate_cells(net_t)
    n = len(cells)
    classes = {}
    for i, c in enumerate(cells):
        classes.setdefault(tuple(c["s2"]), []).append(i)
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
                fs1 = [t for t in range(len(cells[i]["s1"]))
                       if cells[i]["s1"][t] != cells[j]["s1"][t]]
                fs2 = [t for t in range(len(cells[i]["s2"]))
                       if cells[i]["s2"][t] != cells[j]["s2"][t]]
                adj.append((i, j, fs1, fs2))
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for (i, j, fs1, fs2) in adj:
        if not fs2:
            a, b = find(i), find(j)
            if a != b: parent[a] = b
    print("=== %s  sizes=%s  box=%d  n_cells=%d ==="
          % (tag, rpnet.sizes, box, n))
    W1, b1 = net_t[1][0]
    W2, b2 = net_t[1][1]
    for r in range(len(W1)):
        print("  a_%d = %s . (x,y) + %s" % (r, W1[r], b1[r]))
    # parallelity check
    det = W1[0][0] * W1[1][1] - W1[0][1] * W1[1][0]
    print("  wall-parallel? det(W1) = %s %s"
          % (det, "PARALLEL" if det == 0 else "non-parallel"))
    for r in range(len(W2)):
        print("  g_%d = %s . relu(a) + %s" % (r, W2[r], b2[r]))
    for s2, members in classes.items():
        cin = {find(i) for i in members}
        if len(cin) > 1:
            print("  POCKETED class s2=%s cells=%s comps=%s"
                  % (list(s2), members,
                     {c: [i for i in members if find(i) == c]
                      for c in cin}))
            for i in members:
                c = cells[i]
                print("    cell %d: s1=%s poly=%s"
                      % (i, c["s1"],
                         [(str(p[0])[:9], str(p[1])[:9])
                          for p in c["poly"]]))
            for (i, j, fs1, fs2) in adj:
                if i in members and j in members:
                    print("    internal adj %d-%d s1flip=%s s2flip=%s"
                          % (i, j, fs1, fs2))
            # neighbors of the pocket cells (all adjacencies)
            for (i, j, fs1, fs2) in adj:
                if (i in members) != (j in members):
                    print("    boundary adj %d-%d s1flip=%s s2flip=%s"
                          % (i, j, fs1, fs2))
    mism, checked = P4.eval_agreement(rpnet, net_t, cells)
    print("  eval agreement: %d/%d" % (checked - mism, checked))
    print()

if __name__ == "__main__":
    # survivor 1: trained bump k1=2 seed 30192
    X, y = CEN.make_task("bump", 300, CEN.TASK_SEED["bump"])
    Ws, bs = CEN.train_mlp([2, 2, 3, 1], X, y, 30192)
    dissect("bump-k1z2-s92 (trained)",
            CEN.rationalized_net([2, 2, 3, 1], Ws, bs))
    # survivor 2: random [2,2,12,1] seed 40000+1000*6+18 = 46018
    dissect("rnd-[2,2,12,1]-s18", CEN.random_net([2, 2, 12, 1],
                                                 46018))
    # fresh failure: [2,2,8,1] seed 70000+2000+4 = 72004
    dissect("fresh rnd-[2,2,8,1]-s4", CEN.random_net([2, 2, 8, 1],
                                                     72004))
