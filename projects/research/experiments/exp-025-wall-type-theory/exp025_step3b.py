#!/usr/bin/env python3
"""exp-025 Step-3b — THE GATED-TRANSVERSALITY LAW, machine
corroboration. Pre-registered BEFORE this run.

THE LAW (hand-derived this window; adjudicated by hand against the
measured census at ν ∈ {−1, 1/2, 1, 3/2, 2} before this probe):

  WALLS(ν) = L1 ∪ L2 where
  L1 = the loci where an extremal value of u₁ over a FACE of the
       u₂-arrangement ∩ box crosses 0 (faces: box, the u₂≥0
       side, the u₂≤0 side, the u₂-line segment) — the parent
       deaths AND the boundary-segment deaths (the compound
       events). Closed form for T3: {−4, −3, +3, +4}.
  L2 = the loci where a READER form's max or min over a LIVE
       parent region's exact polygon crosses 0 STRICTLY (the
       t-pocket 2-dim ⟺ max > 0 / min < 0 semantics). The
       form-gate and pocket-persistence are SUBSUMED: the
       extremal functions run over the true per-δ₁ vertex sets,
       so infeasible vertices never contribute (form-gate) and
       non-extremal crossings never flip the sign
       (pocket-persistence).

  P-S3b-1 (the law): for every ν ∈ {−3/2,−1,0,1/2,1,3/2,2}:
       WALLS(ν) == the measured census set
       ({−4,−3,3,4} at every ν; +6 added at ν=1). A mismatch = a
       census-refutation candidate (the probe's purpose: seek the
       law's gaps — e.g. an unmodeled W4 terminal-coincidence
       wall would FAIL this check).
  P-S3b-2 (attribution record at ν=1): the L2 loci with their
       (region, form) attributions. RUN-1 UPDATE (honest, the
       first run's FAILs preserved in exp025_step3b-output.txt):
       the pre-registered expectation ("+6 ONLY") was INCOMPLETE
       — the law also produces the −3 locus at every ν ≥ 1/2: a
       THIRD component of the −3 compound event missed by the
       first hand account, namely the m₁ t₁=1-POCKET BIRTH on
       the (1,1)-region (below −3 the region loses the vertex
       (1,2) and, for ν > 1/2, no vertex keeps max m₁ > 0; for
       ν < 1/2 the (2,2) corner value 4−2ν+δ₁ stays positive
       across −3, so no birth — the component is ν-DEPENDENT).
       Run-1's bisection returned −3+2^-26 instead of −3 (the
       on-wall point keeps the OLD strict sign, so the bisection
       converges to the open-interval limit): fixed by EXACT ROOT
       EXTRACTION (the extremal is affine on the open bracket;
       two evaluations + affine interpolation give the exact
       locus, verified inside the bracket). P-S3b-2 now expects
       {(1,1), m₁, −3} ∪ {(1,1), m₁, +6} at ν=1.
  P-S3b-3 (the ν=0 bloom): at ν=0 L2 contributes no locus
       outside L1 (the reader forms degenerate: the (1,1)-form =
       u₁ self-shadowed; the (0,0)-forms ≡ 0).

Honest pre-run note (this window's process record): my first hand
account of the m₁-side claimed −6ν VISIBLE at ν=1 (a max-crossing
of the (1,1)-form over the (0,0)-region at (−2,2)) — WRONG:
reader forms are PER-PARENT (the c≡0 bloom at (0,0); the mixed
parents read single u's whose zero sets are their own region
boundaries). Caught by re-checking against the measured census
BEFORE any registration. The E24-class per-parent lesson, FIFTH
strike this window.

Implementation: exact Fractions; half-plane-intersection vertex
enumeration by pairwise line intersection; aliveness = ≥3
non-collinear vertices; the measured sets hard-coded literals from
the frozen probe-output.txt. Independent of the census probe's
code (the law re-implemented from scratch).
"""

import itertools
from fractions import Fraction as F

NUS = [F(-3, 2), F(-1), F(0), F(1, 2), F(1), F(3, 2), F(2)]

MEASURED = {nu: {F(-4), F(-3), F(3), F(4)} for nu in NUS}
MEASURED[F(1)] = {F(-4), F(-3), F(3), F(4), F(6)}

VERDICTS = []


def check(name, ok, detail=""):
    VERDICTS.append((name, bool(ok)))
    print("[%s] %s%s" % ("PASS" if ok else "FAIL", name,
                         (" — " + detail) if detail else ""),
          flush=True)


def record(name, detail):
    print("[RECORD] %s — %s" % (name, detail), flush=True)


# ---- half-plane vertex enumeration ------------------------------------

BOXC = [(F(1), F(0), F(2)), (F(-1), F(0), F(2)),
        (F(0), F(1), F(2)), (F(0), F(-1), F(2))]


def verts_of(cons):
    pts = set()
    for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(cons, 2):
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x1 = (b1 * c2 - b2 * c1) / det
        x2 = (a2 * c1 - a1 * c2) / det
        if all(a * x1 + b * x2 + c >= 0 for a, b, c in cons):
            pts.add((x1, x2))
    return pts


def alive2(cons):
    vs = verts_of(cons)
    if len(vs) < 3:
        return False
    vs = list(vs)
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            for k in range(j + 1, len(vs)):
                (x1, y1), (x2, y2), (x3, y3) = vs[i], vs[j], vs[k]
                if (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1) != 0:
                    return True
    return False


FACES = {
    "box": BOXC,
    "u2pos": BOXC + [(F(2), F(-1), F(0))],
    "u2neg": BOXC + [(F(-2), F(1), F(0))],
    "u2line": [(F(2), F(-1), F(0))] + BOXC,
}


def l1_loci():
    loci = set()
    for cons in FACES.values():
        vs = verts_of(cons)
        ext = [v[0] + v[1] for v in vs]
        loci.add(-max(ext))
        loci.add(-min(ext))
    return loci


# ---- L2 ----------------------------------------------------------------

def region_cons(s, d1):
    cons = list(BOXC)
    if s[0] == 1:
        cons.append((F(1), F(1), d1))
    else:
        cons.append((F(-1), F(-1), -d1))
    if s[1] == 1:
        cons.append((F(2), F(-1), F(0)))
    else:
        cons.append((F(-2), F(1), F(0)))
    return cons


def reader_form_at(s, which, nu, d1):
    """which in {1, 3} (row 2 = dupe of row 1); returns (a, b, c):
    the masked form a*x1 + b*x2 + c on original coordinates."""
    w1, w2 = (F(1), -nu) if which == 1 else (F(0), F(1))
    a = b = c = F(0)
    if s[0] == 1:
        a += w1
        b += w1
        c += w1 * d1
    if s[1] == 1:
        a += 2 * w2
        b -= w2
    return (a, b, c)


def sign_pair(s, which, nu, d1):
    """(max>0?, min<0?) strict signs over the region's vertices;
    None if the region is not 2-dim-alive."""
    cons = region_cons(s, d1)
    if not alive2(cons):
        return None
    vs = verts_of(cons)
    a, b, c = reader_form_at(s, which, nu, d1)
    vals = [a * x + b * y + c for (x, y) in vs]
    mx, mn = max(vals), min(vals)
    return (1 if mx > 0 else -1, 1 if mn < 0 else -1)


def extremal_value(s, which, nu, d1, use_max):
    cons = region_cons(s, d1)
    vs = verts_of(cons)
    a, b, c = reader_form_at(s, which, nu, d1)
    vals = [a * x + b * y + c for (x, y) in vs]
    return max(vals) if use_max else min(vals)


def l2_loci(nu, d1_lo, d1_hi, n, depth=24):
    grid = [d1_lo + (d1_hi - d1_lo) * F(i, n) for i in range(n + 1)]
    loci = set()
    attrib = []
    warns = []
    for s in itertools.product((0, 1), repeat=2):
        for which in (1, 3):
            prev_d = None
            prev_sig = None
            for d1 in grid:
                sig = sign_pair(s, which, nu, d1)
                if prev_sig is not None and sig is not None \
                        and sig != prev_sig:
                    lo, hi = prev_d, d1
                    s0 = prev_sig
                    for _ in range(depth):
                        mid = (lo + hi) / 2
                        m = sign_pair(s, which, nu, mid)
                        if m == s0:
                            lo = mid
                        else:
                            hi = mid
                    # EXACT ROOT EXTRACTION (run-2 fix): the extremal
                    # function is affine on the open bracket (the
                    # argmax/argmin vertex is constant there); two
                    # evaluations + affine interpolation give the
                    # exact locus. Fallback to hi (flagged) if the
                    # root lands outside the bracket.
                    for comp, use_max in ((0, True), (1, False)):
                        if s0[comp] == sig[comp]:
                            continue
                        f1 = extremal_value(s, which, nu, hi, use_max)
                        m2 = (lo + hi) / 2
                        f2 = extremal_value(s, which, nu, m2, use_max)
                        if f1 == f2:
                            loci.add(hi)
                            attrib.append((s, which, hi))
                            warns.append(
                                "flat extremal at %s/%s, bracket %s-%s"
                                % (s, which, lo, hi))
                            continue
                        slope = (f2 - f1) / (m2 - hi)
                        root = hi - f1 / slope
                        if lo <= root <= hi:
                            loci.add(root)
                            attrib.append((s, which, root))
                        else:
                            loci.add(hi)
                            attrib.append((s, which, hi))
                            warns.append(
                                "root %s outside bracket %s-%s (%s/%s)"
                                % (root, lo, hi, s, which))
                prev_d, prev_sig = d1, sig
    return loci, attrib, warns


SCAN_LO, SCAN_HI, SCAN_N = F(-6), F(7), 52   # step 1/4

for nu in NUS:
    l1 = l1_loci()
    l2, attrib, warns = l2_loci(nu, SCAN_LO, SCAN_HI, SCAN_N)
    if warns:
        record("P-S3b-warns nu=%s" % nu, "; ".join(warns))
    walls = {w for w in (l1 | l2) if SCAN_LO <= w <= SCAN_HI}
    meas = MEASURED[nu]
    check("P-S3b-1 nu=%s: law WALLS == measured census set" % nu,
          walls == meas,
          "law=%s measured=%s (l1=%s l2=%s)"
          % (sorted(walls), sorted(meas), sorted(l1), sorted(l2)))
    if nu == F(1):
        record("P-S3b-2 nu=1 L2 attributions",
               "loci (region, form, locus): %s"
               % [(s, w, str(l)) for s, w, l in sorted(attrib)])
    if nu == F(0):
        check("P-S3b-3 nu=0: L2 contributes no locus outside L1",
              all(l in l1 for l in l2),
              "l2=%s l1=%s" % (sorted(l2), sorted(l1)))

npass = sum(1 for _, ok in VERDICTS if ok)
print("\nSUMMARY: %d/%d checks PASS" % (npass, len(VERDICTS)),
      flush=True)
for name, ok in VERDICTS:
    if not ok:
        print("  FAILED:", name, flush=True)
