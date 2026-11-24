#!/usr/bin/env python3
"""Diagnostic for exp-002b: WHY do distinct feasible (state, pattern) joints
produce IDENTICAL carried states? For each colliding group we print the
differing pattern bits, the involved unit forms (rows of the carried state)
and the weight columns that mediate the transition, plus a computed verdict:
  (a) a flipped unit whose transition contribution is exactly zero, or
  (b) two units whose contributions cancel exactly, or
  (c) two different source states with the same image.
Also prints exact-zero entries/columns/rows of every weight matrix (cheap
first check for 'functionally dead' units created by training).
"""

import importlib.util
import os
from fractions import Fraction
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.normpath(os.path.join(HERE, "..", "pilot-001-exact-region-representation"))
EXPB = os.path.normpath(os.path.join(HERE, "..", "exp-002b-trained-state-merging"))

spec = importlib.util.spec_from_file_location("run_pilot", os.path.join(PILOT, "run_pilot.py"))
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

spec2 = importlib.util.spec_from_file_location("run_exp002b", os.path.join(EXPB, "run_exp002b.py"))
e2b = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(e2b)


def contribution(net, h, sigma, j):
    """Exact (dM, dv) contribution of activating unit j of level h."""
    W, _ = net.layers[h]
    M, v = sigma
    d = len(M[0])
    dM = [[W[i][j] * M[j][k] for k in range(d)] for i in range(len(W))]
    dv = [W[i][j] * v[j] for i in range(len(W))]
    return dM, dv


def is_zero(dM, dv):
    return all(x == 0 for row in dM for x in row) and all(x == 0 for x in dv)


def fmt_form(w, b):
    def s(x):
        f = float(x)
        return f"{f:+.4f}"
    return "(" + ", ".join(s(x) for x in w) + f" ; {s(b)})"


def zero_report(net, name):
    print(f"\n### zero-structure of weights: {name}")
    for idx, (W, b) in enumerate(net.layers):
        for j in range(len(W[0])):  # column j = fan-out of unit j
            col = [W[i][j] for i in range(len(W))]
            if all(x == 0 for x in col):
                print(f"  layer{idx} column {j}: EXACTLY ZERO (unit dead at next layer)")
        for i, row in enumerate(W):
            if all(x == 0 for x in row) and b[i] == 0:
                print(f"  layer{idx} row {i}: zero row AND zero bias (constant-0 form)")


def levelwise_collisions(net, name, max_print=6):
    print(f"\n### collision groups: {name}")
    d = net.sizes[0]
    H = len(net.layers) - 1
    bcons = rp.box_constraints(d)
    W0, b0 = net.layers[0]
    sigma1 = ([list(r) for r in W0], list(b0))
    frontier = {e2b.state_key(sigma1): (sigma1, [[]])}
    printed = 0
    for h in range(1, H + 1):
        w_h = net.sizes[h]
        nxt = {}
        groups = {}  # next-state key -> list of (bits, src_state_key)
        for key, (sigma, cons_list) in frontier.items():
            for bits in product((0, 1), repeat=w_h):
                new_cons = e2b.unit_cons_from_state(sigma, bits)
                feas = False
                for base in cons_list:
                    if rp.feasible2d(base + new_cons + bcons):
                        feas = True
                        sig2 = e2b.transition(net, h, sigma, bits)
                        k2 = e2b.state_key(sig2)
                        if k2 not in nxt:
                            nxt[k2] = (sig2, [])
                        nxt[k2][1].append(base + new_cons)
                if feas:
                    sig2 = e2b.transition(net, h, sigma, bits)
                    k2 = e2b.state_key(sig2)
                    groups.setdefault(k2, []).append((bits, key, sigma))
        n_groups = sum(1 for v in groups.values() if len(v) > 1)
        n_lost = sum(len(v) - 1 for v in groups.values() if len(v) > 1)
        print(f"  level {h}->{h+1}: {sum(len(v) for v in groups.values())} joints, "
              f"{len(groups)} states, {n_groups} colliding groups ({n_lost} conflated)")
        for k2, members in groups.items():
            if len(members) < 2 or printed >= max_print:
                continue
            printed += 1
            print(f"  -- group at level {h} (size {len(members)}):")
            bits_set = set(m[0] for m in members)
            for bits, skey, sigma in members[:3]:
                print(f"     bits={''.join(map(str, bits))} from state {skey[:16]}…")
            if len(bits_set) > 1:
                # differing positions
                positions = [j for j in range(w_h)
                             if len(set(m[0][j] for m in members)) > 1]
                print(f"     differing unit positions: {positions}")
                for j in positions:
                    for bits, skey, sigma in members[:2]:
                        dM, dv = contribution(net, h, sigma, j)
                        z = is_zero(dM, dv)
                        print(f"       unit {j} (bit {bits[j]}): form row "
                              f"{fmt_form(sigma[0][j], sigma[1][j])}; "
                              f"contribution zero={z}")
                    # pairwise cancellation check for the first two members
                    (bA, _, sA), (bB, _, sB) = members[0], members[1]
                    if sA is sB:
                        acc = None
                        for j in positions:
                            dM, dv = contribution(net, h, sA, j)
                            sign = 1 if bA[j] else -1
                            if acc is None:
                                acc = ([[sign * x for x in row] for row in dM],
                                       [sign * x for x in dv])
                            else:
                                acc = ([[acc[0][i][k] + (sign * dM[i][k])
                                         for k in range(len(dM[0]))] for i in range(len(dM))],
                                       [acc[1][i] + sign * dv[i] for i in range(len(dv))])
                        print(f"       net contribution difference over differing "
                              f"positions is zero={is_zero(acc[0], acc[1])}")
            else:
                print("     identical bits, DIFFERENT source states with same image")
        frontier = nxt
    if printed == 0:
        print("  (no collision groups at this level)")


def main():
    cases = [
        ("xor4", [2, 6, 6, 1], 1),
        ("xor4", [2, 6, 3, 3, 1], 1),
        ("circle", [2, 6, 3, 3, 1], 1),
        ("xor4", [2, 6, 3, 3, 1], 0),  # low-acc net: mechanism hint
    ]
    for task, arch, seed in cases:
        X, y = e2b.make_task(task, seed=seed)
        Ws, bs, acc = e2b.train_mlp(arch, X, y, seed=seed)
        net = e2b.to_fraction_net(arch, Ws, bs)
        name = f"{task}-{arch}-seed{seed} (acc={acc:.3f})"
        zero_report(net, name)
        levelwise_collisions(net, name)


if __name__ == "__main__":
    main()
