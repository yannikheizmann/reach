#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""h049p1_probe.py — H049-P1: the certified bits-vs-error curves,
weights vs region complex as the stored code object.

Frozen prereg: audits/h049-rate-distortion/skeleton.md (committed
c46fdbd BEFORE this instrument existed; bars W/K/X frozen there).
Record: hypotheses/H049-rate-distortion-region-complex.md.

Universe (frozen): the H044 9-net universe, rebuilt with the
same loaders verbatim (M13 nu-nets; WPH trained tr-bump nets;
pencil/pencil2 verbatim from the H044 executor definitions).
Box [-2,2]^2; poly_area2 convention: box area-sum = 32.

All arithmetic EXACT (Fractions). No floats in the deterministic
core (timings are process_time, reported outside the core).
Exit 0 clean / 1 X-H49 / 2 crash. P-DET: the deterministic core
is computed twice in-process and must be byte-identical.
"""

import importlib.util
import json
import math
import os
import sys
import time
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
ARGV = list(sys.argv)          # WPH clears sys.argv at import


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


P2 = _load("h048p2", os.path.join(
    ROOT, "audits", "h048-blackbox-identity", "h048p2_probe.py"))
clip_halfplane = P2.clip_halfplane
poly_area2 = P2.poly_area2
net_cells = P2.net_cells

WPH = _load("wph_executor", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
rp = WPH.CEN.rp
M13 = _load("run_exp013", os.path.join(
    ROOT, "experiments", "exp-013-nu-family-phase-diagram",
    "run_exp013.py"))

BOX = [(F(-2), F(-2)), (F(2), F(-2)), (F(2), F(2)), (F(-2), F(2))]
LADDER = [1, 2, 3, 4, 6, 8, 12, 16, 24]
BMAX_CAP = 48


# ---------------- universe (mirror of H044 load_universe) --------------
def net_pencil():
    return rp.Net([2, 2, 2, 1],
                  [([[F(1), F(-1)], [F(1), F(-1)]], [F(0), F(0)]),
                   ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
                   ([[F(1), F(0)]], [F(0)])])


def net_pencil2():
    return rp.Net([2, 3, 3, 1],
                  [([[F(1), F(0)], [F(1), F(0)], [F(1), F(0)]],
                    [F(-1), F(1), F(0)]),
                   ([[F(1), F(0), F(0)], [F(0), F(1), F(0)],
                     [F(0), F(0), F(1)]], [F(0), F(0), F(0)]),
                   ([[F(1), F(1), F(-2)]], [F(0)])])


def load_universe():
    nets = {}
    n_nu = 0
    for w in M13.WS:
        for d in M13.DS:
            for nu in M13.NUS:
                if n_nu >= 4:
                    break
                nets["nu-%s|%s|%s" % (w, d, nu)] = M13.net_wnu(w, d, nu)
                n_nu += 1
    frozen, trained, random_ = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random_)
    loader_ok = len(WPH.FAILS) == 0
    for tag in ("bump-a0-s0", "bump-a1-s0", "bump-a2-s1"):
        nets["tr-%s" % tag] = trained[tag]["net"]
    nets["pencil"] = net_pencil()
    nets["pencil2"] = net_pencil2()
    return nets, loader_ok


# ---------------- exact term extraction ---------------------------------
def cell_terms(layers, cells):
    """Per-cell affine output term (alpha, beta, gamma) by exact
    composition of the pattern's active units. Universe nets are
    all [2, k1, k2, 1]."""
    (W1, b1), (W2, b2), (W3, b3) = layers[0], layers[1], layers[2]
    k1, k2 = len(W1), len(W2)
    out = []
    for c in cells:
        s1 = c["pattern"][:k1]
        s2 = c["pattern"][k1:]
        h1 = [(F(W1[j][0]), F(W1[j][1]), F(b1[j]))
              if s1[j] else (F(0), F(0), F(0)) for j in range(k1)]
        pre = []
        for i in range(k2):
            fa = fb = fc = F(0)
            for j in range(k1):
                if s1[j]:
                    w = F(W2[i][j])
                    fa += w * h1[j][0]
                    fb += w * h1[j][1]
                    fc += w * h1[j][2]
            pre.append((fa, fb, fc + F(b2[i])))
        alpha = beta = gamma = F(0)
        for i in range(k2):
            if s2[i]:
                w = F(W3[0][i])
                alpha += w * pre[i][0]
                beta += w * pre[i][1]
                gamma += w * pre[i][2]
        gamma += F(b3[0])
        out.append((alpha, beta, gamma))
    return out


# ---------------- quantizer --------------------------------------------
def quant(q, b):
    """Round-half-up to b-bit dyadic. Exact."""
    M = 1 << b
    v = q * M + F(1, 2)
    return F(v.numerator // v.denominator, M)


def b_max_of(entries):
    """Smallest b at which every entry is exactly representable,
    or None (non-power-of-2 denominator present)."""
    mx = 0
    for q in entries:
        d = q.denominator
        if d & (d - 1):
            return None
        mx = max(mx, (d - 1).bit_length())
    return mx


# ---------------- geometry helpers --------------------------------------
def poly_of(forms):
    poly = BOX
    for (a, b, c, kp) in forms:
        poly = clip_halfplane(poly, a, b, c, kp)
        if not poly:
            return None
    return poly


def bbox(poly):
    xs = [v[0] for v in poly]
    ys = [v[1] for v in poly]
    return min(xs), max(xs), min(ys), max(ys)


def bbox_overlap(b1_, b2_):
    return not (b1_[1] < b2_[0] or b2_[1] < b1_[0]
                or b1_[3] < b2_[2] or b2_[3] < b1_[2])


def certified_error(cells_t, polys_t, terms_t,
                    cells_o, polys_o, terms_o, bbs_o):
    """Exact sup over the box of |f - g|: max over all
    (true, other) cell pairs of the affine difference at the
    clipped intersection polygon's vertices. An affine map
    attains max |.| on a convex polygon at a vertex."""
    err = F(0)
    for i, (cT, pT, tT) in enumerate(zip(cells_t, polys_t, terms_t)):
        bbT = bbox(pT)
        for j, (cO, tO, bbO) in enumerate(zip(cells_o, terms_o, bbs_o)):
            if bbO is None or not bbox_overlap(bbT, bbO):
                continue
            poly = pT
            ok = True
            for (a, b, c, kp) in cO["forms"]:
                poly = clip_halfplane(poly, a, b, c, kp)
                if not poly:
                    ok = False
                    break
            if not ok or not poly or abs(poly_area2(poly)) == 0:
                continue
            da = tT[0] - tO[0]
            db = tT[1] - tO[1]
            dc = tT[2] - tO[2]
            for v in poly:
                val = da * v[0] + db * v[1] + dc
                a = abs(val)
                if a > err:
                    err = a
    return err


def coverage_check(cells_o, polys_o):
    """Exact partition check for a decoded complex: area-sum == 32
    AND all pairwise intersections zero-area. Vanished (None)
    decoded cells contribute nothing — the partition check rules
    (quantized walls can make neighbors grow). Returns
    (ok, area_sum, n_overlaps)."""
    area_sum = sum(abs(poly_area2(p)) for p in polys_o if p)
    n_over = 0
    bbs = [bbox(p) if p else None for p in polys_o]
    n = len(cells_o)
    for i in range(n):
        if not polys_o[i]:
            continue
        for j in range(i + 1, n):
            if not polys_o[j]:
                continue
            if not bbox_overlap(bbs[i], bbs[j]):
                continue
            poly = polys_o[i]
            ok = True
            for (a, b, c, kp) in cells_o[j]["forms"]:
                poly = clip_halfplane(poly, a, b, c, kp)
                if not poly:
                    ok = False
                    break
            if ok and poly and abs(poly_area2(poly)) > 0:
                n_over += 1
    return (area_sum == F(32) and n_over == 0), area_sum, n_over


# ---------------- arm W -------------------------------------------------
def arm_w(layers, b, cells_t, polys_t, terms_t):
    qlayers = []
    n_entries = 0
    for (W, bb) in layers:
        qW = [[quant(F(w), b) for w in row] for row in W]
        qb = [quant(F(x), b) for x in bb]
        n_entries += sum(len(r) for r in W) + len(bb)
        qlayers.append((qW, qb))
    cells_o = net_cells(qlayers, BOX)
    area_ok = sum(abs(poly_area2(poly_of(c["forms"])))
                  for c in cells_o) == F(32)
    polys_o = [poly_of(c["forms"]) for c in cells_o]
    terms_o = cell_terms(qlayers, cells_o)
    bbs_o = [bbox(p) for p in polys_o]
    err = certified_error(cells_t, polys_t, terms_t,
                          cells_o, polys_o, terms_o, bbs_o)
    return {"b": b, "bits": n_entries * b, "struct_bits":
            sum(x.bit_length() for x in
                [len(layers[0][0][0]), len(layers[0][0]),
                 len(layers[1][0]), 1]),
            "err": err, "area_ok": area_ok, "n_cells_o": len(cells_o)}


# ---------------- arm C --------------------------------------------------
def complex_of(layers):
    """The canonical complex: per cell (pattern, ordered forms,
    affine term); walls deduplicated by exact numeric triple."""
    cells = net_cells(layers, BOX)
    terms = cell_terms(layers, cells)
    walls = set()
    for c in cells:
        for (a, b, cc, kp) in c["forms"]:
            walls.add((a, b, cc))
    return cells, terms, sorted(walls, key=lambda t: (t[0], t[1], t[2]))


def arm_c(cells, terms, walls, b, cells_t, polys_t, terms_t):
    qwalls = {w: (quant(w[0], b), quant(w[1], b), quant(w[2], b))
              for w in walls}
    qterms = [(quant(t[0], b), quant(t[1], b), quant(t[2], b))
              for t in terms]
    k1k2 = len(cells[0]["pattern"])
    n_walls = max(len(walls), 1)
    ref_bits = max(1, (n_walls - 1).bit_length())
    struct_bits = 0
    dec_cells = []
    for idx, c in enumerate(cells):
        qf = []
        for (a, bb, cc, kp) in c["forms"]:
            qa, qb_, qc_ = qwalls[(a, bb, cc)]
            qf.append((qa, qb_, qc_, kp))
        dec_cells.append({"forms": qf})
        struct_bits += k1k2 + len(qf) * ref_bits
    polys_o = [poly_of(c["forms"]) for c in dec_cells]
    ok, area_sum, n_over = coverage_check(dec_cells, polys_o)
    row = {"b": b,
           "bits": (3 * len(walls) + 3 * len(cells)) * b,
           "struct_bits": struct_bits,
           "area_sum": str(area_sum), "n_overlaps": n_over}
    if not ok:
        row["DEGENERATE"] = True
    else:
        bbs_o = [bbox(p) if p else None for p in polys_o]
        row["err"] = certified_error(cells_t, polys_t, terms_t,
                                     dec_cells, polys_o, qterms, bbs_o)
        row["DEGENERATE"] = False
    return row


# ---------------- detector fire test (leg 3, synthetic) -----------------
def detector_fires():
    """Manufactured degeneracy: two complementary cells x<0 / x>0
    with the second wall's offset 'quantized' 0 -> 1 (hole) and
    0 -> -1 (overlap). The coverage check must flag BOTH."""
    base = [(F(1), F(0), F(0))]
    c1 = {"forms": [(F(1), F(0), F(0), False)]}
    results = []
    for shift in (F(1), F(-1)):
        c2 = {"forms": [(F(1), F(0), shift, True)]}
        polys = [poly_of(c1["forms"]), poly_of(c2["forms"])]
        ok, _, _ = coverage_check([c1, c2], polys)
        results.append(not ok)
    return all(results)


# ---------------- measurement core --------------------------------------
def measure(nets, tags, ladder):
    out = {}
    for tag in tags:
        net = nets[tag]
        layers = net.layers
        cells, terms, walls = complex_of(layers)
        polys = [poly_of(c["forms"]) for c in cells]
        area_ok = sum(abs(poly_area2(p)) for p in polys) == F(32)
        assert area_ok, "X: true-complex area sum != 32 for %s" % tag
        went = [w for W, bb in layers for row in W for w in row]
        went += [x for W, bb in layers for x in bb]
        cent = [v for w in walls for v in w] + \
               [v for t in terms for v in t]
        bm_w = b_max_of([F(x) for x in went])
        bm_c = b_max_of(cent)
        lad = sorted(set(ladder for ladder in ladder))
        for bm in (bm_w, bm_c):
            if bm is not None and bm <= BMAX_CAP:
                lad = sorted(set(lad + [bm]))
        rows_w = [arm_w(layers, b, cells, polys, terms) for b in lad]
        rows_c = [arm_c(cells, terms, walls, b, cells, polys, terms)
                  for b in lad]
        out[tag] = {
            "sizes": list(net.sizes) if hasattr(net, "sizes") else None,
            "n_walls": len(walls), "n_cells": len(cells),
            "b_max_W": bm_w, "b_max_C": bm_c,
            "ladder": lad, "arm_w": rows_w, "arm_c": rows_c,
        }
    return out


def legs(nets, meas, smoke_only=False):
    """The §5 legs. Returns (dict, ok)."""
    L = {}
    ok = True
    # leg 1: exactness ceilings
    ceil_ok = True
    for tag, m in meas.items():
        for row in m["arm_w"]:
            if m["b_max_W"] is not None and row["b"] >= m["b_max_W"] \
               and row["err"] != 0:
                ceil_ok = False
        for row in m["arm_c"]:
            if m["b_max_C"] is not None and row["b"] >= m["b_max_C"] \
               and row.get("err") != 0:
                ceil_ok = False
    # leg 2: pinned hand controls
    pin = True
    if "pencil" in meas:
        for row in meas["pencil"]["arm_c"]:
            if row["b"] == 8 and not row.get("DEGENERATE") \
               and row["err"] != 0:
                pin = False
        for row in meas["pencil"]["arm_w"]:
            if row["b"] == 8 and row["err"] != 0:
                pin = False
    if "pencil2" in meas:
        for row in meas["pencil2"]["arm_c"]:
            if row["b"] == 2 and not row.get("DEGENERATE") \
               and row["err"] != 0:
                pin = False
    # leg 3: detector fires
    det = detector_fires()
    # leg 4: P-DET handled by caller (byte-compare)
    # leg 5: area sums on every evaluated decoded leg
    areas = all(row["area_ok"] for m in meas.values()
                for row in m["arm_w"])
    ok = ceil_ok and pin and det and areas
    L = {"exactness_ceilings": ceil_ok, "pinned_controls": pin,
         "detector_fires": det, "arm_w_area_sums": areas}
    return L, ok


def verdicts(meas):
    """Per-net dominance on payload-only and payload+STRUCT bits."""
    out = {}
    for tag, m in meas.items():
        def curve(rows):
            pts = []
            for r in rows:
                if r.get("DEGENERATE"):
                    continue
                pts.append((r["bits"] + 0, r["bits"] + r["struct_bits"],
                            F(r["err"])))
            # lower envelope: min bits at each error level
            env = {}
            for pb, sb, e in pts:
                if e not in env or pb < env[e][0]:
                    env[e] = (pb, sb)
            return env
        ew = curve(m["arm_w"])
        ec = curve(m["arm_c"])
        levels = sorted(set(list(ew.keys()) + list(ec.keys())))
        verdict_p = verdict_s = "NO_DATA"
        if levels:
            cp = cw = sp = sw = 0
            strict_p = strict_s = False
            for e in levels:
                bw = ew.get(e, (None, None))[0]
                bc = ec.get(e, (None, None))[0]
                if bc is None and bw is None:
                    continue
                if bc is None:
                    cw += 1
                elif bw is None:
                    cp += 1
                elif bc <= bw:
                    cp += 1
                    strict_p = strict_p or bc < bw
                else:
                    cw += 1
                bw2 = ew.get(e, (None, None))[1]
                bc2 = ec.get(e, (None, None))[1]
                if bc2 is None and bw2 is None:
                    continue
                if bc2 is None:
                    sw += 1
                elif bw2 is None:
                    sp += 1
                elif bc2 <= bw2:
                    sp += 1
                    strict_s = strict_s or bc2 < bw2
                else:
                    sw += 1
            def v_of(cp_, cw_, strict_):
                if cp_ and cw_:
                    return "CROSSOVER"
                if cp_ and strict_:
                    return "COMPLEX_FEWER_BITS"
                if cw_:
                    return "WEIGHTS_FEWER_BITS"
                return "EQUAL"
            verdict_p = v_of(cp, cw, strict_p)
            verdict_s = v_of(sp, sw, strict_s)
        n_deg_c = sum(1 for r in m["arm_c"] if r.get("DEGENERATE"))
        n_deg_w = sum(1 for r in m["arm_w"] if r.get("DEGENERATE"))
        out[tag] = {"payload_verdict": verdict_p,
                    "payload_struct_verdict": verdict_s,
                    "degenerate_rows_arm_c": n_deg_c,
                    "degenerate_rows_arm_w": n_deg_w,
                    "levels": [str(e) for e in levels]}
    return out


# ---------------- smoke --------------------------------------------------
def smoke(nets):
    print("[SMOKE] H049-P1 subset {pencil, pencil2, "
          "nu-1|-7|-1/2} at b in {1,2,8} + detector test", flush=True)
    sub = [t for t in ("pencil", "pencil2", "nu-1|-7|-1/2")
           if t in nets]
    meas = measure(nets, sub, [1, 2, 8])
    L, ok = legs(nets, meas, smoke_only=True)
    print("[SMOKE] legs:", json.dumps(L, sort_keys=True), flush=True)
    if not ok:
        print("[SMOKE] FAIL", flush=True)
        return False
    for tag, m in meas.items():
        for row in m["arm_c"]:
            print("[SMOKE] %s C b=%s bits=%s deg=%s err=%s"
                  % (tag, row["b"], row["bits"], row["DEGENERATE"],
                     row.get("err", "-")), flush=True)
        for row in m["arm_w"]:
            print("[SMOKE] %s W b=%s bits=%s err=%s"
                  % (tag, row["b"], row["bits"], row["err"]),
                  flush=True)
    print("[SMOKE] PASS", flush=True)
    return True


# ---------------- main ---------------------------------------------------
def core(nets):
    """The deterministic core (no timings)."""
    meas = measure(nets, list(nets.keys()), LADDER)
    L, ok = legs(nets, meas)
    V = verdicts(meas)
    return {"probe": "H049-P1",
            "universe": sorted(nets.keys()),
            "measurement": meas, "legs": L, "verdicts": V,
            "legs_pass": ok}


def main():
    nets, loader_ok = load_universe()
    print("[H049-P1] universe loaded, loader_ok=%s, nets=%d"
          % (loader_ok, len(nets)), flush=True)
    if not loader_ok:
        print("[X] loader controls failed", flush=True)
        return 1
    if not smoke(nets):
        return 1
    print("[H049-P1] full ladder over %d nets; core pass 1"
          % len(nets), flush=True)
    t0 = time.process_time()
    c1 = core(nets)
    print("[H049-P1] pass 1 done, cpu %.1fs"
          % (time.process_time() - t0), flush=True)
    c2 = core(nets)
    s1 = json.dumps(c1, indent=1, sort_keys=True, default=str)
    s2 = json.dumps(c2, indent=1, sort_keys=True, default=str)
    pdet = s1 == s2
    print("[H049-P1] P-DET byte-identical: %s" % pdet, flush=True)
    out = c1
    out["pdet"] = pdet
    out["timings"] = {"cpu_s": round(time.process_time(), 1)}
    with open(os.path.join(HERE, "results-h049p1.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True, default=str)
    print("[H049-P1] legs:", json.dumps(out["legs"],
                                        sort_keys=True), flush=True)
    for tag, v in sorted(out["verdicts"].items()):
        print("[V] %-14s payload=%-18s +struct=%-18s degC=%d"
              % (tag, v["payload_verdict"],
                 v["payload_struct_verdict"],
                 v["degenerate_rows_arm_c"]), flush=True)
    ok = out["legs_pass"] and pdet
    print("[H049-P1] DONE ok=%s, cpu %.1fs"
          % (ok, time.process_time()), flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except BaseException:
        import traceback
        traceback.print_exc()
        sys.exit(2)
