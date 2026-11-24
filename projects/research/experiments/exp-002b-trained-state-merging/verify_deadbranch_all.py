#!/usr/bin/env python3
"""Verify the dead-branch confluence claim on ALL exp-002b nets (not just the
4 diagnosed ones). For every level of every net, in exact arithmetic:
  joints   = #feasible (state, pattern) joints at the level
  dead     = #states whose ALL-INACTIVE pattern is feasible at that level
  states   = #distinct next carried states (observed)
  identity: states == joints - dead + (1 if dead > 0 else 0)
The identity holds iff every conflation is exactly the all-inactive group
(all dead joints map to the single state (0, b_{l+1}) by P4; any additional
colliding group would make states strictly smaller). Output: results-deadbranch.json.
"""

import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.normpath(os.path.join(HERE, "..", "pilot-001-exact-region-representation"))
EXPB = os.path.normpath(os.path.join(HERE, "..", "exp-002b-trained-state-merging"))

spec = importlib.util.spec_from_file_location("run_pilot", os.path.join(PILOT, "run_pilot.py"))
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

spec2 = importlib.util.spec_from_file_location("run_exp002b", os.path.join(EXPB, "run_exp002b.py"))
e2b = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(e2b)


def levelwise_deadcount(net):
    d = net.sizes[0]
    H = len(net.layers) - 1
    bcons = rp.box_constraints(d)
    W0, b0 = net.layers[0]
    sigma1 = ([list(r) for r in W0], list(b0))
    frontier = {e2b.state_key(sigma1): (sigma1, [[]])}
    levels = []
    for h in range(1, H + 1):
        w_h = net.sizes[h]
        zero_bits = (0,) * w_h
        nxt = {}
        joints = 0
        dead = 0
        for key, (sigma, cons_list) in frontier.items():
            # all-inactive joint first (for the dead count)
            new_cons = e2b.unit_cons_from_state(sigma, zero_bits)
            dead_ok = False
            for base in cons_list:
                if rp.feasible2d(base + new_cons + bcons):
                    dead_ok = True
                    break
            if dead_ok:
                dead += 1
                sig2 = e2b.transition(net, h, sigma, zero_bits)
                k2 = e2b.state_key(sig2)
                if k2 not in nxt:
                    nxt[k2] = (sig2, [])
                for base in cons_list:
                    if rp.feasible2d(base + new_cons + bcons):
                        nxt[k2][1].append(base + new_cons)
                joints += 1
            # all other patterns
            from itertools import product
            for bits in product((0, 1), repeat=w_h):
                if bits == zero_bits:
                    continue
                new_cons = e2b.unit_cons_from_state(sigma, bits)
                feas_bases = [base for base in cons_list
                              if rp.feasible2d(base + new_cons + bcons)]
                if feas_bases:
                    joints += 1
                    sig2 = e2b.transition(net, h, sigma, bits)
                    k2 = e2b.state_key(sig2)
                    if k2 not in nxt:
                        nxt[k2] = (sig2, [])
                    for base in feas_bases:
                        nxt[k2][1].append(base + new_cons)
        states = len(nxt)
        predicted = joints - dead + (1 if dead > 0 else 0)
        levels.append({
            "level": h + 1, "joints": joints, "dead_joints": dead,
            "states_observed": states, "states_predicted": predicted,
            "identity_ok": states == predicted,
        })
        frontier = nxt
    return levels


def main():
    runs = []
    all_ok = True
    for arch in ([2, 5, 5, 1], [2, 6, 6, 1], [2, 8, 4, 1], [2, 6, 3, 3, 1]):
        for seed in (0, 1):
            nets = [(f"random-{arch}-seed{seed}", rp.Net.random(arch, seed), None)]
            for task in ("xor4", "circle"):
                X, y = e2b.make_task(task, seed=seed)
                Ws, bs, acc = e2b.train_mlp(arch, X, y, seed=seed)
                nets.append((f"{task}-{arch}-seed{seed}",
                             e2b.to_fraction_net(arch, Ws, bs), acc))
            for name, net, acc in nets:
                levels = levelwise_deadcount(net)
                ok = all(lv["identity_ok"] for lv in levels)
                all_ok = all_ok and ok
                runs.append({"config": name, "train_acc": acc,
                             "levels": levels, "identity_all_ok": ok})
                print(f"[done] {name}: identity_ok={ok} "
                      + " ".join(f"L{lv['level']}: {lv['states_observed']}=={lv['states_predicted']}"
                                 f" (dead {lv['dead_joints']}/{lv['joints']})" for lv in levels),
                      flush=True)
    out = {"summary": {"nets_checked": len(runs), "all_identity_ok": all_ok},
           "runs": runs}
    with open(os.path.join(HERE, "results-deadbranch.json"), "w") as f:
        json.dump(out, f, indent=1, default=str)
    print(f"[saved] results-deadbranch.json — all_identity_ok={all_ok}")


if __name__ == "__main__":
    main()
