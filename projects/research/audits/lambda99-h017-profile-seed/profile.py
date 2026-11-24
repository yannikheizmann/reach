#!/usr/bin/env python3
"""λ99 — H017 coincidence profile P(N) + key κ(N) for [2,2,2,1] nets.

Worker-lane implementation for the H017 seed test (frozen in
hypotheses/H017-coincidence-profile-canonical-type.md, "Cheapest
falsifiable test"). All arithmetic EXACT (fractions.Fraction); no floats
in any verdict path (floats only for display, and none are used here).

PROVENANCE (dated 2026-11-21, worker prompt WARNING honored:
audits/scratch-l92/probe_l92.py is NOT imported — it executes at module
level and would overwrite the frozen JSON. The small parameter-level
functions below were COPIED VERBATIM from it, with line references):
  - cross3        copied verbatim from probe_l92.py l.58-61
  - prop_ratio    copied verbatim from probe_l92.py l.64-74
  - class_sums    copied verbatim from probe_l92.py l.77-83
  - norm_line     copied verbatim from probe_l92.py l.86-98
  - f2s           copied verbatim from probe_l92.py l.101-102
  - lcg, v, the params stream loop
                  copied verbatim from probe_l92.py l.116-135
                  (seed 20261120; x <- (1664525 x + 1013904223) mod 2^32;
                  values F(next(g) % 5 - 2); draw order W1(4), b1(2),
                  W2(4), b2(2), outw(2); 10,000 nets)
  - sha           copied verbatim from probe_l92.py l.138-140
  - state_masked_forms: the inline masked-form formula copied verbatim
                  from probe_l92.py l.494-502 (Phase D; same formula as
                  tropics.masked_forms_direct, computed parameter-side)
Everything else is λ99-original.

Design (declared conventions, registered in report.md BEFORE running):
  * Level-1 census: per row the R1-normalized line (first nonzero of
    (a1,a2) forced +1) or the P2b zero-row flag; P2a coincidences carry
    the exact kappa as DATA (used by verdict logic) but the kappa values
    are NOT hashed into κ(N) (not invariant under a level-1 positive
    rescaling gauge; the hashed level-1 part is the sorted multiset of
    row entries, so P2a shows up as line multiplicity).
  * Per parent state s (all 4 states; hashed UNLABELED as one sorted
    multiset over states): live level-2 units (outw != 0) grouped by the
    geometric zero line of their masked form. The proportionality
    constants c_d are measured against the LINE normalization u (not a
    member form): z_d = c_d * u. This is what makes every product
    w_d*c_d — and hence the class-sum pair (A, B) and the A==B verdict —
    invariant under the per-unit positive rescaling gauge
    (row_d, b2_d, outw_d) -> (mu*row_d, mu*b2_d, outw_d/mu), mu > 0
    (sigma(mu z) = mu sigma(z), so f is UNCHANGED).
  * A = sum_{c_d>0} w_d c_d, B = sum_{c_d<0} w_d c_d; verdict GLUE
    (A == B: the class line is a non-kink of f across the contact —
    lambda92 §2.3 l.147-155) vs KINK (A != B: missing-wall hazard,
    lambda92 §2.4). This unified criterion reproduces both lambda92
    faces: lam<0: w_0 = lam*w_1; lam>0: w_0 = -lam*w_1 (see report).
  * Constants (forms (0,0,bb) with bb != 0) and zero forms carry no
    line; they are recorded as ["CONST", w_d*sigma(bb_d)] (invariant
    under the same gauge). Dead units (outw == 0) are excluded
    (machinery live-row convention).
"""

import hashlib
import json
from fractions import Fraction as F
from itertools import product as _product

R = "/Users/yannikheizmann/github/research"

# ------------------------------------------------- copied verbatim (λ92) --

def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def prop_ratio(v0, v1):
    """If 3-vectors v0, v1 are proportional (v1 = lam*v0), return lam,
    else None. v0 must be nonzero."""
    if all(x == 0 for x in v0) or all(x == 0 for x in v1):
        return None
    if any(x != 0 for x in cross3(v0, v1)):
        return None
    for i in range(3):
        if v0[i] != 0:
            return v1[i] / v0[i]
    return None


def class_sums(base_form, lam, w0, w1):
    """A = sum_{c_d>0} w_d c_d, B = sum_{c_d<0} w_d c_d for the class
    {z_0 = u, z_1 = lam*u} (c_0 = 1, c_1 = lam), outw (w0, w1)."""
    cs = [(F(1), w0), (lam, w1)]
    A = sum(w * c for c, w in cs if c > 0)
    B = sum(w * c for c, w in cs if c < 0)
    return A, B


def norm_line(a1, a2, c):
    """Geometric line canonical form, scale-invariant: first nonzero of
    (a1,a2) normalized to +1."""
    if a1 != 0:
        s = a1
    elif a2 != 0:
        s = a2
    else:
        return None
    a1, a2, c = a1 / s, a2 / s, c / s
    if a1 < 0 or (a1 == 0 and a2 < 0):
        a1, a2, c = -a1, -a2, -c
    return (a1, a2, c)


def f2s(x):
    return str(F(x))


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


_g = lcg(20261120)


def v():
    return F(next(_g) % 5 - 2)


def build_params():
    """The pinned fc1/universe stream: 10,000 [2,2,2,1] nets.
    Copied verbatim from probe_l92.py l.130-135."""
    params = []
    for _ in range(10000):
        W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
        W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
        outw = [v(), v()]
        params.append((W1, b1, W2, b2, outw))
    return params


def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def par_key(W1, b1, W2, b2, outw):
    """The exp-039 parameter-serialization hash (probe_l92.py l.149-151
    convention, copied): sha256 of the sorted-key JSON of the exact
    Fraction strings. Used as the arr_key-proxy difference witness in J4
    (declared in report.md; the prompt allows the raw parameter
    serialization)."""
    return sha([[[f2s(x) for x in r] for r in W1], [f2s(x) for x in b1],
                [[f2s(x) for x in r] for r in W2], [f2s(x) for x in b2],
                [f2s(x) for x in outw]])


def state_masked_forms(W1, b1, W2, b2, s):
    """Masked forms of both level-2 units at parent state s.
    Formula copied verbatim from probe_l92.py l.494-502 (Phase D inline
    computation; same formula as tropics.masked_forms_direct).
    Returns [(r1, r2, bb), (r1', r2', bb')] as exact Fractions."""
    fs = []
    for j in range(2):
        r0 = F(0); r1 = F(0); bb = F(b2[j])
        for ii in range(2):
            if s[ii] == 1:
                w = F(W2[j][ii])
                r0 += w * F(W1[ii][0])
                r1 += w * F(W1[ii][1])
                bb += w * F(b1[ii])
        fs.append((r0, r1, bb))
    return fs


def sigma(bb):
    """Exact ReLU on a constant."""
    return bb if bb > 0 else F(0)


# ------------------------------------------------------ λ99 profile core --

def level1_census(W1, b1):
    """P(N) part 1: the level-1 census. Returns per-row entries (the
    R1-normalized line, or None for a P2b zero row) plus the P2a
    coincidence data (exact kappa, shared normalized line) and P2b
    flag. Zero-row and proportionality tests are the lambda92 Phase D
    conditions (probe_l92.py l.322-336, l.513-521), arithmetic shared
    verbatim via prop_ratio."""
    rows = []
    vecs = []
    for i in range(2):
        vec = (F(W1[i][0]), F(W1[i][1]), F(b1[i]))
        vecs.append(vec)
        if all(x == 0 for x in vec):
            rows.append({"type": "P2b-zero-row", "line": None})
        else:
            rows.append({"type": "line", "line": norm_line(*vec)})
    p2a = None
    if rows[0]["type"] == "line" and rows[1]["type"] == "line":
        kap = prop_ratio(vecs[0], vecs[1])
        if kap is not None:
            p2a = {"kappa": kap, "line": rows[0]["line"]}
    return {"rows": rows,
            "p2a": p2a,
            "p2b": any(r["type"] == "P2b-zero-row" for r in rows),
            "vecs": vecs}


def state_profile(W1, b1, W2, b2, outw, s):
    """P(N) part 2 for one parent state s: the live masked forms grouped
    into geometric-zero-line proportionality classes, per class the
    LINE-REFERENCED class-sum pair (A, B) with the glue/kink verdict,
    plus the constant/zero-form contributions. Exact rationals only."""
    fs = state_masked_forms(W1, b1, W2, b2, s)
    live = [j for j in range(2) if F(outw[j]) != 0]
    by_line = {}
    consts = []
    for j in live:
        (r0, r1, bb) = fs[j]
        w = F(outw[j])
        if (r0, r1) == (F(0), F(0)):
            # constant or zero form: no zero line
            consts.append({"unit": j, "bb": bb, "contrib": w * sigma(bb)})
            continue
        u = norm_line(r0, r1, bb)
        # exact proportionality constant vs the LINE normalization:
        # z_j = c * u as 3-vectors
        if u[0] != 0:
            c = r0 / u[0]
        else:
            c = r1 / u[1]
        assert c * u[0] == r0 and c * u[1] == r1 and c * u[2] == bb, \
            f"line-reference ratio failed: z={fs[j]} u={u} c={c}"
        by_line.setdefault(u, []).append(
            {"unit": j, "c": c, "w": w, "form": fs[j]})
    classes = []
    for u in sorted(by_line):
        members = by_line[u]
        A = sum(m["w"] * m["c"] for m in members if m["c"] > 0)
        B = sum(m["w"] * m["c"] for m in members if m["c"] < 0)
        classes.append({"line": u, "members": members,
                        "products": sorted(
                            ((1 if m["c"] > 0 else -1, m["w"] * m["c"])
                             for m in members)),
                        "A": A, "B": B,
                        "verdict": "GLUE" if A == B else "KINK"})
    return {"classes": classes, "consts": consts, "live": live}


def profile(W1, b1, W2, b2, outw):
    """The full coincidence profile P(N): level-1 census + per-state
    class data (all 4 parent states; the full-dim/box-restricted view
    is a join-time annotation, not part of the parameter-side object)."""
    lvl1 = level1_census(W1, b1)
    states = {}
    for s in _product((0, 1), repeat=2):
        states[s] = state_profile(W1, b1, W2, b2, outw, s)
    return {"lvl1": lvl1, "states": states}


def state_record(sp):
    """Canonical hashable record for one parent state (declared
    convention): sorted class records + sorted constant records, all as
    exact-Fraction strings."""
    recs = []
    for cl in sp["classes"]:
        recs.append(["CLASS", [f2s(x) for x in cl["line"]],
                     sorted([str(sgn), f2s(p)] for (sgn, p)
                            in cl["products"]),
                     f2s(cl["A"]), f2s(cl["B"]), cl["verdict"]])
    for cst in sp["consts"]:
        recs.append(["CONST", f2s(cst["contrib"])])
    return sorted(recs)


def kappa_key(prof):
    """κ(N) := sha256 of the canonical JSON of the scale-invariant core
    of P(N) (declared convention, report.md):
      - the sorted multiset of level-1 row entries (normalized lines /
        ZERO markers; P2a kappa values are data, not hashed);
      - the sorted multiset over the 4 UNLABELED parent states of the
        per-state canonical records (line-referenced class data).
    Invariance (checked in J4 first-hand): per-unit positive level-2
    rescalings (products/A/B line-referenced) and permutations of
    identical units (state records unlabeled; identical units give
    identical forms)."""
    lvl = sorted("ZERO" if r["type"] == "P2b-zero-row"
                 else "LINE:" + ",".join(f2s(x) for x in r["line"])
                 for r in prof["lvl1"]["rows"])
    states = sorted(state_record(prof["states"][s])
                    for s in _product((0, 1), repeat=2))
    return sha({"lvl1": lvl, "states": states})


def sufficient_simple(W1, b1, W2, b2, outw):
    """The λ92 §2.5 (l.195-205) sufficient-simple verdict, computed
    parameter-side (all 4 states, hence a CONSERVATIVE
    strengthening: non-full-dim parents' forms are also required
    simple): level-1 arrangement simple (no P2b zero rows, rows
    pairwise non-proportional-with-matching-bias) AND every two
    distinct DEDUPED masked forms per state have geometrically
    distinct zero lines (equal forms dedup, as in λ92)."""
    lvl1 = level1_census(W1, b1)
    if lvl1["p2b"] or lvl1["p2a"] is not None:
        return False
    for s in _product((0, 1), repeat=2):
        fs = state_masked_forms(W1, b1, W2, b2, s)
        live = [j for j in range(2) if F(outw[j]) != 0]
        lines = {}
        for j in live:
            (r0, r1, bb) = fs[j]
            if (r0, r1) == (F(0), F(0)):
                continue  # constant/zero: no line
            u = norm_line(r0, r1, bb)
            if u in lines:
                # equal forms dedup to one (regime A, allowed by §2.5);
                # distinct forms on one line are NOT
                if fs[lines[u]] != fs[j]:
                    return False
            else:
                lines[u] = j
    return True


def empty_profile(W1, b1, W2, b2, outw):
    """Control definition (declared, report.md): NO coincidence
    configs at all — level-1 simple AND no state has a multi-unit
    class (any two live units sharing a geometric zero line, whether
    regime A or regime B). Strictly stronger than sufficient_simple
    (regime-A coincidences are also excluded)."""
    lvl1 = level1_census(W1, b1)
    if lvl1["p2b"] or lvl1["p2a"] is not None:
        return False
    for s in _product((0, 1), repeat=2):
        sp = state_profile(W1, b1, W2, b2, outw, s)
        if any(len(cl["members"]) >= 2 for cl in sp["classes"]):
            return False
    return True


# --------------------------- λ92 Phase-D detector defs (for the J3 join) --

def detectors_l92(W1, b1, W2, b2, outw):
    """The λ92 Phase D parameter-level detectors, recomputed with the
    copied-verbatim arithmetic (probe_l92.py l.486-522 logic): per
    state s, level-2 regime-B class candidates (proportional-DISTINCT
    masked forms, lam != 1, both outw nonzero) with the A==B face; and
    the level-1 coincidence configs (P2a kappa / P2b zero row).
    Counts over the 10k stream must match phaseD exactly (J3)."""
    rb2 = []
    for s in _product((0, 1), repeat=2):
        fs = state_masked_forms(W1, b1, W2, b2, s)
        if any(x != 0 for x in fs[0]) and any(x != 0 for x in fs[1]) \
                and fs[0][:2] != (F(0), F(0)) \
                and fs[1][:2] != (F(0), F(0)):
            lam = prop_ratio(fs[0], fs[1])
            if lam is not None and lam != 1 and F(outw[0]) != 0 \
                    and F(outw[1]) != 0:
                A, B = class_sums((fs[0][0], fs[0][1]), lam,
                                   F(outw[0]), F(outw[1]))
                rb2.append({"s": s, "lam": str(lam), "AeqB": (A == B)})
    lv = [(F(W1[0][0]), F(W1[0][1]), F(b1[0])),
          (F(W1[1][0]), F(W1[1][1]), F(b1[1]))]
    lvl1 = None
    if all(x == 0 for x in lv[0]) or all(x == 0 for x in lv[1]):
        lvl1 = "P2b-zero-row"
    else:
        kap = prop_ratio(lv[0], lv[1])
        if kap is not None:
            lvl1 = f"P2a kappa={kap}"
    return {"rb2": rb2, "lvl1": lvl1}


def dangerous(probe_det):
    """Nonempty dangerous profile under the λ92 detectors: any level-2
    regime-B class candidate or any level-1 coincidence config."""
    return bool(probe_det["rb2"]) or probe_det["lvl1"] is not None
