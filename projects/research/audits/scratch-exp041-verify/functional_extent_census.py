"""F7: functional-extent census + top-rung risk set for exp-041/FG-P2.

The prereg sized the top rung via N ≈ A/(eps*ell)*ln(W/delta) with
ell = FULL on-box length (worst wall ~6.1e3 < 6400).  But votes
fire only on the FUNCTIONAL (nonzero-jump) extent (C6: net 2 =
37.5%), so the coupon sizing must use ell_func.  This census
computes, exactly per net and per functional on-box wall:
  full length, functional length, and the sized requirement
  N_req = A/(eps*ell_func)*ln(W_func/delta), delta = 0.05, A = 64,
  eps = 1/16, W_func = # functional walls of the net
and flags the PREDICTED-MISS set: functional walls with
full ell >= 1/2 (inside the prereg's recall bar) whose N_req > 6400
(would fire the prereg's REFUTED branch — a registered RESULT per
the falsifier-firing clause).  Also: per-net functional-extent
fraction (the census-level invisibility datum).

Probe-grade, first-hand, deterministic ground truth only (no LCG
stream involved); seconds-scale, nice 19.  The registered run
recomputes all of this identically.
"""
import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(
    ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton"))
import run_fg2 as rg   # noqa: E402

EPS = F(1, 16)
DELTA = 0.05
A = 64.0
TOPN = 6400


def sub_lengths(w):
    s = {"axis": w["axis"], "alpha": F(w["alpha"]),
         "beta": F(w["beta"])}
    stretch = math.sqrt(1 + float(s["alpha"]) ** 2)
    tot = fun = 0.0
    for sub in w["subsegments"]:
        if "jumps" not in sub:
            continue
        L = float(F(sub["v"]) - F(sub["u"])) * stretch
        tot += L
        if sub["any_nonzero"]:
            fun += L
    return tot, fun


print("net | W_func | full/functional extent | frac | "
      "at-risk walls (full ell>=1/2, N_req>6400)")
risk_all = []
fracs = []
for pos, netk in enumerate(rg.NETS, start=1):
    net, _ = rg.fc1.random_net(netk)
    ground, num = rg.ground_truth(net)
    fw = [w for w in ground["walls"] if w["on_box"] and w["functional"]]
    W = len(fw)
    tot_full = tot_fun = 0.0
    rows = []
    for w in fw:
        tot, fun = sub_lengths(w)
        tot_full += tot
        tot_fun += fun
        if fun <= 0:
            fun_tiny = True
        nreq = (A / (float(EPS) * fun)) * math.log(max(W, 1) / DELTA) \
            if fun > 0 else float("inf")
        rows.append((w["line"], tot, fun, nreq))
    frac = tot_fun / tot_full if tot_full else 1.0
    fracs.append((netk, frac))
    risk = [(l, t, f_, n) for (l, t, f_, n) in rows
            if t >= 0.5 and n > TOPN]
    if risk:
        risk_all.append((netk, risk))
    rstr = "; ".join(f"{l} full={t:.2f} func={f_:.2f} Nreq={n:.0f}"
                     for (l, t, f_, n) in risk)
    print(f"{netk} | {W} | {tot_full:.2f}/{tot_fun:.2f} | "
          f"{frac:.3f} | {rstr or '-'}")

print("\nPREDICTED-MISS SET (fires the prereg's REFUTED branch "
      "if realized):")
for netk, risk in risk_all:
    for (l, t, f_, n) in risk:
        print(f"  net {netk}: line {l} full={t:.2f} func={f_:.2f} "
              f"Nreq={n:.0f}")
if not risk_all:
    print("  (empty)")
print("\nfunctional-extent fraction stats: min="
      f"{min(f for _, f in fracs):.3f} "
      f"median={sorted(f for _, f in fracs)[len(fracs) // 2]:.3f} "
      f"max={max(f for _, f in fracs):.3f}")
