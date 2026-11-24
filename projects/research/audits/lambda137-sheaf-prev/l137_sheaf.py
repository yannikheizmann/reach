#!/usr/bin/env python3
"""λ137 — SHEAF-PREV: the exact built-vs-trained sheaf census (unit 153).

PREREGISTRATION: report.md in this directory (frozen at commit 982e03b,
BEFORE any measurement computation; bars + falsifiers + rate readings
R1–R4/W1–W2 frozen there; the δ-facts layer committed at e22aed2 before
any FINDING prose).

MACHINERY PROVENANCE (dated 2026-11-21):

  The κ_v core is COPIED VERBATIM from
  audits/lambda134-wallkey-kv/kv_probe.py (λ134, LANDED + adjudicated
  ACCEPT) into this file — kv_probe.py is NEVER imported as a
  verification engine.  kv_probe's own provenance chain (all copies
  verbatim with line references; NOTHING that executes at module level
  is imported; probe_l92.py / l78-fg-p1-verify2.py /
  base_rate_census.py never imported):
    - canonical_line        ~ kv_probe l.66-70   (reps.py l.96-101)
    - clip_interval         ~ kv_probe l.73-83   (run_fg2 l.124-134)
    - seg_of_line           ~ kv_probe l.86-109  (run_fg2 l.137-160)
    - seg_point / seg_t     ~ kv_probe l.111-118 (run_fg2 l.162-168)
    - line_intersect        ~ kv_probe l.121-129 (run_fg2 l.173-180)
    - _gcd3 / norm_line     ~ kv_probe l.170-194 (the λ134 primitive
                            normalization — unique key per geometric
                            line; net-2 bring-up catch, dated there)
    - _side_piece / kv_wall_jump / kv_census skeletons
                            ~ kv_probe l.197-341 (the κ_v core)

  THE GENERALIZATION (this lane's own extension, declared in the frozen
  prereg §3): the exp-042 cohort is NOT [2,2,2,1] (a0/a1/a2 =
  [2,2,3,1]/[2,3,2,1]/[2,4,2,1], census.py ARCHS, verified first-hand).
  The κ_v core is generalized to (n1 L1 units, n2 readers, scalar
  output + bias b3):  L1 unit walls for all units with nonzero rows;
  per-L1-state masked forms of LIVE readers (outw_j != 0) for all
  s in {0,1}^n1;  the [2,2,2,1] specialization (n1=n2=2, b3=0) must be
  IDENTICAL to λ134's committed machinery — verified by the full
  piece-level cross-check against the committed sidecar
  (jump-pieces-sidecar.jsonl) on the entire clean denominator
  (8,821 nets, every wall, every subsegment): F0-class STOP on any
  difference.

  WALL-LINE CONVENTION (pinned from the emission code, never memory):
  a·x + b·y + c = 0 — verified first-hand at run_exp042.py (grad_at:
  v = a1·x[0] + a2·x[1] + c; seg_pts: y = (−c − a·x)/b), census.py /
  reps.py certified_box (line built as (W0[i][0], W0[i][1], −b0[i])).
  The λ138 adjudication's mirror-line bug is the recorded counterlesson.

TRUE-CLASS SEMANTICS (the orchestrator's committed battery convention,
audits/scratch-orch-l94verify/README.md; λ138 F0-passed MODEL S):
  a wall is functional on a subsegment iff the two-sided gradient jump
  of f across the wall is nonzero there;  CK-const ⟺ all FIRED
  subsegments share one jump value;  SHEAF ⟺ ≥ 2 distinct fired values;
  DEAD ⟺ never fires on the ±4 census box;  no ±4 segment: certified-
  box exploration (fires → OFFBOX, never → NO-SEG; λ138's uniform
  rule).  My route computes the jump exactly by parameter-side rational
  affine algebra at each subsegment midpoint (no ε, no sampling — the
  per-side state computation is exact at the midpoint);  the fired-μ
  identity: jump vector = μ·(a,b) with μ = sd/(ε(a²+b²)) = λ138's lam
  convention EXACTLY (verified in the frozen prereg §3).

EXACTNESS (F1): exact Fractions everywhere in the decision path.
Floats appear ONLY in (i) the registered mse byte-match replay
assertion (the λ138/λ94 registered replay-integrity gate — NOT a
decision path) and (ii) timing records.

census.py is imported AS A LIBRARY (explicitly allowed by the firing
register; the λ138 precedent): make_task/train_mlp/rationalized_net
(the verified deterministic replay), random_net (the registered exact
rule), R.tropics.certified_box.  Its stdout is redirected on import
(the λ138 pattern).

Modes:
  validate — the L1/F0 leg: all 45 exp-042 cohort nets, per-wall TRUE
             classes vs the AUTHORITATIVE l138-trueclasses.json; any
             divergence = STOP (exit 1).
  census   — the built census: all 10,000 census-corpus nets, κ_v
             parameter-side SHEAF/CK-const/DEAD classification on the
             ±4 box + the sidecar inheritance cross-check; writes
             l137-built-census.jsonl + l137-census-summary.json.
  bars     — the pre-committed rate readings R1–R4 + W1/W2, the frozen
             bar verdicts at both levels; writes l137-bars.json.
"""
import contextlib
import importlib.util
import io
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import product as _product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
CENSUS = os.path.join(ROOT, "audits", "lambda105-census-base-rate",
                      "census-records.jsonl")
SIDECAR = os.path.join(ROOT, "audits", "lambda134-wallkey-kv",
                       "jump-pieces-sidecar.jsonl")
E024 = os.path.join(ROOT, "experiments", "exp-024-trained-net-scale-probe")
RES_PATH = os.path.join(ROOT, "experiments", "exp-042-h008-pocket-tilt",
                        "results", "exp042-results.json")
TRUE_PATH = os.path.join(ROOT, "audits", "lambda138-exp042-trueclasses",
                         "l138-trueclasses.json")

M_BOX = F(4)          # the census box [-4,4]^2 (base_rate_census l.87)

# ---------------- copied VERBATIM from kv_probe.py (provenance above) --

def canonical_line(a1, a2, c):
    """reps.py l.96-101, verbatim (via kv_probe l.66-70)."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def clip_interval(alpha, beta, lo, hi):
    """run_fg2.py l.124-134, verbatim (via kv_probe l.73-83)."""
    if alpha == 0:
        if lo <= beta <= hi:
            return (None, None)
        return ("empty",)
    l1 = (lo - beta) / alpha
    h1 = (hi - beta) / alpha
    if alpha < 0:
        l1, h1 = h1, l1
    return (l1, h1)


def seg_of_line(line, lo=-M_BOX, hi=M_BOX):
    """run_fg2.py l.137-160, verbatim (via kv_probe l.86-109)."""
    a1, a2, c = line
    if a2 != 0 and abs(a2) >= abs(a1):
        axis, alpha, beta = 0, -a1 / a2, -c / a2
        scale = (a1 * a1 + a2 * a2) / (a2 * a2)
    elif a1 != 0:
        axis, alpha, beta = 1, -a2 / a1, -c / a1
        scale = (a1 * a1 + a2 * a2) / (a1 * a1)
    else:
        return None
    iv = clip_interval(alpha, beta, lo, hi)
    if iv == ("empty",):
        return None
    l1, h1 = iv
    if l1 is None:
        l1, h1 = lo, hi
    tlo, thi = max(l1, lo), min(h1, hi)
    if tlo > thi:
        return None
    return {"axis": axis, "alpha": alpha, "beta": beta,
            "tlo": tlo, "thi": thi,
            "len2": (thi - tlo) * (thi - tlo) * scale}


def seg_point(seg, t):
    if seg["axis"] == 0:
        return (F(t), seg["alpha"] * t + seg["beta"])
    return (seg["alpha"] * t + seg["beta"], F(t))


def seg_t(seg, p):
    return p[seg["axis"]]


def line_intersect(l1, l2):
    """run_fg2.py l.173-180, verbatim (via kv_probe l.121-129)."""
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det,
            (c1 * b1 - a1 * c2) / det)


def _gcd3(a, b, c):
    a, b, c = abs(a), abs(b), abs(c)
    while b:
        a, b = b, a % b
    while c:
        a, c = c, a % c
    return a


def norm_line(a1, a2, c):
    """kv_probe l.179-194, verbatim: primitive normalization (scale to
    coprime integers + canonical sign).  Unique key per GEOMETRIC line."""
    if (a1, a2) == (F(0), F(0)):
        return None
    dl = (a1.denominator * a2.denominator
          // _gcd3(a1.denominator, a2.denominator, 0))
    dl = dl * c.denominator // _gcd3(dl, c.denominator, 0)
    A1, A2, C = int(a1 * dl), int(a2 * dl), int(c * dl)
    g = _gcd3(A1, A2, C)
    assert g > 0
    return canonical_line(F(A1 // g), F(A2 // g), F(C // g))


# ---------------- κ_v core, GENERALIZED (this lane; prereg §3) ----------

def state_masked_forms_gen(W1, b1, W2, b2, s):
    """kv_probe l.132-144 generalized to (n1, n2): the masked affine
    form (r0, r1, bb) of every reader j under L1 state s.
    For n1 = 2 this is kv_probe's state_masked_forms verbatim."""
    n1 = len(W1)
    fs = []
    for j in range(len(W2)):
        r0 = F(0); r1 = F(0); bb = F(b2[j])
        for i in range(n1):
            if s[i] == 1:
                w = F(W2[j][i])
                r0 += w * F(W1[i][0])
                r1 += w * F(W1[i][1])
                bb += w * F(b1[i])
        fs.append((r0, r1, bb))
    return fs


def origin_lines_gen(W1, b1, W2, b2, outw):
    """kv_probe l.147-163 generalized: the candidate inventory (L1 unit
    walls of all nonzero-row units + per-L1-state mask lines of LIVE
    readers), canonicalized.  Complete by construction on any box."""
    n1 = len(W1)
    L1 = set()
    for i in range(n1):
        if (F(W1[i][0]), F(W1[i][1])) != (F(0), F(0)):
            L1.add(canonical_line(F(W1[i][0]), F(W1[i][1]), F(b1[i])))
    L2 = set()
    live = [j for j in range(len(outw)) if F(outw[j]) != 0]
    for s in _product((0, 1), repeat=n1):
        fs = state_masked_forms_gen(W1, b1, W2, b2, s)
        for j in live:
            (r0, r1, bb) = fs[j]
            if (r0, r1) != (F(0), F(0)):
                L2.add(canonical_line(r0, r1, bb))
    return L1, L2


def _side_piece_gen(line, p, sigma, forms, W1, b1, outw, b3):
    """kv_probe l.197-255 generalized: the one-sided affine piece of f on
    side sigma of `line` at interior point p.  Returns ((a0, a1c, cc),
    st).  Exact rational algebra only (F1)."""
    n1 = len(W1)
    a1n, a2n = line[0], line[1]
    s = []
    for i in range(n1):
        v = F(W1[i][0]) * p[0] + F(W1[i][1]) * p[1] + F(b1[i])
        if v > 0:
            s.append(1)
        elif v < 0:
            s.append(0)
        else:
            d = sigma * (F(W1[i][0]) * a1n + F(W1[i][1]) * a2n)
            if d == 0:
                # degenerate zero-row unit (pre == 0 identically):
                # h_i = ReLU(0) = 0 either way; state immaterial.
                assert (F(W1[i][0]), F(W1[i][1])) == (F(0), F(0))
                s.append(0)
            else:
                s.append(1 if d > 0 else 0)
    st = tuple(s)
    fs = forms[st]
    a0 = F(0); a1c = F(0); cc = F(b3)
    for j in range(len(outw)):
        if F(outw[j]) == 0:
            continue                      # dead reader: no f contribution
        (r0, r1, bb) = fs[j]
        if (r0, r1) == (F(0), F(0)):
            if bb > 0:
                cc += F(outw[j]) * bb
            continue
        v = r0 * p[0] + r1 * p[1] + bb
        if v == 0:
            d = sigma * (r0 * a1n + r1 * a2n)
            if d == 0:
                raise AssertionError("interior point on foreign mask line")
            active = d > 0
        else:
            active = v > 0
        if active:
            a0 += F(outw[j]) * r0
            a1c += F(outw[j]) * r1
            cc += F(outw[j]) * bb
    return (a0, a1c, cc), st


def kv_wall_jump_gen(line, p, forms, W1, b1, outw, b3):
    """kv_probe l.258-269 generalized: exact two-sided gradient jump of f
    across `line` at interior point p + the continuity self-check."""
    (ap0, ap1, cp), stp = _side_piece_gen(line, p, 1, forms, W1, b1, outw, b3)
    (am0, am1, cm), stm = _side_piece_gen(line, p, -1, forms, W1, b1, outw, b3)
    cont = (ap0 * p[0] + ap1 * p[1] + cp) == (am0 * p[0] + am1 * p[1] + cm)
    return ((ap0 - am0, ap1 - am1), cont), (stp, stm)


def net_forms_states(W1, b1, W2, b2):
    return {s: state_masked_forms_gen(W1, b1, W2, b2, s)
            for s in _product((0, 1), repeat=len(W1))}


def kv_census_gen(W1, b1, W2, b2, outw, b3=F(0)):
    """kv_probe l.272-341 generalized: the exact parameter-side wall
    census on the census box [-4,4]^2 — per on-box inventory wall:
    functional flag, subsegment pieces [(u, v, d0, d1)], etc.  For
    [2,2,2,1] (b3=0) this must equal kv_probe's kv_census exactly."""
    forms = net_forms_states(W1, b1, W2, b2)
    L1set, L2set = origin_lines_gen(W1, b1, W2, b2, outw)
    inv = set()
    for ln in (L1set | L2set):
        nl = norm_line(*ln)
        if nl is not None:
            inv.add(nl)
    segs = {}
    for line in inv:
        segs[line] = seg_of_line(line)
    onbox = [ln for ln in sorted(inv) if segs[ln] is not None]

    cuts = {ln: set() for ln in onbox}
    for i, li in enumerate(onbox):
        for lj in onbox[i + 1:]:
            q = line_intersect(li, lj)
            if q is None:
                continue
            si, sj = segs[li], segs[lj]
            if (si["tlo"] <= seg_t(si, q) <= si["thi"] and
                    sj["tlo"] <= seg_t(sj, q) <= sj["thi"]):
                cuts[li].add(seg_t(si, q))
                cuts[lj].add(seg_t(sj, q))

    walls = {}
    n_functional = 0
    for ln in onbox:
        sg = segs[ln]
        ts = sorted(set([sg["tlo"], sg["thi"]]) | cuts[ln])
        subs = [(ts[i], ts[i + 1])
                for i in range(len(ts) - 1) if ts[i + 1] > ts[i]]
        functional = False
        n_zero = 0
        pieces = []
        for (u, v) in subs:
            t = (u + v) / 2          # interior midpoint (never a cut)
            p = seg_point(sg, t)
            ((d0, d1), cont), _sts = kv_wall_jump_gen(
                ln, p, forms, W1, b1, outw, b3)
            assert cont, "continuity self-check failed (F1-class)"
            pieces.append([u, v, d0, d1])
            if (d0, d1) != (F(0), F(0)):
                functional = True
            else:
                n_zero += 1
        walls[ln] = {"functional": functional,
                     "n_subseg": len(subs),
                     "n_zero_jump_subseg": n_zero,
                     "pieces": pieces}
        if functional:
            n_functional += 1
    return {"walls": walls, "n_functional": n_functional,
            "n_walls_onbox": len(onbox), "inventory": sorted(inv)}


def fired_mus(line, pieces):
    """The DISTINCT FIRED jump scalars μ of a wall (jump vector = μ·(a,b)
    — parallel to the normal by continuity; asserted).  The fired-only
    rule: zero-jump subsegments do not enter."""
    a, b = line[0], line[1]
    mus = set()
    for (u, v, d0, d1) in pieces:
        if (d0, d1) == (F(0), F(0)):
            continue
        assert d0 * b == d1 * a, "jump not parallel to wall normal"
        mu = d0 / a if a != 0 else d1 / b
        mus.add(mu)
    return mus


def wall_class(fired):
    """TRUE-class fired-only rule (the battery convention)."""
    if len(fired) == 0:
        return "DEAD"
    if len(fired) == 1:
        return "CK-const"
    return "SHEAF"


# ------- validation-leg classifier (RECORDED wall lines) --------------

def classify_recorded_wall(line, inv_norm, inv_list, forms, W1, b1, outw,
                           b3, cert_M):
    """TRUE class of one RECORDED wall line (a·x+b·y+c=0, the emission
    convention) under my κ_v route:
      - ±4-box segment exists → per-subsegment midpoint jumps (cuts at
        ALL inventory lines, geometrically distinct from this one);
        fired-only classification → DEAD / CK-const / SHEAF;
      - no ±4 segment → certified-box exploration (λ138's uniform rule):
        fires somewhere on [-M,M]^2 → OFFBOX; never fires / no segment
        → NO-SEG.
    Returns (class, fired_mu_set, n_subseg)."""
    if (line[0], line[1]) == (F(0), F(0)):
        return "NO-SEG", set(), 0        # degenerate (none in cohort)
    nl_self = norm_line(*line)
    assert nl_self in inv_norm, \
        "recorded wall not in the candidate inventory (F2-class): %r" % (line,)
    seg = seg_of_line(line)
    if seg is None:
        # ---- certified-box leg
        segM = seg_of_line(line, -cert_M, cert_M)
        if segM is None:
            return "NO-SEG", set(), 0
        subs = _subs_of(line, segM, inv_norm, inv_list, cert_M)
        fired = _midpoint_fired(line, subs, forms, W1, b1, outw, b3)
        if fired:
            return "OFFBOX", fired, len(subs)
        return "NO-SEG", set(), len(subs)
    subs = _subs_of(line, seg, inv_norm, inv_list, M_BOX)
    fired = _midpoint_fired(line, subs, forms, W1, b1, outw, b3)
    return wall_class(fired), fired, len(subs)


def _subs_of(line, seg, inv_norm, inv_list, box):
    """Open subsegments of `line`'s [−box,box] segment, cut at crossings
    with every inventory line geometrically distinct from `line`."""
    cuts = set()
    for l2 in inv_list:
        if norm_line(*l2) == norm_line(*line):
            continue
        q = line_intersect(line, l2)
        if q is None:
            continue
        t = seg_t(seg, q)
        if seg["tlo"] < t < seg["thi"]:
            cuts.add(t)
    ts = sorted(set([seg["tlo"], seg["thi"]]) | cuts)
    return [(ts[i], ts[i + 1]) for i in range(len(ts) - 1)
            if ts[i + 1] > ts[i]]


def _midpoint_fired(line, subs, forms, W1, b1, outw, b3):
    # the segment geometry (axis/alpha/beta) is box-independent (only
    # the clip range differs), so build it locally:
    a1, a2, c = line
    if a2 != 0 and abs(a2) >= abs(a1):
        axis, alpha, beta = 0, -a1 / a2, -c / a2
    elif a1 != 0:
        axis, alpha, beta = 1, -a2 / a1, -c / a1
    else:
        return set()
    sg = {"axis": axis, "alpha": alpha, "beta": beta}
    fired = set()
    for (u, v) in subs:
        t = (u + v) / 2
        p = seg_point(sg, t)
        ((d0, d1), cont), _sts = kv_wall_jump_gen(
            line, p, forms, W1, b1, outw, b3)
        assert cont, "continuity self-check failed (F1-class)"
        if (d0, d1) != (F(0), F(0)):
            assert d0 * line[1] == d1 * line[0], \
                "jump not parallel to wall normal"
            mu = d0 / line[0] if line[0] != 0 else d1 / line[1]
            fired.add(mu)
    return fired


# ---------------- census corpus parsing ---------------------------------

def parse_params(pj):
    """kv_probe l.496-498, verbatim: census-record params → Fractions."""
    return ([[F(x) for x in row] for row in pj[0]], [F(x) for x in pj[1]],
            [[F(x) for x in row] for row in pj[2]], [F(x) for x in pj[3]],
            [F(x) for x in pj[4]])


# ---------------- census.py as library (allowed; λ138 precedent) ------

_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    _spec = importlib.util.spec_from_file_location(
        "cen", os.path.join(E024, "census.py"))
    cen = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(cen)
R = cen.R


def net_to_params(net):
    """rp.Net → (W1, b1, W2, b2, outw, b3) exact parameter tuple
    (sizes [2,n1,n2,1]; the linear output layer's bias is b3)."""
    (W1, b1) = net.layers[0]
    (W2, b2) = net.layers[1]
    (W3, b3l) = net.layers[2]
    outw = [F(W3[0][j]) for j in range(len(W3[0]))]
    return ([[F(x) for x in row] for row in W1], [F(x) for x in b1],
            [[F(x) for x in row] for row in W2], [F(x) for x in b2],
            outw, F(b3l[0]))


def rebuild(tag, is_random):
    """λ138 l138_battery.py l.311-325 pattern, verbatim semantics: the
    registered deterministic replay + mse (trained) / seed (control)."""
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


# ---------------- mode: validate (L1 / F0) -------------------------------

def run_validate(out_path):
    RES = json.load(open(RES_PATH))
    TRUE = json.load(open(TRUE_PATH))
    fails = []
    t0 = time.time()
    results = {}

    order = ([(t, False) for t in RES["trained"]]
             + [(t, True) for t in RES["random"]])
    for tag, is_random in order:
        stored = (RES["random"] if is_random else RES["trained"])[tag]
        net, seed, mse = rebuild(tag, is_random)
        if not is_random:
            if mse != stored["final_mse"]:
                fails.append(f"{tag}: mse byte-match {mse!r} != "
                             f"{stored['final_mse']!r}")
        else:
            if seed != stored["seed"]:
                fails.append(f"{tag}: seed {seed} != {stored['seed']}")
        W1, b1, W2, b2, outw, b3 = net_to_params(net)
        _big, M = R.tropics.certified_box(net)
        forms = net_forms_states(W1, b1, W2, b2)
        L1s, L2s = origin_lines_gen(W1, b1, W2, b2, outw)
        inv_list = sorted(L1s | L2s)
        inv_norm = {norm_line(*ln) for ln in inv_list}
        walls = [tuple(F(v) for v in w["line"]) for w in stored["walls"]]
        rec_W = stored["W"]
        if len(walls) != rec_W:
            fails.append(f"{tag}: wall-list length {len(walls)} != W {rec_W}")

        net_res = {"tag": tag, "is_random": is_random, "seed": seed,
                   "W": rec_W, "M_certified": str(M), "walls": []}
        truth = TRUE["nets"][tag]
        if len(truth["walls"]) != len(walls):
            fails.append(f"{tag}: trueclass wall count "
                         f"{len(truth['walls'])} != {len(walls)}")
        for i, w in enumerate(walls):
            cls, fired, nsub = classify_recorded_wall(
                w, inv_norm, inv_list, forms, W1, b1, outw, b3, M)
            tw = truth["walls"][i]
            want_cls = tw["true"]
            want_lams = {F(x) for x in tw["true_lams"]}
            ok_cls = (cls == want_cls)
            ok_lams = (fired == want_lams)
            if not ok_cls:
                fails.append(f"{tag} wall {i}: class {cls} != TRUE "
                             f"{want_cls} (line {w})")
            if not ok_lams:
                fails.append(f"{tag} wall {i}: fired mu set "
                             f"{sorted(str(x) for x in fired)} != "
                             f"true_lams {sorted(str(x) for x in want_lams)}")
            net_res["walls"].append({
                "wall": i, "line": [str(v) for v in w],
                "mine": cls, "true": want_cls,
                "fired_mu": sorted(str(x) for x in fired),
                "n_subseg": nsub})
        # line-consistency vs the authoritative table's stored line
        for i, tw in enumerate(truth["walls"]):
            tw_line = tuple(F(v) for v in tw["line"])
            if walls[i] != tw_line:
                fails.append(f"{tag} wall {i}: line mismatch vs "
                             f"trueclasses table")
        # net-level TRUE counts (my classification)
        mc = {}
        for wr in net_res["walls"]:
            mc[wr["mine"]] = mc.get(wr["mine"], 0) + 1
        net_res["my_counts"] = mc
        net_res["true_counts"] = truth["true_counts"]
        net_res["my_sheaf_net"] = mc.get("SHEAF", 0) > 0
        results[tag] = net_res
        print(f"{tag:12s} W={rec_W:2d} my={mc} "
              f"({'ok' if not fails else 'FAILS'})", flush=True)

    # ---- the authoritative per-task sheaf-net counts reproduce?
    want_sheaf = {"bump": 4, "xor4": 2, "fold": 1, "pwl3": 2}
    want_noncollapsed = {"bump": 7, "xor4": 7, "fold": 8, "pwl3": 6}
    for task, want_n in want_sheaf.items():
        nc = [t for t in RES["trained"]
              if RES["trained"][t]["task"] == task
              and RES["trained"][t]["W"] > 0]
        got = sum(1 for t in nc if results[t]["my_sheaf_net"])
        if (got, len(nc)) != (want_n, want_noncollapsed[task]):
            fails.append(f"task {task}: my sheaf-nets {got}/{len(nc)} != "
                         f"authoritative {want_n}/{want_noncollapsed[task]}")
    ctl = [t for t in RES["random"]]
    got_ctl = sum(1 for t in ctl if results[t]["my_sheaf_net"])
    if got_ctl != 3:
        fails.append(f"control: my sheaf-nets {got_ctl}/9 != 3/9")
    # collapsed sets reproduce (W=0 → no walls)
    for task in ("bump", "xor4", "fold", "pwl3"):
        col = sum(1 for t in RES["trained"]
                  if RES["trained"][t]["task"] == task
                  and RES["trained"][t]["W"] == 0)
        want_col = {"pwl3": 3, "xor4": 2, "fold": 1, "bump": 2}[task]
        if col != want_col:
            fails.append(f"task {task}: collapsed {col} != {want_col}")

    # trained-side wall-level T4 rate from the AUTHORITATIVE tables
    ck = sh = 0
    for tag, n in TRUE["nets"].items():
        if n.get("is_random") or n["W"] == 0 or n["task"] != "bump":
            continue
        ck += n["true_counts"].get("CK-const", 0)
        sh += n["true_counts"].get("SHEAF", 0)
    t4_wall = (sh, ck, F(sh, sh + ck))

    summary = {"mode": "validate", "wall_seconds": time.time() - t0,
               "n_nets": len(results), "fails": fails,
               "t4_wall_level_true_rate": [str(t4_wall[0]),
                                           str(t4_wall[1]), str(t4_wall[2])],
               "results": results}
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=1, default=str)
    print(f"\nVALIDATE: {len(fails)} FAILURES "
          f"({time.time() - t0:.1f}s; T4 wall rate "
          f"{t4_wall[0]}/{t4_wall[0] + t4_wall[1]} = {t4_wall[2]})")
    return summary, fails


# ---------------- mode: census (the built universe) ----------------------

def run_census(out_path, summary_path, pilot_n=None):
    t0 = time.time()
    recs = []
    with open(CENSUS) as f:
        for line in f:
            recs.append(json.loads(line))
    recs.sort(key=lambda r: r["net"])
    if pilot_n is not None:
        recs = recs[:pilot_n]

    # sidecar (clean-denominator inheritance cross-check)
    sidecar = {}
    with open(SIDECAR) as f:
        for line in f:
            d = json.loads(line)
            sidecar[d["net"]] = d["walls"]

    n_sidecar_diff = 0
    n_census_func_diff = 0
    n_census_func_diff_clean = 0
    n_census_func_diff_flagged = 0
    func_diff_examples = []
    sidecar_diff_examples = []
    per_net = []
    t_start = time.time()
    for k, rec in enumerate(recs):
        W1, b1, W2, b2, outw = parse_params(rec["params"])
        assert len(W1) == 2 and len(W2) == 2 and len(outw) == 2
        tp = time.perf_counter()
        kv = kv_census_gen(W1, b1, W2, b2, outw, F(0))
        dt = time.perf_counter() - tp
        n_func = 0; n_sheaf = 0; n_ck = 0
        walls_out = {}
        for ln, d in kv["walls"].items():
            fired = fired_mus(ln, d["pieces"])
            cls = wall_class(fired)
            key = ",".join(str(x) for x in ln)
            walls_out[key] = {
                "functional": d["functional"],
                "cls": cls,
                "fired_mu": sorted(str(x) for x in fired)}
            if d["functional"]:
                n_func += 1
                if cls == "SHEAF":
                    n_sheaf += 1
                elif cls == "CK-const":
                    n_ck += 1
            else:
                assert cls == "DEAD"
        clean = (rec["status"] == "ok") and not rec["stratum"]["flagged"]
        # --- sidecar cross-check (clean nets: piece-level identity)
        if clean and rec["net"] in sidecar:
            sw = sidecar[rec["net"]]
            ok = (set(sw.keys()) == set(walls_out.keys()))
            if ok:
                for key, sd in sw.items():
                    md = kv["walls"][tuple(F(x) for x in key.split(","))]
                    my_pieces = [[str(u), str(v), str(d0), str(d1)]
                                 for (u, v, d0, d1) in md["pieces"]]
                    if (sd["functional"] != md["functional"]
                            or sd["n_subseg"] != md["n_subseg"]
                            or sd["pieces"] != my_pieces):
                        ok = False
                        break
            if not ok:
                n_sidecar_diff += 1
                if len(sidecar_diff_examples) < 10:
                    sidecar_diff_examples.append(rec["net"])
        # --- census-record functional-count comparison
        cenf = None
        if rec.get("census"):
            cenf = rec["census"].get("n_functional")
            if cenf is not None and cenf != n_func:
                n_census_func_diff += 1
                if clean:
                    n_census_func_diff_clean += 1
                else:
                    n_census_func_diff_flagged += 1
                if len(func_diff_examples) < 20:
                    func_diff_examples.append(
                        [rec["net"], cenf, n_func])
        row = {"net": rec["net"], "status": rec["status"],
               "flagged": bool(rec["stratum"]["flagged"]), "clean": clean,
               "n_inv_onbox": kv["n_walls_onbox"], "n_functional": n_func,
               "n_sheaf": n_sheaf, "n_ck": n_ck,
               "sheaf_net": n_sheaf > 0,
               "census_n_functional": cenf,
               "census_n_walls": (rec["census"]["n_walls"]
                                  if rec.get("census") else None),
               "census_n_onbox": (rec["census"]["n_onbox"]
                                  if rec.get("census") else None),
               "walls": walls_out, "kv_seconds": dt}
        per_net.append(row)
        if (k + 1) % 1000 == 0:
            print(f"  ... {k + 1} nets, {time.time() - t_start:.1f}s",
                  flush=True)

    with open(out_path, "w") as f:
        for row in per_net:
            f.write(json.dumps(row, default=str) + "\n")
    summary = {
        "mode": "census", "n_nets": len(per_net),
        "wall_seconds": time.time() - t0,
        "sidecar_piece_diffs": n_sidecar_diff,
        "sidecar_diff_examples": sidecar_diff_examples,
        "census_func_count_diffs": n_census_func_diff,
        "census_func_diff_clean": n_census_func_diff_clean,
        "census_func_diff_flagged": n_census_func_diff_flagged,
        "census_func_diff_examples": func_diff_examples,
    }
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=1, default=str)
    print(json.dumps(summary, indent=1, default=str))
    return summary


# ---------------- mode: bars --------------------------------------------

def run_bars(census_path, true_path, out_path):
    rows = []
    with open(census_path) as f:
        for line in f:
            rows.append(json.loads(line))
    TRUE = json.load(open(true_path))

    def branch(rate, half, parity):
        if rate <= half:
            return "BAR-TRAINED-NATIVE"
        if rate >= parity:
            return "BAR-BUILT-PREVALENT"
        return "third-branch (mixed)"

    # ---- trained-side authoritative rates
    t4_net = F(4, 7)
    ck = sh = 0
    for tag, n in TRUE["nets"].items():
        if n.get("is_random") or n["W"] == 0 or n["task"] != "bump":
            continue
        ck += n["true_counts"].get("CK-const", 0)
        sh += n["true_counts"].get("SHEAF", 0)
    t4_wall = F(sh, sh + ck)

    # ---- built net-level readings
    n_all = len(rows)
    r1_num = sum(1 for r in rows if r["sheaf_net"])
    clean_rows = [r for r in rows if r["clean"]]
    r2_num = sum(1 for r in clean_rows if r["sheaf_net"])
    wpos_rows = [r for r in rows if r["census_n_walls"] is not None
                 and r["census_n_walls"] > 0]
    r3_num = sum(1 for r in wpos_rows if r["sheaf_net"])
    func_rows = [r for r in rows if r["n_functional"] > 0]
    r4_num = sum(1 for r in func_rows if r["sheaf_net"])

    # ---- built wall-level readings
    tot_func = sum(r["n_functional"] for r in rows)
    tot_sheaf = sum(r["n_sheaf"] for r in rows)
    tot_onbox = sum(r["n_inv_onbox"] for r in rows)
    tot_func_clean = sum(r["n_functional"] for r in clean_rows)
    tot_sheaf_clean = sum(r["n_sheaf"] for r in clean_rows)

    out = {
        "trained_authority": {
            "t4_net_level": str(t4_net),
            "per_task_net": {"bump": "4/7", "xor4": "2/7",
                             "fold": "1/8", "pwl3": "2/6"},
            "t4_wall_level": str(t4_wall)},
        "net_level": {
            "R1_full_corpus": {"num": r1_num, "den": n_all,
                               "rate": str(F(r1_num, n_all)),
                               "branch": branch(F(r1_num, n_all),
                                                t4_net / 2, t4_net)},
            "R2_clean_denominator": {
                "num": r2_num, "den": len(clean_rows),
                "rate": str(F(r2_num, len(clean_rows))),
                "branch": branch(F(r2_num, len(clean_rows)),
                                t4_net / 2, t4_net)},
            "R3_collapse_matched_nwalls_positive": {
                "num": r3_num, "den": len(wpos_rows),
                "rate": str(F(r3_num, len(wpos_rows))),
                "branch": branch(F(r3_num, len(wpos_rows)),
                                t4_net / 2, t4_net),
                "note": "140 build_fail nets excluded (no census W)"},
            "R4_functional_matched_sensitivity": {
                "num": r4_num, "den": len(func_rows),
                "rate": str(F(r4_num, len(func_rows))),
                "branch": branch(F(r4_num, len(func_rows)),
                                t4_net / 2, t4_net)},
        },
        "wall_level": {
            "W1_sheaf_over_functional_full": {
                "num": tot_sheaf, "den": tot_func,
                "rate": str(F(tot_sheaf, tot_func)) if tot_func else None,
                "t4_rate": str(t4_wall),
                "branch": branch(F(tot_sheaf, tot_func),
                                t4_wall / 2, t4_wall)},
            "W1_clean": {
                "num": tot_sheaf_clean, "den": tot_func_clean,
                "rate": str(F(tot_sheaf_clean, tot_func_clean)),
                "branch": branch(F(tot_sheaf_clean, tot_func_clean),
                                 t4_wall / 2, t4_wall)},
            "W2_sheaf_over_onbox_full": {
                "num": tot_sheaf, "den": tot_onbox,
                "rate": str(F(tot_sheaf, tot_onbox))},
        },
        "strata": {
            "n_all": n_all, "n_clean": len(clean_rows),
            "n_walls_positive": len(wpos_rows),
            "n_functional_positive": len(func_rows),
            "n_sheaf_nets_all": r1_num,
            "collapsed_analogs_clean": sum(
                1 for r in clean_rows if r["n_functional"] == 0),
            "no_onbox_walls_clean": sum(
                1 for r in clean_rows if r["census_n_onbox"] == 0)},
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, default=str)
    print(json.dumps(out, indent=1, default=str))
    return out


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if mode == "validate":
        _, fails = run_validate(os.path.join(
            HERE, "l137-validation.json"))
        sys.exit(1 if fails else 0)
    elif mode == "census":
        pilot = int(sys.argv[2]) if len(sys.argv) > 2 else None
        run_census(os.path.join(HERE, "l137-built-census.jsonl"),
                   os.path.join(HERE, "l137-census-summary.json"),
                   pilot_n=pilot)
    elif mode == "bars":
        run_bars(os.path.join(HERE, "l137-built-census.jsonl"),
                 TRUE_PATH, os.path.join(HERE, "l137-bars.json"))
