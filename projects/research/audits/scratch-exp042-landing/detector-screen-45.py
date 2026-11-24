#!/usr/bin/env python3
"""exp-042 landing addendum v2 (2026-11-21): DETECTOR-FIRST routing-
fidelity screen, replacing the naive rebuild-everything design
(which would cost ~7.6 h of reps.build — see the cost note in the
exp-042 README).

Design (from the ADJUDICATED λ92 derivation, §2.2/§2.4/§2.5): a
net's region build can only be corrupt (missing wall / misroute)
if it has a COINCIDENCE configuration:
  (a) level-2 regime-B: at some parent state, two level-2 units'
      masked forms are proportional-DISTINCT (same geometric zero
      line, λ != 1, nonzero rows) with nonzero outw on both — the
      class line is then either a legitimate same-term glue (A==B,
      the skip face) or a GENUINE kink that reps never walls
      (A!=B, the SILENT misroute face);
  (b) level-1 coincidence: two rows of W1 proportional-with-
      matching-bias (P2a) or a zero level-1 row (P2b).
NO coincidence  ==>  the build is CORRECT (λ92 §2.5 sufficient
simple condition; both machineries exhaustive) — no build needed.

This probe rebuilds the 45 cohort nets CHEAPLY (train 0.03 s/net +
rationalize; random: instant), runs the generalized detectors, and
flags at-risk nets. Flagged nets get the expensive build+grid check
at landing (or PROVISIONAL-PENDING-REPAIR if their W is too large).
"""
import io
import contextlib
import importlib.util
import os
import sys
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
R_DIR = os.path.normpath(os.path.join(HERE, "..", ".."))

spec = importlib.util.spec_from_file_location(
    "cen", os.path.join(
        R_DIR, "experiments", "exp-024-trained-net-scale-probe",
        "census.py"))
cen = importlib.util.module_from_spec(spec)
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    spec.loader.exec_module(cen)


def prop_ratio(t1, t2):
    """t2 = lam * t1 (all three components, same lam), else None."""
    lams = set()
    for a, b in zip(t1, t2):
        if a == 0:
            if b != 0:
                return None
            continue
        if b == 0:
            return None
        lams.add(b / a)
    return lams.pop() if len(lams) == 1 else None


def net_params(net):
    """Return (W1, b1, W2, b2, outw) as Fraction lists from the
    rationalized net's layer tuples (sizes [2, n1, n2, 1])."""
    (W1, b1), (W2, b2), ([outw], _) = net.layers
    return ([[F(x) for x in r] for r in W1], [F(x) for x in b1],
            [[F(x) for x in r] for r in W2], [F(x) for x in b2],
            [F(x) for x in outw])


def masked_forms(W1, b1, W2, b2, s):
    """Level-2 masked forms at parent state s (len(W1) bits)."""
    n2 = len(W2)
    forms = []
    for j in range(n2):
        r0 = r1 = bb = F(0)
        for i in range(len(W1)):
            if s[i] == 1:
                w = W2[j][i]
                r0 += w * W1[i][0]
                r1 += w * W1[i][1]
                bb += w * b1[i]
        forms.append((r0, r1, bb + b2[j]))
    return forms


def class_sums(ref, lam, w_ref, w_other):
    """A = sum of w_d*c_d over c_d>0, B over c_d<0, for the 2-member
    class {ref (c=1), other (c=lam)}."""
    cs = [(w_ref, F(1)), (w_other, lam)]
    A = sum(w * c for (w, c) in cs if c > 0)
    B = sum(w * c for (w, c) in cs if c < 0)
    return A, B


def detect(net):
    """Return the flag record for one rationalized net."""
    W1, b1, W2, b2, outw = net_params(net)
    n1, n2 = len(W1), len(W2)
    rec = {"rb2": [], "lvl1": []}
    # (a) level-2 proportional-distinct pairs per parent
    for s in product((0, 1), repeat=n1):
        fs = masked_forms(W1, b1, W2, b2, s)
        for j, k in combinations(range(n2), 2):
            fj, fk = fs[j], fs[k]
            if (fj[0], fj[1]) == (0, 0) or (fk[0], fk[1]) == (0, 0):
                continue
            if outw[j] == 0 or outw[k] == 0:
                continue
            lam = prop_ratio(fj, fk)
            if lam is not None and lam != 1:
                A, B = class_sums(fj, lam, outw[j], outw[k])
                rec["rb2"].append({"s": s, "pair": (j, k),
                                   "lam": str(lam),
                                   "AeqB": (A == B)})
    # (b) level-1 coincidences (pairwise; includes zero rows)
    rows = [(F(W1[i][0]), F(W1[i][1]), F(b1[i])) for i in range(n1)]
    for i, k in combinations(range(n1), 2):
        ri, rk = rows[i], rows[k]
        if all(x == 0 for x in ri) or all(x == 0 for x in rk):
            rec["lvl1"].append({"pair": (i, k), "type": "P2b-zero-row"})
            continue
        if (ri[0], ri[1]) == (0, 0) or (rk[0], rk[1]) == (0, 0):
            continue
        kap = prop_ratio(ri, rk)
        if kap is not None:
            rec["lvl1"].append({"pair": (i, k),
                                "type": f"P2a kappa={kap}"})
    return rec


def build_cohort():
    """(tag, net) for all 45 cohort nets (cheap: no reps.build)."""
    for ti, task in enumerate(cen.TASKS):
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        for ai, sizes in enumerate(cen.ARCHS):
            for si in range(3):
                seed = 1000 + 100 * ti + 10 * ai + si
                Ws, bs = cen.train_mlp(sizes, X, y, seed)
                net = cen.rationalized_net(sizes, Ws, bs)
                yield f"{task}-a{ai}-s{si}", net
    for ai, sizes in enumerate(cen.ARCHS):
        for si in range(3):
            seed = 7000 + 10 * ai + si
            yield f"rnd-a{ai}-s{si}", cen.random_net(sizes, seed)


if __name__ == "__main__":
    flagged = {}
    n_total = 0
    for tag, net in build_cohort():
        n_total += 1
        rec = detect(net)
        if rec["rb2"] or rec["lvl1"]:
            flagged[tag] = rec
            kinds = [c["type"] for c in rec["lvl1"]] + \
                    [f"rb2 lam={c['lam']} {'A==B' if c['AeqB'] else 'A!=B'}"
                     for c in rec["rb2"]]
            print(f"FLAGGED {tag}: {kinds}")
    print(f"\n{n_total} nets screened; "
          f"flagged at-risk: {len(flagged)} -> {sorted(flagged)}")
