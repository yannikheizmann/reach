#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_exp045.py — H009 skeleton-first convergence (exp-024 cohort).

REGISTERED executor for PREREGISTRATION-H009-EXP045.md (frozen
2026-11-20, BEFORE any run; knowledge/frontiers/FH/). Frozen
literals (see the prereg's "Registered literals"):

  cohort: 4 tasks x 3 archs x 3 seeds (36 nets), census.py's
          registered scheme verbatim;
  schedule: K = 25 -> epochs {0,25,...,375,399};
  per checkpoint: rationalized_net (rat tie rule) + max_drift +
          reps.build -> func_key/arr_key (exp-043's keys);
  bars: |S| >= 6; median(delta/tau_func) >= 1/3; delta > 0 on
          >= 2/3 of S (skeleton-first); mutating >= 1/3 of
          wall-carrying (mutating-tail); unreliable if skips
          > 8/17; falsifier B if total skips > 25% of 612;
  falsifier A: any net's checkpointed final state must equal
          census.train_mlp's output bit-for-bit.

The computed verdict is PROVISIONAL (rule 13) until a
λ-numbered audit adjudicates.

Usage: python3 run_exp045.py   (writes results/results.json +
       run-output.txt in this directory; ~63 min at mean census
       cost, nice 20 on the serial queue).
"""
import importlib.util
import json
import hashlib
import math
import os
import time

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
CEN = os.path.join(R, "experiments/exp-024-trained-net-scale-probe",
                   "census.py")
EPOCHS = 400
K = 25
CKPTS = list(range(0, EPOCHS, K)) + [EPOCHS - 1]
FINAL_EP = EPOCHS - 1


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


cen = _load("cen", CEN)
rp = cen.rp
reps = cen.R
import numpy as np  # noqa: E402  (after cen's own import)


def sha(obj):
    return hashlib.sha256(json.dumps(
        obj, sort_keys=True, default=str).encode()).hexdigest()


def train_mlp_ckpts(sizes, X, y, seed, ckpts,
                    epochs=EPOCHS, lr=0.1, mu=0.9):
    """census.py's train_mlp VERBATIM (same float op order) +
    snapshots at the listed epochs (taken BEFORE the epoch's
    update); validated bit-for-bit against train_mlp per net."""
    rng = np.random.default_rng(seed)
    L = len(sizes) - 1
    Ws = [rng.normal(0.0, 0.8, size=(sizes[i + 1], sizes[i]))
          for i in range(L)]
    bs = [rng.normal(0.0, 0.5, size=sizes[i + 1]) for i in range(L)]
    vWs = [np.zeros_like(W) for W in Ws]
    vbs = [np.zeros_like(b) for b in bs]
    n = X.shape[0]
    snaps = {}
    want = set(ckpts)
    for ep in range(epochs):
        if ep in want:
            snaps[ep] = ([W.copy() for W in Ws],
                         [b.copy() for b in bs])
        acts = [X]
        for i in range(L):
            z = acts[-1] @ Ws[i].T + bs[i]
            acts.append(z if i == L - 1 else np.maximum(z, 0.0))
        out = acts[-1]
        delta = 2.0 * (out - y.reshape(-1, 1)) / n
        grads_W = [None] * L
        grads_b = [None] * L
        for i in range(L - 1, -1, -1):
            grads_W[i] = delta.T @ acts[i]
            grads_b[i] = delta.sum(axis=0)
            if i > 0:
                delta = (delta @ Ws[i]) * (acts[i] > 0.0)
        for i in range(L):
            vWs[i] = mu * vWs[i] - lr * grads_W[i]
            vbs[i] = mu * vbs[i] - lr * grads_b[i]
            Ws[i] += vWs[i]
            bs[i] += vbs[i]
    return snaps, (Ws, bs)


def keys_of(net):
    region = reps.build(net)["region"]
    fk = sha(region)
    lines = sorted([[str(a), str(b), str(c)]
                    for (a, b, c) in region["walls"]])
    ak = sha(lines)
    return fk, ak, lines


def main():
    t0 = time.time()
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    lines = []

    def say(s):
        print(s, flush=True)
        lines.append(s)

    say("exp-045 H009 skeleton-first convergence (registered"
        " executor; prereg frozen 2026-11-20)")
    say("schedule K=%d -> %d checkpoints/net; cohort 36 nets"
        % (K, len(CKPTS)))

    nets = {}
    total_skips = 0
    total_censuses = 0
    falsifier_a = False
    for ti, task in enumerate(cen.TASKS):
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        for ai, sizes in enumerate(cen.ARCHS):
            for si in range(3):
                seed = 1000 + 100 * ti + 10 * ai + si
                tid = "%s-a%d-s%d" % (task, ai, si)
                snaps, final = train_mlp_ckpts(
                    sizes, X, y, seed, CKPTS)

                # falsifier A: bit-for-bit replay check
                ref = cen.train_mlp(sizes, X, y, seed)
                same = all((w == rw).all() for w, rw in
                           zip(final[0], ref[0])) and \
                    all((b == rb).all() for b, rb in
                        zip(final[1], ref[1]))
                if not same:
                    falsifier_a = True
                    say("!! FALSIFIER A: %s checkpointed replay"
                        " DIVERGES from train_mlp — run VOID" % tid)

                traj = []
                prev_fk = prev_ak = None
                tau_f = tau_a = 0
                n_skips = 0
                walls_final = None
                lines_final = None
                first_app = {}
                for ep in CKPTS:
                    Ws, bs = snaps[ep]
                    net = cen.rationalized_net(sizes, Ws, bs)
                    drift = float(cen.max_drift(net, Ws, bs))
                    try:
                        fk, ak, wl_lines = keys_of(net)
                        walls = len(wl_lines)
                        if ep == FINAL_EP:
                            walls_final = walls
                            lines_final = wl_lines
                        for wl in wl_lines:
                            fa = first_app.setdefault(
                                tuple(wl), ep)
                        if fk != prev_fk:
                            tau_f = ep
                        if ak != prev_ak:
                            tau_a = ep
                        prev_fk, prev_ak = fk, ak
                        traj.append({"ep": ep, "fk": fk, "ak": ak,
                                     "walls": walls,
                                     "wall_lines": wl_lines,
                                     "drift": drift})
                        total_censuses += 1
                    except Exception as e:
                        n_skips += 1
                        total_skips += 1
                        total_censuses += 1
                        traj.append({"ep": ep,
                                     "skip": type(e).__name__,
                                     "drift": drift})
                # P3 data layer: first-appearance checkpoint per
                # FINAL wall line (canonical (a,b,c) tuples)
                p3 = None
                if lines_final is not None:
                    p3 = {"|".join(wl): first_app[tuple(wl)]
                          for wl in lines_final}
                nets[tid] = {
                    "task": task, "arch_idx": ai, "seed_idx": si,
                    "seed": seed, "replay_ok": same,
                    "traj": traj, "tau_func": tau_f,
                    "tau_arr": tau_a, "delta": tau_f - tau_a,
                    "skips": n_skips,
                    "walls_final": walls_final,
                    "p3_first_appearance": p3,
                    "train_s": None,
                }
                say("  %-12s tau_f=%3d tau_a=%3d delta=%3d "
                    "skips=%d walls_final=%s (%.0fs elapsed)"
                    % (tid, tau_f, tau_a, tau_f - tau_a, n_skips,
                       walls_final, time.time() - t0))

    # ---- frozen stratification + bars -------------------------
    wall_carrying = {k: v for k, v in nets.items()
                     if v["walls_final"] is not None
                     and v["walls_final"] >= 1}
    degenerate = {k: v for k, v in nets.items()
                  if v["walls_final"] == 0}
    unreliable = {k: v for k, v in nets.items()
                  if v["skips"] > 8}
    mutating = {k: v for k, v in wall_carrying.items()
                if (v["tau_func"] == FINAL_EP
                    or v["tau_arr"] == FINAL_EP)
                and k not in unreliable}
    frozen_init = {k: v for k, v in wall_carrying.items()
                   if v["tau_func"] == 0 and k not in unreliable}
    S = {k: v for k, v in wall_carrying.items()
         if k not in unreliable and k not in mutating
         and k not in frozen_init and v["tau_func"] > 0}

    ratios = sorted(v["delta"] / v["tau_func"] for v in S.values())
    med = (ratios[len(ratios) // 2]
           if len(ratios) % 2 == 1 else
           (ratios[len(ratios) // 2 - 1]
            + ratios[len(ratios) // 2]) / 2) if ratios else None
    frac_pos = (sum(1 for v in S.values() if v["delta"] > 0)
                / len(S)) if S else None
    n_wc_reliable = len([k for k in wall_carrying
                         if k not in unreliable])
    frac_mut = (len(mutating) / n_wc_reliable) \
        if n_wc_reliable else None

    skeleton_first = (len(S) >= 6 and med is not None
                      and med >= 1 / 3
                      and frac_pos is not None
                      and frac_pos >= 2 / 3)
    mutating_tail = (frac_mut is not None
                     and frac_mut >= 1 / 3)
    underpowered = len(S) < 6
    falsifier_b = (total_skips
                   > 0.25 * total_censuses)
    falsifier_c = (len(wall_carrying) == 0)

    say("=" * 64)
    say("strata: wall-carrying %d (reliable %d) | degenerate %d |"
        " unreliable %d | frozen-from-init %d | mutating %d"
        % (len(wall_carrying), n_wc_reliable, len(degenerate),
           len(unreliable), len(frozen_init), len(mutating)))
    say("S (stabilizing wall-carrying support): %d" % len(S))
    if ratios:
        say("delta/tau_func over S: median %.3f | frac delta>0 "
            "%.2f" % (med, frac_pos))
    say("skips: %d/%d censuses (%.1f%%)"
        % (total_skips, total_censuses,
           100.0 * total_skips / max(total_censuses, 1)))
    verdict = ("VOID (falsifier A: replay divergence)"
               if falsifier_a else
               "PARK (falsifier B: census skips > 25%%)"
               if falsifier_b else
               "PARK (falsifier C: no wall-carrying nets)"
               if falsifier_c else
               "UNDERPOWERED (|S| < 6) - no verdict"
               if underpowered else
               ("SKELETON-FIRST at this scope"
                if skeleton_first else "measured middle")
               + (" + MUTATING-TAIL at this scope"
                  if mutating_tail else ""))
    say("COMPUTED VERDICT (PROVISIONAL until lambda-audit): %s"
        % verdict)

    out = {
        "nets": nets, "strata": {
            "wall_carrying": sorted(wall_carrying),
            "degenerate": sorted(degenerate),
            "unreliable": sorted(unreliable),
            "frozen_from_init": sorted(frozen_init),
            "mutating": sorted(mutating),
            "S": sorted(S)},
        "bars": {"median_ratio": med, "frac_delta_pos": frac_pos,
                 "frac_mutating": frac_mut, "skeleton_first":
                 skeleton_first, "mutating_tail": mutating_tail,
                 "underpowered": underpowered,
                 "falsifier_a": falsifier_a,
                 "falsifier_b": falsifier_b,
                 "falsifier_c": falsifier_c},
        "verdict_provisional": verdict,
        "skips": {"total": total_skips,
                  "censuses": total_censuses},
        "cost_s": round(time.time() - t0, 1),
        "prereg": "knowledge/frontiers/FH/"
                  "PREREGISTRATION-H009-EXP045.md",
        "rule13": "PROVISIONAL until lambda-numbered audit",
    }
    path = os.path.join(HERE, "results", "results.json")
    json.dump(out, open(path, "w"), indent=1)
    with open(os.path.join(HERE, "run-output.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    say("-> %s (%.0f s total)" % (path, time.time() - t0))


if __name__ == "__main__":
    main()
