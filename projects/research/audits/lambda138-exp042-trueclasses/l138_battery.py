#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l138_battery.py — λ138 EXP-042 TRUE-CLASSES REPAIR LANE.

Re-implementation of the orchestrator's exact sampling-free
second-difference test (the TRUE standard), with provenance to
audits/scratch-orch-l94verify/README.md (commit 8865d22):

  For a continuous PWL f and a wall line (a,b,c), a subsegment is
  FUNCTIONAL iff the second difference
      f(m+eps*n) + f(m-eps*n) - 2f(m) != 0
  at the subsegment midpoint m, n = (a,b), eps an exact rational
  strictly below half the nearest perpendicular crossing of another
  recorded wall (continuity forces the gradient jump parallel to n,
  so the test is exact — no sampling, no rep tables, no sliver
  conventions).  CK-const <=> all fired subsegments share one
  gradient-jump vector D = lam*(a,b) with
  lam = sd/(eps*(a^2+b^2)) (eps-independent); SHEAF <=> >= 2 distinct.

MODEL S reconstruction of the battery's per-wall semantics (reverse-
engineered from the committed outputs t14-battery.txt / ctl-battery.txt;
see report.md §F0 for the full derivation):

  * Wall classes are evaluated on the +-4 census box (lambda105's
    operative box; the box the CATCH-1 comparators were measured on).
    A wall with no on-box segment is tested along its certified-box
    segment with the same exact second-difference test (the wall
    inventory is certified complete there; the eps-neighborhood is
    capped to stay inside): fires -> OFFBOX (a live kink line with
    no census-box segment); never fires -> NO-SEG (a not-live
    relabel that agrees with the recorded bucket).  This uniform
    rule reproduces t14-battery.txt's OFFBOX lines exactly.
  * ctl-battery.txt's per-net diffs list only CK-status changes
    (its purpose is BAR-3): NO-SEG->OFFBOX relabels are
    CK-irrelevant and absent from the committed file, so the F0
    ctl comparison filters the full miss list down to CK-status
    flips.  (The committed ctl output cannot discriminate "the ctl
    script did not explore beyond +-4" from "it explored but
    reported CK-flips only"; the uniform exploration is adopted for
    L1 and both readings agree on every BAR-3-relevant number.)
  * truefunc = # walls whose TRUE class is in {CK-const, SHEAF,
    OFFBOX} (the live kink lines).
  * Census-miss listing: t14-battery.txt reports only LIVE-STATUS
    flips (not-live {DEAD, NO-SEG, NO-SAMPLE} <-> live {CK-const,
    SHEAF, OFFBOX}) — live->live relabels (e.g. a recorded-SHEAF
    zero-and-nonzero wall whose fired subsegments share one jump,
    which the README's rule reads as CK-const) are NOT listed;
    ctl-battery.txt reports CK-status flips only.  The full
    per-wall class table (the L1 deliverable) keeps every
    disagreement, with the listing filters applied only in the F0
    comparisons.
  * Flats (lambda105 flats_of semantics): distinct in-box (+-4 box)
    points where >= 3 TRUE-functional (CK-const or SHEAF) wall lines
    concur.

Nets rebuilt via the verified deterministic replay (census.py as
library: make_task -> train_mlp -> rationalized_net, mse byte-match
asserted per trained net; random control via the registered exact
rule).  Wall inventories: the exp-042 records' recorded lines (both
censuses agree on them).  f evaluated EXACTLY (Fractions) via
R.net_eval on the rationalized net — never via the rep's pattern
table.  NO FLOATS anywhere in the classification decision path.

F0 gate: the per-net results MUST reproduce the committed battery
outputs exactly (t14: the 8/14 flat-rich set, per-net truefunc /
flat / npts / census-miss lists; ctl: per-net rec_CK/true_CK/diffs,
total 33/94; fold-a0-s0 both-walls-CK-const).  Any divergence:
STOP, investigate, record.

Usage: python3 l138_battery.py [--eps-variant]   (nice 19)
"""
import argparse
import contextlib
import importlib.util
import io
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E024 = os.path.join(ROOT, "experiments", "exp-024-trained-net-scale-probe")
RES_PATH = os.path.join(ROOT, "experiments", "exp-042-h008-pocket-tilt",
                        "results", "exp042-results.json")
T14_PATH = os.path.join(ROOT, "audits", "scratch-orch-l94verify",
                        "t14-battery.txt")
CTL_PATH = os.path.join(ROOT, "audits", "scratch-orch-l94verify",
                        "ctl-battery.txt")
L94S1_PATH = os.path.join(ROOT, "audits", "scratch-l94",
                          "l94-stage1-results.json")

BOX = F(4)          # the battery's classification box (lambda105's)
EPS_NUM, EPS_DEN = F(1), F(4)   # eps = nearest-crossing/4 (< half)

_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    _spec = importlib.util.spec_from_file_location(
        "cen", os.path.join(E024, "census.py"))
    cen = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(cen)
R = cen.R

RES = json.load(open(RES_PATH))
NOT_LIVE = ("DEAD", "NO-SEG", "NO-SAMPLE")
LIVE_C = ("CK-const", "SHEAF", "OFFBOX")


# ---------- exact geometry helpers (all Fractions) ----------------------

def same_line(w1, w2):
    a1, b1, c1 = w1
    a2, b2, c2 = w2
    if (a1, b1) == (0, 0) or (a2, b2) == (0, 0):
        return False
    return (a1 * b2 - a2 * b1 == 0 and a1 * c2 == c1 * a2
            and b1 * c2 == c1 * b2)


def clip_endpoints(w, lo, hi):
    """The wall line's on-box segment endpoints (boundary scan),
    exact.  Returns 0, 1 or 2 distinct points."""
    a, b, c = w
    pts = []
    if b != 0:
        for x in (lo, hi):
            y = (-c - a * x) / b
            if lo <= y <= hi:
                pts.append((x, y))
    if a != 0:
        for y in (lo, hi):
            x = (-c - b * y) / a
            if lo <= x <= hi:
                pts.append((x, y))
    out = []
    for p in pts:
        if not any(p == q for q in out):
            out.append(p)
    return out


def seg_partition(w, walls, lo, hi):
    """Open subsegments of the wall's on-box segment after corner
    cuts (strictly-interior pairwise intersections).  Returns list of
    (midpoint, t_a, t_b) or None if no on-box segment."""
    a, b, c = w
    bpts = clip_endpoints(w, lo, hi)
    if len(bpts) < 2:
        return None
    p, q = bpts[0], bpts[1]
    dx, dy = q[0] - p[0], q[1] - p[1]
    cuts = []
    for w2 in walls:
        if same_line(w, w2):
            continue
        a2, b2, c2 = w2
        det = a * b2 - a2 * b
        if det == 0:
            continue
        ix = (b * c2 - c * b2) / det
        iy = (c * a2 - a * c2) / det
        if dx != 0:
            t = (ix - p[0]) / dx
        elif dy != 0:
            t = (iy - p[1]) / dy
        else:
            continue
        if 0 < t < 1:
            cuts.append(t)
    cuts.sort()
    segs, prev = [], F(0)
    for tc in cuts + [F(1)]:
        if tc > prev:
            segs.append((prev, tc))
        prev = tc
    out = []
    for (ta, tb) in segs:
        tm = (ta + tb) / 2
        m = (p[0] + dx * tm, p[1] + dy * tm)
        out.append((m, ta, tb))
    return out


def eps_at(m, w, walls):
    """eps strictly below half the nearest perpendicular crossing of
    another recorded (non-same-line) wall, in the m +- eps*(a,b)
    parametrization.  Fractions only."""
    a, b, c = w
    best = None
    for w2 in walls:
        if same_line(w, w2):
            continue
        a2, b2, c2 = w2
        den = a2 * a + b2 * b
        if den == 0:
            continue
        t = -(a2 * m[0] + b2 * m[1] + c2) / den
        if t == 0:
            continue       # cannot happen at subsegment midpoints
        t = abs(t)
        if best is None or t < best:
            best = t
    if best is None:
        return F(1)        # no other wall constrains: any eps is exact
    return best * EPS_NUM / EPS_DEN


def second_diffs(w, walls, f, lo, hi, certified=False):
    """Exact second differences at every open-subsegment midpoint of
    the wall's [lo,hi]-box segment.  Returns None (no segment) or a
    list of dicts {m, eps, sd, lam, jump}.  With certified=True the
    eps-neighborhood is additionally capped to stay inside the box
    (the recorded wall list is only complete there, so an excursion
    could cross an unrecorded kink line); the cap keeps every
    otherwise-valid test exact (lam is eps-independent within a
    cell)."""
    a, b, c = w
    n2 = a * a + b * b
    segs = seg_partition(w, walls, lo, hi)
    if segs is None:
        return None
    out = []
    for (m, ta, tb) in segs:
        eps = eps_at(m, w, walls)
        if certified:
            tcap = None
            for (coord, slope) in ((m[0], a), (m[1], b)):
                if slope == 0:
                    continue
                for t in ((hi - coord) / slope, (lo - coord) / slope):
                    if t > 0 and (tcap is None or t < tcap):
                        tcap = t
            if tcap is not None and eps > tcap:
                eps = tcap / 2
        x1 = (m[0] + eps * a, m[1] + eps * b)
        x2 = (m[0] - eps * a, m[1] - eps * b)
        sd = f(x1) + f(x2) - 2 * f(m)
        lam = sd / (eps * n2) if n2 != 0 else None
        rec = {"m": [str(m[0]), str(m[1])], "eps": str(eps),
               "sd": str(sd), "lam": str(lam),
               "jump": ([str(lam * a), str(lam * b)]
                        if (n2 != 0 and lam is not None) else None),
               "t": [str(ta), str(tb)]}
        out.append(rec)
    return out


def classify(sds):
    """TRUE class from the per-subsegment second differences,
    per the README: CK-const <=> all FIRED subsegments share one
    jump value; SHEAF <=> >= 2 distinct fired values; DEAD = never
    fires.  (Dead subsegments do not break constancy.)"""
    fired = [F(r["lam"]) for r in sds if F(r["lam"]) != 0]
    if not fired:
        return "DEAD"
    if all(l == fired[0] for l in fired):
        return "CK-const"
    return "SHEAF"


def true_class(w, walls, f, M):
    """MODEL S per-wall TRUE class (see module docstring)."""
    a, b, c = w
    if (a, b) == (0, 0):
        return "NO-SEG", None, None     # degenerate: no line (none in cohort)
    sds4 = second_diffs(w, walls, f, -BOX, BOX)
    if sds4 is not None:
        return classify(sds4), sds4, 4
    # beyond the +-4 box: test the line along its certified-box
    # segment (the wall inventory is complete there).  Fires -> OFFBOX
    # (a live kink line, but with no census-box segment); never fires
    # -> NO-SEG (not-live, agrees with the recorded bucket).
    sdsM = second_diffs(w, walls, f, -M, M, certified=True)
    if sdsM is None:
        return "NO-SEG", None, 0
    if classify(sdsM) == "DEAD":
        return "NO-SEG", None, 0
    return "OFFBOX", sdsM, 0


def geometric_flats(walls, tclasses, lo, hi):
    """lambda105 flats_of semantics: distinct in-box points where
    >= 3 TRUE-functional (CK-const or SHEAF) wall lines concur."""
    considered = [i for i, tc in enumerate(tclasses)
                  if tc in ("CK-const", "SHEAF")]
    pts = {}
    for i, j in combinations(considered, 2):
        a1, b1, c1 = walls[i]
        a2, b2, c2 = walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        ix = (b1 * c2 - c1 * b2) / det
        iy = (c1 * a2 - a1 * c2) / det
        if lo <= ix <= hi and lo <= iy <= hi:
            key = (ix, iy)
            if key not in pts:
                through = [d for d in considered
                           if walls[d][0] * ix + walls[d][1] * iy
                           + walls[d][2] == 0]
                pts[key] = len(through)
    flats = [{"xy": [str(k[0]), str(k[1])], "k": v}
             for k, v in pts.items() if v >= 3]
    return flats


# ---------- net rebuild (verified deterministic replay) ------------------

def rebuild(tag, is_random):
    task = "rnd" if is_random else tag.split("-")[0]
    ai = int(tag.split("-a")[1][0])
    si = int(tag[-1])
    sizes = cen.ARCHS[ai]
    if is_random:
        seed = 7000 + 10 * ai + si
        return cen.random_net(sizes, seed), seed, None
    ti = cen.TASKS.index(task)
    seed = 1000 + 100 * ti + 10 * ai + si
    X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
    Ws, bs = cen.train_mlp(sizes, X, y, seed)
    net = cen.rationalized_net(sizes, Ws, bs)
    mse = float(((cen.f_float(Ws, bs, X).ravel() - y) ** 2).mean())
    return net, seed, mse


# ---------- F0 comparison against the committed battery ------------------

def parse_t14(path):
    nets, cur = {}, None
    for line in open(path):
        line = line.rstrip("\n")
        if not line.strip():
            continue
        if not line.startswith("   "):
            fields = line.split()
            if len(fields) < 6 or "=" not in fields[1]:
                continue
            cur = {"tag": fields[0], "rec_stratum": fields[1].split("=")[1],
                   "W": int(fields[2].split("=")[1]),
                   "truefunc": int(fields[3].split("=")[1]),
                   "flat": fields[4].split("=")[1] == "True",
                   "npts": int(fields[5].split("=")[1]), "misses": []}
            nets[cur["tag"]] = cur
        else:
            f = line.strip().split()
            cur["misses"].append({
                "wall": int(f[2]), "rec": f[3].split("=")[1],
                "true": f[4].split("=")[1],
                "n_segs": int(f[5].split("=")[1]),
                "n_sampled": int(
                    f[6].split("=")[1].rstrip(")"))})
    return nets


def parse_ctl(path):
    nets, total = {}, None
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        if line.startswith("TOTAL"):
            f = line.split()
            total = (int(f[1].split("=")[1]),
                     int(f[2].split("=")[1]),
                     int(f[4].split("=")[1]))
            continue
        f = line.split()
        tag = f[0]
        rec_ck = int(f[2].split("=")[1])
        true_ck = int(f[3].split("=")[1])
        diffs = []
        if not line.endswith("diffs: none"):
            body = line[line.index("diffs:") + 7:].strip()
            for chunk in body.split("), "):
                chunk = chunk.strip("[]() ")
                if not chunk:
                    continue
                i, rec, tc = chunk.split(", ")
                diffs.append((int(i), rec.strip("'"), tc.strip("'")))
        nets[tag] = {"rec_ck": rec_ck, "true_ck": true_ck, "diffs": diffs}
    return nets, total


def listed_misses(rec_cls, true_cls):
    """The battery's census-miss listing rule: report iff the labels
    differ AND not both labels are in the not-live bucket."""
    if rec_cls == true_cls:
        return None
    if rec_cls in NOT_LIVE and true_cls in NOT_LIVE:
        return None
    return True


# ---------- main ---------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--eps-variant", action="store_true",
                    help="rerun classification with eps = crossing/8 "
                         "(the falsifier-2 robustness check)")
    ap.add_argument("--out", default=os.path.join(
        HERE, "l138-battery-results.json"))
    args = ap.parse_args()
    if args.eps_variant:
        global EPS_NUM, EPS_DEN
        EPS_NUM, EPS_DEN = F(1), F(8)

    t14 = parse_t14(T14_PATH)
    ctl, ctl_total = parse_ctl(CTL_PATH)
    l94s1 = json.load(open(L94S1_PATH))["nets"]

    t0 = time.time()
    fails = []
    out = {"nets": {}, "eps_variant": bool(args.eps_variant),
           "fails": None}

    def check(cond, msg):
        if not cond:
            fails.append(msg)
            print("  [FAIL] " + msg)
        return cond

    order = ([(t, False) for t in RES["trained"]]
             + [(t, True) for t in RES["random"]])
    for tag, is_random in order:
        stored = (RES["random"] if is_random else RES["trained"])[tag]
        t0n = time.time()
        net, seed, mse = rebuild(tag, is_random)
        if not is_random:
            check(mse == stored["final_mse"],
                  f"{tag}: mse byte-match {mse!r} != "
                  f"{stored['final_mse']!r}")
        else:
            check(seed == stored["seed"], f"{tag}: seed {seed}")
        f = lambda x: R.net_eval(net, (x[0], x[1]))
        big, M = R.tropics.certified_box(net)
        if tag in l94s1:
            check(str(M) == l94s1[tag]["M_certified_box"],
                  f"{tag}: certified M {M} != l94 recorded "
                  f"{l94s1[tag]['M_certified_box']}")
        walls = [tuple(F(v) for v in w["line"]) for w in stored["walls"]]
        rec_cls = [w["class"] for w in stored["walls"]]
        W = len(walls)
        check(W == stored["W"], f"{tag}: W {W} != {stored['W']}")
        tclasses, details = [], []
        for w in walls:
            tc, sds, box_used = true_class(w, walls, f, M)
            tclasses.append(tc)
            details.append({"line": [str(v) for v in w],
                            "rec": None, "true": tc,
                            "box": box_used,
                            "subsegs": sds})
        for i, d in enumerate(details):
            d["rec"] = rec_cls[i]
        truefunc = sum(1 for tc in tclasses
                       if tc in ("CK-const", "SHEAF", "OFFBOX"))
        true_ck = sum(1 for tc in tclasses if tc == "CK-const")
        flats = geometric_flats(walls, tclasses, -BOX, BOX)
        rec_func = sum(1 for c in rec_cls if c in ("CK-const", "SHEAF"))
        rec_ck = sum(1 for c in rec_cls if c == "CK-const")

        # miss list per the battery's listing rule
        misses = []
        for i, (rc, tc) in enumerate(zip(rec_cls, tclasses)):
            if listed_misses(rc, tc):
                misses.append({
                    "wall": i, "rec": rc, "true": tc,
                    "n_segs": stored["walls"][i]["n_segs"],
                    "n_sampled": stored["walls"][i]["n_sampled"]})

        rec_net = {"tag": tag, "is_random": is_random, "seed": seed,
                   "final_mse": mse, "W": W,
                   "rec_stratum": stored["stratum"],
                   "rec_classes": rec_cls, "true_classes": tclasses,
                   "rec_func": rec_func, "rec_ck": rec_ck,
                   "true_func": truefunc, "true_ck": true_ck,
                   "walls": details, "flats": flats,
                   "npts": len(flats), "misses": misses,
                   "M_certified": str(M)}
        out["nets"][tag] = rec_net

        # ---- F0 comparison ----
        if not is_random and tag in t14:
            ref = t14[tag]
            check(truefunc == ref["truefunc"],
                  f"{tag}: truefunc {truefunc} != {ref['truefunc']}")
            check(rec_net["npts"] == ref["npts"],
                  f"{tag}: npts {rec_net['npts']} != {ref['npts']}")
            check((rec_net["npts"] > 0) == ref["flat"],
                  f"{tag}: flat flag mismatch")
            # t14-battery.txt's census-miss list reports only
            # live-status flips (not-live {DEAD, NO-SEG, NO-SAMPLE}
            # <-> live {CK-const, SHEAF, OFFBOX}); live->live
            # relabels — e.g. the zero-and-nonzero walls the README's
            # fired-only rule reads as CK-const against a recorded
            # SHEAF — are absent from the committed file.
            got = [(m["wall"], m["rec"], m["true"]) for m in misses
                   if (m["rec"] in LIVE_C) != (m["true"] in LIVE_C)]
            want = [(m["wall"], m["rec"], m["true"])
                    for m in ref["misses"]]
            check(got == want, f"{tag}: miss list {got} != {want}")
        if is_random and tag in ctl:
            ref = ctl[tag]
            check(rec_ck == ref["rec_ck"],
                  f"{tag}: rec_ck {rec_ck} != {ref['rec_ck']}")
            check(true_ck == ref["true_ck"],
                  f"{tag}: true_ck {true_ck} != {ref['true_ck']}")
            # ctl-battery.txt reports only CK-status changes (its
            # purpose is BAR-3); NO-SEG->OFFBOX etc. are CK-irrelevant
            # and absent from the committed file, so the comparison
            # filters the full miss list down to CK-status flips.
            got = [(m["wall"], m["rec"], m["true"]) for m in misses
                   if (m["rec"] == "CK-const")
                   != (m["true"] == "CK-const")]
            check(got == ref["diffs"], f"{tag}: diffs {got} != "
                                      f"{ref['diffs']}")

        mk = " / ".join(f"{c}:{tclasses.count(c)}"
                        for c in ("CK-const", "SHEAF", "DEAD",
                                  "NO-SEG", "OFFBOX") if tclasses.count(c))
        print(f"{tag:12s} W={W:2d} truefunc={truefunc:2d} "
              f"true_ck={true_ck:2d} npts={rec_net['npts']} "
              f"[{mk}] ({time.time() - t0n:.1f}s)")

    # ---- F0 aggregates ----
    if ctl_total is not None and not args.eps_variant:
        tw = sum(out["nets"][t]["W"] for t in ctl)
        trc = sum(out["nets"][t]["rec_ck"] for t in ctl)
        ttc = sum(out["nets"][t]["true_ck"] for t in ctl)
        check((tw, trc, ttc) == ctl_total,
              f"ctl totals W/rec_ck/true_ck {(tw, trc, ttc)} != {ctl_total}")
        print(f"ctl totals: walls={tw} rec_CK={trc} true_CK={ttc}")
    if not args.eps_variant:
        t13 = [t for t in RES["trained"]
               if RES["trained"][t]["task"] in ("pwl3", "fold")
               and RES["trained"][t]["W"] > 0]
        rich = sorted(t for t in t13 if out["nets"][t]["npts"] > 0)
        print("t13 flat-rich:", rich)

    out["fails"] = fails
    with open(args.out, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(f"\nBATTERY: {len(fails)} FAILURES ({time.time() - t0:.1f}s total)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
