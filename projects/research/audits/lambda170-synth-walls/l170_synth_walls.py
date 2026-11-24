#!/usr/bin/env python3
"""λ170 (unit 186) — C-4 SYNTH-WALLS executor: λ166's walk-vs-enumeration
replacement-ratio ladder extended beyond the corpus ceiling (W=8) into
W ∈ {9..12} via the DECLARED synthetic-wall cohort.

PREREGISTRATION: report.md in this directory (frozen at commit 9104ca2,
pushed BEFORE this implementation existed). Bars (§2, VERBATIM), the
bar-reading operationalization incl. the pre-committed graded middle
(§2.1), falsifiers F1 (the two-leg control, §3) / F2 (the tiers, §5) /
F3 (the ENUM_GUARD sentinel, §3), the per-net design (§4), the plan
(§5), the negative bar (§7) and the mandatory credits (§8) are all frozen
there. This file implements exactly that prereg.

MACHINERY PROVENANCE (importlib-direct, sha-pinned, asserted at load;
NEVER reimplemented — prereg §1.3 P3):
  - l157_derive_skip.py: the incremental walk machinery + the copied
    λ135 baseline with the F3 ENUM_GUARD sentinel + the CF op counter +
    ser1_bytes_SC1/parse_stream/build_stream + make_queries/eval_S +
    struct_divergences + the batteries.
  - l153_regimeuniverse.py: solve_pinned (the C-RANK resolution block).
  - sc1_machinery.py + walls_path.py: the SC1 form machinery + the
    pre-table walls route (walls_path == reps.build walls+M, pinned
    28/28 + 4/4 at L0, prereg §1.3 P4a).
  - run_fc1.py: the generator, copied with the THREE declared constant
    changes (prereg §1.2: %13-6 grid, [2,3,2,1], general nonzero W1).

THE COUNTED PIPELINE (F3 scope, prereg §3): l157.derive_skip only. The
λ135-baseline enumeration (plain + CF per-phase) runs OUTSIDE it, in
battery context, ENUM_GUARD-counted (expected exactly 2 cells_of calls
per net).

STAGES (prereg §5): control (F1 LEG-1, 28 primaries, byte-exact vs the
frozen λ157 columns — any divergence = KILL, the probe STOPS) | pilot
(the first cohort net per band, full battery, the F2 tier decision) |
full (the remaining cohort nets per the fired tier) | det (2-net
determinism byte-match).

EXACTNESS: exact Fractions everywhere in values, structure, ratios and
bar comparisons; zero floating arithmetic in any decision path. Floats
ONLY in the timing records.

probe_pair87.py NEVER imported; l78-fg-p1-verify2.py NEVER imported.
"""
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")
L126 = os.path.join(ROOT, "audits", "lambda126-canon-eval")
L153D = os.path.join(ROOT, "audits", "lambda153-regime-universe")
L157D = os.path.join(ROOT, "audits", "lambda157-derive-skip")
L112D = os.path.join(ROOT, "audits", "lambda112-bytes-sc1-census")

PINS = {
    os.path.join(E028, "run_fc1.py"):
        "a1e7fffbc4d15c6336070dca001c7d9f9bb11b7c2661938ee23bcd204c8152be",
    os.path.join(L126, "sc1_machinery.py"):
        "e33a2140e6eceb904e7e9d16200ac30218a6ca76b517572374c14d37b07f7ead",
    os.path.join(L126, "walls_path.py"):
        "6049eb5af5b6d285172f4a651146a5bafdb66f2863f74c8cfb10c2c909bfd0b4",
    os.path.join(L153D, "l153_regimeuniverse.py"):
        "d223bcf2e1d152e76f54e1c3fcc34800fd49622497217932da60dfa318ca23bb",
    os.path.join(L157D, "l157_derive_skip.py"):
        "41ba22c0cb66cc003b52a0022f3bcc288b37ccdf17df21ddeef5cda53b393f38",
    os.path.join(L112D, "results-l112.json"):
        "c47864c778a97f1739d5c706ffcb3fc86f42d1c3a7515c94769c5b09915d1105",
    os.path.join(L157D, "results-l157.json"):
        "da0f042cf2714abef59c68b6aee03b7f52d25c1e397f7df6256303fa0bc5e651",
    os.path.join(ROOT, "audits", "lambda135-s-form", "results-l135.json"):
        "24f6b6fbf1bc69e8bca2c7677b593bf9170839b36221dfcb94bbdd09454ab1f4",
    os.path.join(ROOT, "audits", "lambda166-walk-scale",
                 "results-l166.json"):
        "523f16f97b5c41dc1f7839897d869a9dc975f8ae1e90c3f6dc0cb37598a54609",
}


def sha_check(path):
    import hashlib
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if PINS[path] != h:
        raise SystemExit("SHA256 PIN MISMATCH for %s: %s" % (path, h))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


for p in PINS:
    sha_check(p)

sm = _load("sc1_machinery", os.path.join(L126, "sc1_machinery.py"))
sys.modules["sc1_machinery"] = sm
rp = sm.reps.rp
fc1 = _load("fc1_l170", os.path.join(E028, "run_fc1.py"))
reps = fc1.reps                        # l157's own route (l157 l.85-86)
wp = _load("wp_l170", os.path.join(L126, "walls_path.py"))
l153 = _load("l153_l170", os.path.join(L153D, "l153_regimeuniverse.py"))
l157 = _load("l157_l170", os.path.join(L157D, "l157_derive_skip.py"))
for attr in ("ser1_bytes_SC1", "parse_stream", "reconstruct_gens",
             "make_f_stream", "gen_battery", "derive_skip",
             "derive_structure", "build_stream", "make_queries", "eval_S",
             "struct_divergences", "cons_for", "box_cons", "cnt_reset",
             "cnt_snap", "ops_reset", "ops_snap", "CF", "cfify", "uncf",
             "uncf_struct", "ENUM_GUARD", "R112", "hinge_battery",
             "poly_battery"):
    assert hasattr(l157, attr), "l157 incomplete after SystemExit guard: %s" % attr
R157 = {r["net"]: r for r in json.load(
    open(os.path.join(L157D, "results-l157.json")))["records"]}
PRIMARY_KS = [k for k in range(1, 31) if k not in (13, 28)]   # P4c
assert len(PRIMARY_KS) == 28

# ---------------- the frozen comparison bands (prereg §1.3 P1) ----------
W8_MIN = F(662, 121339)
W8_MEDIAN = F(4491, 379903)
W8_MAX = F(4657, 334843)

# ---------------- the frozen cohort (prereg §1.3 P5) ---------------------
COHORT = {9: [8, 12, 14, 19], 10: [15, 43, 55, 60],
          11: [6, 20, 22, 39], 12: [3, 30, 57, 61]}
_pin3 = json.load(open(os.path.join(HERE, "l170-pin3.json")))
assert {int(w): ks for w, ks in _pin3["cohort"].items()} == COHORT, \
    "cohort pin violated: l170-pin3.json != the preregistered membership"
COHORT_META = _pin3["cohort_meta"]

# ---------------- the L0 spend ledger (prereg §6) ------------------------
_bring = json.load(open(os.path.join(HERE, "l170-bringup.json")))
_p2 = json.load(open(os.path.join(HERE, "l170-pin2.json")))
L0_SPENT = (_bring["cpu_sec"] + _p2["summary"]["cpu_sec"]
            + _pin3["cpu_sec"])

F2_TRIGGER_T0 = 810.0     # prereg §5 tiers (CPU-s, projected lane total)
F2_TRIGGER_T12 = 870.0
HARD_CEILING = 900.0

M_BOX = F(4)              # the declared census box (prereg §1.3 P9)


# ---------------- the census on-box convention (base_rate_census ----------
# l.199-234, read-only provenance; verbatim as pinned) ----------------------
def clip_interval(alpha, beta, lo, hi):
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


# ---------------- the declared synthetic generation route ----------------
# (prereg §1.2: the THREE declared constant changes on the pinned
# run_fc1.random_net copy; all else verbatim) ------------------------------
ARCH = [2, 3, 2, 1]


def rval_small(g):
    """The declared grid expression (random_net's rval: %25-12 -> %13-6)."""
    return F(next(g) % 13 - 6, 6)


def synth_net(k, arch=ARCH):
    """The declared synthetic net draw, seed convention verbatim from
    run_fc1.random_net (lcg_stream(1000*k+7), one stream per net)."""
    g = fc1.lcg_stream(1000 * k + 7)

    def rval():
        return rval_small(g)

    def nonzero():
        v = rval()
        while v == 0:
            v = rval()
        return v

    n1, n2 = arch[1], arch[2]
    W1 = [[nonzero(), nonzero()] for _ in range(n1)]
    b1 = [rval() for _ in range(n1)]
    W2 = [[nonzero() for _ in range(n1)] for _ in range(n2)]
    b2 = [rval() for _ in range(n2)]
    outw = [nonzero() for _ in range(n2)]
    net = rp.Net(list(arch), [
        (W1, b1),
        (W2, b2),
        ([list(outw)], [F(0)]),
    ])
    pars = {"W1": [[str(x) for x in r] for r in W1],
            "b1": [str(x) for x in b1],
            "W2": [[str(x) for x in r] for r in W2],
            "b2": [str(x) for x in b2],
            "outw": [str(x) for x in outw]}
    return net, pars


def walls_and_box(net):
    """λ126's walls-path (== reps.build walls+M, pinned P4a) + the census
    on-box filter at M=4 (prereg §1.3 P9)."""
    wpd = wp.build_walls_path(net)
    walls = [tuple(F(v) for v in w) for w in wpd["walls"]]
    onbox = [w for w in walls if seg_of_line(w) is not None]
    return walls, onbox, wpd["M"]


# ---------------- the declared form builder ------------------------------
# λ153's build_form_corpus text with the TWO declared adaptations
# (fnet := the net's forward eval; walls := the on-box list at M=4) —
# the text frozen in the committed L0 pins, byte-identical here.
def build_form_synth(net, walls, M):
    n = len(walls)
    import itertools as _it
    for i, j in _it.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        cr = a1 * b2 - a2 * b1
        if cr == 0:
            same = (a1 * c2 == a2 * c1) and (b1 * c2 == b2 * c1)
            assert not same, "geometric-duplicate walls (V7b, F1-class)"
    cand = {}
    for i, j in _it.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = ((-c1) * b2 - b1 * (-c2)) / det
        y = (a1 * (-c2) - (-c1) * a2) / det
        if abs(x) <= M and abs(y) <= M:
            cand.setdefault((x, y), set()).update([i, j])
    flats = []
    for (pt, ks0) in cand.items():
        full = {i for i in range(n)
                if walls[i][0] * pt[0] + walls[i][1] * pt[1]
                + walls[i][2] == 0}
        if len(full) >= 3:
            flats.append((pt, sorted(full)))
    flats.sort(key=lambda t: (t[0][0], t[0][1], t[1]))
    flat_data, gens, flat_meta = [], [], []
    for (pt, ks) in flats:
        sub_lines = [walls[i] for i in ks]
        det_ok = sm.verify_rule_determinism(sub_lines, pt)
        assert det_ok, "rule not deterministic at %s" % (pt,)
        gl, flags, _ = sm.sc1_gens_for_flat(sub_lines, pt)
        flat_data.append((pt, ks, gl))
        gens.extend(gl)
        flat_meta.append({"pt": [str(pt[0]), str(pt[1])],
                           "lines": ks, "flags": flags})
    delta = len(gens)
    dimb = 3 + n + delta
    pts = sm.cell_constraint_pts(walls, sm.box_cons(M))
    basis = sm.hinge_fns(walls) + [g["fn"] for g in gens]
    fnet = (lambda x, y, net=net: reps.net_eval(net, (x, y)))
    cons, rk, coeffs, neq = sm.solve_exact(basis, fnet, pts)
    zeroed = []
    while (not cons) or any(c is None for c in coeffs):
        unresolved = [i for i, c in enumerate(coeffs) if c is None]
        pick = None
        for i in unresolved:
            if i >= 3 + n:
                pick = i
                break
        if pick is None:
            for i in unresolved:
                if 3 <= i < 3 + n:
                    pick = i
                    break
        if pick is None or not cons:
            raise AssertionError(
                "V2b inconsistent (cons=%s, unresolved=%s) — F1-class"
                % (cons, unresolved))
        zeroed.append(pick)
        rows = []
        for q in pts:
            rows.append([bf(*q) for bf in basis] + [fnet(*q)])
        for z in zeroed:
            row = [F(0)] * (dimb + 1)
            row[z] = F(1)
            rows.append(row)
        cons, rk, coeffs, neq = l153.solve_pinned(rows, dimb)
    assert all(c is not None for c in coeffs), "coeffs unresolved after C-RANK"
    mism = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            rhs = sum(c * bf(px, py) for c, bf in zip(coeffs, basis))
            if fnet(px, py) != rhs:
                mism += 1
    assert mism == 0, "%d V2c mismatches (KILL)" % mism
    ser_gens = []
    gi = 0
    for (pt, ks, gl) in flat_data:
        for g in gl:
            sg = sm.serialize_gen(g, ks, walls, coeffs[3 + n + gi])
            sg["flat_pt"] = [str(pt[0]), str(pt[1])]
            ser_gens.append(sg)
            gi += 1
    form = {"M": M, "walls": walls, "affine": tuple(coeffs[0:3]),
            "hinges": list(coeffs[3:3 + n]), "gens": ser_gens}
    meta = {"n_walls": n, "n_flats": len(flats), "delta": delta,
            "n_solve_pts": neq, "rank_zeroed_cols": zeroed,
            "flats_meta": flat_meta,
            "kge4_any": any(fm["flags"]["kge4"] for fm in flat_meta),
            "rescaled_any": any(fm["flags"]["rescaled"] for fm in flat_meta)}
    return form, meta


def _tot(d):
    return d["mul"] + d["add"] + d["cmp"] + d["div"]


def median_exact(xs):
    """Exact median (λ135's median_frac convention; prereg §2.1)."""
    s = sorted(xs)
    n = len(s)
    if n % 2:
        return F(s[n // 2])
    return (F(s[n // 2 - 1]) + F(s[n // 2])) / 2


# ---------------- F1 LEG-1: the control (prereg §3) -----------------------
def control_net(k):
    """The UNCHANGED generator re-run for one frozen primary, through
    l157's own stream route + derive_skip; the columns compared
    byte-exactly vs the frozen results-l157.json record."""
    nid = "rand%02d" % k
    t0 = time.time()
    c0 = time.process_time()
    out = {"k": k, "nid": nid}
    net = fc1.random_net(k)[0]
    rep = reps.build(net)
    M = rep["M"]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    rec112 = l157.R112[nid]
    srec = l157.build_stream(nid, rec112, walls, M)   # asserts bytes_SC1
    st = l157.parse_stream(srec["s"])                # D1
    assert st["walls"] == walls
    P = l157.derive_skip(st, wrap=False)
    C = l157.derive_skip(st, wrap=True)
    assert C["wmeta"] == P["wmeta"], "control: plain/CF walk-meta divergence"
    assert not l157.struct_divergences(l157.uncf_struct(C["struct"]),
                                      P["struct"]), \
        "control: plain/CF struct divergence"
    fr = R157[nid]
    diffs = []

    def cmp(name, got, want):
        if got != want:
            diffs.append({"field": name, "got": str(got)[:200],
                          "want": str(want)[:200]})
    cmp("n_walls", len(st["walls"]), fr["n_walls"])
    cmp("n_flats", len(st["entries"]), fr["n_flats"])
    cmp("n_cells", len(P["cells"]), fr["n_cells"])
    cmp("walk_meta", P["wmeta"], fr["walk_meta"])
    cmp("verify_points", P["n_vpts"], fr["verify_points"])
    for p in ("d2_gens", "walk", "pieces", "verify", "assembly"):
        cmp("phase_cnt_%s" % p, C["phases"][p]["cnt"],
            fr["derive_skip_phases"][p])
        cmp("phase_total_%s" % p, _tot(C["phases"][p]["cnt"]),
            fr["derive_skip_phase_totals"][p])
    cmp("phase_cnt_assembly_ride",
        _tot(C["phases"]["assembly_ride"]["cnt"]),
        fr["assembly_ride_ops"])
    cmp("verify_fstr_build",
        C["phases"]["verify"].get("fstr_build"),
        fr.get("verify_fstr_build"))
    cmp("verify_fstr_share",
        C["phases"]["verify"].get("fstr_share"),
        fr.get("verify_fstr_share"))
    for p in ("walk", "pieces", "verify"):
        cmp("site_%s" % p, P["phases"][p]["site"], fr["site_phases"][p])
    cmp("derive_skip_ops_total", C["phases"]["derive_skip_ops_total"],
        fr["derive_skip_ops_total"])
    out.update({"match": len(diffs) == 0, "diffs": diffs,
                "n_cells": len(P["cells"]),
                "times_sec": {"total": time.time() - t0,
                              "cpu": time.process_time() - c0}})
    return out


# ---------------- the per-net synthetic battery (prereg §4) ---------------
def process_synth_net(k):
    nid = "syn%04d" % k
    t_net0 = time.time()
    c0 = time.process_time()
    out = {"k": k, "nid": nid}
    # ---- 1. form (the declared synthetic route, uncounted substrate) ---
    net, pars = synth_net(k)
    walls_all, onbox, Mcert = walls_and_box(net)
    out["n_walls_total"] = len(walls_all)
    out["n_walls"] = len(onbox)               # the registered W (P9)
    out["cert_M"] = str(Mcert)
    meta_pin = COHORT_META[str(k)]
    assert out["n_walls"] == meta_pin["n_walls_onbox"], "band drift vs pin3"
    form, meta = build_form_synth(net, onbox, M_BOX)
    assert meta["delta"] == meta["n_flats"] and not meta["kge4_any"], \
        "stream convention violated vs pin3"
    entries = []
    for fm, sg in zip(meta["flats_meta"], form["gens"]):
        ks = tuple(sorted(fm["lines"]))
        assert tuple(sorted(sg["sub_walls"])) == ks, \
            "gen sub-triple != flat's sorted line triple"
        entries.append((ks[0], ks[1], ks[2], sg["beta"]))
    b1, s = l157.ser1_bytes_SC1(nid, M_BOX, onbox, tuple(form["affine"]),
                                list(form["hinges"]), entries)
    assert b1 == meta_pin["bytes_SC1"], \
        "bytes_SC1 drift vs the frozen pin3 substrate record"
    st = l157.parse_stream(s)                              # D1
    assert st["walls"] == onbox                            # R1 roundtrip
    assert st["aff"] == list(form["affine"])
    assert st["hinges"] == list(form["hinges"])
    assert st["M"] == M_BOX
    out.update({"n_flats": len(st["entries"]),
                "rank_zeroed_cols": meta["rank_zeroed_cols"],
                "rescaled_any": meta["rescaled_any"]})
    # ---- 2. G0-class + GEN battery (uncounted) --------------------------
    gens0, gp0 = l157.reconstruct_gens(st)
    fstr0 = l157.make_f_stream(st, gens0)
    mism0 = 0
    for i in range(9):
        for j in range(9):
            px = M_BOX * F(i - 4, 4)
            py = M_BOX * F(j - 4, 4)
            if fstr0(px, py) != reps.net_eval(net, (px, py)):
                mism0 += 1
    assert mism0 == 0, "G0: stream expansion != net_eval on the 9x9 sweep"
    l157.gen_battery(st, gens0, gp0)
    # ---- 3. the counted pipeline (F3 sentinel snapshotted around it) ----
    g0 = l157.ENUM_GUARD["cells_of_calls"]
    t0 = time.time()
    Pw = l157.derive_skip(st, wrap=False)
    t_plain = time.time() - t0
    t0 = time.time()
    Cw = l157.derive_skip(st, wrap=True)
    t_cf = time.time() - t0
    assert Cw["wmeta"] == Pw["wmeta"], "plain/CF walk-meta divergence"
    assert l157.ENUM_GUARD["cells_of_calls"] == g0, \
        "F3 VIOLATION: 2^n sign-combo enumeration fired inside the " \
        "counted incremental pipeline"
    n_walls = len(st["walls"])
    n_final = len(Pw["cells"])
    assert Pw["wmeta"]["created"] <= 1 + n_walls * n_final, \
        "F3: polynomiality bound violated (created > 1+n_walls*n_final)"
    assert not l157.struct_divergences(l157.uncf_struct(Cw["struct"]),
                                       Pw["struct"]), \
        "plain/CF struct divergence (F2-grade)"
    # ---- 4. the λ135-baseline enumeration (battery context) -------------
    t0 = time.time()
    struct135, gens135, fstr135, n_combos = l157.derive_structure(st)
    t_base_plain = time.time() - t0
    stc = {"nid": st["nid"], "M": l157.CF(st["M"]),
           "walls": l157.cfify(st["walls"]),
           "aff": l157.cfify(st["aff"]),
           "hinges": l157.cfify(st["hinges"]),
           "entries": [(i, j, m, l157.CF(b))
                       for (i, j, m, b) in st["entries"]]}
    t0 = time.time()
    l157.cnt_reset()
    gens_c, _gparams_c = l157.reconstruct_gens(stc)
    d2 = l157.cnt_snap()
    l157.cnt_reset()
    combos_c = l157.enumerate_cells(stc)
    d4 = l157.cnt_snap()
    l157.cnt_reset()
    cells_c = l157.fit_terms(stc, l157.make_f_stream(stc, gens_c),
                             combos_c)
    d5 = l157.cnt_snap()
    l157.cnt_reset()
    struct_cf = l157.build_structure(cells_c, stc["M"])
    d6 = l157.cnt_snap()
    t_base_cf = time.time() - t0
    n_batt_calls = l157.ENUM_GUARD["cells_of_calls"] - g0
    assert n_batt_calls == 2, \
        "battery cells_of calls = %d (expected 2: plain + CF baseline)" \
        % n_batt_calls
    assert not l157.struct_divergences(l157.uncf_struct(struct_cf),
                                       struct135), \
        "baseline CF/plain struct divergence (F2-grade)"
    # ---- 5. PI per net (the F1-class KILL-bar; net-local, in-lane) ------
    div = l157.struct_divergences(Pw["struct"], struct135)
    pi_clean = (len(div) == 0)
    if pi_clean:
        assert n_final == n_combos, "PI (a): walked count != enumerated"
        for cell, cb in zip(Pw["walked"], Pw["cells"]):
            ref = [((-A, -B), C_) for (A, B, C_)
                   in l157.cons_for(st["walls"], cell["combo"],
                                    l157.box_cons(st["M"]))]
            assert cb["cons"] == ref, "W3: walked cons != cons_for"
        l157.hinge_battery(st, Pw["walked"])
        l157.poly_battery(Pw["cells"], Pw["polys"])
    # ---- 6. the declared query set (λ115 machinery over the ENUMERATED
    #         baseline cells; prereg §1.3 P8) ------------------------------
    Q, qmeta = l157.make_queries(struct135["cells"], M_BOX)
    # ---- 7. PI (e): per-query ops equality, walk vs enum, in-lane -------
    zero = F(0)
    perq_W = []
    perq_E = []
    mism_S = 0
    for (x1, x2) in Q:
        l157.ops_reset()
        l157.eval_S(Pw["struct"], x1, x2, zero)
        perq_W.append(list(l157.ops_snap()))
        l157.ops_reset()
        l157.eval_S(struct135, x1, x2, zero)
        perq_E.append(list(l157.ops_snap()))
        if l157.eval_S(Pw["struct"], x1, x2, zero)[0] \
                != reps.net_eval(net, (x1, x2)):
            mism_S += 1
    ops_equal = (perq_W == perq_E)
    if pi_clean:
        assert ops_equal, "PI (e): per-query ops walk != enum"
    # ---- 8. G1-class (vs the direct forward pass) + G1.2 + G1.3 ---------
    assert mism_S == 0, "G1: derived eval != net_eval"
    cf_struct = {"bs": Cw["struct"]["bs"],
                 "slabs": Cw["struct"]["slabs"],
                 "trap": Cw["struct"]["trap"],
                 "cells": Cw["struct"]["cells"]}
    cf_zero = l157.CF(0)
    dual_bad = 0
    for qi, (x1, x2) in enumerate(Q):
        cx1 = l157.CF(x1)
        cx2 = l157.CF(x2)
        l157.cnt_reset()
        l157.ops_reset()
        val = l157.eval_S(cf_struct, cx1, cx2, cf_zero)
        arith = (l157.CNT["mul"], l157.CNT["add"], l157.CNT["cmp"])
        if l157.ops_snap() != arith:
            dual_bad += 1
        if l157.uncf(val)[0] != reps.net_eval(net, (x1, x2)):
            dual_bad += 1
    assert dual_bad == 0, "G1.2: dual-counter or value disagreement"
    red_cells = [{"cons": c["cons"], "combo": c["combo"],
                  "term": ((c["term"][0][0], c["term"][0][1]),
                           c["term"][1] + 1)} for c in Pw["cells"]]
    struct_red = dict(Pw["struct"])
    struct_red["cells"] = red_cells
    mism_red = 0
    for (x1, x2) in Q:
        if l157.eval_S(struct_red, x1, x2, zero)[0] \
                != reps.net_eval(net, (x1, x2)):
            mism_red += 1
    assert mism_red == len(Q), "G1.3 red: corruption NOT detected"
    # ---- 9. the measured columns + r + the census (the datum) -----------
    walk_ops = _tot(Cw["phases"]["walk"]["cnt"])
    d4_ops = _tot(d4)
    r = F(walk_ops) / F(d4_ops)
    skip_total = Cw["phases"]["derive_skip_ops_total"]
    asm = _tot(Cw["phases"]["assembly"]["cnt"])
    out.update({
        "n_cells": n_final, "n_combos_enum": n_combos,
        "combo_grid": 2 ** n_walls,
        "density_exact": str(F(n_final, 2 ** n_walls)),
        "walk_meta": Pw["wmeta"], "verify_points": Pw["n_vpts"],
        "derive_skip_phases": {p: Cw["phases"][p]["cnt"]
                               for p in ("d2_gens", "walk", "pieces",
                                         "verify", "assembly")},
        "derive_skip_phase_totals": {
            p: _tot(Cw["phases"][p]["cnt"])
            for p in ("d2_gens", "walk", "pieces", "verify", "assembly")},
        "assembly_ride_ops": _tot(Cw["phases"]["assembly_ride"]["cnt"]),
        "derive_skip_ops_total": skip_total,
        "baseline_phases": {"d2_gens": d2, "d4_cells": d4,
                            "d5_fits": d5, "d6_structure": d6},
        "baseline_phase_totals": {"d2_gens": _tot(d2), "d4_cells": d4_ops,
                                  "d5_fits": _tot(d5),
                                  "d6_structure": _tot(d6)},
        "assembly_share_exact": str(F(asm) / F(skip_total)),
        "walk_ops": walk_ops, "d4_baseline_ops": d4_ops,
        "r_exact": str(r), "r_num": r.numerator, "r_den": r.denominator,
        "enum_guard_pipeline_calls": 0,
        "battery_cells_of_calls": n_batt_calls,
        "pi_clean": pi_clean, "pi_divergences": div,
        "g1": {"mism_S": mism_S, "n_query": len(Q), "dual_bad": dual_bad,
               "red_fired": mism_red, "green": 0},
        "q_counts": qmeta,
        "times_sec": {"plain": t_plain, "cf": t_cf,
                      "baseline_plain": t_base_plain,
                      "baseline_cf": t_base_cf,
                      "cpu": time.process_time() - c0,
                      "total": time.time() - t_net0},
    })
    if not pi_clean:
        out["status"] = "KILL_F1_PRODUCT_IDENTITY"
    else:
        out["status"] = "OK"
    return out


def run_nets(ks, label, battery):
    recs = []
    cpu0 = time.process_time()
    for i, k in enumerate(ks):
        t0 = time.time()
        try:
            r = battery(k)
        except AssertionError as exc:
            r = {"k": k, "nid": "syn%04d" % k,
                 "status": "DESCOPE: %s" % (exc,),
                 "times_sec": {"total": time.time() - t0,
                               "cpu": time.process_time() - c0}}
        except Exception as exc:
            r = {"k": k, "nid": "syn%04d" % k,
                 "status": "ERROR: %r" % (exc,),
                 "times_sec": {"total": time.time() - t0,
                               "cpu": time.process_time() - c0}}
        recs.append(r)
        if battery is process_synth_net:
            print("[%s] %d/%d k=%d: %s band=%s cells=%s walk=%s d4=%s r=%s"
                  " (%.1fs cpu)" % (label, i + 1, len(ks), k,
                                   r.get("status"), r.get("n_walls"),
                                   r.get("n_cells"), r.get("walk_ops"),
                                   r.get("d4_baseline_ops"),
                                   r.get("r_exact"),
                                   r["times_sec"]["cpu"]), flush=True)
        else:
            print("[%s] %d/%d %s: match=%s (%.1fs cpu)"
                  % (label, i + 1, len(ks), r["nid"], r["match"],
                     r["times_sec"]["cpu"]), flush=True)
    return recs, time.process_time() - cpu0


def strip_timing(rec):
    out = dict(rec)
    out.pop("times_sec", None)
    return out


def write_atomic(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True, default=str)
        fh.write("\n")
    os.replace(tmp, path)


def f2_tier(projected):
    """The prereg §5 F2 tiers (pre-committed, mechanical)."""
    if projected <= F2_TRIGGER_T0:
        return "T0", 4
    if projected <= F2_TRIGGER_T12:
        return "T1", 3
    return "T2", 2       # T3 handled by the caller if 2/band still fails


def project_total(spent, control_cpu, pilot_cpu, band_means, remaining,
                  det_est):
    # conservative default for an unpriced band (a descoped pilot net):
    # price it at the max of the measured band means
    default = max(band_means.values()) if band_means else 0.0
    return (spent + control_cpu + pilot_cpu
            + sum(band_means.get(w, default) * n
                  for w, n in remaining.items())
            + det_est)


def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    # ---------------- CONTROL (F1 LEG-1; before ANY cohort measurement) --
    if stage in ("control", "all"):
        recs, cpu = run_nets(PRIMARY_KS, "control", control_net)
        n_match = sum(1 for r in recs if r["match"])
        write_atomic(os.path.join(HERE, "l170-control.json"),
                     {"records": recs, "n_primaries": len(recs),
                      "n_match": n_match, "f1_fired": n_match != 28,
                      "cpu_sec": cpu})
        print("control done: %d/28 byte-exact, %.1f cpu-s"
              % (n_match, cpu), flush=True)
        if n_match != 28:
            print("F1 KILL: the control diverges from the frozen λ157 "
                  "columns — the probe STOPS (prereg §3).", flush=True)
            return
        if stage == "control":
            return
    # ---------------- PILOT ------------------------------------------------
    if stage in ("pilot", "all"):
        ctrl = json.load(open(os.path.join(HERE, "l170-control.json")))
        control_cpu = ctrl["cpu_sec"]
        pilot_ks = [COHORT[w][0] for w in (9, 10, 11, 12)]
        recs, pilot_cpu = run_nets(pilot_ks, "pilot", process_synth_net)
        by_band = {}
        for r in recs:
            if r.get("status") == "OK":
                by_band.setdefault(r["n_walls"], []).append(
                    r["times_sec"]["cpu"])
        band_means = {w: sum(v) / len(v) for w, v in by_band.items()}
        w12_mean = band_means.get(12, 0.0)
        det_est = 2 * w12_mean
        spent = L0_SPENT + control_cpu + pilot_cpu
        for tier, per_band in (("T0", 4), ("T1", 3), ("T2", 2), ("T3", 1)):
            remaining = {w: max(0, min(per_band, len(COHORT[w])) - 1)
                         for w in (9, 10, 11, 12)}
            remaining = {w: n for w, n in remaining.items() if n > 0}
            proj = project_total(L0_SPENT, control_cpu, pilot_cpu,
                                 band_means, remaining, det_est)
            print("[F2] tier %s (n/band=%d): projected lane total %.1f "
                  "CPU-s" % (tier, per_band, proj), flush=True)
            if proj <= F2_TRIGGER_T0 or tier == "T3":
                break
            if tier in ("T1", "T2") and proj <= F2_TRIGGER_T12:
                break
        fired = tier != "T0"
        write_atomic(os.path.join(HERE, "l170-pilot.json"),
                     {"records": recs, "pilot_ks": pilot_ks,
                      "pilot_cpu_sec": pilot_cpu,
                      "band_means_cpu_sec": band_means,
                      "l0_spent_cpu_sec": L0_SPENT,
                      "control_cpu_sec": control_cpu,
                      "projected_total_cpu_sec": proj,
                      "f2_tier": tier, "f2_per_band": per_band,
                      "f2_fired": fired})
        print("pilot done: %.1f cpu-s; F2 tier %s (%s)"
              % (pilot_cpu, tier,
                 "FIRES — the declared subsample, recorded never silent"
                 if fired else "does not fire — the full 16-net cohort"),
              flush=True)
        if stage == "pilot":
            return
    # ---------------- FULL (the remaining cohort nets per the tier) -------
    if stage in ("full", "all"):
        pilot = json.load(open(os.path.join(HERE, "l170-pilot.json")))
        tier, per_band = pilot["f2_tier"], pilot["f2_per_band"]
        pilot_by_k = {r["k"]: r for r in pilot["records"]}
        remaining_ks = []
        for w in (9, 10, 11, 12):
            band_ks = COHORT[w][:per_band]
            for k in band_ks:
                if k not in pilot_by_k:
                    remaining_ks.append(k)
        recs, cpu = run_nets(remaining_ks, "full", process_synth_net)
        all_recs = []
        for w in (9, 10, 11, 12):
            for k in COHORT[w][:per_band]:
                if k in pilot_by_k:
                    all_recs.append(pilot_by_k[k])
        all_recs.extend(recs)
        # ---------------- L2: the ladder + the bar arithmetic (exact) -----
        ok = [r for r in all_recs if r.get("status") == "OK"]
        band_r = {}
        for w in (9, 10, 11, 12):
            rs = [F(x["r_num"], x["r_den"]) for x in ok
                  if x["n_walls"] == w]
            if rs:
                band_r[str(w)] = {"n": len(rs),
                                  "median_exact": str(median_exact(rs)),
                                  "min_exact": str(min(rs)),
                                  "max_exact": str(max(rs))}
        rs_all = [F(x["r_num"], x["r_den"]) for x in ok]
        overall = median_exact(rs_all) if rs_all else None
        saturates_c1 = any(
            F(v["median_exact"]) >= W8_MEDIAN
            for v in band_r.values())
        continues_c1 = (bool(band_r)
                        and all(F(v["median_exact"]) < W8_MIN
                                for v in band_r.values())
                        and overall is not None and overall < W8_MIN)
        pi_clean_all = all(r.get("pi_clean") for r in all_recs
                           if r.get("status") == "OK")
        g1_clean_all = all(r.get("g1", {}).get("mism_S") == 0
                           and r.get("g1", {}).get("dual_bad") == 0
                           and r.get("g1", {}).get("red_fired")
                           == r.get("g1", {}).get("n_query")
                           for r in all_recs if r.get("status") == "OK")
        write_atomic(os.path.join(HERE, "results-l170.json"),
                     {"records": all_recs,
                      "cohort": [r["k"] for r in all_recs],
                      "f2_tier": tier, "f2_fired": pilot["f2_fired"],
                      "cohort_kind": "%s-%d-per-band" % (tier, per_band),
                      "descope_log": [r for r in all_recs
                                      if r.get("status", "").startswith(
                                          ("DESCOPE", "ERROR", "KILL"))],
                      "band_r": band_r,
                      "overall_median_exact": (str(overall)
                                               if overall is not None
                                               else None),
                      "bar_read": {
                          "continues_c1_band_and_overall_below_W8min":
                              bool(continues_c1),
                          "continues_c2_pi_g1_clean":
                              bool(pi_clean_all and g1_clean_all),
                          "saturates_c1_some_band_ge_W8median":
                              bool(saturates_c1),
                          "saturates_c2_pi_fail": bool(
                              any(not r.get("pi_clean", True)
                                  for r in all_recs
                                  if r.get("status") == "OK"
                                  or r.get("status")
                                  == "KILL_F1_PRODUCT_IDENTITY"))},
                      "l0_spent_cpu_sec": L0_SPENT,
                      "cpu_sec": (cpu + pilot["pilot_cpu_sec"]
                                  + pilot["control_cpu_sec"])})
        print("full done: %d nets measured, %.1f cpu-s; band medians %s"
              % (len(ok), cpu,
                 {w: v["median_exact"] for w, v in band_r.items()}),
              flush=True)
        if stage == "full":
            return
    # ---------------- DET (2-net determinism byte-match) ------------------
    if stage in ("det", "all"):
        full = json.load(open(os.path.join(HERE, "results-l170.json")))
        by_k = {r["k"]: r for r in full["records"]}
        det_ks = []
        for w in (9, 12):
            for k in COHORT[w]:
                if k in by_k and by_k[k].get("status") == "OK":
                    det_ks.append(k)
                    break
        recs, cpu = run_nets(det_ks, "det", process_synth_net)
        bad = []
        for r in recs:
            if strip_timing(r) != strip_timing(by_k[r["k"]]):
                bad.append(r["k"])
        write_atomic(os.path.join(HERE, "l170-det.json"),
                     {"det_ks": det_ks, "byte_match": len(bad) == 0,
                      "mismatches": bad, "cpu_sec": cpu})
        print("det done: byte_match=%s (%s)"
              % (len(bad) == 0, "clean" if not bad else bad), flush=True)
    # import hygiene (the λ136 incident layer; asserted at run end)
    loaded = sorted(m for m in sys.modules
                    if m and ("probe_pair87" in m or "l78" in m))
    assert not loaded, "IMPORT HYGIENE: forbidden modules loaded: %s" % loaded
    print("IMPORT HYGIENE: clean (no probe_pair87/l78 module loaded)")


if __name__ == "__main__":
    main()
