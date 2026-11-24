#!/usr/bin/env python3
"""λ160 (unit 176) — C-1 PAIR-RULE: the realized form of the
pair-decidable corpus law — the per-(W,supp) plurality map, its
simple-family membership (families frozen at the skeleton §1.2,
commit 97cc6c8, BEFORE any map was read), the best-pair residue
anatomy, the tie census structure, and the decoupled-358 third-key
screen.

PREREGISTRATION: report.md in this directory (frozen at commit
97cc6c8, BEFORE any implementation or registered run; bars
BAR-RULE-SIMPLE / BAR-RULE-RUGGED + falsifiers F1/F2/F3 + the family
operationalizations + the pin battery + the no-re-run rule all frozen
there).

MACHINERY PROVENANCE (dated 2026-11-22, this lane; the λ153
importlib-direct + sha-pin idiom, l153_regimeuniverse.py l.72–113,
followed verbatim; probe_pair87.py / l78-fg-p1-verify2.py NEVER
imported — no import path reaches either; asserted at run end):
  - l150_regimekey.py (λ150, the oracle level-set plurality rule +
    tie-break + lenient/strict fractions — key_structure_test,
    argmin_regimes, REGIME_ORDER consumed VERBATIM)
  - pass-l153.json (λ153's frozen registered per-net pass: ops_sc1,
    R_ops, winners, rep, tie, W, nf, supp, keys.c_geo,
    census_box_exceeds — consumed as-is, NEVER recomputed)
  - census-records.jsonl (λ105; n_functional, flat_rich,
    census_box_exceeds_certified — the class/join columns, the λ155
    §3.3 route)
  - l149-l1-join.jsonl (λ149's adjudicated join; flat_rich, nf_kv)
  - kf_join.py (λ141; group_of l.201–205 transcribed VERBATIM — the
    module itself is NOT imported: it executes at import time on a
    different cohort; the λ155 §3.3 transcription route)

THE ENGINE (the only new code; skeleton §1.2): a product-partition
enumeration engine that applies the FROZEN oracle labeling rule
(per-level-set plurality over measured representatives, plurality
ties -> the declared regime order form-eval < D < R — exactly
l150.key_structure_test's rule) to declared partitions of frozen
columns. Exhaustive within every declared family (no sampling, no
heuristic member selection). Cross-validated at its FINEST members
against the frozen instrument (singles supp/n_walls + the
(n_walls,supp) pair) — any disagreement = F1 KILL.

EXACTNESS (F2): exact integers/Fractions in every decision path;
floats ONLY in timing fields. D = 24 (the λ115/λ126 frozen constant).

STAGES: single entry point `all` (L0 pins -> L1 map + families ->
L2 residue + ties + screen -> bar read -> atomic results-l160.json).
"""

import hashlib
import importlib.util
import json
import os
import sys
import time
from collections import Counter
from fractions import Fraction as F
from itertools import combinations

sys.dont_write_bytecode = True

try:
    os.nice(19)
except OSError:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
L105 = os.path.join(ROOT, "audits", "lambda105-census-base-rate")
L149 = os.path.join(ROOT, "audits", "lambda149-tri-notion")
L150 = os.path.join(ROOT, "audits", "lambda150-regime-key")
L153 = os.path.join(ROOT, "audits", "lambda153-regime-universe")
L141 = os.path.join(ROOT, "audits", "lambda141-kf-class-structure")

PASS = os.path.join(L153, "pass-l153.json")
CENSUS = os.path.join(L105, "census-records.jsonl")
L149L1 = os.path.join(L149, "l149-l1-join.jsonl")
KFJOIN = os.path.join(L141, "kf_join.py")

# ------------- sha256 pins (asserted at load; skeleton §4) -------------
PINS = {
    os.path.join(L150, "l150_regimekey.py"):
        "4af18a4e10681303673a0d94b0e861462e152f5c4b1bf64319045bab10e701d0",
    PASS:
        "547813669e37d04e8c8b23316cad2a1754bf219641cf9a7bb5e168892c80d38e",
    CENSUS:
        "8b45c6258a9015c0938b949309a880c8a5b59de7db6f7fd7fd4fdcca69626fdd",
    L149L1:
        "98420bb7812186fe029531aca7a9e64d25e093ef101a20a994fd6144ee6ef8bf",
    KFJOIN:
        "fa2105ea30821a956998f9a93083e9bf4ecf2cf4a0df76725f6fdc465eceed34",
}


def sha_check(path):
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if PINS[path] != h:
        raise SystemExit("SHA256 PIN MISMATCH for %s: %s" % (path, h))
    return h


def _load(name, path):
    sha_check(path)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


l150 = _load("l150_regimekey_l160",
             os.path.join(L150, "l150_regimekey.py"))

D_OPS = 24
REGIMES = ["form-eval", "D", "R"]           # in-scope (λ153 descope)
REGIME_ORDER = l150.REGIME_ORDER            # frozen listing order
N = 8821
GATE = F(95, 100)

# ---- λ141 group_of, VERBATIM (kf_join.py l.201–205; transcribed, the
# module NOT imported — see docstring). Inputs: census n_functional +
# flat_rich (the λ155 §3.3 route).


def group_of(nf, flat):                      # noqa: E301 (verbatim shape)
    if nf == 0: return "DEGENERATE"          # kf_join.py l.201–205
    if nf in (1, 2): return "LOW-WALL"
    if flat: return "FLAT-RICH"
    return "GENERIC"


def nf_band(nf):                             # λ149's frozen bands
    if nf == 0: return "0"
    if nf <= 2: return "1-2"
    if nf <= 4: return "3-4"
    return ">=5"


def nf_band153(nf):                          # λ153's realized 3-band rule
    if nf == 0: return 0
    if nf <= 3: return 1
    return 2


def fstr(x):
    return l150.fstr(x)


# =========================================================================
# substrates
# =========================================================================

def load_all():
    pd = json.load(open(PASS))
    assert pd["n"] == N == len(pd["per_net"]), (pd["n"], len(pd["per_net"]))
    assert pd["is_subsample"] is False
    per = pd["per_net"]

    census = {}
    with open(CENSUS) as f:
        for line in f:
            r = json.loads(line)
            if r.get("status") == "ok" and not r.get("stratum", {}).get("flagged"):
                census[r["net"]] = {
                    "nf": r["census"]["n_functional"],
                    "flat_rich": bool(r["census"]["flat_rich"]),
                    "box_exceeds": bool(r["census"]["census_box_exceeds_certified"]),
                }
    assert len(census) == N, len(census)

    l149j = {}
    with open(L149L1) as f:
        for line in f:
            r = json.loads(line)
            l149j[r["net"]] = {"nf_kv": r["n_functional_kv"],
                               "flat_rich": bool(r["flat_rich"])}
    assert len(l149j) == N, len(l149j)
    return per, census, l149j


# =========================================================================
# L0 — the pin battery (skeleton §1.4; every check F1-class)
# =========================================================================

def recompute_net(r):
    totals = {"form-eval": r["ops_sc1"], "D": D_OPS, "R": r["R_ops"]}
    best = min(totals.values())
    winners = {k for k, v in totals.items() if v == best}
    rep = min(winners, key=REGIME_ORDER.index)
    return winners, rep


def stage_l0(per, census, l149j):
    fails = []
    rec_mm = 0
    win_census = Counter()
    tie_census = Counter()
    strata = Counter()
    sum_nf = 0
    nf0 = 0
    box_n = 0
    join_census_nf = 0
    join_flat = 0
    join_nf_kv = 0
    join_box = 0
    cls_census = Counter()
    band_census = Counter()
    per_net = {}
    for r in per:
        w, rep_ = recompute_net(r)
        if w != set(r["winners"]) or rep_ != r["rep"] \
                or (len(w) > 1) != bool(r["tie"]):
            rec_mm += 1
        win_census[rep_] += 1
        tie_census[tuple(sorted(w))] += 1
        c = census[r["net"]]
        j = l149j[r["net"]]
        net = {
            "net": r["net"], "W": r["W"], "nf": r["nf"], "supp": r["supp"],
            "ops_sc1": r["ops_sc1"], "R_ops": r["R_ops"],
            "winners": set(r["winners"]), "rep": r["rep"],
            "tie": bool(r["tie"]), "c_geo": r["keys"]["c_geo"],
            "box_exceeds": bool(r["census_box_exceeds"]),
            "flat_rich": c["flat_rich"], "cls": group_of(c["nf"], c["flat_rich"]),
            "nf_band": nf_band(r["nf"]), "band153": nf_band153(r["nf"]),
        }
        per_net[r["net"]] = net
        # strata + joins
        strata["decoupled" if r["W"] > r["nf"] else "coupled"] += 1
        sum_nf += r["nf"]
        nf0 += 1 if r["nf"] == 0 else 0
        box_n += 1 if net["box_exceeds"] else 0
        join_census_nf += 1 if c["nf"] == r["nf"] else 0
        join_flat += 1 if c["flat_rich"] == j["flat_rich"] else 0
        join_nf_kv += 1 if c["nf"] == j["nf_kv"] == r["nf"] else 0
        join_box += 1 if net["box_exceeds"] == c["box_exceeds"] else 0
        cls_census[net["cls"]] += 1
        band_census[net["nf_band"]] += 1
        # column self-consistency
        if not (r["W"] == r["keys"]["n_walls"] and r["nf"] == r["keys"]["n_functional"]
                and r["supp"] == r["keys"]["supp"]):
            fails.append("keys-self-consistency net %d" % r["net"])

    if rec_mm != 0:
        fails.append("L0 recompute standard: %d mismatches (need 0/8821)" % rec_mm)
    if dict(win_census) != {"R": 3882, "D": 2710, "form-eval": 2229}:
        fails.append("winner census pin: %s" % dict(win_census))
    if dict(tie_census) != {
        ("R",): 3882, ("D",): 1886, ("form-eval",): 500,
        ("D", "R"): 824, ("R", "form-eval"): 1727, ("D", "form-eval"): 2,
    }:
        fails.append("tie census pin: %s" % dict(tie_census))
    if dict(strata) != {"coupled": 8463, "decoupled": 358}:
        fails.append("strata pin: %s" % dict(strata))
    if sum_nf != 23180:
        fails.append("Σnf pin: %d" % sum_nf)
    if nf0 != 1572:
        fails.append("nf=0 pin: %d" % nf0)
    if box_n != 1067:
        fails.append("box_exceeds pin: %d" % box_n)
    for nm, v, need in (("census nf == pass nf", join_census_nf, N),
                        ("flat_rich join", join_flat, N),
                        ("three-way nf", join_nf_kv, N),
                        ("box_exceeds join", join_box, N)):
        if v != need:
            fails.append("%s: %d/%d" % (nm, v, need))
    if dict(cls_census) != {"DEGENERATE": 1572, "LOW-WALL": 2846,
                            "FLAT-RICH": 3902, "GENERIC": 501}:
        fails.append("class pin: %s" % dict(cls_census))
    if dict(band_census) != {"0": 1572, "1-2": 2846, "3-4": 2601, ">=5": 1802}:
        fails.append("nf-band pin: %s" % dict(band_census))

    l0 = {
        "recompute_mismatches": rec_mm,
        "winner_census": dict(win_census),
        "tie_census": {"+".join(k): v for k, v in sorted(tie_census.items())},
        "strata": dict(strata),
        "sum_nf": sum_nf,
        "nf0": nf0,
        "box_exceeds_n": box_n,
        "joins": {"census_nf": join_census_nf, "flat_rich": join_flat,
                  "three_way_nf": join_nf_kv, "box_exceeds": join_box},
        "class_census": dict(cls_census),
        "nf_band_census": dict(band_census),
        "pins_all_pass": not fails,
        "pin_failures": fails,
    }
    return per_net, l0, fails


# =========================================================================
# the engine (skeleton §1.2) — the frozen oracle labeling rule applied to
# declared partitions of frozen columns; exhaustive per family
# =========================================================================

def plurality_label(rep_counts):
    """The frozen oracle labeling rule: plurality over measured
    representatives; ties -> the declared regime order (min
    REGIME_ORDER.index). Verbatim semantics of l150.key_structure_test
    l.445–452."""
    top = max(rep_counts.values())
    return min((r for r, v in rep_counts.items() if v == top),
               key=REGIME_ORDER.index)


def cell_stats(pn_list):
    st = {"n": 0, "rep": Counter(), "win": Counter()}
    for net in pn_list:
        st["n"] += 1
        st["rep"][net["rep"]] += 1
        for r in net["winners"]:
            st["win"][r] += 1
    return st


def eval_cells(cells):
    """cells: {key: stats}. Returns (matched_lenient, matched_strict,
    rule)."""
    ml = ms = 0
    rule = {}
    for k, st in sorted(cells.items(), key=str):
        lab = plurality_label(st["rep"])
        ml += st["win"].get(lab, 0)
        ms += st["rep"].get(lab, 0)
        rule[str(k)] = lab
    return ml, ms, rule


def band_of(idx, cuts):
    b = 0
    for c in cuts:
        if c < idx:
            b += 1
    return b


def all_cuts(n_gaps, max_bands):
    for k in range(max_bands):
        for cuts in combinations(range(n_gaps), k):
            yield cuts


def eval_product_partition(stats_by_key, v0_list, v1_list, cuts0, cuts1):
    """Aggregate two-axis product cells over the finest per-key stats.
    stats_by_key: {(a, b): stats}; v0_list/v1_list: the sorted observed
    value lists of axis 0/1; cuts over gaps of each axis."""
    pos0 = {v: i for i, v in enumerate(v0_list)}
    pos1 = {v: i for i, v in enumerate(v1_list)}
    cells = {}
    for (a, b), st in stats_by_key.items():
        k = (band_of(pos0[a], cuts0), band_of(pos1[b], cuts1))
        c = cells.get(k)
        if c is None:
            c = cells[k] = {"n": 0, "rep": Counter(), "win": Counter()}
        c["n"] += st["n"]
        c["rep"].update(st["rep"])
        c["win"].update(st["win"])
    return eval_cells(cells)


def render_bands(values, cuts):
    bands = []
    start = 0
    for c in sorted(cuts):
        bands.append(values[start:c + 1])
        start = c + 1
    bands.append(values[start:])
    return [list(b) for b in bands]


def search_family(stats_by_key, v0_list, v1_list, b0, b1, cuts0_fixed=None):
    """Exhaustive over all partitions with <= b0 bands on axis 0 and
    <= b1 bands on axis 1. cuts0_fixed: if given, the axis-0 partition is
    FROZEN to exactly these cuts (family D's nf three-band structure) and
    only axis 1 is searched. Returns the full member scan summary."""
    best_len = best_str = None
    joint = None
    members = 0
    cuts0_iter = ([cuts0_fixed] if cuts0_fixed is not None
                  else all_cuts(len(v0_list) - 1, b0))
    for cuts0 in cuts0_iter:
        for cuts1 in all_cuts(len(v1_list) - 1, b1):
            ml, ms, rule = eval_product_partition(
                stats_by_key, v0_list, v1_list, cuts0, cuts1)
            members += 1
            member = {"cuts0": list(cuts0), "cuts1": list(cuts1),
                      "bands0": render_bands(v0_list, cuts0),
                      "bands1": render_bands(v1_list, cuts1),
                      "matched_lenient": ml, "matched_strict": ms,
                      "frac_lenient": fstr(F(ml, N)),
                      "frac_strict": fstr(F(ms, N))}
            if best_len is None or ml > best_len["matched_lenient"] or (
                    ml == best_len["matched_lenient"]
                    and ms > best_len["matched_strict"]):
                best_len = dict(member, rule=rule)
            if best_str is None or ms > best_str["matched_strict"] or (
                    ms == best_str["matched_strict"]
                    and ml > best_str["matched_lenient"]):
                best_str = dict(member, rule=rule)
            if F(ml, N) >= GATE and F(ms, N) >= GATE:
                if joint is None or (ml, ms) > (joint["matched_lenient"],
                                                joint["matched_strict"]):
                    joint = dict(member, rule=rule)
    return {"members_evaluated": members, "max_lenient": best_len,
            "max_strict": best_str, "joint_eligible_best": joint}


def membership_of_lookup(stats_by_key, lookup_rule, v0_list, v1_list, b0, b1):
    """Is the per-cell lookup labeling constant on the product cells of
    SOME budget partition? (skeleton §1.2 membership test; equivalent to
    a budget member whose predictions equal the lookup's everywhere)."""
    pos0 = {v: i for i, v in enumerate(v0_list)}
    pos1 = {v: i for i, v in enumerate(v1_list)}
    for cuts0 in all_cuts(len(v0_list) - 1, b0):
        for cuts1 in all_cuts(len(v1_list) - 1, b1):
            ok = True
            seen = {}
            for (a, b), lab in lookup_rule.items():
                k = (band_of(pos0[a], cuts0), band_of(pos1[b], cuts1))
                if k in seen and seen[k] != lab:
                    ok = False
                    break
                seen[k] = lab
            if ok:
                return {"member": True, "cuts0": list(cuts0),
                        "cuts1": list(cuts1),
                        "bands0": render_bands(v0_list, cuts0),
                        "bands1": render_bands(v1_list, cuts1)}
    return {"member": False}


# =========================================================================
# L1 — the map + the families
# =========================================================================

def stage_l1(per_net):
    nets = sorted(per_net.values(), key=lambda x: x["net"])

    # cells for the frozen instrument (the λ153 idiom, §1.1)
    cells = [{"id": "net%d" % x["net"], "net": x["net"], "slice": 0,
              "totals": {"form-eval": x["ops_sc1"], "D": D_OPS,
                         "R": x["R_ops"]},
              "winners": x["winners"], "rep": x["rep"]} for x in nets]
    keys_map = {x["net"]: {"supp": x["supp"], "n_walls": x["W"],
                           "n_functional": x["nf"], "c_geo": x["c_geo"]}
                for x in nets}

    t_supp = l150.key_structure_test(cells, keys_map, ["supp"],
                                     lambda c: c["slice"])
    t_W = l150.key_structure_test(cells, keys_map, ["n_walls"],
                                  lambda c: c["slice"])
    t_pair = l150.key_structure_test(cells, keys_map, [("n_walls", "supp")],
                                     lambda c: c["slice"])

    pins = []
    if t_supp["supp"]["matched_lenient"] != 8075 \
            or t_supp["supp"]["matched_strict"] != 7680:
        pins.append("supp oracle pin: %s/%s" % (
            t_supp["supp"]["matched_lenient"], t_supp["supp"]["matched_strict"]))
    if t_W["n_walls"]["matched_lenient"] != 8321 \
            or t_W["n_walls"]["matched_strict"] != 8144:
        pins.append("n_walls oracle pin: %s/%s" % (
            t_W["n_walls"]["matched_lenient"], t_W["n_walls"]["matched_strict"]))
    if t_pair["n_walls+supp"]["matched_lenient"] != 8726 \
            or t_pair["n_walls+supp"]["matched_strict"] != 8551:
        pins.append("(W,supp) pair oracle pin: %s/%s" % (
            t_pair["n_walls+supp"]["matched_lenient"],
            t_pair["n_walls+supp"]["matched_strict"]))

    # ---- the engine: finest per-key stats
    ws_stats = {}
    for x in nets:
        ws_stats.setdefault((x["W"], x["supp"]), []).append(x)
    ws_stats = {k: cell_stats(v) for k, v in ws_stats.items()}
    W_vals = sorted({x["W"] for x in nets})
    S_vals = sorted({x["supp"] for x in nets})

    # family E: the per-(W,supp)-cell plurality lookup (the map of record)
    e_ml = e_ms = 0
    lookup_rule = {}
    map_cells = {}
    for k in sorted(ws_stats, key=str):
        st = ws_stats[k]
        lab = plurality_label(st["rep"])
        lookup_rule[k] = lab
        e_ml += st["win"].get(lab, 0)
        e_ms += st["rep"].get(lab, 0)
        map_cells[str(k)] = {
            "n": st["n"], "label": lab,
            "lenient_matched": st["win"].get(lab, 0),
            "strict_matched": st["rep"].get(lab, 0),
            "rep_counts": dict(st["rep"]), "win_counts": dict(st["win"]),
        }
    # engine == instrument at the finest member (F1-class)
    if (e_ml, e_ms) != (8726, 8551):
        pins.append("engine finest (W,supp): %d/%d vs instrument 8726/8551"
                    % (e_ml, e_ms))

    # families A/B via the engine (exhaustive one-axis partitions)
    s_stats = {}
    w_stats = {}
    for x in nets:
        s_stats.setdefault(x["supp"], []).append(x)
        w_stats.setdefault(x["W"], []).append(x)
    s_stats = {k: cell_stats(v) for k, v in s_stats.items()}
    w_stats = {k: cell_stats(v) for k, v in w_stats.items()}
    # one-axis search = product search with a single band on the other axis
    famA = search_family({(s, 0): st for s, st in s_stats.items()},
                         S_vals, [0], len(S_vals), 1)
    famB = search_family({(w, 0): st for w, st in w_stats.items()},
                         W_vals, [0], len(W_vals), 1)
    # engine == instrument at A/B finest members
    if famA["max_lenient"]["matched_lenient"] != 8075:
        pins.append("engine A finest lenient: %d vs 8075"
                    % famA["max_lenient"]["matched_lenient"])
    if famB["max_lenient"]["matched_lenient"] != 8321:
        pins.append("engine B finest lenient: %d vs 8321"
                    % famB["max_lenient"]["matched_lenient"])

    # families C2/C3 (the (supp,W) rectangle/interval lattice at the
    # frozen budgets) — exhaustive
    famC2 = search_family(ws_stats, W_vals, S_vals, 2, 2)
    famC3 = search_family(ws_stats, W_vals, S_vals, 3, 3)

    # the membership test (§1.2): is the lookup in C2/C3?
    memb = {
        "C2": membership_of_lookup(ws_stats, lookup_rule, W_vals, S_vals, 2, 2),
        "C3": membership_of_lookup(ws_stats, lookup_rule, W_vals, S_vals, 3, 3),
    }

    # family D: the nf three-band rule × ALL W interval partitions
    d_stats = {}
    for x in nets:
        d_stats.setdefault((x["band153"], x["W"]), []).append(x)
    d_stats = {k: cell_stats(v) for k, v in d_stats.items()}
    nf_vals = sorted({x["band153"] for x in nets})   # [0, 1, 2]
    # the nf three-band partition is FROZEN (cuts at BOTH gaps of [0,1,2]
    # = the bands {0}, {1}, {2}); only the W axis is searched (F3)
    famD = search_family(d_stats, nf_vals, W_vals, 3, len(W_vals),
                         cuts0_fixed=(0, 1))
    # the declared specific members (nf cuts FROZEN to the three-band
    # structure (0, 1) in both; W axis: none / the single 3|4 cut)
    anchor_ml, anchor_ms, anchor_rule = eval_product_partition(
        d_stats, nf_vals, W_vals, (0, 1), ())
    cut3_ml, cut3_ms, cut3_rule = eval_product_partition(
        d_stats, nf_vals, W_vals, (0, 1), (3,))
    # the anchor's labels must be λ153's realized rule (documentary pin)
    if sorted(anchor_rule.items()) != [
            ("(0, 0)", "form-eval"), ("(1, 0)", "R"), ("(2, 0)", "D")]:
        pins.append("D anchor labels: %s" % anchor_rule)

    families = {
        "A_supp_threshold": famA,
        "B_W_threshold": famB,
        "C2_rectangle_lattice": famC2,
        "C3_rectangle_lattice": famC3,
        "D_nf3band_x_Wpartition": famD,
        "E_lookup_terminal": {
            "matched_lenient": e_ml, "matched_strict": e_ms,
            "frac_lenient": fstr(F(e_ml, N)), "frac_strict": fstr(F(e_ms, N)),
            "excluded_from_bar": True,
        },
    }
    d_members = {
        "anchor_pure_three_band": {
            "matched_lenient": anchor_ml, "matched_strict": anchor_ms,
            "frac_lenient": fstr(F(anchor_ml, N)),
            "frac_strict": fstr(F(anchor_ms, N)), "rule": anchor_rule},
        "single_cut_W3_4": {
            "matched_lenient": cut3_ml, "matched_strict": cut3_ms,
            "frac_lenient": fstr(F(cut3_ml, N)),
            "frac_strict": fstr(F(cut3_ms, N)), "rule": cut3_rule},
    }
    l1 = {
        "map_cells": map_cells,
        "lookup_rule": {str(k): v for k, v in sorted(lookup_rule.items(),
                                                      key=str)},
        "families": families,
        "D_declared_members": d_members,
        "membership": memb,
        "instrument_fractions": {
            "supp": {"lenient": t_supp["supp"]["fraction_lenient"],
                     "strict": t_supp["supp"]["fraction_strict"],
                     "realized_rule": t_supp["supp"]["realized_rule"]},
            "n_walls": {"lenient": t_W["n_walls"]["fraction_lenient"],
                        "strict": t_W["n_walls"]["fraction_strict"],
                        "realized_rule": t_W["n_walls"]["realized_rule"]},
            "pair_W_supp": {
                "lenient": t_pair["n_walls+supp"]["fraction_lenient"],
                "strict": t_pair["n_walls+supp"]["fraction_strict"],
                "impure_level_sets": t_pair["n_walls+supp"]["impure_level_sets"]},
        },
        "engine_instrument_pins": pins,
        "W_values": W_vals, "supp_values": S_vals,
    }
    return l1, pins, lookup_rule, map_cells, nets, cells, keys_map


# =========================================================================
# L2 — residue anatomy + tie census structure + the third-key screen
# =========================================================================

def stratify(pop):
    """pop: the miss population, each element pre-attached with 'pred'."""
    out = {"decoupled": Counter(), "nf_band": Counter(), "class": Counter(),
           "box_exceeds": Counter(), "tie_membership": Counter(),
           "cells": Counter(), "nf_band_x_decoupled": Counter(),
           "class_x_decoupled": Counter()}
    rows = []
    for x in pop:
        miss = x["pred"] not in x["winners"]
        smiss = x["pred"] != x["rep"]
        kind = "lenient" if miss else "strict_only"
        tcls = "+".join(sorted(x["winners"])) if x["tie"] else "none"
        out["decoupled"]["decoupled" if x["W"] > x["nf"] else "coupled"] += 1
        out["nf_band"][x["nf_band"]] += 1
        out["class"][x["cls"]] += 1
        out["box_exceeds"][str(x["box_exceeds"])] += 1
        out["tie_membership"][tcls] += 1
        out["cells"]["(W=%d,supp=%d)" % (x["W"], x["supp"])] += 1
        out["nf_band_x_decoupled"][(x["nf_band"],
                                    "dec" if x["W"] > x["nf"] else "cpl")] += 1
        out["class_x_decoupled"][(x["cls"],
                                 "dec" if x["W"] > x["nf"] else "cpl")] += 1
        rows.append({
            "net": x["net"], "W": x["W"], "nf": x["nf"], "supp": x["supp"],
            "c_geo": x["c_geo"], "ops_sc1": x["ops_sc1"], "R_ops": x["R_ops"],
            "winners": sorted(x["winners"]), "rep": x["rep"], "pred": x["pred"],
            "lenient_miss": miss, "strict_miss": smiss, "kind": kind,
            "decoupled": x["W"] > x["nf"], "nf_band": x["nf_band"],
            "class": x["cls"], "box_exceeds": x["box_exceeds"],
            "tie_class": tcls})
    for k in ("nf_band_x_decoupled", "class_x_decoupled"):
        out[k] = {"|".join(str(y) for y in key): v
                  for key, v in sorted(out[k].items(), key=str)}
    return {"marginals": {k: dict(sorted(v.items(), key=str))
                          for k, v in out.items()}, "rows": rows}


def stage_l2(nets, lookup_rule):
    def pred_of(x):
        return lookup_rule[(x["W"], x["supp"])]

    def with_pred(x):
        y = dict(x)
        y["pred"] = pred_of(x)
        return y

    len_miss = [x for x in nets if pred_of(x) not in x["winners"]]
    str_miss = [x for x in nets if pred_of(x) != x["rep"]]
    assert len(len_miss) == N - 8726, len(len_miss)
    assert len(str_miss) == N - 8551, len(str_miss)
    residue = {
        "lenient_95": stratify([with_pred(x) for x in len_miss]),
        "strict_270_marginals": stratify(
            [with_pred(x) for x in str_miss])["marginals"],
    }

    # tie census structure
    ties = {}
    for cls in (("D", "form-eval"), ("D", "R"), ("R", "form-eval")):
        members = [x for x in nets if x["tie"]
                   and sorted(x["winners"]) == list(cls)]
        ident = {
            ("D", "form-eval"): all(x["ops_sc1"] == D_OPS for x in members),
            ("D", "R"): all(x["R_ops"] == D_OPS for x in members),
            ("R", "form-eval"): all(x["ops_sc1"] == x["R_ops"] for x in members),
        }[cls]
        by_W = Counter(x["W"] for x in members)
        by_supp = Counter(x["supp"] for x in members)
        by_cell = Counter("(W=%d,supp=%d)" % (x["W"], x["supp"])
                          for x in members)
        dec = sum(1 for x in members if x["W"] > x["nf"])
        extra = {}
        if cls == ("D", "R"):
            extra["all_W_eq_4"] = all(x["W"] == 4 for x in members)
        if cls == ("D", "form-eval"):
            extra["nets"] = [x["net"] for x in members]
        ties["+".join(cls)] = {
            "n": len(members), "cost_identity_assert": ident,
            "by_W": dict(sorted(by_W.items())),
            "by_supp": dict(sorted(by_supp.items())),
            "by_cell": dict(sorted(by_cell.items(), key=str)),
            "decoupled_n": dec, **extra}

    # the third-key screen on the decoupled-358
    dec = [x for x in nets if x["W"] > x["nf"]]
    assert len(dec) == 358, len(dec)
    cells_dec = [{"id": "net%d" % x["net"], "net": x["net"], "slice": 0,
                  "totals": {"form-eval": x["ops_sc1"], "D": D_OPS,
                             "R": x["R_ops"]},
                  "winners": x["winners"], "rep": x["rep"]} for x in dec]
    keys_dec = {x["net"]: {"c_geo": x["c_geo"], "W_minus_nf": x["W"] - x["nf"],
                           "nf_band": x["nf_band"], "class": x["cls"],
                           "box_exceeds": x["box_exceeds"]} for x in dec}
    singles = ["c_geo", "W_minus_nf", "nf_band", "class", "box_exceeds"]
    pairs = list(combinations(singles, 2))
    triples = list(combinations(singles, 3))
    screen = l150.key_structure_test(
        cells_dec, keys_dec, singles + pairs + triples, lambda c: c["slice"])
    # the ceiling pin (λ153's adjudicated confound-table value — a PIN,
    # never a new claim; the no-re-run rule, skeleton §3)
    ceil_pin = l150.key_structure_test(
        cells_dec, {x["net"]: {"n_functional": x["nf"], "supp": x["supp"]}
                    for x in dec}, [("n_functional", "supp")],
        lambda c: c["slice"])
    cg = screen["c_geo"]
    screen_pins = []
    if ceil_pin["n_functional+supp"]["matched_lenient"] != 325:
        screen_pins.append("ceiling pin nf+supp on 358: %d vs 325"
                           % ceil_pin["n_functional+supp"]["matched_lenient"])
    if cg["matched_lenient"] != 276:
        screen_pins.append("c_geo single pin on 358: %d vs 276"
                           % cg["matched_lenient"])
    best_len = max(screen.items(), key=lambda kv: kv[1]["matched_lenient"])
    best_str = max(screen.items(), key=lambda kv: kv[1]["matched_strict"])
    screen_out = {
        "stratum_n": 358,
        "gate_95_is": fstr(F(95, 100)) + " of 358 = 341/358",
        "ceiling_pin": {"nf+supp_lenient": fstr(
            F(ceil_pin["n_functional+supp"]["matched_lenient"], 358))},
        "c_geo_single_pin": fstr(F(cg["matched_lenient"], 358)),
        "results": {k: {"lenient": v["fraction_lenient"],
                        "strict": v["fraction_strict"],
                        "matched_lenient": v["matched_lenient"],
                        "matched_strict": v["matched_strict"],
                        "realized_rule": v["realized_rule"],
                        "impure_level_sets": v["impure_level_sets"][:20]}
                    for k, v in screen.items()},
        "best_lenient": {"key": best_len[0],
                         "matched": best_len[1]["matched_lenient"],
                         "fraction": best_len[1]["fraction_lenient"]},
        "best_strict": {"key": best_str[0],
                        "matched": best_str[1]["matched_strict"],
                        "fraction": best_str[1]["fraction_strict"]},
        "any_reaches_95_lenient": any(
            F(v["matched_lenient"], 358) >= GATE for v in screen.values()),
        "any_reaches_95_strict": any(
            F(v["matched_strict"], 358) >= GATE for v in screen.values()),
        "any_lifts_ceiling_lenient": any(
            v["matched_lenient"] > 325 for v in screen.values()),
        "pins": screen_pins,
    }
    return residue, ties, screen_out, screen_pins


# =========================================================================
# the bar read (VERBATIM bars, skeleton §0.2; both ways, none silent)
# =========================================================================

def stage_bar(l1):
    fams = ["A_supp_threshold", "B_W_threshold", "C2_rectangle_lattice",
            "C3_rectangle_lattice", "D_nf3band_x_Wpartition"]
    summary = {}
    joint_any = None
    reach95_len = []
    reach95_str = []
    for f in fams:
        d = l1["families"][f]
        ml = d["max_lenient"]["matched_lenient"]
        ms = d["max_strict"]["matched_strict"]
        summary[f] = {
            "max_lenient_matched": ml, "max_lenient_frac": fstr(F(ml, N)),
            "max_strict_matched": ms, "max_strict_frac": fstr(F(ms, N)),
            "joint_eligible_member": d["joint_eligible_best"],
        }
        if d["joint_eligible_best"] is not None:
            if joint_any is None:
                joint_any = (f, d["joint_eligible_best"])
        if F(ml, N) >= GATE:
            reach95_len.append(f)
        if F(ms, N) >= GATE:
            reach95_str.append(f)
    simple_fires = joint_any is not None
    rugged_fires = not reach95_len and not reach95_str
    graded = []
    for f in fams:
        d = l1["families"][f]
        ml, ms = d["max_lenient"]["matched_lenient"], d["max_strict"]["matched_strict"]
        len95 = F(ml, N) >= GATE
        str95 = F(ms, N) >= GATE
        both90 = F(ml, N) >= F(90, 100) and F(ms, N) >= F(90, 100)
        if len95 and str95 and d["joint_eligible_best"] is None:
            graded.append({"family": f,
                           "grade": ">=95% both conventions at family level, "
                                    "no single joint member",
                           "lenient": fstr(F(ml, N)), "strict": fstr(F(ms, N))})
        elif len95 and not str95:
            graded.append({"family": f, "grade": ">=95% lenient-only",
                           "lenient": fstr(F(ml, N)), "strict": fstr(F(ms, N))})
        elif both90 and not (len95 and str95):
            graded.append({"family": f, "grade": "90-95% both",
                           "lenient": fstr(F(ml, N)), "strict": fstr(F(ms, N))})
    return {
        "per_family": summary,
        "BAR_RULE_SIMPLE_fires": simple_fires,
        "BAR_RULE_SIMPLE_evidence": (
            {"family": joint_any[0], "member": joint_any[1]}
            if joint_any else None),
        "BAR_RULE_RUGGED_fires": rugged_fires,
        "BAR_RULE_RUGGED_evidence": (
            "no declared simple family reaches 95% under either convention"
            if rugged_fires else
            {"families_reaching_95_lenient": reach95_len,
             "families_reaching_95_strict": reach95_str}),
        "graded_middles": graded,
    }


# =========================================================================
# main
# =========================================================================

def main():
    t0 = time.process_time()
    per, census, l149j = load_all()
    per_net, l0, fails = stage_l0(per, census, l149j)
    if fails:
        print("F1 KILL — L0 pin battery failures:")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    l1, l1_pins, lookup_rule, map_cells, nets, cells, keys_map = stage_l1(per_net)
    if l1_pins:
        print("F1 KILL — engine/instrument pin failures:")
        for f in l1_pins:
            print("  -", f)
        raise SystemExit(1)
    residue, ties, screen, l2_pins = stage_l2(nets, {k: v for k, v in
                                                    lookup_rule.items()})
    if l2_pins:
        print("F1 KILL — L2 pin failures:")
        for f in l2_pins:
            print("  -", f)
        raise SystemExit(1)
    bar = stage_bar(l1)

    hygiene = {
        "probe_pair87_imported": any("probe_pair87" in m for m in sys.modules),
        "l78_fg_p1_verify2_imported": any("l78-fg-p1-verify2" in m
                                          or "l78_fg_p1" in m
                                          for m in sys.modules),
        "nice": os.nice(0),
    }
    out = {
        "label": "l160-pairrule", "n": N,
        "cpu_seconds": time.process_time() - t0,
        "l0": l0,
        "l1": {"map_cells": map_cells,
               "lookup_rule": l1["lookup_rule"],
               "families": l1["families"],
               "D_declared_members": l1["D_declared_members"],
               "membership": l1["membership"],
               "instrument_fractions": l1["instrument_fractions"],
               "W_values": l1["W_values"], "supp_values": l1["supp_values"]},
        "l2": {"residue": residue, "tie_census": ties,
               "third_key_screen": screen},
        "bar_read": bar,
        "hygiene": hygiene,
    }
    tmp = os.path.join(HERE, ".results-l160.json.tmp")
    with open(tmp, "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    os.replace(tmp, os.path.join(HERE, "results-l160.json"))

    # compact console summary
    print("L0 pins: ALL PASS (recompute 8821/8821)")
    print("map cells: %d populated (W,supp) cells" % len(map_cells))
    for f, d in bar["per_family"].items():
        print("%-26s max lenient %6s  max strict %6s  joint: %s" % (
            f, d["max_lenient_frac"], d["max_strict_frac"],
            "YES" if d["joint_eligible_member"] else "no"))
    print("BAR-RULE-SIMPLE fires: %s" % bar["BAR_RULE_SIMPLE_fires"])
    print("BAR-RULE-RUGGED fires: %s" % bar["BAR_RULE_RUGGED_fires"])
    if bar["graded_middles"]:
        for g in bar["graded_middles"]:
            print("graded middle: %s %s (len %s / strict %s)" %
                  (g["family"], g["grade"], g["lenient"], g["strict"]))
    print("membership C2/C3:", l1["membership"]["C2"]["member"],
          l1["membership"]["C3"]["member"])
    print("residue: lenient 95 / strict 270 (asserted)")
    print("screen: best lenient %s %s; any>=95%%: %s; any lift of 325: %s" % (
        screen["best_lenient"]["key"], screen["best_lenient"]["fraction"],
        screen["any_reaches_95_lenient"], screen["any_lifts_ceiling_lenient"]))
    print("cpu_seconds %.3f  nice %d" % (out["cpu_seconds"], hygiene["nice"]))


if __name__ == "__main__":
    main()
