#!/usr/bin/env python3
"""H057-P1 probe — the certified corruption-damage geometry census.

Frozen spec: audits/h057-corruption-damage-geometry/skeleton.md
§1–§8 + §9 AMENDMENT-1 and AMENDMENT-2 (GOVERNING) + §9 items 8–9
AUTHORING NOTE / AMENDMENT-2 (dated 2026-11-24, pre-registered-fire;
filed before any smoke or fire / before the registered fire).
Registered fire: python3 h057p1_probe.py   (full 9-net census, k ladder
{-8,-4,0,4}, both signs, P-DET x2 -> results-h057p1.json + report.md)
Smoke:         python3 h057p1_probe.py --smoke
               (pencil + tr-bump-a0-s0 + AMENDMENT-2 nu/pencil2
               pins, k in {-8,0}, §7 battery)

Authoring decisions recorded here (all pre-instrument; the skeleton
§9 item 8 note governs):
  * Areas are 2x-shoelace (poly_area2) units — box = 32 — matching
    the skeleton's frozen pins.
  * R5 wall-table content = forms with (a,b) != (0,0); degenerate
    (0,0,c) forms stay per-cell constants (R3 census covers them).
  * D1 containment is MEASURED (row + column unit readings over the
    damaged joint cells), never asserted.
  * The pencil duplicate-copy masking law is measured, not assumed.
  * Per-occurrence wall corruptions: value damage = 0 is a THEOREM,
    verified per instance by the U-identity
        |new| - sum|overlap_j| == |new AND H_old|
    (unique coverage of the corrupted cell = new-cap-orig-cell,
    where the term is the true one).  A violation => X (loud).
  * The dense overlay is the frozen METHOD (pairwise convex-cell
    intersection via clip_halfplane) with a bbox-prefiltered driver
    and a cached true complex; validated against h048's joint_cells
    on smoke instances before any registered fire.
  * General coverage decomposition (three-column decomposition
    from scratch) is the R5-inconsistent fallback AND the smoke
    brute validator for the fast one-clip path — BOUNDED v2 per
    §9 item 9(e) (pairwise + sequential, no refinement branching).
  * §9 item 9 (AMENDMENT-2): R5 consistency and the phantom
    TOTAL-zero theorem are CORRIDOR-SCOPED; the per-instance
    check applies to CONSISTENT phantom instances; inconsistent
    instances record the sweep datum.
  * Observable-restart protocol (H035 skeleton §15 forward rule):
    flush-per-instance progress, hard wall ceiling CEILING_S with a
    graceful partial exit (exit 2 + ceiling_hit flag in results) —
    a ceiling hit is X-class, diagnosed, never silent.  On a
    ceiling hit the P-DET second pass is skipped (partials are
    timing-dependent, hence never compared).
"""

import os
import sys
import json
import time
import hashlib
import importlib.util
from fractions import Fraction as F

SMOKE = "--smoke" in sys.argv          # MUST precede machinery import
ARGV = list(sys.argv)                  # WPH clears sys.argv at import

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
T0 = time.time()
CEILING_S = 7200.0                     # hard wall ceiling (X-class if hit)

N_CHECKS = [0]
FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print("  FAIL  %s" % msg, flush=True)
    return cond


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


# ---- frozen machinery (sha16 pins, computed at authoring) ------------------
_P48 = os.path.join(ROOT, "audits", "h048-blackbox-identity",
                    "h048p2_probe.py")
_P49 = os.path.join(ROOT, "audits", "h049-rate-distortion",
                    "h049p1_probe.py")
_PWPH = os.path.join(ROOT, "audits", "wp-harness-protocol",
                     "executor.py")
PINS = {
    "h048p2_probe.py": "e87f5d69377122c8",
    "h049p1_probe.py": "68e25daddfcef582",
    "executor.py": "4c94b6a9390c8a7a",
}
for _f, _pin in PINS.items():
    check(_sha16({"h048p2_probe.py": _P48, "h049p1_probe.py": _P49,
                  "executor.py": _PWPH}[_f]) == _pin,
          "PIN: %s sha16 changed" % _f)

P2 = _load("h048p2", _P48)
H49 = _load("h049p1", _P49)
WPH = _load("wph_executor", _PWPH)

clip_halfplane = P2.clip_halfplane
poly_area2 = P2.poly_area2
net_cells = P2.net_cells
joint_cells = P2.joint_cells
BOX = H49.BOX
load_universe = H49.load_universe
cell_terms = H49.cell_terms
poly_of = H49.poly_of
bbox_of = H49.bbox
bbox_overlap = H49.bbox_overlap

# ---- frozen corruption ladder ----------------------------------------------
KS = [-8, -4, 0, 4]
LADDER = {k: F(2) ** k for k in KS}
SIGNS = [1, -1]
BOX_AREA2 = F(32)          # 2x-shoelace units (box [-2,2]^2)


def area2(poly):
    if not poly:
        return F(0)
    return abs(poly_area2(poly))


def clip_all(poly, forms):
    for (a, b, c, kp) in forms:
        poly = clip_halfplane(poly, a, b, c, kp)
        if not poly:
            return []
    return poly


def minus_forms(R, forms):
    """R \\ (and-forms) as disjoint polygons, plus the remainder
    R AND (and-forms) ([] if empty)."""
    pieces = []
    for (a, b, c, kp) in forms:
        neg = clip_halfplane(R, a, b, c, not kp)
        if neg:
            pieces.append(neg)
        R = clip_halfplane(R, a, b, c, kp)
        if not R:
            return pieces, []
    return pieces, R


def subtract_all(pieces, forms, bb):
    """Subtract the polygon (and-forms, bbox bb) from every piece.
    Bbox-prefiltered, and exactly disjointness-tested: a piece that
    does not meet the polygon passes through UNCHANGED (re-parti-
    tioning on no-op subtractions was the a1 k=4 explosion)."""
    out = []
    for p in pieces:
        if not p:
            continue
        if not bbox_overlap(bbox_of(p), bb):
            out.append(p)
            continue
        if not clip_all(p, forms):
            out.append(p)          # disjoint: nothing to subtract
            continue
        pcs, _rem = minus_forms(p, forms)
        out.extend(pcs)
    return out


# ---- exact forward pass ------------------------------------------------------
def fwd(layers, x, y):
    """Exact forward pass. Returns (bits, value); bits = all hidden
    unit signs in order (s=1 iff pre > 0)."""
    v = [x, y]
    bits = []
    L = len(layers)
    for li, (W, b) in enumerate(layers):
        pre = []
        for i in range(len(W)):
            acc = F(b[i])
            for j in range(len(v)):
                acc += F(W[i][j]) * v[j]
            pre.append(acc)
        if li < L - 1:
            bits.extend([1 if p > 0 else 0 for p in pre])
            v = [p if p > 0 else F(0) for p in pre]
        else:
            v = pre
    return tuple(bits), v[0]


def term_at(t, x, y):
    return t[0] * x + t[1] * y + t[2]


# ---- S0 gate -------------------------------------------------------------------
def s0_gate(layers, cells, terms, polys, tag):
    tot = F(0)
    for p in polys:
        tot += area2(p)
    check(tot == BOX_AREA2, "S0 %s: area sum %s != 32" % (tag, tot))
    for ci, c in enumerate(cells):
        poly = polys[ci]
        if not poly:
            check(False, "S0 %s: cell %d empty polygon" % (tag, ci))
            continue
        n = len(poly)
        cands = [(sum(v[0] for v in poly) / n,
                  sum(v[1] for v in poly) / n)]
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, min(j + 3, n)):
                    cands.append(((poly[i][0] + poly[j][0] +
                                   poly[k][0]) / 3,
                                  (poly[i][1] + poly[j][1] +
                                   poly[k][1]) / 3))
        ok = False
        for (x, y) in cands:
            bits, val = fwd(layers, x, y)
            if bits == tuple(c["pattern"]):
                t = terms[ci]
                check(term_at(t, x, y) == val,
                      "S0 %s: cell %d term != forward at interior "
                      "point" % (tag, ci))
                ok = True
                break
        check(ok, "S0 %s: cell %d has no interior point realizing "
              "its pattern" % (tag, ci))


# ---- wall classification (frozen touching rule, §9 item 4) ---------------------
def touching_cells(a, b, c, polys, terms):
    """Cells with a positive-length boundary edge on the line
    ax+by+c=0. Returns list of (cell_idx, side, term)."""
    out = []
    for ci, poly in enumerate(polys):
        if not poly:
            continue
        n = len(poly)
        touched = False
        for i in range(n):
            P, Q = poly[i], poly[(i + 1) % n]
            if P == Q:
                continue
            v1 = a * P[0] + b * P[1] + c
            v2 = a * Q[0] + b * Q[1] + c
            if v1 == 0 and v2 == 0:
                touched = True
                break
        if touched:
            pos = clip_halfplane(poly, a, b, c, True)
            side = 1 if area2(pos) > 0 else -1
            out.append((ci, side, terms[ci]))
    return out


def wall_is_kink(a, b, c, polys, terms):
    if a == 0 and b == 0:
        return False, []          # degenerate: value-flat => R3
    tc = touching_cells(a, b, c, polys, terms)
    tset = {t for (_, _, t) in tc}
    return (len(tset) >= 2), tc


def chord_inf(a, b, c):
    """L-infinity chord length of the line ax+by+c=0 inside the box
    (exact rational)."""
    if a == 0 and b == 0:
        return F(0)
    if b != 0:
        pts = []
        for x in (F(-2), F(2)):
            y = -(a * x + c) / b
            if F(-2) <= y <= F(2):
                pts.append((x, y))
        if a != 0:
            for y in (F(-2), F(2)):
                x = -(b * y + c) / a
                if F(-2) <= x <= F(2):
                    pts.append((x, y))
        uniq = []
        for p in pts:
            if p not in uniq:
                uniq.append(p)
        if len(uniq) < 2:
            return F(0)
        (x1, y1), (x2, y2) = uniq[0], uniq[1]
        return max(abs(x1 - x2), abs(y1 - y2))
    x = -c / a
    if F(-2) <= x <= F(2):
        return F(4)
    return F(0)


def gcd_int(x, y):
    x, y = abs(int(x)), abs(int(y))
    while y:
        x, y = y, x % y
    return x


def canon_wall(a, b, c):
    """Canonical primitive integer wall (sign-fixed) or None if the
    form is degenerate (no line)."""
    if a == 0 and b == 0:
        return None
    den = 1
    for v in (a, b, c):
        d = v.denominator
        den = den * d // gcd_int(den, d)
    A = int(a * den)
    B = int(b * den)
    C = int(c * den)
    g = gcd_int(gcd_int(abs(A), abs(B)), abs(C))
    if g:
        A //= g
        B //= g
        C //= g
    if A < 0 or (A == 0 and B < 0):
        A, B, C = -A, -B, -C
    return (A, B, C)


# ---- per-occurrence form instance (fast exact path) ----------------------------
def form_instance(cells, terms, polys, i, j, q, k, sgn):
    """Corrupt cells[i].forms[j], coefficient q (0=a,1=b,2=c).
    Returns the three-column damage decomposition + verification."""
    f = cells[i]["forms"][j]
    a, b, c, kp = f
    delta = sgn * LADDER[k]
    if q == 0:
        f2 = (a + delta, b, c, kp)
    elif q == 1:
        f2 = (a, b + delta, c, kp)
    else:
        f2 = (a, b, c + delta, kp)
    new_forms = list(cells[i]["forms"])
    new_forms[j] = f2
    new_poly = poly_of(new_forms)
    if new_poly is None:
        new_poly = []

    hole_poly = clip_halfplane(polys[i], f2[0], f2[1], f2[2], not kp)
    hole = area2(hole_poly)

    spill = clip_halfplane(new_poly, a, b, c, not kp)
    amb = F(0)
    agr = F(0)
    tot_ov = F(0)
    if spill:
        bb = bbox_of(spill)
        for l in range(len(polys)):
            if l == i:
                continue
            if not bbox_overlap(bb, bbox_of(polys[l])):
                continue
            O = clip_all(spill, cells[l]["forms"])
            if O:
                ar = area2(O)
                tot_ov += ar
                if terms[i] == terms[l]:
                    agr += ar
                else:
                    amb += ar
    U = clip_halfplane(new_poly, a, b, c, kp)
    ok_ident = (area2(new_poly) - tot_ov) == area2(U)
    # value damage = 0 (theorem); ok_ident is its per-instance proof.
    return {"cell": i, "form": j, "coeff": q, "k": k, "sgn": sgn,
            "cls": None, "chord": None,
            "hole": hole, "amb": amb, "agree": agr,
            "val": F(0), "sup": F(0), "ok": ok_ident,
            "wall": canon_wall(a, b, c)}


def term_instance(polys, i, q, k, sgn):
    """Corrupt cells[i]'s term coefficient q (0=alpha,1=beta,2=gamma).
    Damage = the cell minus the agreement line (measure zero)."""
    delta = sgn * LADDER[k]
    val = area2(polys[i])
    if q == 0:
        xs = [v[0] for v in polys[i]]
        sup = abs(delta) * max(max(xs), -min(xs))
        agree_line = "x=0"
    elif q == 1:
        ys = [v[1] for v in polys[i]]
        sup = abs(delta) * max(max(ys), -min(ys))
        agree_line = "y=0"
    else:
        sup = abs(delta)
        agree_line = ""
    return {"cell": i, "form": "t", "coeff": q, "k": k, "sgn": sgn,
            "cls": "R1", "chord": None,
            "hole": F(0), "amb": F(0), "agree": F(0),
            "val": val, "sup": sup, "ok": True,
            "wall": None, "agree_line": agree_line}


# ---- general coverage decomposition (R5 fallback + smoke brute
# validator) — BOUNDED v2 per skeleton §9 item 9(e): multi-cover
# regions from pairwise changed-cell overlaps with canonical-pair
# deduplication; single-cover regions and holes by sequential
# subtraction.  Exact, same columns, no refinement branching. ------
def general_columns(cells, terms, polys, M, new_polys, new_forms_map):
    n = len(polys)
    hole = amb = agr = val = vsup = F(0)
    Mset = set(M)
    unchanged = [l for l in range(n) if l not in Mset]

    def split_unchanged(stack):
        """stack: list of (piece, tag).  Splits pieces by the
        unchanged cells (disjoint): inside parts get tagged with
        the covering unchanged cell index."""
        for l in unchanged:
            if not stack:
                break
            nxt = []
            for (p, tag) in stack:
                if not p:
                    continue
                if not bbox_overlap(bbox_of(p), bbox_of(polys[l])):
                    nxt.append((p, tag))
                    continue
                pcs, rem = minus_forms(p, cells[l]["forms"])
                if rem:
                    nxt.append((rem, l))
                for q in pcs:
                    nxt.append((q, tag))
            stack = nxt
        return stack

    # --- multi-cover regions among changed polys (>= 2 changed).
    # §9 item 9(g): for uniform-lambda walls changed cells can
    # never overlap (theorem, verified per instance by the empty
    # pairwise test below); the refinement runs ONLY when a real
    # pairwise overlap exists (mixed-lambda walls).
    multi_pairs = []
    for ai in range(len(M)):
        for bi in range(ai + 1, len(M)):
            mi, mj = M[ai], M[bi]
            Qi, Qj = new_polys[mi], new_polys[mj]
            if not Qi or not Qj:
                continue
            if not bbox_overlap(bbox_of(Qi), bbox_of(Qj)):
                continue
            O = clip_all(Qi, new_forms_map[mj])
            if O and area2(O) > 0:
                multi_pairs.append((mi, mj, O))
    multi = []
    for (mi, mj, O) in multi_pairs:
        pool = [m for m in M if m != mi and m != mj]

        def refine_ov(piece, covers, idx):
            if not piece:
                return
            if idx >= len(pool):
                multi.append((piece, covers, (mi, mj)))
                return
            m2 = pool[idx]
            if new_polys[m2] and bbox_overlap(
                    bbox_of(piece), bbox_of(new_polys[m2])):
                pcs, rem = minus_forms(piece, new_forms_map[m2])
                if rem:
                    refine_ov(rem, sorted(set(covers) | {m2}),
                              idx + 1)
                for p in pcs:
                    refine_ov(p, covers, idx + 1)
            else:
                refine_ov(piece, covers, idx + 1)

        refine_ov(O, [mi, mj], 0)
    for (piece, covers, pair) in multi:
        # canonical-pair dedupe: accept only from the pair of the
        # two smallest covered changed cells
        if sorted(covers)[:2] != [pair[0], pair[1]]:
            continue
        stack = split_unchanged([(piece, None)])
        for (p, tag) in stack:
            if not p:
                continue
            tset = {terms[c] for c in covers}
            if tag is not None:
                tset.add(terms[tag])
            ar = area2(p)
            if len(tset) == 1:
                agr += ar
            else:
                amb += ar
    # --- single-changed-cover regions (exactly one changed cell)
    for m in M:
        Q = new_polys[m]
        if not Q:
            continue
        pieces = [Q]
        for m2 in M:
            if m2 == m or not new_polys[m2]:
                continue
            if not pieces:
                break
            pieces = subtract_all(pieces, new_forms_map[m2],
                                  bbox_of(new_polys[m2]))
        stack = split_unchanged([(p, None) for p in pieces])
        for (piece, tag) in stack:
            if not piece:
                continue
            if tag is not None:
                ar = area2(piece)
                if terms[m] == terms[tag]:
                    agr += ar
                else:
                    amb += ar
            else:
                # unique by m alone: value vs f_true (orig cells
                # tile the box \ unchanged territory = R0)
                covered = F(0)
                for o in range(n):
                    if not piece:
                        break
                    if not bbox_overlap(bbox_of(piece),
                                        bbox_of(polys[o])):
                        continue
                    part = clip_all(piece, cells[o]["forms"])
                    if part:
                        par = area2(part)
                        covered += par
                        if terms[m] != terms[o]:
                            val += par
                            for v in part:
                                d = abs(term_at(terms[m], v[0], v[1]) -
                                        term_at(terms[o], v[0], v[1]))
                                if d > vsup:
                                    vsup = d
                check(covered == area2(piece),
                      "GEN: unique piece not fully covered by orig "
                      "complex")
    # --- holes: R0 minus the union of all new polys
    for m in M:
        pieces = [polys[m]]
        for m2 in M:
            if not new_polys[m2] or not pieces:
                continue
            pieces = subtract_all(pieces, new_forms_map[m2],
                                  bbox_of(new_polys[m2]))
        for p in pieces:
            hole += area2(p)
    return {"hole": hole, "amb": amb, "agree": agr,
            "val": val, "sup": vsup}


# ---- R5 coherent-wall instance ----------------------------------------------------
def r5_instance(cells, terms, polys, occs, w, k, sgn, kink, chord,
                uniform):
    """occ: list of (cell_idx, form_idx, lam, old_form). All copies
    of the canonical wall move coherently: c -> c + lam*(sgn*2^k).
    uniform: all copies share one scale lambda (§9 item 9(g)
    no-overlap theorem applies; verified per instance)."""
    delta = sgn * LADDER[k]
    new_forms_map = {}
    for (ci, fi, lam, (a, b, c, kp)) in occs:
        if ci not in new_forms_map:
            new_forms_map[ci] = list(cells[ci]["forms"])
        new_forms_map[ci][fi] = (a, b, c + lam * delta, kp)
    M = sorted(new_forms_map)
    new_polys = {}
    for m in M:
        p = poly_of(new_forms_map[m])
        new_polys[m] = p if p is not None else []

    # consistency check: tiling (area sum + no positive-area
    # overlap); changed x changed overlaps are separately flagged
    # (§9 item 9(g) theorem verification)
    tot = F(0)
    for ci in range(len(polys)):
        tot += area2(new_polys[ci] if ci in M else polys[ci])
    consistent = (tot == BOX_AREA2)
    changed_overlap = False
    if consistent:
        for m in M:
            if not consistent:
                break
            for l in range(len(polys)):
                if l == m:
                    continue
                pl = new_polys[l] if l in M else polys[l]
                pm = new_polys[m]
                if not pm or not pl:
                    continue
                if not bbox_overlap(bbox_of(pm), bbox_of(pl)):
                    continue
                O = clip_all(pm, new_forms_map[l] if l in M
                             else cells[l]["forms"])
                if O and area2(O) > 0:
                    consistent = False
                    if l in M:
                        changed_overlap = True
                    break
    hole = amb = agr = val = vsup = F(0)
    if consistent:
        for m in M:
            if not new_polys[m]:
                continue
            oldcopies = [f for (ci, fi, lam, f) in occs if ci == m]
            pieces, _rem = minus_forms(new_polys[m], oldcopies)
            for piece in pieces:
                covered = F(0)
                for o in range(len(polys)):
                    if o == m or not piece:
                        continue
                    if not bbox_overlap(bbox_of(piece),
                                        bbox_of(polys[o])):
                        continue
                    part = clip_all(piece, cells[o]["forms"])
                    if part:
                        par = area2(part)
                        covered += par
                        if terms[m] != terms[o]:
                            val += par
                            for v in part:
                                d = abs(term_at(terms[m], v[0], v[1]) -
                                        term_at(terms[o], v[0], v[1]))
                                if d > vsup:
                                    vsup = d
                check(covered == area2(piece),
                      "R5: spill piece not fully covered by orig "
                      "complex (net cell %d)" % m)
    else:
        g = general_columns(cells, terms, polys, M, new_polys,
                            new_forms_map)
        hole, amb, agr, val, vsup = (g["hole"], g["amb"], g["agree"],
                                     g["val"], g["sup"])
    cls = "R5-kink" if kink else "R5-phantom"
    return {"wall": w, "k": k, "sgn": sgn, "cls": cls,
            "chord": chord, "hole": hole, "amb": amb, "agree": agr,
            "val": val, "sup": vsup, "consistent": consistent,
            "changed_overlap": changed_overlap, "uniform": uniform}


# ---- dense side ---------------------------------------------------------------------
def dense_constants(layers):
    out = []
    for li, (W, b) in enumerate(layers):
        for i in range(len(W)):
            for j in range(len(W[i])):
                out.append(("W", li, i, j))
        for i in range(len(b)):
            out.append(("b", li, i, None))
    return out


def corrupt_layers(layers, kind, li, i, j, k, sgn):
    new = []
    for cli, (W, b) in enumerate(layers):
        if cli != li:
            new.append((W, b))
            continue
        if kind == "W":
            WL = [list(r) for r in W]
            WL[i][j] = F(WL[i][j]) + sgn * LADDER[k]
            new.append((WL, b))
        else:
            bL = list(b)
            bL[i] = F(bL[i]) + sgn * LADDER[k]
            new.append((W, bL))
    return new


def dense_damage(layers, layers2, cellsA, polysA, termsA):
    """Frozen overlay method: pairwise convex-cell intersection via
    clip_halfplane (bbox-prefiltered driver; true complex cached)."""
    cellsB = net_cells(layers2, BOX)
    polysB = []
    for cB in cellsB:
        p = poly_of(cB["forms"])
        polysB.append(p if p is not None else [])
    tcache = {}

    def termB(pat):
        if pat not in tcache:
            tcache[pat] = cell_terms(layers2, [{"pattern": pat}])[0]
        return tcache[pat]

    area = F(0)
    sup = F(0)
    dam_bits = []
    for ciA, cA in enumerate(cellsA):
        pA = polysA[ciA]
        if not pA:
            continue
        bbA = bbox_of(pA)
        tA = termsA[ciA]
        for ciB, cB in enumerate(cellsB):
            pB = polysB[ciB]
            if not pB:
                continue
            if not bbox_overlap(bbA, bbox_of(pB)):
                continue
            poly = pA
            for f in cB["forms"]:
                poly = clip_halfplane(poly, f[0], f[1], f[2], f[3])
                if not poly:
                    break
            if not poly:
                continue
            tB = termB(tuple(cB["pattern"]))
            if tA != tB:
                ar = area2(poly)
                area += ar
                dam_bits.append(tuple(cA["pattern"]))
                for v in poly:
                    d = abs(term_at(tA, v[0], v[1]) -
                            term_at(tB, v[0], v[1]))
                    if d > sup:
                        sup = d
    return area, sup, dam_bits


def dense_classify(layers, cells):
    k1 = len(layers[0][1])
    alive1 = [any(c["pattern"][j] == 1 for c in cells)
              for j in range(k1)]
    alive2 = [any(c["pattern"][k1 + i] == 1 for c in cells)
              for i in range(len(layers[1][1]))]
    out = {}
    for (kind, li, i, j) in dense_constants(layers):
        if li == 2 and kind == "b":
            cls, rowbit, colbit = "D2", None, None
        elif li == 2:
            # W3[0][j]: the layer-2 unit is j (the column index)
            cls = "D3b" if not alive2[j] else "D1"
            rowbit = colbit = k1 + j
        else:
            if li == 0:
                dead = not alive1[i]
                rowbit = i
            else:
                dead = not alive2[i]
                rowbit = k1 + i
            cls = "D3a" if dead else "D1"
            colbit = j if (li == 1 and kind == "W") else rowbit
        out[(kind, li, i, j)] = (cls, rowbit, colbit)
    return out, alive1, alive2


# ---- per-net census ---------------------------------------------------------------------
def region_census(layers, tag, ks):
    cells = net_cells(layers, BOX)
    terms = cell_terms(layers, cells)
    polys = []
    for c in cells:
        p = poly_of(c["forms"])
        polys.append(p if p is not None else [])
    s0_gate(layers, cells, terms, polys, tag)

    # per-occurrence classification + wall table (each occurrence
    # registered exactly once)
    occ = []           # (ci, fi, cls, chord, wall, lam)
    wall_table = {}
    for ci, c in enumerate(cells):
        for fi, f in enumerate(c["forms"]):
            a, b, cc, kp = f
            if a == 0 and b == 0:
                kink, chord = False, F(0)
            else:
                kink, _tc = wall_is_kink(a, b, cc, polys, terms)
                chord = chord_inf(a, b, cc)
            cls = "R2" if kink else "R3"
            w = canon_wall(a, b, cc)
            lam = None
            if w is not None:
                lam = (a / w[0]) if w[0] != 0 else (b / w[1])
                wall_table.setdefault(w, []).append(
                    (ci, fi, lam, f))
            occ.append((ci, fi, cls, chord, w, lam))

    rows = []
    for (ci, fi, cls, chord, w, lam) in occ:
        for q in range(3):
            qcls = "R4" if q in (0, 1) else cls
            for k in ks:
                for sgn in SIGNS:
                    r = form_instance(cells, terms, polys,
                                      ci, fi, q, k, sgn)
                    r["cls"] = qcls
                    if qcls == "R2":
                        r["chord"] = chord
                    check(r["ok"],
                          "U-IDENTITY %s: cell %d form %d coeff %d "
                          "k %d sgn %d" % (tag, ci, fi, q, k, sgn))
                    rows.append(r)
                    if (time.time() - T0) > CEILING_S:
                        return rows, [], True
            if len(rows) % 500 == 0:
                print("    %s region %d rows %.0fs"
                      % (tag, len(rows), time.time() - T0),
                      flush=True)
    for ci in range(len(cells)):
        for q in range(3):
            for k in ks:
                for sgn in SIGNS:
                    rows.append(term_instance(polys, ci, q, k, sgn))
                    if (time.time() - T0) > CEILING_S:
                        return rows, [], True
    r5_rows = []
    for w in sorted(wall_table):
        occs = wall_table[w]
        lams = {lam for (_, _, lam, _) in occs}
        uniform = (len(lams) == 1)
        for (ci, fi, lam, f) in occs:
            if f[0] != lam * w[0] or f[1] != lam * w[1] \
                    or f[2] != lam * w[2]:
                check(False, "R5 %s: canonical scale inconsistency"
                      % str(w))
        a0, b0, c0 = occs[0][3][0], occs[0][3][1], occs[0][3][2]
        kink, _ = wall_is_kink(a0, b0, c0, polys, terms)
        chord = chord_inf(a0, b0, c0)
        for k in ks:
            for sgn in SIGNS:
                r = r5_instance(cells, terms, polys, occs, w,
                                k, sgn, kink, chord, uniform)
                r5_rows.append(r)
                if uniform and r["changed_overlap"]:
                    check(False,
                          "R5-NO-OVERLAP THEOREM %s: uniform wall %s "
                          "k %d sgn %d has a changed-x-changed "
                          "overlap (§9 item 9(g) falsified)"
                          % (tag, str(w), k, sgn))
                if r["cls"] == "R5-phantom" and r["consistent"]:
                    # §9 item 9(b): the TOTAL-zero theorem is
                    # corridor-scoped — verified per CONSISTENT
                    # instance; inconsistent phantoms record the
                    # sweep datum (no check).
                    check(r["hole"] + r["amb"] + r["val"] == 0,
                          "R5-PHANTOM-ZERO %s: CONSISTENT phantom "
                          "wall %s k %d sgn %d total damage nonzero "
                          "(theorem falsified)"
                          % (tag, str(w), k, sgn))
                if (time.time() - T0) > CEILING_S:
                    return rows, r5_rows, True
        print("    %s R5 wall %s done (%d copies) %.0fs"
              % (tag, str(w), len(occs), time.time() - T0),
              flush=True)
    rows.extend(r5_rows)
    n_expected = (len(occ) * 3 + len(cells) * 3) * len(ks) * 2 \
        + len(wall_table) * len(ks) * 2
    check(len(rows) == n_expected,
          "COMPLETENESS %s: region rows %d != expected %d"
          % (tag, len(rows), n_expected))
    return rows, wall_table, False


def dense_census(layers, tag, ks, cells, polys, terms):
    dcls, alive1, alive2 = dense_classify(layers, cells)
    rows = []
    for (kind, li, i, j) in dense_constants(layers):
        cls, rowbit, colbit = dcls[(kind, li, i, j)]
        for k in ks:
            for sgn in SIGNS:
                layers2 = corrupt_layers(layers, kind, li, i, j,
                                         k, sgn)
                area, sup, dam_bits = dense_damage(
                    layers, layers2, cells, polys, terms)
                cont_row = (all(b[rowbit] == 1 for b in dam_bits)
                            if (dam_bits and rowbit is not None)
                            else True)
                cont_col = (all(b[colbit] == 1 for b in dam_bits)
                            if (dam_bits and colbit is not None)
                            else True)
                rows.append({"c": [kind, li, i, j], "k": k,
                             "sgn": sgn, "cls": cls, "area": area,
                             "sup": sup, "cont_row": cont_row,
                             "cont_col": cont_col})
                if cls == "D2":
                    check(area == BOX_AREA2,
                          "D2 %s: b3 damage area %s != 32"
                          % (tag, area))
                if cls == "D3b":
                    check(area == 0 and sup == 0,
                          "D3b %s: dead-unit output weight damage "
                          "nonzero (theorem falsified)" % tag)
                if (time.time() - T0) > CEILING_S:
                    return rows, True
        if len(rows) % 200 == 0:
            print("    %s dense %d rows %.0fs"
                  % (tag, len(rows), time.time() - T0), flush=True)
    n_exp = len(dense_constants(layers)) * len(ks) * 2
    check(len(rows) == n_exp,
          "COMPLETENESS %s: dense rows %d != expected %d"
          % (tag, len(rows), n_exp))
    return rows, False


def net_data(layers):
    cells = net_cells(layers, BOX)
    terms = cell_terms(layers, cells)
    polys = []
    for c in cells:
        p = poly_of(c["forms"])
        polys.append(p if p is not None else [])
    return cells, terms, polys


def build(universe, ks):
    """The deterministic census dict (no timing fields; legs are
    computed in main, outside the P-DET comparison)."""
    out = {"ks": list(ks), "ladder": {str(k): str(LADDER[k])
                                      for k in ks},
           "schema": {
               "region_rows": ["cell", "form", "coeff", "k", "sgn",
                               "cls", "wall", "chord", "hole", "amb",
                               "agree", "val", "sup"],
               "r5_rows": ["wall", "k", "sgn", "cls", "chord",
                           "hole", "amb", "agree", "val", "sup",
                           "consistent", "changed_overlap",
                           "uniform"],
               "dense_rows": ["kind", "layer", "i", "j", "k", "sgn",
                              "cls", "area", "sup", "cont_row",
                              "cont_col"],
               "units": "2x-shoelace (box=32)"},
           "nets": {}}
    for tag in sorted(universe):
        layers = universe[tag].layers
        cells, terms, polys = net_data(layers)
        rrows, wall_table, ceil = region_census(layers, tag, ks)
        # split: form/term rows vs r5 rows (r5 rows lack "cell")
        form_rows = [r for r in rrows if "cell" in r]
        r5_rows = [r for r in rrows if "cell" not in r]
        drows, ceil2 = dense_census(layers, tag, ks, cells, polys,
                                     terms)
        # criticality + tallies
        crit = {}
        tallies = {}
        for r in form_rows:
            if r["form"] == "t":
                cid = "c%d:t:%s" % (r["cell"], r["coeff"])
            else:
                cid = "c%d:f%s:%s" % (r["cell"], r["form"],
                                      r["coeff"])
            dam = (r["hole"] > 0) or (r["amb"] > 0) or (r["val"] > 0)
            e = crit.setdefault(cid, {"damaged": False, "mink": None,
                                      "maxbill": F(0)})
            if dam:
                e["damaged"] = True
                if e["mink"] is None or r["k"] < e["mink"]:
                    e["mink"] = r["k"]
                bill = r["val"] * r["sup"]
                if bill > e["maxbill"]:
                    e["maxbill"] = bill
            t = tallies.setdefault(r["cls"], {"n": 0, "ndam": 0})
            t["n"] += 1
            if dam:
                t["ndam"] += 1
        for r in r5_rows:
            cid = "w%s" % (r["wall"],)
            dam = (r["hole"] > 0) or (r["amb"] > 0) or (r["val"] > 0)
            e = crit.setdefault(cid, {"damaged": False, "mink": None,
                                      "maxbill": F(0)})
            if dam:
                e["damaged"] = True
                if e["mink"] is None or r["k"] < e["mink"]:
                    e["mink"] = r["k"]
                bill = r["val"] * r["sup"]
                if bill > e["maxbill"]:
                    e["maxbill"] = bill
            t = tallies.setdefault(r["cls"], {"n": 0, "ndam": 0})
            t["n"] += 1
            if dam:
                t["ndam"] += 1
        dcrit = {}
        dtallies = {}
        for r in drows:
            cid = "d%s:%d:%d:%s" % (r["c"][0], r["c"][1], r["c"][2],
                                    r["c"][3])
            e = dcrit.setdefault(cid, {"damaged": False, "mink": None})
            if r["area"] > 0:
                e["damaged"] = True
                if e["mink"] is None or r["k"] < e["mink"]:
                    e["mink"] = r["k"]
            t = dtallies.setdefault(r["cls"], {"n": 0, "ndam": 0})
            t["n"] += 1
            if r["area"] > 0:
                t["ndam"] += 1
        # priority (frozen rule): ascending smallest-damaging-k,
        # then descending bill — first 20 per format
        prio = sorted((e["mink"], -e["maxbill"], cid)
                      for cid, e in crit.items() if e["damaged"])
        # comparative (W-bar v): matched scale, D1-conditioned
        max_cell = max((area2(p) for p in polys), default=F(0))
        comp = {"max_cell_area": str(max_cell)}
        for k in ks:
            for sgn in SIGNS:
                d1 = [r for r in drows if r["cls"] == "D1"
                      and r["k"] == k and r["sgn"] == sgn
                      and r["area"] > 0]
                nexc = sum(1 for r in d1 if r["area"] > max_cell)
                comp["k%d_s%d" % (k, sgn)] = {
                    "n_d1_damaged": len(d1),
                    "n_exceed_maxcell": nexc}
        # band-law ratios (R2 + R5-kink, TOTAL columns)
        ratios = []
        for r in form_rows + r5_rows:
            if r["cls"] in ("R2", "R5-kink") and r.get("chord"):
                tot = r["hole"] + r["amb"] + r["val"]
                if r["chord"] > 0:
                    ratios.append(tot / (r["chord"] * LADDER[r["k"]]))
                elif tot > 0:
                    ratios.append(None)
        out["nets"][tag] = {
            "n_cells": len(cells),
            "region_rows": [[r["cell"], str(r["form"]), r["coeff"],
                             r["k"], r["sgn"], r["cls"],
                             str(r["wall"]), str(r["chord"]),
                             str(r["hole"]), str(r["amb"]),
                             str(r["agree"]), str(r["val"]),
                             str(r["sup"])] for r in form_rows],
            "r5_rows": [[str(r["wall"]), r["k"], r["sgn"], r["cls"],
                         str(r["chord"]), str(r["hole"]),
                         str(r["amb"]), str(r["agree"]),
                         str(r["val"]), str(r["sup"]),
                         int(r["consistent"]),
                         int(r["changed_overlap"]),
                         int(r["uniform"])] for r in r5_rows],
            "dense_rows": [[r["c"][0], r["c"][1], r["c"][2],
                            r["c"][3], r["k"], r["sgn"], r["cls"],
                            str(r["area"]), str(r["sup"]),
                            int(r["cont_row"]), int(r["cont_col"])]
                           for r in drows],
            "criticality_region": {cid: [int(e["damaged"]),
                                         e["mink"],
                                         str(e["maxbill"])]
                                   for cid, e in sorted(
                                       crit.items())},
            "criticality_dense": {cid: [int(e["damaged"]),
                                        e["mink"]]
                                  for cid, e in sorted(
                                      dcrit.items())},
            "priority_region_first20": [[cid, mk, str(-nb)]
                                        for (mk, nb, cid)
                                        in prio[:20]],
            "tallies_region": {cls: [t["n"], t["ndam"]]
                               for cls, t in sorted(
                                   tallies.items())},
            "tallies_dense": {cls: [t["n"], t["ndam"]]
                              for cls, t in sorted(
                                  dtallies.items())},
            "walls": {str(w): len(wall_table[w]) for w in
                      sorted(wall_table)},
            "comparative": comp,
            "band_ratios": [str(x) if x is not None else None
                            for x in ratios],
        }
        print("  %s: %d form rows, %d r5 rows, %d dense rows, "
              "%d walls" % (tag, len(form_rows), len(r5_rows),
                            len(drows), len(wall_table)), flush=True)
        if ceil or ceil2:
            out["ceiling_hit"] = True
            return out
    return out


# ---- smoke battery (skeleton §7) ------------------------------------------------------
def smoke():
    print("== H057-P1 SMOKE BATTERY ==", flush=True)
    universe, loader_ok = load_universe()
    check(loader_ok, "loader controls")
    ks_sm = [-8, 0]

    # ---- pencil hand-pins (§5.2), hand-derived at authoring ----
    pencil = universe["pencil"]
    layers = pencil.layers
    cells, terms, polys = net_data(layers)
    s0_gate(layers, cells, terms, polys, "pencil")
    check(len(cells) == 2, "pencil: expected 2 cells")
    check(tuple(cells[0]["pattern"]) == (0, 0, 0, 0),
          "pencil: cell0 pattern")
    check(tuple(cells[1]["pattern"]) == (1, 1, 1, 1),
          "pencil: cell1 pattern")
    check(len(cells[0]["forms"]) == 2 and
          len(cells[1]["forms"]) == 4,
          "pencil: duplicate-copy form counts (2 and 4)")

    BAND = F(2047, 65536)
    r = form_instance(cells, terms, polys, 0, 0, 2, -8, 1)
    check(r["hole"] == BAND and r["amb"] == 0 and r["agree"] == 0
          and r["val"] == 0 and r["ok"],
          "PIN P1: cell0 form0 c k=-8 sgn+ hole == 2047/65536, "
          "no spill (got hole=%s amb=%s)" % (r["hole"], r["amb"]))
    r = form_instance(cells, terms, polys, 0, 0, 2, -8, -1)
    check(r["hole"] == 0 and r["amb"] == 0 and r["agree"] == 0
          and r["ok"],
          "PIN P2: cell0 form0 c k=-8 sgn- MASKED (all zero)")
    r = form_instance(cells, terms, polys, 1, 0, 2, -8, -1)
    check(r["hole"] == BAND and r["amb"] == 0 and r["agree"] == 0
          and r["val"] == 0 and r["ok"],
          "PIN P3: cell1 form0 c k=-8 sgn- hole == 2047/65536 "
          "(got %s)" % r["hole"])
    r = form_instance(cells, terms, polys, 1, 0, 2, -8, 1)
    check(r["hole"] == 0 and r["amb"] == 0 and r["agree"] == 0
          and r["ok"],
          "PIN P4: cell1 form0 c k=-8 sgn+ MASKED (all zero)")
    r = term_instance(polys, 1, 1, -8, 1)
    check(r["val"] == F(16) and r["sup"] == F(1, 128),
          "PIN P5: cell1 term beta k=-8 sgn+ val==16 sup==1/128 "
          "(got %s, %s)" % (r["val"], r["sup"]))
    dcls, _, _ = dense_classify(layers, cells)
    check(dcls[("b", 2, 0, None)][0] == "D2", "PIN P6: b3 class D2")
    layers2 = corrupt_layers(layers, "b", 2, 0, None, -8, 1)
    area, sup, _ = dense_damage(layers, layers2, cells, polys, terms)
    check(area == BOX_AREA2 and sup == F(1, 256),
          "PIN P6: pencil b3 k=-8 sgn+ area==32 sup==1/256 "
          "(got %s, %s)" % (area, sup))

    # ---- brute validation: fast path vs general_columns ----
    for (i, j) in [(0, 0), (1, 0)]:
        for sgn in (1, -1):
            rf = form_instance(cells, terms, polys, i, j, 2, -8, sgn)
            f = cells[i]["forms"][j]
            f2 = (f[0], f[1], f[2] + sgn * LADDER[-8], f[3])
            nf = list(cells[i]["forms"])
            nf[j] = f2
            qp = poly_of(nf)
            qp = qp if qp is not None else []
            g = general_columns(cells, terms, polys, [i],
                                {i: qp}, {i: nf})
            check(g["hole"] == rf["hole"]
                  and g["amb"] == rf["amb"]
                  and g["agree"] == rf["agree"]
                  and g["val"] == rf["val"]
                  and g["sup"] == rf["sup"],
                  "BRUTE cell%d form0 sgn%s: fast path != general "
                  "(%s vs %s)" % (i, sgn,
                                  (rf["hole"], rf["amb"],
                                   rf["agree"], rf["val"]),
                                  (g["hole"], g["amb"],
                                   g["agree"], g["val"])))

    # ---- dense overlay validation vs h048 joint_cells ----
    for (kind, li, i, j) in [("b", 2, 0, None), ("W", 0, 0, 0),
                             ("W", 0, 0, 1)]:
        layers2 = corrupt_layers(layers, kind, li, i, j, -8, 1)
        area, sup, _ = dense_damage(layers, layers2, cells, polys,
                                    terms)
        jc = joint_cells(layers, layers2, BOX)
        jarea = F(0)
        jsup = F(0)
        for cell in jc:
            tA = cell_terms(
                layers, [{"pattern": cell["bits"][:cell["nA"]]}])[0]
            tB = cell_terms(
                layers2,
                [{"pattern": cell["bits"][cell["nA"]:]}])[0]
            if tA != tB:
                jarea += area2(cell["poly"])
                for v in cell["poly"]:
                    d = abs(term_at(tA, v[0], v[1]) -
                            term_at(tB, v[0], v[1]))
                    if d > jsup:
                        jsup = d
        check(area == jarea and sup == jsup,
              "OVERLAY %s%d%d%s: local driver != joint_cells "
              "(%s vs %s)" % (kind, li, i, j, (area, sup),
                              (jarea, jsup)))

    # ---- RED phantom control on tr-bump-a0-s0 (§5.3) ----
    a0 = universe["tr-bump-a0-s0"]
    l0 = a0.layers
    cells0, terms0, polys0 = net_data(l0)
    s0_gate(l0, cells0, terms0, polys0, "tr-bump-a0-s0")
    target = None
    for ci, c in enumerate(cells0):
        for fi, f in enumerate(c["forms"]):
            if f[0] == 0 and f[1] == 0:
                continue
            kink, tc = wall_is_kink(f[0], f[1], f[2], polys0, terms0)
            if not kink and len(tc) >= 2:
                tset = {t for (_, _, t) in tc}
                if len(tset) == 1:
                    target = (ci, fi)
                    break
        if target:
            break
    if target:
        ci, fi = target
        for sgn in (1, -1):
            rr = form_instance(cells0, terms0, polys0, ci, fi, 2,
                               -8, sgn)
            check(rr["val"] == 0 and rr["ok"],
                  "RED phantom (cell%d form%d sgn%d): value damage "
                  "must be 0" % (ci, fi, sgn))
            check((rr["hole"] > 0) != (rr["agree"] > 0),
                  "RED phantom (cell%d form%d sgn%d): one-sided "
                  "hole/agree structure (hole=%s agree=%s)"
                  % (ci, fi, sgn, rr["hole"], rr["agree"]))
        print("  RED phantom control: wall occurrence cell%d form%d"
              % target, flush=True)
    else:
        # honest fallback: no touching phantom wall on a0-s0; use
        # the first R3 occurrence and verify only the theorem.
        done = False
        for ci, c in enumerate(cells0):
            for fi, f in enumerate(c["forms"]):
                if f[0] == 0 and f[1] == 0:
                    continue
                kink, _ = wall_is_kink(f[0], f[1], f[2], polys0,
                                       terms0)
                if not kink:
                    for sgn in (1, -1):
                        rr = form_instance(cells0, terms0, polys0,
                                           ci, fi, 2, -8, sgn)
                        check(rr["val"] == 0 and rr["ok"],
                              "RED inert-R3 (cell%d form%d sgn%d): "
                              "value 0" % (ci, fi, sgn))
                    done = True
                    break
            if done:
                break
        print("  RED control: NO touching phantom wall found on "
              "a0-s0; inert R3 fallback used (recorded, not silent)",
              flush=True)

    # ---- §9 item 9(d) battery additions (AMENDMENT-2 pins) ----
    def wall_occurrences(cells_n, w):
        occs = []
        for ci, c in enumerate(cells_n):
            for fi, f in enumerate(c["forms"]):
                if canon_wall(f[0], f[1], f[2]) == w:
                    lam = ((f[0] / w[0]) if w[0] != 0
                           else (f[1] / w[1]))
                    occs.append((ci, fi, lam, f))
        return occs

    nu = universe["nu-1|-7|-1"]
    cells_n, terms_n, polys_n = net_data(nu.layers)
    s0_gate(nu.layers, cells_n, terms_n, polys_n, "nu-1|-7|-1")
    o17 = wall_occurrences(cells_n, (1, 0, -7))
    check(len(o17) == 2, "PIN P7 setup: wall (1,0,-7) has 2 copies")
    kink17, tc17 = wall_is_kink(1, 0, -7, polys_n, terms_n)
    check(not kink17 and len(tc17) == 0,
          "PIN P7 setup: wall (1,0,-7) is inert (no touching cells)")
    r = r5_instance(cells_n, terms_n, polys_n, o17, (1, 0, -7),
                    4, 1, kink17, chord_inf(1, 0, -7), True)
    check((not r["consistent"]) and r["hole"] == F(32)
          and r["amb"] == 0 and r["val"] == 0
          and r["cls"] == "R5-phantom",
          "PIN P7 (sweep datum): nu wall (1,0,-7) k=4 s=+ => "
          "inconsistent, hole 32 (both cells die), amb 0, val 0 "
          "(got %s)" % str(r)[:160])
    r = r5_instance(cells_n, terms_n, polys_n, o17, (1, 0, -7),
                    0, 1, kink17, chord_inf(1, 0, -7), True)
    check(r["consistent"] and r["hole"] + r["amb"] + r["val"] == 0,
          "PIN P8 (corridor zero): nu wall (1,0,-7) k=0 s=+ => "
          "consistent, TOTAL 0 (got %s)" % str(r)[:160])
    o01 = wall_occurrences(cells_n, (0, 1, 0))
    check(len(o01) >= 2, "PIN P9 setup: wall (0,1,0) copies")
    kink01, _ = wall_is_kink(0, 1, 0, polys_n, terms_n)
    r = r5_instance(cells_n, terms_n, polys_n, o01, (0, 1, 0),
                    0, 1, kink01, chord_inf(0, 1, 0), True)
    check(r["consistent"] and r["hole"] == 0 and r["amb"] == 0
          and r["val"] == F(8) and r["cls"] == "R5-kink",
          "PIN P9 (kink band law EXACT): nu wall (0,1,0) k=0 s=+ "
          "=> val == 8 == chord 4 x step 1 (got %s)" % str(r)[:160])
    p2 = universe["pencil2"]
    cells_p2, terms_p2, polys_p2 = net_data(p2.layers)
    s0_gate(p2.layers, cells_p2, terms_p2, polys_p2, "pencil2")
    o11 = wall_occurrences(cells_p2, (1, 0, -1))
    kink11, _ = wall_is_kink(1, 0, -1, polys_p2, terms_p2)
    r = r5_instance(cells_p2, terms_p2, polys_p2, o11, (1, 0, -1),
                    4, 1, kink11, chord_inf(1, 0, -1), True)
    check((not r["consistent"]) and r["hole"] == F(16)
          and r["val"] == F(8) and r["amb"] == 0,
          "PIN P10 (pencil2 sweep): wall (1,0,-1) k=4 s=+ => "
          "inconsistent, hole 16, val 8, amb 0 (got %s)"
          % str(r)[:160])

    # ---- subset census + P-DET + taxonomy closure ----
    sub = {"pencil": universe["pencil"],
           "tr-bump-a0-s0": universe["tr-bump-a0-s0"]}
    t1 = time.time()
    res1 = build(sub, ks_sm)
    dt1 = time.time() - t1
    s1 = json.dumps(res1, sort_keys=True)
    nchecks1 = N_CHECKS[0]
    t2 = time.time()
    res2 = build(sub, ks_sm)
    dt2 = time.time() - t2
    s2 = json.dumps(res2, sort_keys=True)
    N_CHECKS[0] = nchecks1      # keep the first pass's count
    check(s1 == s2, "P-DET: subset census x2 serialization diverges")
    known = {"R1", "R2", "R3", "R4", "R5-kink", "R5-phantom",
             "D1", "D2", "D3a", "D3b"}
    for tag, nd in res1["nets"].items():
        for row in nd["region_rows"]:
            check(row[5] in known,
                  "TAXONOMY %s: unclassified region row %s"
                  % (tag, row))
        for row in nd["r5_rows"]:
            check(row[3] in known,
                  "TAXONOMY %s: unclassified r5 row %s" % (tag, row))
        for row in nd["dense_rows"]:
            check(row[6] in known,
                  "TAXONOMY %s: unclassified dense row %s"
                  % (tag, row))
        n_r1 = sum(1 for row in nd["region_rows"] if row[5] == "R1")
        check(n_r1 > 0, "TAXONOMY %s: R1 rows missing" % tag)
    n_inst = sum(len(nd["region_rows"]) + len(nd["r5_rows"]) +
                 len(nd["dense_rows"])
                 for nd in res1["nets"].values())
    mean_inst = (dt1 + dt2) / 2.0 / max(n_inst, 1)
    print("  smoke census: %d instances, pass1 %.1fs pass2 %.1fs "
          "(%.4fs/instance)" % (n_inst, dt1, dt2, mean_inst),
          flush=True)
    full_inst_est = n_inst * (9.0 / len(sub)) * (4.0 / len(ks_sm))
    print("  full-grid projection: ~%.0f instances x 2 passes "
          "(P-DET) x %.4fs -> ~%.0fs wall (ceiling %ds)"
          % (full_inst_est, mean_inst,
             full_inst_est * 2 * mean_inst, int(CEILING_S)),
          flush=True)


def main():
    print("H057-P1: certified corruption-damage geometry census",
          flush=True)
    print("skeleton incl. §9 AMENDMENT-1 + authoring note; "
          "machinery sha16-pinned", flush=True)
    if SMOKE:
        smoke()
        print("TOTAL checks %d, FAILS %d"
              % (N_CHECKS[0], len(FAILS)), flush=True)
        if FAILS:
            sys.exit(1)
        print("SMOKE COMPLETE", flush=True)
        return 0
    universe, loader_ok = load_universe()
    check(loader_ok, "loader controls")
    t1 = time.time()
    res1 = build(universe, KS)
    dt1 = time.time() - t1
    if res1.get("ceiling_hit"):
        res1["pdet"] = None
        with open(os.path.join(HERE, "results-h057p1.json"),
                  "w") as fh:
            fh.write(json.dumps(res1, sort_keys=True))
        print("CEILING HIT at %.0fs — partial results written, "
              "P-DET skipped, X-class" % dt1, flush=True)
        sys.exit(2)
    s1 = json.dumps(res1, sort_keys=True)
    nchecks1 = N_CHECKS[0]
    fails1 = list(FAILS)
    t2 = time.time()
    res2 = build(universe, KS)
    dt2 = time.time() - t2
    s2 = json.dumps(res2, sort_keys=True)
    N_CHECKS[0] = nchecks1
    del FAILS[:]
    FAILS.extend(fails1)
    pdet = (s1 == s2)
    check(pdet, "P-DET: full census x2 serialization diverges")
    res = res1
    res["pdet"] = pdet
    res["wall_s"] = {"pass1": int(dt1), "pass2": int(dt2)}

    def walk_float_free(o):
        if isinstance(o, F):
            return False
        if isinstance(o, float):
            return True
        if isinstance(o, dict):
            return any(walk_float_free(v) for v in o.values())
        if isinstance(o, list):
            return any(walk_float_free(v) for v in o)
        return False

    check(not walk_float_free(res), "FLOAT-FREEDOM: float in results")
    with open(os.path.join(HERE, "results-h057p1.json"), "w") as fh:
        fh.write(json.dumps(res, sort_keys=True))
    lines = ["H057-P1 report (adjudication reads the JSON):"]
    for tag in sorted(res["nets"]):
        nd = res["nets"][tag]
        lines.append("%s: cells=%d walls=%s tallies_region=%s "
                     "tallies_dense=%s"
                     % (tag, nd["n_cells"], nd["walls"],
                        nd["tallies_region"], nd["tallies_dense"]))
    lines.append("checks=%d fails=%d pdet=%s"
                 % (N_CHECKS[0], len(FAILS), pdet))
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("TOTAL checks %d, FAILS %d" % (N_CHECKS[0], len(FAILS)),
          flush=True)
    if FAILS:
        sys.exit(1)
    print("H057-P1 COMPLETE", flush=True)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except BaseException:
        import traceback
        tb = traceback.format_exc()
        print(tb, flush=True)
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(tb)
        sys.exit(2)
