"""exp-036 — FB-P6: the Wall–Carrier Law, THIRD direction (outw[0]
output weight, 30-net cohort).

Registered against knowledge/frontiers/FB/PREREGISTRATION-FB-P6.md
(commit 79bf92d, BEFORE this run).  Executor: first-hand; imports
the FROZEN exp-026 machinery and exp-028 cohort generator,
unmodified; applies the error-ledger class-10 cache guardrail.

Event taxonomy (prereg): ED0 liveness (triple point at o=0);
ED1 single-component difference-row zeros (M2 poles for P/Q;
f calm); ED2 full difference-row degenerations (line vanishes;
certified-box pole; (0,0)-cell structural identity for the
small-glob conditional); ED3 parallelism of collected lines
(linear + quadratic-with-rational-roots; irrational roots are
provably scan-invisible); ED4 cross-parent cell-term
coincidences.

Scan: uniform 1/16 over [-6,6] AUGMENTED with all predicted
in-range events (mandatory: wall-only points off-grid are
scan-invisible).  Wall types: side-type / wall-only / triple.
K1: exp-035 endpoint convention.  K2: conditional machine-checked
attachments per the prereg.
"""
import importlib.util
import json
import math
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations, product

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
E004 = "/Users/yannikheizmann/github/research/experiments/exp-004-nonidentifiable-pairs/run_exp004.py"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, E026)

EPS = F(1, 2 ** 20)
PARENTS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fb = _load("fb1b", E026 + "/run_fb1b.py")
fc1 = _load("fc1", E028 + "/run_fc1.py")
e4 = _load("e4", E004)
BOX = [((1, 0), F(2)), ((-1, 0), F(2)), ((0, 1), F(2)), ((0, -1), F(2))]


def net_at_o(net, o):
    W3 = net.layers[2]
    return fc1.rp.Net(net.sizes, list(net.layers[:2]) +
                      [([[o, W3[0][0][1]]], list(W3[1]))])


def raw_at_o(net, o):
    net2 = net_at_o(net, o)
    fb._dp_cache.clear()
    k = fb.type_key(net2)
    fb._dp_cache.clear()
    return k


class NetCtx:
    """Per-net caches: keys, canon, realized cells, masked forms."""

    def __init__(self, net):
        self.net = net
        self.W1, self.b1 = net.layers[0]
        self.W2, self2b = net.layers[1]
        self.b2 = self2b
        self.u = net.layers[2][0][0][1]
        self._keys = {}
        self._canon = {}

    def key(self, o):
        if o not in self._keys:
            self._keys[o] = raw_at_o(self.net, o)
        return self._keys[o]

    def canon(self, o):
        if o not in self._canon:
            self._canon[o] = fb.canonical(self.key(o))
        return self._canon[o]

    def masked(self, j, s):
        W2, b2, b1 = self.W2, self.b2, self.b1
        if s == (1, 1):
            return ((W2[j][0], W2[j][1]),
                    W2[j][0] * b1[0] + W2[j][1] * b1[1] + b2[j])
        if s == (1, 0):
            return ((W2[j][0], F(0)), W2[j][0] * b1[0] + b2[j])
        if s == (0, 1):
            return ((F(0), W2[j][1]), W2[j][1] * b1[1] + b2[j])
        return ((F(0), F(0)), b2[j])

    # ---- realized cells per (region, class) ----------------------
    def parent_cons(self, s):
        out = []
        for i, sg in enumerate(s):
            r = (self.W1[i][0], self.W1[i][1])
            out.append(((-sg * r[0], -sg * r[1]), sg * self.b1[i]))
        return out

    def class_rows(self, cls, region):
        if cls == "P":
            return [0] + ([1] if self.u > 0 else [])
        if cls == "Q":
            return [0] + ([1] if self.u < 0 else [])
        return [0, 1]          # f: all live (o != 0)

    def class_sgn(self, cls):
        return {"P": 1, "f": 1}.get(cls, -1)

    def realized(self, s, rows, beta):
        cons = list(BOX) + self.parent_cons(s)
        for idx, j in enumerate(rows):
            (r, bb) = self.masked(j, s)
            cons.append(((-beta[idx] * r[0], -beta[idx] * r[1]),
                         beta[idx] * bb))
        return e4.dim2d(cons) == 2

    def realized_cells(self, cls, region):
        if not hasattr(self, "_rc"):
            self._rc = {}
        if (cls, region) not in self._rc:
            rows = self.class_rows(cls, region)
            cells = []
            for s in PARENTS:
                for beta in product((0, 1), repeat=len(rows)):
                    if self.realized(s, rows, beta):
                        cells.append((s, beta))
            self._rc[(cls, region)] = cells
        return self._rc[(cls, region)]

    def cell_term_at(self, o, s, beta, cls):
        """(row, bias) of the class-cell term at parameter o."""
        rows = self.class_rows(cls, 1 if o > 0 else -1)
        sgn = self.class_sgn(cls)
        row = (F(0), F(0))
        bias = F(0)
        for idx, j in enumerate(rows):
            if not beta[idx]:
                continue
            (r, bb) = self.masked(j, s)
            w = sgn * (o if j == 0 else self.u)
            row = (row[0] + w * r[0], row[1] + w * r[1])
            bias += w * bb
        return (row, bias)


# ------------------------------------------------------------ events --
def predicted_events(ctx):
    """dict: value -> list of event records (dicts)."""
    net = ctx.net
    W1, b1 = ctx.W1, ctx.b1
    W2, b2, u = ctx.W2, ctx.b2, ctx.u
    ev = {}

    def add(val, rec):
        ev.setdefault(val, []).append(rec)

    # ED0
    add(F(0), {"tag": "ED0"})

    # ED1/ED2: class conventions with per-value sign validation
    for s in PARENTS:
        r0, b0_ = ctx.masked(0, s)
        r1, b1_ = ctx.masked(1, s)
        for cls, s0, w1, has1, valid in (
                ("P", 1, u if u > 0 else None, u > 0,
                 lambda o: o > 0),
                ("Q", -1, -u if u < 0 else None, u < 0,
                 lambda o: o < 0),
                ("f", 1, u, True, lambda o: o != 0)):
            if has1 and w1 is None:
                continue
            combos = [(0, 0), (1, 0)] + ([(0, 1), (1, 1)] if has1 else [])
            for c, cp in combinations(combos, 2):
                d0 = c[0] - cp[0]
                d1 = (c[1] - cp[1]) if has1 else 0
                if d0 == 0 and d1 == 0:
                    continue
                A = (d0 * s0 * r0[0], d0 * s0 * r0[1])
                B = ((d1 * w1 * r1[0] if has1 else 0),
                     (d1 * w1 * r1[1] if has1 else 0))
                Abias = d0 * s0 * b0_
                Bbias = d1 * w1 * b1_ if has1 else 0
                if A == (0, 0):
                    continue
                # ED2: both components zero
                ok = True
                cand = None
                for k in (0, 1):
                    if A[k] == 0 and B[k] != 0:
                        ok = False
                if ok:
                    for k in (0, 1):
                        if A[k] != 0:
                            cand = -B[k] / A[k]
                            break
                    if cand is not None:
                        other = [k for k in (0, 1) if A[k] == 0]
                        if all(A[k] * cand + B[k] == 0 for k in (0, 1)):
                            if valid(cand):
                                biasdiff = Abias * cand + Bbias
                                # degenerate forms at cand:
                                # term(o) rows vanish by construction;
                                # biases:
                                mb = None
                                add(cand, {"tag": "ED2", "cls": cls,
                                           "parent": s, "c": c, "cp": cp,
                                           "biasdiff": biasdiff})
                # ED1: single-component zeros
                for k in (0, 1):
                    if A[k] != 0:
                        val = -B[k] / A[k]
                        if not valid(val):
                            continue
                        if A[0] * val + B[0] == 0 and \
                           A[1] * val + B[1] == 0:
                            continue      # ED2 value
                        tag = "ED1" if cls in ("P", "Q") else "ED1f"
                        add(val, {"tag": tag, "cls": cls, "parent": s,
                                  "comp": k})

    # ED3: parallelism among certified-box collected lines
    fixed = []
    for i in range(net.sizes[1]):
        fixed.append((W1[i][0], W1[i][1], -b1[i]))
    for s in PARENTS:
        for j in (0, 1):
            (r, bb) = ctx.masked(j, s)
            if r != (0, 0):
                fixed.append((r[0], r[1], -bb))
    fixed = list(dict.fromkeys(fixed))
    moving = []
    for s in PARENTS:
        r0, b0_ = ctx.masked(0, s)
        r1, b1_ = ctx.masked(1, s)
        for region in (1, -1):
            for cls, s0, w1, has1 in (
                    ("P", 1, u if u > 0 else None, u > 0),
                    ("Q", -1, -u if u < 0 else None, u < 0)):
                if has1 and w1 is None:
                    continue
                combos = [(0, 0), (1, 0)] + ([(0, 1), (1, 1)]
                                             if has1 else [])
                for c, cp in combinations(combos, 2):
                    d0 = c[0] - cp[0]
                    d1 = (c[1] - cp[1]) if has1 else 0
                    if d0 == 0 and d1 == 0:
                        continue
                    Arow = (d0 * s0 * r0[0], d0 * s0 * r0[1])
                    Brow = ((d1 * w1 * r1[0] if has1 else 0),
                            (d1 * w1 * r1[1] if has1 else 0))
                    if Arow == (0, 0):
                        continue
                    moving.append((Arow, Brow,
                                   d0 * s0 * b0_,
                                   d1 * w1 * b1_ if has1 else 0,
                                   region, cls, s))
    moving = list({(m[0], m[1], m[2], m[3], m[4]): m
                   for m in moving}.values())

    def quad_roots(a, b, c):
        if a == 0:
            return [x for x in [(-c / b) if b != 0 else None]
                    if x is not None]
        disc = b * b - 4 * a * c
        if disc < 0:
            return []
        nd, dd = math.isqrt(disc.numerator), math.isqrt(disc.denominator)
        if nd * nd != disc.numerator or dd * dd != disc.denominator:
            return []          # irrational: provably scan-invisible
        sq = F(nd, dd)
        return [(-b + sq) / (2 * a), (-b - sq) / (2 * a)]

    def report(val, recs):
        if val is None:
            return
        for m in recs:
            region = m[4]
            if region == 1 and val <= 0:
                return
            if region == -1 and val >= 0:
                return
            for mm in recs:
                Ar, Br = mm[0], mm[1]
                if (Ar[0] * val + Br[0], Ar[1] * val + Br[1]) == (0, 0):
                    return          # line excluded at val (ED2 covers)
        add(val, {"tag": "ED3",
                  "parents": sorted({m[6] for m in recs})})

    for f in fixed:
        for m in moving:
            A2, B2 = m[0], m[1]
            qa = f[0] * A2[1] - f[1] * A2[0]
            qb = f[0] * B2[1] - f[1] * B2[0]
            for val in quad_roots(qa, qb, 0):
                report(val, [m])
    for m1, m2 in combinations(moving, 2):
        if m1[4] != m2[4]:
            continue
        A1, B1, A2, B2 = m1[0], m1[1], m2[0], m2[1]
        qa = A1[0] * A2[1] - A1[1] * A2[0]
        qb = (A1[0] * B2[1] + B1[0] * A2[1]
              - A1[1] * B2[0] - B1[1] * A2[0])
        qc = B1[0] * B2[1] - B1[1] * B2[0]
        for val in quad_roots(qa, qb, qc):
            report(val, [m1, m2])

    # ED4: cross-parent realized cell-term coincidences
    for region in (1, -1):
        for cls in ("P", "Q", "f"):
            cells = ctx.realized_cells(cls, region)
            for (sa, ba), (sb, bb2) in combinations(cells, 2):
                ta = ctx.cell_term_at(F(1 if region == 1 else -1),
                                      sa, ba, cls)
                tb = ctx.cell_term_at(F(1 if region == 1 else -1),
                                      sb, bb2, cls)
                # term(o) linear: extract A,B from o=1 and o=0 points
                t0a = ctx.cell_term_at(F(0), sa, ba, cls)
                t0b = ctx.cell_term_at(F(0), sb, bb2, cls)
                dA = ((ta[0][0] - t0a[0][0]) - (tb[0][0] - t0b[0][0]),
                      (ta[0][1] - t0a[0][1]) - (tb[0][1] - t0b[0][1]))
                dB = (t0a[0][0] - t0b[0][0], t0a[0][1] - t0b[0][1])
                dAb = (ta[1] - t0a[1]) - (tb[1] - t0b[1])
                dBb = t0a[1] - t0b[1]
                if dA == (0, 0) and dB == (0, 0) and dAb == 0 and dBb == 0:
                    continue
                cands = set()
                for (A, B) in ((dA[0], dB[0]), (dA[1], dB[1]),
                               (dAb, dBb)):
                    if A != 0:
                        cands.add(-B / A)
                for val in cands:
                    if region == 1 and val <= 0:
                        continue
                    if region == -1 and val >= 0:
                        continue
                    if (dA[0] * val + dB[0] == 0 and
                            dA[1] * val + dB[1] == 0 and
                            dAb * val + dBb == 0):
                        add(val, {"tag": "ED4", "cls": cls,
                                  "cells": [(sa, ba), (sb, bb2)]})
    return ev


# ------------------------------------------------- adjudication ------
ALL_MECH = ({f"parent{s}presence" for s in PARENTS} |
            {f"parent{s}.{f}" for s in PARENTS
             for f in ("survP", "survQ", "cells")} |
            {"small_glob", "big_glob"})


def norm_mech(m):
    if m.startswith("small_glob"):
        return "small_glob"
    if m.startswith("big_glob"):
        return "big_glob"
    return m


def per_surv_parts(s, keys):
    """surv mech parts of parent s that differ among the given raw
    keys (at-wall / sides); presence too if membership differs."""
    vals = []
    for k in keys:
        d = k["per"].get(s)
        vals.append(None if d is None else (d["survP"], d["survQ"]))
    out = set()
    if len(set(map(str, vals))) > 1:
        for k, v in zip(keys, vals):
            if v is None:
                out.add(f"parent{s}presence")
        out |= {f"parent{s}.survP", f"parent{s}.survQ"}
    return out


def attachments(ctx, records, km, kn, kp):
    att = set()
    for rec in records:
        t = rec["tag"]
        if t == "ED0":
            return ALL_MECH
        if t == "ED2":
            att.add("big_glob")
            if rec["biasdiff"] == 0:
                att.add("small_glob")
            else:
                s, cls = rec["parent"], rec["cls"]
                region = 1 if (km["M"] and True) else 1
                o = rec.get("oval")
                region = 1 if o > 0 else -1
                # degenerate forms at o: biases of the two combos
                for combo in (rec["c"], rec["cp"]):
                    form = ctx.cell_term_at(o, s, combo, cls)
                    own = {(s, rec["c"]), (s, rec["cp"])}
                    for (s2, beta) in ctx.realized_cells(cls, region):
                        if (s2, beta) in own:
                            continue
                        if ctx.cell_term_at(o, s2, beta, cls) == form:
                            att.add("small_glob")
                            break
                    if "small_glob" in att:
                        break
            att |= per_surv_parts(rec["parent"], [km, kn, kp])
        elif t in ("ED1", "ED1f", "ED3"):
            att.add("big_glob")
            for s in rec.get("parents", [rec.get("parent")]):
                if s is None:
                    continue
                att |= per_surv_parts(s, [km, kn, kp])
        elif t == "ED4":
            att |= {"small_glob", "big_glob"}
            for (s2, _) in rec["cells"]:
                att |= per_surv_parts(s2, [km, kn, kp])
    return att


def main():
    t0 = time.time()
    print("FB-P6: Wall-Carrier Law, outw[0] direction (registered run)")
    print("30-net cohort, augmented grid 1/16 over [-6,6] + events\n")
    results = {"nets": {}, "verdict": None}
    k1_fails, k2_fails = [], []
    n_jumps = n_side = n_only = n_events = n_calm = 0
    for netk in range(1, 31):
        net, meta = fc1.random_net(netk)
        ctx = NetCtx(net)
        ev = predicted_events(ctx)
        for v in ev:
            for rec in ev[v]:
                if rec["tag"] == "ED2":
                    rec["oval"] = v
        in_range = {v: recs for v, recs in ev.items() if abs(v) <= 6}
        n_events += len(in_range)
        grid = sorted(set([F(i, 16) for i in range(-96, 97)]) |
                      set(in_range.keys()))
        keys = [ctx.canon(g) for g in grid]
        intervals = [(i, keys[i], keys[i + 1])
                      for i in range(len(grid) - 1)
                      if keys[i] != keys[i + 1]]
        netres = {"meta": meta,
                  "events_in_range": [str(v) for v in
                                      sorted(in_range)],
                  "jumps": []}
        for (idx, ka, kb) in intervals:
            a, b = grid[idx], grid[idx + 1]
            n_jumps += 1
            cands = sorted(v for v in in_range if a <= v <= b)
            walls = []
            for v in cands:
                km = ctx.key(v)
                kn = ctx.key(v - EPS)
                kp = ctx.key(v + EPS)
                cn, cm, cp = (fb.canonical(kn), fb.canonical(km),
                              fb.canonical(kp))
                side = cn != cp
                only = (cm != cn) and (cm != cp)
                if side or only:
                    walls.append((v, side, only, km, kn, kp))
                    if side:
                        n_side += 1
                    if only:
                        n_only += 1
            # K1
            resolved = True
            if walls:
                wv = [w[0] for w in walls]
                if a != wv[0]:
                    resolved = (fb.canonical(ctx.key(a)) ==
                                fb.canonical(ctx.key(wv[0] - EPS)))
                for i in range(len(wv) - 1):
                    resolved = resolved and (
                        fb.canonical(ctx.key(wv[i] + EPS)) ==
                        fb.canonical(ctx.key(wv[i + 1] - EPS)))
                if b != wv[-1]:
                    resolved = resolved and (
                        fb.canonical(ctx.key(wv[-1] + EPS)) ==
                        fb.canonical(ctx.key(b)))
            if not resolved:
                k1_fails.append((netk, str(a), str(b),
                                 [str(v) for v in cands]))
            # K2: mech of the interval, vs attachments of its walls
            kraw_a, kraw_b = ctx.key(a), ctx.key(b)
            mech, _ = fb.diff_parts(kraw_a, kraw_b)
            att = set()
            for (v, side, only, km, kn, kp) in walls:
                att |= attachments(ctx, in_range[v], km, kn, kp)
            unatt = [norm_mech(m) for m in mech
                     if norm_mech(m) not in att]
            # also the at-wall mechs for wall-only walls
            for (v, side, only, km, kn, kp) in walls:
                for kx in (kn, kp):
                    m2, _ = fb.diff_parts(km, kx)
                    for m in m2:
                        if norm_mech(m) not in att:
                            unatt.append(f"@{v}:{m}")
            if unatt:
                k2_fails.append((netk, str(a), str(b), mech,
                                 sorted(att), sorted(set(unatt))))
            netres["jumps"].append({
                "interval": [str(a), str(b)], "mech": mech,
                "cand_events": [str(v) for v in cands],
                "walls": [[str(w[0]), "side" if w[1] else "",
                           "wall-only" if w[2] else ""] for w in walls],
                "resolved": resolved,
                "unattached": sorted(set(unatt))})
            print(f"  k={netk} ({a}, {b}): walls="
                  f"{[(str(w[0]), 'side' if w[1] else '',
                       'only' if w[2] else '') for w in walls]} "
                  f"mech={mech} resolved={resolved} "
                  f"unatt={sorted(set(unatt))}", flush=True)
        # calm census
        wallvals = {w[0] for j in netres["jumps"] for w in
                    [(x[0], x[1], x[2]) for x in []]}
        # (walls collected per interval above; recompute set)
        wset = set()
        for j in netres["jumps"]:
            for wrec in j["walls"]:
                wset.add(F(wrec[0]))
        for v in in_range:
            if v in wset:
                continue
            km = ctx.key(v)
            cn = fb.canonical(ctx.key(v - EPS))
            cp = fb.canonical(ctx.key(v + EPS))
            cm = fb.canonical(km)
            if not ((cn != cp) or ((cm != cn) and (cm != cp))):
                n_calm += 1
        results["nets"][str(netk)] = netres
        print(f"k={netk}: {len(intervals)} jumps, {len(in_range)} "
              f"events in range ({time.time() - t0:.0f}s)", flush=True)
    verdict = {"k1_fails": k1_fails, "k2_fails": k2_fails,
               "jumps": n_jumps, "walls_side": n_side,
               "walls_only": n_only, "events": n_events,
               "calm": n_calm}
    if not k1_fails and not k2_fails:
        vtxt = (f"ALL PASS: {n_jumps} jumps resolved (K1) and "
                f"attached (K2); {n_side} side-type + {n_only} "
                f"wall-only wall-instances; {n_calm}/{n_events} "
                f"predicted events calm")
    else:
        vtxt = (f"REFUTED/SCOPED: {len(k1_fails)} K1 fails, "
                f"{len(k2_fails)} K2 fails")
    verdict["text"] = vtxt
    results["verdict"] = verdict
    print(f"\nVERDICT: {vtxt}")
    print(f"({time.time() - t0:.0f}s total)")
    json.dump(results, open(os.path.join(HERE, "results-e036.json"),
                             "w"), indent=1)
    print(f"results -> {HERE}/results-e036.json")


if __name__ == "__main__":
    main()
