#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — FE-P3 coarse gluing invariants: out-of-family
cohomology + the separation ladder (F-E direction (c), toy leg).

Frozen prereg: audits/fe-p3-gluing-separation/skeleton.md (committed
BEFORE this file; AMENDMENT-1 items 1-7 are binding and dated
2026-11-23). Scan-cleared SCOPED-NOVEL with three binding riders
(audits/scan-fe-direction-c-2026-11-23/report.md):
  R1  Fu arXiv:2509.05894 = nearest citation; realizability != our
      separation question (answered in the report, not here).
  R2  invariance is TESTED (leg INVAR), never asserted.
  R3  G3 = Kahlert-Chua (H006) — upper anchor, zero novelty claim.

Legs:
  INVAR  the 91 frozen lambda-78 f-equal witness pairs
         (reconstructed per AMENDMENT-1 item 3/5/7; re-certified
         first-hand) — G0-G3 must be equal on every pair
         (X-FE3 falsifier; COH is net-side per item 2).
  SEP    all nonconst pairs within {408 nu} u {36 trained + 9
         random} grouped by fold-set key G0; certified f-
         different pairs get a minimal separating grain from the
         ladder G1 -> G2 -> G3 (pair policy: item 6).
  COH    exp-029 census (Gamma_TTheta, H^1(S_Theta), Gamma_TAff,
         H^1(S_Aff), H^0 both) on the 45 cohort nets + 4 pencil
         controls — out-of-family vacuity (W-FE3(a) / K-FE3);
         first exception or >600 s process_time = pre-declared
         whole-leg deferral (skeleton fallback; never silent).

Bars W-FE3 / K-FE3 / X-FE3: verbatim in the skeleton. Exit 0
clean / 1 registered FAIL (X-FE3) / 2 crash. P-DET: production
runs twice in-process; byte-identical results JSON required
(P-DET divergence = X-FE3). All outputs exact (Fractions as
strings); no timestamps/floats/timings in results-fep3.json.
"""

import os
import sys
import json
import math
import time
import hashlib
import ast
import traceback
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
# WP-H clears sys.argv at module level (its line 60); capture the
# smoke-only flag BEFORE any instrument import.
SMOKE_ONLY = ("--smoke" in sys.argv)

N_CHECKS = [0]
SMOKE_FAILS = []
REG_FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        SMOKE_FAILS.append(msg)
        print(f"  FAIL  {msg}")
    return cond


def rfail(msg):
    REG_FAILS.append(msg)
    print(f"  REG-FAIL  {msg}")


def log(msg):
    print(msg, flush=True)


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


# ---- frozen imports, sha-pinned (skeleton instruments + AMENDMENT-1) ----
PINS = {
    "audits/wp-harness-protocol/executor.py": "4c94b6a9390c8a7a",
    "experiments/exp-018-exact-rep-efficiency/reps.py":
        "25b56075435dc402",
    "experiments/exp-013-nu-family-phase-diagram/run_exp013.py":
        "1ca299738abdd867",
    "audits/h042-function-space-dedup/executor.py":
        "b4ae3890ce45548e",
    "experiments/exp-029-terminal-sheaf-census/run_exp029.py":
        "355b7ef13e8517ab",
    "audits/l78-fg-p1-verify2.py": "50349696aa510ade",
    "audits/l78-fg-p1-audit-results.json": "8d4a15a35bb31123",
    "audits/h040-input-symmetry-discovery/executor.py":
        "4515636fce739af1",
}
for _rel, _pin in PINS.items():
    _got = _sha16(os.path.join(ROOT, _rel))
    if _got != _pin:
        raise SystemExit(f"SHA-PIN VIOLATION: {_rel} {_got} != {_pin}")

WPH = _load("wph_executor", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
PD42 = _load("pd42_executor", os.path.join(
    ROOT, "audits", "h042-function-space-dedup", "executor.py"))
M13 = _load("run_exp013", os.path.join(
    ROOT, "experiments", "exp-013-nu-family-phase-diagram",
    "run_exp013.py"))
E29 = _load("run_exp029", os.path.join(
    ROOT, "experiments", "exp-029-terminal-sheaf-census",
    "run_exp029.py"))
PS40 = _load("ps40_executor", os.path.join(
    ROOT, "audits", "h040-input-symmetry-discovery", "executor.py"))
R = WPH.R
rp = WPH.CEN.rp


# ---- lambda-78 witness generator (AMENDMENT-1 item 5) --------------------
# verify2.py has NO __main__ guard; importing the module would re-run
# the verification and OVERWRITE the frozen results file. We load the
# three FunctionDefs (lcg, make_net, net_n; source lines 26-45)
# VERBATIM from the sha-pinned file via ast-extraction: the pinned
# source text executes, zero transcription. Functional cross-check:
# every reconstructed pair is re-certified f-equal below (item 7).
def _load_verify2_net_n():
    path = os.path.join(ROOT, "audits", "l78-fg-p1-verify2.py")
    with open(path, "r") as fh:
        tree = ast.parse(fh.read())
    keep = [n for n in tree.body if isinstance(n, ast.FunctionDef)
            and n.name in ("lcg", "make_net", "net_n")]
    if len(keep) != 3:
        raise SystemExit("verify2 ast-extraction: expected 3 FunctionDefs")
    ns = {"F": F, "rp": rp}
    exec(compile(ast.Module(body=keep, type_ignores=[]),
                  path, "exec"), ns)
    return ns["net_n"]


NET_N = _load_verify2_net_n()


def witness_seed(src):
    return 20261120 if src == "frozen-sub" else 20261122


# ---- gluing-profile ladder (AMENDMENT-1 item 1) --------------------------

def wall_str(w):
    return f"{w[0]}|{w[1]}|{w[2]}"


def term_str(t):
    return f"{t[0]}|{t[1]}|{t[2]}"


def prim_unoriented(jx, jy):
    """Unoriented primitive class + positive scale of the exact
    rational jump (jx, jy). Zero jump -> class ("z",), scale 0
    (pattern-cell pairs along a partially-kinking wall can share a
    term; that is coarse-grain reality, function-determined)."""
    if jx == 0 and jy == 0:
        return ("z",), F(0)
    q1, q2 = F(jx).denominator, F(jy).denominator
    den = q1 * q2 // math.gcd(q1, q2)
    kx = int(F(jx) * den)
    ky = int(F(jy) * den)
    g = math.gcd(abs(kx), abs(ky))
    kx, ky = kx // g, ky // g
    if (kx, ky) > (-kx, -ky):
        kx, ky = -kx, -ky
    scale = abs(F(jx) / kx) if kx != 0 else abs(F(jy) / ky)
    return (kx, ky), scale


def net_profiles(net):
    """G0/G1/G2/G3 from the region rep (function-determined by
    construction; the routing table is keyed by wall-sign pattern).
    AMENDMENT-1 item 8: the rep's terms exclude the output bias
    (tropics.subset_cells never adds b_out; verified — every
    grid-verified corpus net has b_out = 0). We add b_out back so
    every tb is exact f. Item 9: route_eval shifts left per wall
    in build order, so build-wall d lives at bit position
    W−1−d. Returns (profile, hash16, rep)."""
    rep = R.build(net)
    region = rep["region"]
    walls_build = [tuple(F(x) for x in w) for w in region["walls"]]
    terms_raw = region["terms"]
    table = region["table"]
    W = len(walls_build)
    # AMENDMENT-1 item 10: region walls are stored in DERIVATION
    # scale (the same geometric line can appear as (1,2,1/2) in
    # one net and (5/4,5/2,5/8) in a scale-gauged f-equal twin —
    # caught at smoke S3b via the gauge twin). Canonicalize with
    # exp-029's prim_line (the skeleton's named fold-set key fix).
    order = {}
    for i, w in enumerate(walls_build):
        order[E29.prim_line(F(w[0]), F(w[1]), F(w[2]))] = i
    canon = sorted(order.keys())
    out_bias = F(net.layers[-1][1][0])

    def sv_of(pi):
        return tuple((pi >> (W - 1 - order[c])) & 1 for c in canon)

    sv_table = {}
    for pi, ti in table.items():
        t = terms_raw[ti]
        sv_table[sv_of(pi)] = (F(t[0][0]), F(t[0][1]),
                               F(t[1]) + out_bias)

    G1, G2 = {}, {}
    zero_pairs = 0
    for d, w in enumerate(canon):
        cls1, cls2 = set(), set()
        for sv in sv_table:
            if sv[d] != 0:
                continue
            sv2 = sv[:d] + (1,) + sv[d + 1:]
            if sv2 not in sv_table:
                continue
            jx = sv_table[sv2][0] - sv_table[sv][0]
            jy = sv_table[sv2][1] - sv_table[sv][1]
            if jx == 0 and jy == 0:
                zero_pairs += 1
            (k, s) = prim_unoriented(jx, jy)
            cls1.add(k)
            cls2.add((k, str(s)))
        ws = wall_str(w)
        G1[ws] = sorted(cls1, key=str)
        G2[ws] = sorted(cls2, key=str)

    G0 = tuple(wall_str(w) for w in canon)
    G3 = [list(G0),
          sorted([[list(sv), term_str(sv_table[sv])]
                  for sv in sv_table], key=lambda p: (p[0], p[1]))]
    profile = {"G0": G0, "G1": G1, "G2": G2, "G3": G3,
               "zero_pairs": zero_pairs}
    h = hashlib.sha256(json.dumps(
        profile, sort_keys=True, separators=(",", ":"),
        default=str).encode()).hexdigest()[:16]
    return profile, h, rep


# ---- certified helpers (WP-H / PD42, imported) ---------------------------

def certified_err(ipA, ipB):
    err, _v = WPH.certified_error(ipA, ipB)
    return err


# ---- legs ----------------------------------------------------------------

def invar_leg():
    """The 91 frozen lambda-78 f-equal witness pairs: reconstruct,
    re-certify, and test G0-G3 equality (X-FE3 scope; COH is
    net-side per AMENDMENT-1 item 2 and NOT compared here)."""
    audit = json.load(open(os.path.join(
        ROOT, "audits", "l78-fg-p1-audit-results.json")))
    splits = audit["hunt"]["split_groups_equal_fp_diff_fk"]
    splits.sort(key=lambda g: -g["size"])
    top = splits[:12]
    verify = json.load(open(os.path.join(
        ROOT, "audits", "l78-fg-p1-verify-results.json")))

    ev = {"n_pairs": 0, "recertified_equal": 0,
          "grain_equal": {"G0": 0, "G1": 0, "G2": 0, "G3": 0},
          "mismatches": []}
    ok = len(verify["groups"]) == len(top)
    for g, vg in zip(top, verify["groups"]):
        ok = ok and g["fp"] == vg["fp"]
        want = [list(m) for m in g["members"][1:12]]
        ok = ok and [p["vs"] for p in vg["pairs"]] == want
        ok = ok and all(p["exactly_equal_on_box"] for p in vg["pairs"])
    if not check(ok, "INVAR cross-check vs frozen verify file (item 7)"):
        rfail("INVAR: pair reconstruction diverges from the frozen "
              "verify file (X-FE3)")

    net_cache = {}
    ip_cache = {}

    def wit(src, n):
        key = (witness_seed(src), n)
        if key not in net_cache:
            net_cache[key] = NET_N(key[0], n)
            ip_cache[key] = WPH.build_ipnet(
                list(net_cache[key].sizes), net_cache[key].layers)
        return net_cache[key], ip_cache[key]

    prof_cache = {}

    def prof(net):
        if id(net) not in prof_cache:
            prof_cache[id(net)] = net_profiles(net)
        return prof_cache[id(net)]

    for gi, g in enumerate(top):
        members = g["members"]
        s0, n0 = members[0]
        netA, ipA = wit(s0, n0)
        pA = prof(netA)[0]
        for (src, n) in members[1:12]:
            netB, ipB = wit(src, n)
            pB = prof(netB)[0]
            pid = f"g{gi}:{s0},{n0}~{src},{n}"
            err = certified_err(ipA, ipB)
            if err != 0:
                rfail(f"INVAR {pid}: re-certification err {err} != 0 "
                      f"(X-FE3 reconstruction falsifier)")
                continue
            ev["recertified_equal"] += 1
            for grain in ("G0", "G1", "G2", "G3"):
                if pA[grain] == pB[grain]:
                    ev["grain_equal"][grain] += 1
                else:
                    ev["mismatches"].append(f"{pid}:{grain}")
                    rfail(f"INVAR {pid}: {grain} differs on a "
                          f"certified f-equal pair (X-FE3)")
            ev["n_pairs"] += 1
    return ev


def sep_pairs_policy(members):
    """AMENDMENT-1 item 6 cost rail: k<=12 -> all pairs; else
    12-member clique + (first, every other member)."""
    ms = sorted(members)
    if len(ms) <= 12:
        return [(ms[i], ms[j])
                for i in range(len(ms)) for j in range(i + 1, len(ms))]
    head, tail = ms[:12], ms[12:]
    pairs = [(head[i], head[j])
             for i in range(12) for j in range(i + 1, 12)]
    pairs += [(ms[0], t) for t in tail]
    return pairs


def sep_leg(universe):
    """universe: tag -> net (453 nets). Group nonconst nets by G0;
    certified checks on within-group pairs (item-6 policy)."""
    ip_cache = {t: WPH.build_ipnet(list(n.sizes), n.layers)
                for t, n in sorted(universe.items())}
    const_map = {}
    for t in sorted(universe):
        const_map[t] = PD42.is_func_const(ip_cache[t])
    pa = {t: net_profiles(universe[t]) for t in sorted(universe)}
    profiles = {t: v[0] for t, v in pa.items()}
    hashes = {t: v[1] for t, v in pa.items()}
    prof_ev = {"n_const": sum(1 for v in const_map.values() if v),
               "const_tags": sorted(t for t in const_map
                                    if const_map[t]),
               "n_groups": 0, "group_sizes": [], "n_pairs": 0,
               "f_equal_found": 0, "f_equal_grain_mismatch": 0,
               "sep_hist": {"G1": 0, "G2": 0, "G3": 0},
               "sep_none": 0, "exemplars": {}}
    groups = {}
    for t in sorted(universe):
        if const_map[t]:
            continue
        key = json.dumps(profiles[t]["G0"], separators=(",", ":"))
        groups.setdefault(key, []).append(t)
    multi = {k: v for k, v in groups.items() if len(v) > 1}
    prof_ev["n_groups"] = len(multi)
    prof_ev["group_sizes"] = sorted(
        (len(v) for v in multi.values()), reverse=True)
    for key in sorted(multi):
        for (ta, tb) in sep_pairs_policy(multi[key]):
            err = certified_err(ip_cache[ta], ip_cache[tb])
            prof_ev["n_pairs"] += 1
            pA, pB = profiles[ta], profiles[tb]
            if err == 0:
                prof_ev["f_equal_found"] += 1
                bad = [g for g in ("G1", "G2", "G3")
                       if pA[g] != pB[g]]
                if bad:
                    prof_ev["f_equal_grain_mismatch"] += len(bad)
                    rfail(f"SEP {ta}~{tb}: certified f-equal but "
                          f"{','.join(bad)} differ (X-FE3)")
                continue
            grain = None
            for g in ("G1", "G2", "G3"):
                if pA[g] != pB[g]:
                    grain = g
                    break
            if grain is None:
                prof_ev["sep_none"] += 1
                rfail(f"SEP {ta}~{tb}: certified err {err} > 0 but "
                      f"G3 equal (X-FE3 region-rep falsifier)")
                continue
            prof_ev["sep_hist"][grain] += 1
            if grain not in prof_ev["exemplars"]:
                prof_ev["exemplars"][grain] = [ta, tb, str(err)]
    return prof_ev, const_map, profiles, hashes


def coh_leg(candidates, cap_s=600):
    """exp-029 census on 45 cohort + 4 controls (out-of-family
    vacuity). First exception or > cap_s process_time = the
    pre-declared whole-leg deferral (skeleton fallback)."""
    rows = {}
    deferred = None
    t0 = time.process_time()
    for tag in sorted(candidates):
        if time.process_time() - t0 > cap_s:
            deferred = deferred or f"cap {cap_s}s exceeded"
            break
        try:
            _rep, _cx, sheaf = E29.census_member(candidates[tag], tag)
        except Exception as e:  # noqa: BLE001 — deferral records it
            deferred = f"{tag}: {type(e).__name__}: {e}"
            break
        rows[tag] = {"Gamma_TTheta": sheaf["Gamma_TTheta"],
                     "H0_STheta": sheaf["S_Theta"]["H0"],
                     "H1_STheta": sheaf["S_Theta"]["H1"],
                     "Gamma_TAff": sheaf["Gamma_TAff"],
                     "H0_SAff": sheaf["S_Aff"]["H0"],
                     "H1_SAff": sheaf["S_Aff"]["H1"]}
    return rows, deferred


# ---- smoke battery (skeleton §controls/pins; all must pass pre-fire) ------

def smoke():
    log("SMOKE: loader sha pins asserted at import (8) OK")
    controls = PS40.control_nets()

    # 1. C-ABS1 pencil derivation (exact, hand-derived):
    #    f = 2*relu(|x1|-1)+1/4. Cells (sv over canon walls
    #    [(1,0,-1)=x1:1, (1,0,1)=x1:-1]): left [0,0]: (-2,0),
    #    tb -7/4; middle [0,1]: (0,0), tb 1/4; right [1,1]:
    #    (2,0), tb -7/4. Jumps (2,0)-vs-(0,0) resp.
    #    (-2,0)-vs-(0,0) -> primitive (1,0) -> unoriented
    #    canonical = lexicographic min of {(1,0),(-1,0)} =
    #    (-1,0), scale 2 (per wall).
    cabs1 = controls["C-ABS1"]
    pA, _h, _r = net_profiles(cabs1)
    check(list(pA["G0"]) == ["1|0|-1", "1|0|1"],
          f"S1a: C-ABS1 fold set {pA['G0']}")
    check(pA["G1"] == {"1|0|-1": [(-1, 0)], "1|0|1": [(-1, 0)]},
          f"S1b: C-ABS1 G1 {pA['G1']}")
    check(pA["G2"] == {"1|0|-1": [((-1, 0), "2")],
                      "1|0|1": [((-1, 0), "2")]},
          f"S1c: C-ABS1 G2 {pA['G2']}")
    check(pA["G3"] == [["1|0|-1", "1|0|1"],
                      [[[0, 0], "-2|0|-7/4"],
                       [[0, 1], "0|0|1/4"],
                       [[1, 1], "2|0|-7/4"]]],
          f"S1d: C-ABS1 G3 {pA['G3']}")
    check(pA["zero_pairs"] == 0, "S1e: C-ABS1 zero_pairs")

    # 2. const pin: f == 0 (zero output weight) — certified const,
    #    empty fold set, empty G1/G2.
    const_net = rp.Net([2, 1, 1, 1], [
        ([[F(1), F(1)]], [F(-1)]),
        ([[F(2)]], [F(0)]),
        ([[F(0)]], [F(0)])])
    ipc = WPH.build_ipnet(list(const_net.sizes), const_net.layers)
    check(PD42.is_func_const(ipc), "S2a: const net not certified const")
    pC, _h2, _r2 = net_profiles(const_net)
    check(list(pC["G0"]) == [] and pC["G1"] == {} and pC["G2"] == {},
          f"S2b: const net profile not empty-grain: {pC}")

    # 3. INVAR micro-pin: gauge twin (PD42.gauge_clone = h1 perm +
    #    positive rescale with inverse downstream) must be
    #    certified f-equal with identical profiles at all grains.
    base = controls["C-NEG"]
    sizesT, layersT = PD42.gauge_clone([2, 2, 1, 1], base.layers)
    twin = rp.Net(sizesT, layersT)
    ipb = WPH.build_ipnet(list(base.sizes), base.layers)
    ipt = WPH.build_ipnet(list(twin.sizes), twin.layers)
    check(certified_err(ipb, ipt) == 0,
          "S3a: gauge twin not certified f-equal")
    pB, _h3, _r3 = net_profiles(base)
    pT, _h4, _r4 = net_profiles(twin)
    check(all(pB[g] == pT[g] for g in ("G0", "G1", "G2", "G3")),
          "S3b: gauge twin profile differs (INVAR micro-pin)")

    # 4. SEP construction pin: f2 = 3*relu(|x1|-1)+1/4 — same fold
    #    set, same G1 classes, G2 scales differ (2 vs 3),
    #    certified-different (err = 1 at x1 = +-2).
    f2 = rp.Net([2, 2, 1, 1], [
        ([[F(1), F(0)], [F(-1), F(0)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(-1)]),
        ([[F(3)]], [F(1, 4)])])
    ip1 = WPH.build_ipnet(list(cabs1.sizes), cabs1.layers)
    ip2 = WPH.build_ipnet(list(f2.sizes), f2.layers)
    err = certified_err(ip1, ip2)
    check(err > 0, f"S4a: SEP pin pair certified err {err} <= 0")
    p2, _h5, _r5 = net_profiles(f2)
    check(p2["G0"] == pA["G0"] and p2["G1"] == pA["G1"],
          "S4b: SEP pin pair G0/G1 not equal")
    check(p2["G2"] != pA["G2"],
          "S4c: SEP pin pair not separated at G2")
    check(p2["G3"] != pA["G3"], "S4d: SEP pin pair G3 not separated")

    # 6. lambda-78 single-pair reconstruction pin (INVAR machinery
    #    pre-fire: ast-extraction of net_n, the audit-file pair
    #    path, and [2,2,2,1] profiles — one pair of the largest
    #    split group; the registered 91-pair measurement runs at
    #    fire). Rebuild, re-certify, require G0-G3 equality.
    audit = json.load(open(os.path.join(
        ROOT, "audits", "l78-fg-p1-audit-results.json")))
    splits = sorted(
        audit["hunt"]["split_groups_equal_fp_diff_fk"],
        key=lambda g: -g["size"])
    members = splits[0]["members"]
    s0, n0 = members[0]
    src, n = members[1]
    netA = NET_N(witness_seed(s0), n0)
    netB = NET_N(witness_seed(src), n)
    ipa = WPH.build_ipnet(list(netA.sizes), netA.layers)
    ipb = WPH.build_ipnet(list(netB.sizes), netB.layers)
    check(certified_err(ipa, ipb) == 0,
          "S6a: lambda-78 smoke pair not f-equal under "
          "re-certification (ast-extraction falsifier)")
    pLA = net_profiles(netA)[0]
    pLB = net_profiles(netB)[0]
    check(all(pLA[g] == pLB[g] for g in ("G0", "G1", "G2", "G3")),
          f"S6b: lambda-78 smoke pair profiles differ "
          f"(G0 {pLA['G0'] == pLB['G0']}, "
          f"G1 {pLA['G1'] == pLB['G1']}, "
          f"G2 {pLA['G2'] == pLB['G2']}, "
          f"G3 {pLA['G3'] == pLB['G3']})")

    # 7. COH gate (pre-declared fallback: failure arms the deferral,
    #    it does NOT fail the smoke).
    gate = []
    try:
        for tag, net in (("smoke-nu", M13.net_wnu(F(1), F(-2), F(0))),
                         ("C-ABS1", cabs1),
                         ("C-SWAP", controls["C-SWAP"])):
            _rep, _cx, sheaf = E29.census_member(net, tag)
            gate.append([tag, sheaf["Gamma_TTheta"],
                         sheaf["S_Theta"]["H1"]])
    except Exception as e:  # noqa: BLE001
        log(f"SMOKE: COH gate EXCEPTION {type(e).__name__}: {e}")
        log("SMOKE: COH leg DEFERS (pre-declared fallback armed)")
        return len(SMOKE_FAILS) == 0, None
    log(f"SMOKE: COH gate OK {gate}")
    return len(SMOKE_FAILS) == 0, gate


# ---- production ----------------------------------------------------------

def production():
    t_start = time.process_time()
    fail0 = len(REG_FAILS)      # per-pass slice: P-DET compares passes
    ev = {}

    frozen, trained, random = WPH.rebuild_corpus()
    n_fails = len(WPH.FAILS)
    WPH.loader_controls(frozen, trained, random)
    if len(WPH.FAILS) > n_fails:
        for m in WPH.FAILS[n_fails:]:
            rfail(f"loader-controls: {m}")

    universe = {}
    for w in M13.WS:
        for d in M13.DS:
            for nu in M13.NUS:
                universe[f"nu-{w}|{d}|{nu}"] = M13.net_wnu(w, d, nu)
    for tag in sorted(trained):
        universe[f"tr-{tag}"] = trained[tag]["net"]
    for tag in sorted(random):
        universe[f"rnd-{tag}"] = random[tag]["net"]
    controls = PS40.control_nets()

    log(f"PROD: universe {len(universe)} nets + {len(controls)} controls")
    t0 = time.process_time()
    sep_ev, const_map, profiles, hashes = sep_leg(universe)
    log(f"PROD: SEP leg {time.process_time() - t0:.1f}s "
        f"({sep_ev['n_pairs']} pairs, groups {sep_ev['group_sizes']})")

    t0 = time.process_time()
    inv_ev = invar_leg()
    log(f"PROD: INVAR leg {time.process_time() - t0:.1f}s "
        f"({inv_ev['n_pairs']} pairs)")

    coh_universe = dict(universe)
    for name, net in controls.items():
        coh_universe[name] = net
    # COH universe = 45 cohort + 4 controls (skeleton): drop the
    # 408 nu-nets from the COH run, keep trained/rnd/controls.
    coh_cand = {t: n for t, n in sorted(coh_universe.items())
                if not t.startswith("nu-")}
    t0 = time.process_time()
    coh_rows, coh_deferred = coh_leg(coh_cand)
    log(f"PROD: COH leg {time.process_time() - t0:.1f}s "
        f"({len(coh_rows)} rows"
        + (f", DEFERRED: {coh_deferred}" if coh_deferred else ")"))

    nonconst_rows = {t: r for t, r in coh_rows.items()
                     if not const_map.get(t, False)}
    coh_nonvac = any(r["H1_STheta"] != 0 or r["Gamma_TTheta"] != 1
                     for r in nonconst_rows.values())
    pass_fails = REG_FAILS[fail0:]
    invar_green = (inv_ev["n_pairs"] == inv_ev["grain_equal"]["G3"]
                   == inv_ev["grain_equal"]["G2"]
                   == inv_ev["grain_equal"]["G1"]
                   == inv_ev["grain_equal"]["G0"]
                   and inv_ev["n_pairs"] > 0
                   and not any("INVAR" in m for m in pass_fails))
    sep_at_g1 = sep_ev["sep_hist"]["G1"]

    adj = {
        "coh_deferred": coh_deferred,
        "coh_nonvacuous_out_of_family": (None if coh_deferred
                                         else coh_nonvac),
        "coh_nonconst_rows": len(nonconst_rows),
        "invar_green": invar_green,
        "sep_separated_at_G1": sep_at_g1,
        "sep_hist": sep_ev["sep_hist"],
        "X_FIRED": list(pass_fails),
    }
    if coh_deferred:
        adj["W_FIND"] = bool(sep_at_g1 > 0 and invar_green)
        adj["K_BOUNDARY_partial"] = (sep_at_g1 == 0)
        adj["verdict_note"] = ("COH deferred (fallback): COH bars "
                               "move to the deferred record; SEP/INVAR "
                               "outcomes stand alone.")
    else:
        wfind = coh_nonvac or (sep_at_g1 > 0 and invar_green)
        adj["W_FIND"] = bool(wfind)
        adj["K_BOUNDARY"] = bool((not coh_nonvac) and sep_at_g1 == 0)

    ev["sep"] = sep_ev
    ev["invar"] = inv_ev
    ev["coh"] = {"deferred": coh_deferred, "rows": coh_rows}
    ev["adjudication"] = adj
    ev["profile_hashes"] = hashes
    ev["universe"] = {"n_nu": 408,
                      "n_trained": len(trained),
                      "n_random": len(random),
                      "n_controls": len(controls),
                      "n_const": sep_ev["n_const"]}
    ev["cpu_seconds"] = round(time.process_time() - t_start, 1)
    # cpu_seconds is NOT deterministic: strip before P-DET compare
    return ev


def strip_nondet(ev):
    out = dict(ev)
    out.pop("cpu_seconds", None)
    return out


def write_results(ev, pdet_ok, path):
    body = {
        "probe": "FE-P3",
        "skeleton": ("audits/fe-p3-gluing-separation/skeleton.md "
                     "(AMENDMENT-1 items 1-7, dated 2026-11-23)"),
        "pins": PINS,
        "universe": ev["universe"],
        "profile_hashes": ev["profile_hashes"],
        "invar": ev["invar"],
        "sep": {k: v for k, v in ev["sep"].items()
                if k not in ("const_tags",)},
        "sep_const_tags": ev["sep"]["const_tags"],
        "coh": ev["coh"],
        "adjudication": ev["adjudication"],
        "pdet": "identical" if pdet_ok else "DIVERGED",
    }
    with open(path, "w") as f:
        f.write("{\n")
        keys = ["probe", "skeleton", "pins", "universe",
                "profile_hashes", "invar", "sep", "sep_const_tags",
                "coh", "adjudication", "pdet"]
        for i, k in enumerate(keys):
            f.write(f'"{k}": ' + json.dumps(
                body[k], sort_keys=True, default=str)
                + (",\n" if i < len(keys) - 1 else "\n"))
        f.write("}\n")


def main():
    log("=" * 72)
    log("FE-P3 — coarse gluing invariants: COH vacuity + SEP ladder")
    log("prereg: audits/fe-p3-gluing-separation/skeleton.md "
        "(AMENDMENT-1 binding)")
    log("=" * 72)
    ok, gate = smoke()
    if SMOKE_ONLY:
        for m in SMOKE_FAILS:
            log(f"  {m}")
        log(f"SMOKE-ONLY MODE: {'PASS' if ok else 'FAIL'} "
            f"({N_CHECKS[0]} checks, COH gate "
            + ("OK" if gate else "FALLBACK ARMED") + ")")
        sys.exit(0 if ok else 2)
    if not ok:
        log(f"SMOKE FAILED ({len(SMOKE_FAILS)} fails) — exit 2, no fire")
        for m in SMOKE_FAILS:
            log(f"  {m}")
        sys.exit(2)
    log(f"SMOKE PASS ({N_CHECKS[0]} checks, COH gate "
        + ("OK" if gate else "FALLBACK ARMED") + ")")

    ev1 = production()
    log(f"PASS-1 done ({ev1['cpu_seconds']}s CPU). PASS-2 (P-DET)...")
    ev2 = production()
    j1 = json.dumps(strip_nondet(ev1), sort_keys=True, default=str)
    j2 = json.dumps(strip_nondet(ev2), sort_keys=True, default=str)
    pdet_ok = j1 == j2
    log(f"P-DET: results {'byte-identical' if pdet_ok else 'DIVERGED'}")
    if not pdet_ok:
        rfail("P-DET divergence between the two production passes "
              "(X-FE3)")

    res_path = os.path.join(HERE, "results-fep3.json")
    write_results(ev1 if pdet_ok else ev2, pdet_ok, res_path)

    adj = ev1["adjudication"]
    with open(os.path.join(HERE, "report.md"), "w") as f:
        f.write("# FE-P3 report — gluing invariants (toy leg)\n\n")
        f.write("Question: does gluing local wall data separate "
                "fold-set-equal nets, and does the sheaf-cohomology "
                "layer stay vacuous out-of-family?\n\n")
        f.write(f"- INVAR: {ev1['invar']['n_pairs']} witness pairs; "
                f"grain-equal {ev1['invar']['grain_equal']}; "
                f"mismatches {len(ev1['invar']['mismatches'])}\n")
        f.write(f"- SEP: {ev1['sep']['n_pairs']} certified pairs over "
                f"{ev1['sep']['n_groups']} multi-groups (sizes "
                f"{ev1['sep']['group_sizes'][:8]}...); histogram "
                f"{ev1['sep']['sep_hist']}; f-equal found "
                f"{ev1['sep']['f_equal_found']}\n")
        f.write(f"- SEP exemplars: {ev1['sep']['exemplars']}\n")
        f.write(f"- COH: deferred={adj['coh_deferred']}; nonconst rows "
                f"{adj['coh_nonconst_rows']}; nonvacuous "
                f"{adj['coh_nonvacuous_out_of_family']}\n")
        f.write(f"- W_FIND={adj['W_FIND']} "
                + (f"K_BOUNDARY={adj['K_BOUNDARY']}"
                   if "K_BOUNDARY" in adj
                   else f"K_BOUNDARY_partial={adj['K_BOUNDARY_partial']}")
                + f"; X_FIRED={len(adj['X_FIRED'])}\n")
        f.write(f"- P-DET: {'identical' if pdet_ok else 'DIVERGED'}; "
                f"CPU pass-1 {ev1['cpu_seconds']}s, pass-2 "
                f"{ev2['cpu_seconds']}s\n")

    if REG_FAILS:
        log(f"REGISTERED FAIL ({len(REG_FAILS)}) — exit 1")
        sys.exit(1)
    log("CLEAN — exit 0")
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as f:
            f.write(traceback.format_exc())
        print(traceback.format_exc(), flush=True)
        sys.exit(2)
