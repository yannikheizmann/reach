#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — H033b CROWN-class looseness probe (frozen prereg:
audits/h033b-crown-looseness/skeleton.md, commits f48511f + the dated
pre-run correction 4c56f8d, BEFORE this run). Fixed-rule CROWN
backward linear bounds on the difference network over B = [-2,2]^2:
forward IBP pre-activation intervals supply the ReLU relaxation
classes/slopes; backward symbolic linear forms in x (exact
rationals) assemble per-term lower/upper bounds; the shared-x
coefficients subtract exactly (input-level correlations tracked);
eps_CROWN = corner max of the two difference forms. Soundness bar
P-S against the IMPORTED frozen exact epsilons (never recomputed),
P1-P4 loader controls, P-import/P-class frozen-data integrity,
P-tight comparison against the frozen H033a IBP run (recorded, not a
bar), E0-CROWN identity record, P7 byte-identical determinism.
ONE process; registered run only after the smoke battery passes. A
float anywhere in a certified-value path raises (declared guard).
Exit 0 pass, 1 registered FAIL, 2 crash (preserved)."""

import json
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
F = Fraction
SWEEP = list(range(0, 11))            # b = 0..10 (frozen)
GATES = [F(1, 16), F(1, 256)]         # frozen gates
BOX = 2                               # B = [-2,2]^2 (frozen, binding)
WPH = os.path.join(ROOT, "audits", "wp-harness-protocol",
                   "results-wph.json")
WPP1 = os.path.join(ROOT, "audits", "wp-p1-shared-template",
                    "results-wpp1.json")
H033A = os.path.join(ROOT, "audits", "h033-ibp-looseness",
                     "results-h033.json")
SKELETON_COMMIT = "f48511f"
CORRECTION_COMMIT = "4c56f8d"

N_CHECKS = [0]
FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print(f"  FAIL  {msg}")
    return cond


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---- the frozen registration artifact, imported (never re-transcribed)
sys.argv = [sys.argv[0]]              # census reads argv at module level
CEN = _load("census", os.path.join(
    ROOT, "experiments", "exp-024-trained-net-scale-probe",
    "census.py"))
rp = CEN.rp


# ---- value-path guards -------------------------------------------------

def _F(x):
    """Exact coercion; a float in a value path raises (RED-verified)."""
    if isinstance(x, float):
        raise TypeError(f"float in value path: {x!r}")
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return F(x)
    raise TypeError(f"non-exact value: {x!r}")


# ---- quantization (the frozen census tie rule; HC4-pinned) --------------

def q_b(v, b):
    """floor(2^b * v + 1/2)/2^b, ties toward +inf (census rat idiom)."""
    x = _F(v) * (1 << b) + F(1, 2)
    k = x // 1
    assert k.denominator == 1
    return F(int(k), 1 << b)


def quantize_layers(frac_layers, b):
    return [([[q_b(x, b) for x in row] for row in W],
             [q_b(x, b) for x in bias]) for (W, bias) in frac_layers]


# ---- the challenger: fixed-rule CROWN on the difference network ----------
# A linear form in x = (x0, x1) is a 3-tuple (a0, a1, k) meaning
# a0*x0 + a1*x1 + k. All exact Fractions.

ZERO_FORM = (F(0), F(0), F(0))


def _scale(f, s):
    s = _F(s)
    return (f[0] * s, f[1] * s, f[2] * s)


def _add(f, g):
    return (f[0] + g[0], f[1] + g[1], f[2] + g[2])


def _lin_form_interval(row, bias, ivs):
    """Exact range of the single linear form sum_j row[j]*ivs[j] + bias
    over the interval box ivs (term-wise = exact for one linear form)."""
    lo = hi = _F(bias)
    for w, (a, b_) in zip(row, ivs):
        w = _F(w)
        t1, t2 = w * _F(a), w * _F(b_)
        lo += min(t1, t2)
        hi += max(t1, t2)
    return (lo, hi)


def _relu_enc(iv):
    """relu([lo,hi]) = [max(lo,0), max(hi,0)] (monotone => exact)."""
    lo, hi = iv
    return (max(lo, F(0)), max(hi, F(0)))


def forward_pre_intervals(layers):
    """Per hidden layer, per-unit PRE-activation intervals over B
    (exact at layer 1; sound IBP enclosures deeper — H033a's theorem)."""
    iv = [(F(-BOX), F(BOX)), (F(-BOX), F(BOX))]
    pres = []
    for (W, b) in layers[:-1]:
        pre = [_lin_form_interval(W[j], b[j], iv) for j in range(len(W))]
        pres.append(pre)
        iv = [_relu_enc(p) for p in pre]
    return pres


def _relu_form_bounds(pre_iv, z_lo_form, z_hi_form, corrupt_upper=False):
    """Linear-form (lower, upper) bounds of relu(z) given z's linear-form
    bounds and z's forward pre-activation interval [lo, hi] (skeleton
    §2 rules). hi <= 0 => exactly 0; lo >= 0 => exactly z; crossing =>
    lam = hi/(hi-lo); lower = lam*z; upper = lam*(z - lo).
    corrupt_upper=True is the declared RED corruption: the crossing
    LOWER rule used as the upper bound (unsound; smoke only)."""
    lo, hi = pre_iv
    lo, hi = _F(lo), _F(hi)
    if hi <= 0:
        return ZERO_FORM, ZERO_FORM
    if lo >= 0:
        return z_lo_form, z_hi_form
    lam = hi / (hi - lo)
    lform = _scale(z_lo_form, lam)          # lam >= 0 => lower composes
    if corrupt_upper:
        uform = _scale(z_hi_form, lam)      # RED: the lower rule as upper
    else:
        uform = _add(_scale(z_hi_form, lam),
                     (F(0), F(0), -lam * lo))
    return lform, uform


def crown_eps(layers_ref, layers_cand, corrupt_upper=False):
    """Certified UPPER bound on sup_{x in B} |f_cand - f_ref| by
    fixed-rule CROWN on the difference network (skeleton §2). Exact
    rational linear forms; returns an exact Fraction."""
    def branch_forms(layers):
        pres = forward_pre_intervals(layers)
        # layer-0 "previous units" are the input coordinates themselves
        # (exact identity forms, lower == upper):
        prev = [((F(1), F(0), F(0)), (F(1), F(0), F(0))),
                ((F(0), F(1), F(0)), (F(0), F(1), F(0)))]
        for li, (W, b) in enumerate(layers[:-1]):
            units = []
            for j in range(len(W)):
                lf = (F(0), F(0), _F(b[j]))
                uf = (F(0), F(0), _F(b[j]))
                for k in range(len(prev)):
                    w = _F(W[j][k])
                    pl, pu = prev[k]
                    if w >= 0:
                        lf = _add(lf, _scale(pl, w))
                        uf = _add(uf, _scale(pu, w))
                    else:
                        lf = _add(lf, _scale(pu, w))
                        uf = _add(uf, _scale(pl, w))
                units.append(_relu_form_bounds(
                    pres[li][j], lf, uf, corrupt_upper))
            prev = units
        W3, b3 = layers[-1]
        assert len(W3) == 1, "output layer must be 1 unit"
        lf = (F(0), F(0), _F(b3[0]))
        uf = (F(0), F(0), _F(b3[0]))
        for j in range(len(W3[0])):
            w = _F(W3[0][j])
            pl, pu = prev[j]
            if w >= 0:
                lf = _add(lf, _scale(pl, w))
                uf = _add(uf, _scale(pu, w))
            else:
                lf = _add(lf, _scale(pu, w))
                uf = _add(uf, _scale(pl, w))
        return lf, uf

    lc, uc = branch_forms(layers_cand)
    lr, ur = branch_forms(layers_ref)
    U = _add(uc, _scale(lr, F(-1)))        # upper(D) = upper(cand) - lower(ref)
    L = _add(lc, _scale(ur, F(-1)))        # lower(D) = lower(cand) - upper(ref)
    corners = [(F(-BOX), F(-BOX)), (F(-BOX), F(BOX)),
               (F(BOX), F(-BOX)), (F(BOX), F(BOX))]
    supU = max(U[0] * cx + U[1] * cy + U[2] for cx, cy in corners)
    supNegL = max(-(L[0] * cx + L[1] * cy + L[2])
                  for cx, cy in corners)
    eps = max(supU, supNegL)
    assert isinstance(eps, Fraction)
    return eps


# ---- hand cases (the WP-H §2 nets, reused verbatim) ----------------------

def hc_nets():
    A1 = rp.Net([2, 3, 1, 1], [
        ([[F(1), F(0)], [F(1), F(0)], [F(1), F(0)]],
         [F(0), F(-1), F(-2)]),
        ([[F(1), F(-2), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])                                   # HC1-A: tent on x1
    B1 = rp.Net([2, 1, 1, 1], [
        ([[F(0), F(0)]], [F(0)]),
        ([[F(0)]], [F(0)]),
        ([[F(0)]], [F(0)]),
    ])                                   # HC1-B: zero net
    A2 = rp.Net([2, 1, 1, 1], [
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])                                   # HC2-A / HC3-A: relu(x1)
    B2 = rp.Net([2, 1, 1, 1], [
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(1, 4)]),
    ])                                   # HC2-B: relu(x1) + 1/4
    B3 = rp.Net([2, 1, 1, 1], [
        ([[F(2), F(0)]], [F(0)]),
        ([[F(1, 2)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])                                   # HC3-B: relu(relu(2x1)/2)
    return A1, B1, A2, B2, B3


# exact certified errors of the HCs (frozen WP-H §2, imported as known)
HC_EXACT = {"HC1": F(1), "HC2": F(1, 4), "HC3": F(0)}
# hand-computed CROWN values (skeleton §3, frozen with the dated
# pre-run correction 4c56f8d):
#   HC1: U=1/2, L=-7/4 -> 7/4   (IBP 2; strictly tighter)
#   HC2: U=5/4, L=-3/4 -> 5/4   (IBP 9/4)
#   HC3: shared-x coefficients cancel EXACTLY -> U=(0,0,1), L=(0,0,-1)
#        -> 1  (IBP 2) — still identity-blind (exact eps is 0)
HC_CROWN = {"HC1": F(7, 4), "HC2": F(5, 4), "HC3": F(1)}


def smoke_battery():
    results = {}
    A1, B1, A2, B2, B3 = hc_nets()
    pairs = {"HC1": (A1, B1), "HC2": (A2, B2), "HC3": (A2, B3)}
    for name, (A, B) in pairs.items():
        e = crown_eps(A.layers, B.layers)
        check(e == HC_CROWN[name],
              f"{name}: eps_CROWN {e} != hand value {HC_CROWN[name]}")
        check(e >= HC_EXACT[name], f"{name}: soundness {e} < exact")
        results[name] = str(e)
    # HC4: the frozen quantization tie rule
    check(q_b(F(1, 256), 0) == 0, "HC4a")
    check(q_b(F(1, 2), 0) == 1, "HC4b (tie -> +inf)")
    check(q_b(F(-1, 2), 0) == 0, "HC4c (tie -> +inf)")
    check(q_b(F(3, 4), 1) == 1, "HC4d")
    check(q_b(F(1, 3), 1) == F(1, 2), "HC4e")
    results["HC4"] = [str(q_b(F(1, 256), 0)), str(q_b(F(1, 2), 0)),
                      str(q_b(F(-1, 2), 0)), str(q_b(F(3, 4), 1)),
                      str(q_b(F(1, 3), 1))]
    # RED-relaxation: the crossing LOWER rule used as UPPER on HC1.
    # DATED CORRECTION (smoke caught the wrong pin): the corruption
    # threads through every crossing unit in both branches -> both
    # z2 forms collapse to (0,0,1/2) -> eps = 1/4 < exact 1 — fires
    e_red = crown_eps(pairs["HC1"][0].layers, pairs["HC1"][1].layers,
                      corrupt_upper=True)
    check(e_red == F(1, 4) and e_red < HC_EXACT["HC1"],
          f"RED-relaxation: corrupted rule gave {e_red} "
          f"(want 1/4 < 1: fires)")
    results["RED_relaxation"] = str(e_red)
    # RED-float: a float weight in a value path must raise
    try:
        crown_eps([([[0.5, F(0)]], [F(0)]), ([[F(1)]], [F(0)]),
                   ([[F(1)]], [F(0)])],
                  pairs["HC2"][1].layers)
        check(False, "RED-float: float weight did not raise")
    except TypeError:
        check(True, "")
    results["RED_float"] = "raised"
    return results


# ---- corpus rebuild + loader-divergence controls (WP-H §1.1 verbatim) ----

def rebuild_corpus():
    frozen = json.load(open(os.path.join(
        ROOT, "experiments", "exp-024-trained-net-scale-probe",
        "results", "results-run3.json")))
    trained = {}
    for ti, task in enumerate(CEN.TASKS):
        X, y = CEN.make_task(task, 300, CEN.TASK_SEED[task])
        for ai, sizes in enumerate(CEN.ARCHS):
            for si in range(3):
                tag = f"{task}-a{ai}-s{si}"
                seed = 1000 + 100 * ti + 10 * ai + si
                Ws, bs = CEN.train_mlp(sizes, X, y, seed)
                net = CEN.rationalized_net(sizes, Ws, bs)
                drift = CEN.max_drift(net, Ws, bs)
                mse = float(((CEN.f_float(Ws, bs, X).ravel() - y) ** 2)
                            .mean())
                trained[tag] = {"sizes": list(sizes), "net": net,
                                "drift": drift, "mse": mse}
    random = {}
    for ai, sizes in enumerate(CEN.ARCHS):
        for si in range(3):
            tag = f"rnd-a{ai}-s{si}"
            seed = 7000 + 10 * ai + si
            net = CEN.random_net(sizes, seed)
            drift = CEN.max_drift(net, [np.array(
                [[float(x) for x in row] for row in W])
                for (W, b) in net.layers], [np.array(
                [float(x) for x in b]) for (W, b) in net.layers])
            random[tag] = {"sizes": list(sizes), "net": net,
                           "drift": drift, "mse": None}
    return frozen, trained, random


def loader_controls(frozen, trained, random):
    ft, fr = frozen["trained"], frozen["random"]
    check(set(trained.keys()) == set(ft.keys()),
          f"P1a: trained key set != frozen ({len(trained)} vs {len(ft)})")
    check(set(random.keys()) == set(fr.keys()),
          f"P1b: random key set != frozen ({len(random)} vs {len(fr)})")
    for tag, rec in trained.items():
        check(rec["sizes"] == ft[tag]["sizes"], f"P2: {tag} sizes")
        check(rec["drift"] == ft[tag]["drift_f"],
              f"P3: {tag} drift {rec['drift']!r} != frozen "
              f"{ft[tag]['drift_f']!r}")
        check(rec["drift"] <= 1.0 / 16.0, f"P3b: {tag} drift > 1/16")
        check(rec["mse"] == ft[tag]["final_mse"],
              f"P4: {tag} mse {rec['mse']!r} != frozen "
              f"{ft[tag]['final_mse']!r}")
    for tag, rec in random.items():
        check(rec["sizes"] == fr[tag]["sizes"], f"P2: {tag} sizes")
        check(rec["drift"] == fr[tag]["drift_f"],
              f"P3: {tag} drift {rec['drift']!r} != frozen "
              f"{fr[tag]['drift_f']!r}")
        check(rec["drift"] <= 1.0 / 16.0, f"P3b: {tag} drift > 1/16")


# ---- frozen-data import bars (P-import, P-class) --------------------------

def import_controls():
    wph = json.load(open(WPH))
    wpp1 = json.load(open(WPP1))
    tr = wph["trained"]
    check(len(tr) == 36, f"P-import: {len(tr)} trained keys != 36")
    for tag, r in tr.items():
        check(len(r["curve"]) == 11, f"P-import: {tag} curve len")
        for i, c in enumerate(r["curve"]):
            check(c["b"] == i, f"P-import: {tag} curve[{i}] b={c['b']}")
            e = F(c["err"])                    # must parse exact
            assert isinstance(e, Fraction)
        for g, key in ((F(1, 16), "bytes_star_1_16"),
                       (F(1, 256), "bytes_star_1_256")):
            best = None
            for c in r["curve"]:
                if F(c["err"]) <= g:
                    if best is None or c["ent_bytes"] < best:
                        best = c["ent_bytes"]
            check(best == r[key],
                  f"P-import: {tag} {key} {r[key]} != derived {best}")
    const = set(wpp1["classification"]["const_tags"])
    check(len(const) == 14, f"P-class: {len(const)} const tags != 14")
    nonconst = sorted(set(tr.keys()) - const)
    check(len(nonconst) == 22, f"P-class: {len(nonconst)} nonconst != 22")
    check(len(const) + len(nonconst) == 36 and not (const & set(nonconst)),
          "P-class: 14 + 22 partition broken")
    return wph, sorted(const), nonconst


# ---- the registered run ---------------------------------------------------

def net_params(sizes):
    h1, h2 = sizes[1], sizes[2]
    return 3 * h1 + h1 * h2 + 2 * h2 + 1


def compute_production():
    wph, const_tags, nonconst = import_controls()
    h033a = json.load(open(H033A))
    check(len(h033a["trained"]) == 36, "P-tight import: h033a key count")
    frozen, trained, random = rebuild_corpus()
    loader_controls(frozen, trained, random)

    rec = {"trained": {}}
    sound_viol = []
    e0_crown = {}
    tight_counts = {"tighter": 0, "equal": 0, "looser": 0}
    for tag in sorted(trained.keys()):
        net = trained[tag]["net"]
        frz = wph["trained"][tag]
        per_b = []
        for b in SWEEP:
            ql = quantize_layers(net.layers, b)
            eps_crown = crown_eps(net.layers, ql)
            eps_exact = F(frz["curve"][b]["err"])    # IMPORTED, frozen
            eps_ibp = F(h033a["trained"][tag]["per_b"][b]["eps_ibp"])
            if eps_crown < eps_exact:
                sound_viol.append((tag, b, str(eps_crown),
                                   str(eps_exact)))
            if eps_crown < eps_ibp:
                tight_counts["tighter"] += 1
            elif eps_crown == eps_ibp:
                tight_counts["equal"] += 1
            else:
                tight_counts["looser"] += 1
            factor = (None if eps_exact == 0
                      else str(eps_crown / eps_exact))
            per_b.append({
                "b": b,
                "eps_crown": str(eps_crown),
                "eps_exact": str(eps_exact),   # imported verbatim
                "eps_ibp": str(eps_ibp),       # imported (h033a frozen)
                "ent_bytes": frz["curve"][b]["ent_bytes"],  # imported
                "factor": factor,
                "sound": eps_crown >= eps_exact,
            })
        # E0-CROWN record: identity quantization (exact eps is 0 there)
        e0 = [per_b[b]["eps_crown"] for b in (8, 9, 10)]
        check(e0[0] == e0[1] == e0[2],
              f"E0-CROWN: {tag} eps_crown not constant across b=8,9,10")
        e0_crown[tag] = e0[0]
        # bytes*_CROWN at both gates (ent_bytes imported from row zero)
        bs_crown = {}
        min_feas = {}
        for g in GATES:
            key = f"{g.numerator}_{g.denominator}"
            best, bestb = None, None
            for c in per_b:
                if F(c["eps_crown"]) <= g:
                    if best is None or c["ent_bytes"] < best:
                        best, bestb = c["ent_bytes"], c["b"]
            bs_crown[key] = best
            min_feas[key] = bestb
        min_le8 = min(F(c["eps_crown"]) for c in per_b if c["b"] <= 8)
        penalty = (None if bs_crown["1_16"] is None
                   else bs_crown["1_16"] - frz["bytes_star_1_16"])
        rec["trained"][tag] = {
            "sizes": trained[tag]["sizes"],
            "params": net_params(trained[tag]["sizes"]),
            "per_b": per_b,
            "bytes_star_1_16": frz["bytes_star_1_16"],      # imported
            "bytes_star_1_256": frz["bytes_star_1_256"],    # imported
            "bytes_star_crown_1_16": bs_crown["1_16"],
            "bytes_star_crown_1_256": bs_crown["1_256"],
            "min_feasible_b_1_16": min_feas["1_16"],
            "min_feasible_b_1_256": min_feas["1_256"],
            "min_eps_crown_le8_1_16_gt_gate": min_le8 > F(1, 16),
            "penalty_1_16": penalty,
            "certified_constant": tag in set(const_tags),
        }

    # P-S: soundness on all 36 x 11 points
    check(not sound_viol,
          f"P-S SOUNDNESS VIOLATED: {sound_viol[:5]} "
          f"({len(sound_viol)} points)")

    # the frozen bars (skeleton §5)
    nc = [rec["trained"][t] for t in nonconst]
    imposs_count = sum(1 for r in nc if r["min_eps_crown_le8_1_16_gt_gate"])
    feas16 = [r for r in nc if r["bytes_star_crown_1_16"] is not None]
    feas256 = [r for r in nc if r["bytes_star_crown_1_256"] is not None]
    L = None
    if len(feas16) == 22:
        L = statistics.median([r["penalty_1_16"] for r in feas16])
    if imposs_count >= 12:
        verdict = "IMPOSSIBLE"
    elif len(feas16) == 22 and L is not None and L <= 2:
        verdict = "SCALES"
    else:
        verdict = "MIXED"
    e0_zero = sum(1 for t in sorted(e0_crown)
                  if F(e0_crown[t]) == 0)
    rec["bars"] = {
        "P_S": {"n_points": 36 * 11, "violations": len(sound_viol),
                "verdict": "PASS" if not sound_viol else "KILL"},
        "E0_CROWN": {"n_nets_eps_zero_at_identity": e0_zero,
                     "max_eps_at_identity": str(max(
                         (F(v) for v in e0_crown.values()),
                         default=F(0)))},
        "P_tight": tight_counts,
        "L_1_16": L,
        "n_feasible_1_16_of_22": len(feas16),
        "n_feasible_1_256_of_22": len(feas256),
        "imposs_count_le8_1_16_of_22": imposs_count,
        "verdict_1_16": verdict,
        "nonconstant_tags": nonconst,
        "constant_tags": const_tags,
    }
    return rec


def writer(rec, meta):
    """Serialize with type asserts: every eps string must be an exact
    Fraction string (K3-style writer assert)."""
    for tag, r in rec["trained"].items():
        for c in r["per_b"]:
            e = F(c["eps_crown"])
            assert isinstance(e, Fraction)
            assert c["eps_crown"] == str(e)
            x = F(c["eps_exact"])
            assert c["eps_exact"] == str(x)
            y = F(c["eps_ibp"])
            assert c["eps_ibp"] == str(y)
    out = {"meta": meta}
    out.update(rec)
    return json.dumps(out, indent=1, sort_keys=True)


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                            text=True).stdout.strip()
    print(f"H033b CROWN looseness executor — start {date0}")
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")

    print("SMOKE BATTERY")
    s1 = smoke_battery()
    s2 = smoke_battery()
    d1 = json.dumps(s1, sort_keys=True)
    d2 = json.dumps(s2, sort_keys=True)
    check(d1 == d2, "smoke determinism: battery not byte-identical")
    print(f"smoke done: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    print(f"smoke results: {d1}")
    if FAILS:
        print("SMOKE FAILED — registered run NOT performed")
        sys.exit(1)

    print("REGISTERED RUN")
    rec1 = compute_production()
    ser1 = writer(rec1, {})
    print("determinism pass 2 ...")
    rec2 = compute_production()
    ser2 = writer(rec2, {})
    check(ser1 == ser2, "P7: production not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {
        "start_date": date0, "end_date": date1,
        "wall_sec": round(time.time() - t0, 1),
        "checks": N_CHECKS[0], "fails": len(FAILS),
        "sweep": SWEEP, "box": "[-2,2]^2",
        "gates": ["1/16", "1/256"],
        "skeleton_commit": SKELETON_COMMIT,
        "correction_commit": CORRECTION_COMMIT,
        "challenger": "fixed-rule CROWN (no slope optimization)",
        "smoke": s1,
    }
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-h033b.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    b = rec1["bars"]
    print(f"P-S soundness: {b['P_S']['verdict']} "
          f"({b['P_S']['violations']} violations / {b['P_S']['n_points']})")
    print(f"E0-CROWN: eps_CROWN = 0 at identity on "
          f"{b['E0_CROWN']['n_nets_eps_zero_at_identity']}/36 nets; "
          f"max {b['E0_CROWN']['max_eps_at_identity']}")
    print(f"P-tight (CROWN vs IBP, 396 points): {b['P_tight']}")
    print(f"1/16 gate: feasible on {b['n_feasible_1_16_of_22']}/22 "
          f"nonconstant; infeasible at ALL b<=8 on "
          f"{b['imposs_count_le8_1_16_of_22']}/22")
    print(f"1/256 gate: feasible on {b['n_feasible_1_256_of_22']}/22 "
          f"nonconstant")
    print(f"L (median penalty over 22): {b['L_1_16']}")
    print(f"VERDICT @1/16: {b['verdict_1_16']}")
    print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
    print(f"end {date1}  wall {time.time() - t0:.1f}s")
    if FAILS:
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        crash = traceback.format_exc()
        print(crash)
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(crash)
        sys.exit(2)
