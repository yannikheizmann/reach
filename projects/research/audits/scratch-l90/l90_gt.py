# λ90 duty 2: independent ground-truth re-derivation for ALL 28 nets
# (table path) + deep value-level (net_eval) jump-oracle verification
# on nets 2, 17, 19, 24, 27; per-wall comparison against the stored
# per-net JSONs.  Writes l90-gt-census.json + prints a verdict feed.
import json
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l90_common import (NETS, ground_truth_mine, func_len_of)  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RUN = os.path.join(ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton")

DEEP = (2, 17, 19, 24, 27)

census = {}
mismatches = []
deep_report = {"nets": {}, "sigma_nonzero": [], "tang_nonzero": [],
               "nrm_mismatch": [], "nz_disagree": []}

tot = {"walls": 0, "onbox": 0, "functional": 0, "dead": 0, "off": 0}
for netk in NETS:
    mine = ground_truth_mine(netk, DEEP)
    stored = json.load(open(os.path.join(
        RUN, f"results-net{netk}.json")))["ground"]
    for key in ("n_walls", "n_onbox", "n_functional", "n_dead_on_box",
                "n_off_box"):
        if mine[key] != stored[key]:
            mismatches.append((netk, key, mine[key], stored[key]))
    tot["walls"] += mine["n_walls"]
    tot["onbox"] += mine["n_onbox"]
    tot["functional"] += mine["n_functional"]
    tot["dead"] += mine["n_dead_on_box"]
    tot["off"] += mine["n_off_box"]

    # per-wall comparison (on-box walls; line tuples by index)
    for d, (w_m, w_s) in enumerate(zip(mine["walls"],
                                       stored["walls"])):
        assert w_m["line"] == w_s["line"], (netk, d, "line mismatch")
        if w_m["on_box"] != w_s["on_box"]:
            mismatches.append((netk, d, "on_box", w_m, w_s))
            continue
        if not w_m["on_box"]:
            continue
        if F(w_m["len2"]) != F(w_s["len2"]):
            mismatches.append((netk, d, "len2", w_m["len2"],
                               w_s["len2"]))
        if mine["walls"][d]["n_subseg"] != w_s["n_subseg"]:
            mismatches.append((netk, d, "n_subseg",
                               mine["walls"][d]["n_subseg"],
                               w_s["n_subseg"]))
        if mine["walls"][d]["n_zero_jump_subseg"] != \
                w_s["n_zero_jump_subseg"]:
            mismatches.append((netk, d, "n_zero_jump_subseg",
                               mine["walls"][d]["n_zero_jump_subseg"],
                               w_s["n_zero_jump_subseg"]))
        if bool(w_m["functional"]) != bool(w_s["functional"]):
            mismatches.append((netk, d, "functional",
                               w_m["functional"], w_s["functional"]))
        # geometric subsegment multiset: (len2, nz, jumps-multiset)
        gm = sorted((F(s["len2"]), s["nz"],
                     tuple(sorted(map(tuple, [[F(x) for x in j]
                                              for j in s["jumps"]]))))
                    for s in w_m["subsegments"])
        # stored: axis param t; subseg len2 = (v-u)^2 * stretch^2 with
        # stretch^2 = len2 / (thi-tlo)^2
        span2 = (F(w_s["thi"]) - F(w_s["tlo"])) ** 2
        stretch2 = (F(w_s["len2"]) / span2) if span2 != 0 else F(0)
        gs = sorted(((F(s["v"]) - F(s["u"])) ** 2 * stretch2,
                     s["any_nonzero"],
                     tuple(sorted(map(tuple, [[F(x) for x in j]
                                              for j in s["jumps"]]))))
                    for s in w_s["subsegments"])
        if len(gm) != len(gs):
            mismatches.append((netk, d, "subseg_count", len(gm),
                               len(gs)))
        else:
            for (l2m, nzm, jm), (l2s, nzs, js) in zip(gm, gs):
                if l2m != l2s or nzm != nzs or jm != js:
                    mismatches.append((netk, d, "subseg_data",
                                       (str(l2m), nzm, jm),
                                       (str(l2s), nzs, js)))
                    break
        # constancy (my proof-sketch check)
        for s in w_m["subsegments"]:
            if not s["const"]:
                mismatches.append((netk, d, "jump_not_constant",
                                   s["u"], s["v"]))
            if not s["perp"]:
                mismatches.append((netk, d, "not_perp", s["u"]))

    # dead walls must be zero everywhere (my data)
    for d, w_m in enumerate(mine["walls"]):
        if w_m["on_box"] and not w_m["functional"]:
            for s in w_m["subsegments"]:
                if s["nz"]:
                    mismatches.append((netk, d, "dead_but_nonzero",
                                       s["u"]))

    # deep value-level check
    if mine["deep"] is not None:
        n_pts = len(mine["deep"])
        sig_ok = tang_ok = nrm_ok = nz_ok = True
        for rec in mine["deep"]:
            if F(rec["sigma"]) != 0:
                sig_ok = False
                deep_report["sigma_nonzero"].append((netk, rec))
            if F(rec["tang"]) != 0:
                tang_ok = False
                deep_report["tang_nonzero"].append((netk, rec))
            if F(rec["nrm"]) != F(rec["table_nrm"]):
                nrm_ok = False
                deep_report["nrm_mismatch"].append((netk, rec))
            nz_v = F(rec["nrm"]) != 0
            # stored nz for this subsegment:
            wallrec = mine["walls"][rec["wall"]]
            sub = [s for s in wallrec["subsegments"]
                   if s["u"] == rec["u"] and s["v"] == rec["v"]][0]
            if nz_v != sub["nz"]:
                nz_ok = False
                deep_report["nz_disagree"].append((netk, rec))
        deep_report["nets"][netk] = {
            "n_points": n_pts, "sigma_zero": sig_ok,
            "tangential_zero": tang_ok, "nrm_matches_table": nrm_ok,
            "nz_agrees": nz_ok}
    census[str(netk)] = mine

print("cohort totals (mine):", tot)
print("duplicate wall lines cohort-wide:",
      sum(len(c["duplicates"]) for c in census.values()))
kinds = [w["kind"] for c in census.values() for w in c["walls"]
         if w["on_box"]]
print("on-box kinds: SEG:", sum(1 for k in kinds if k == "SEG"),
      " TANGENT:", sum(1 for k in kinds if k == "TANGENT"),
      " EDGE:", sum(1 for k in kinds if k == "EDGE"))
print("n walls with mismatches:", len(mismatches))
for m in mismatches[:40]:
    print("  MISMATCH:", m)
print("deep value-level check:")
for netk, r in deep_report["nets"].items():
    print(f"  net {netk}: {r}")

# ℓ_func census + the three missed walls
import math
missed = [(2, 4), (24, 3), (27, 2)]
for (netk, d) in missed:
    w = census[str(netk)]["walls"][d]
    fl, pieces = func_len_of(w)
    full = math.sqrt(float(F(w["len2"])))
    print(f"missed wall net {netk} wall {d}: line={w['line']} "
          f"full={full:.3f} func={fl:.3f} "
          f"frac={fl / full:.3f} n_zero={w['n_zero_jump_subseg']}")

out = {"totals": tot,
       "deep": deep_report,
       "mismatches": [str(m) for m in mismatches],
       "func_lengths": {
           f"{netk}:{d}": func_len_of(census[str(netk)]["walls"][d])[0]
           for netk in NETS
           for d, w in enumerate(census[str(netk)]["walls"])
           if w["on_box"] and w["functional"]}}
with open(os.path.join(HERE, "l90-gt-census.json"), "w") as fh:
    json.dump({"summary": out, "census": census}, fh)
print("census written to l90-gt-census.json")
