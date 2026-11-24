#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l138_l3_l4_bars.py — λ138 L3 (bar re-read) + L4 (H019 descriptive
re-derivation) under TRUE classes.

Reads ONLY the F0-passed battery output, the L1/L2 deliverables and
the frozen records; no reclassification.  BAR-3 is reported under
both conventions: the battery's fired-only rule (the TRUE standard,
33/94) and the census-strict alternative (all-sampled-equal applied
to the exact subsegments) — both must stay < 1/2 for the bar to be
convention-robust.

Writes l138-bars-l34.json; read-only outside this lane directory.
"""
import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
RES_PATH = os.path.join(ROOT, "experiments", "exp-042-h008-pocket-tilt",
                        "results", "exp042-results.json")
BAT = json.load(open(os.path.join(HERE, "l138-battery-results.json")))
STR = json.load(open(os.path.join(HERE, "l138-strata.json")))["nets"]
RES = json.load(open(RES_PATH))


def true_stratum(tag):
    return STR[tag]["true_stratum_A_onbox"]


def is_sheaf_net(tag):
    return "SHEAF" in BAT["nets"][tag]["true_classes"]


def census_strict_ck(tag):
    """CK count under the census's all-sampled-equal convention
    applied to the EXACT subsegments (dead subsegments break
    constancy).  The battery's sd records are the exact inputs."""
    n = 0
    for w in BAT["nets"][tag]["walls"]:
        sds = w["subsegs"]
        if not sds:
            continue
        lams = [F(s["lam"]) for s in sds]
        if lams and all(l != 0 for l in lams) and all(
                l == lams[0] for l in lams):
            n += 1
    return n


def main():
    out = {"layer": "L3 bars + L4 H019 descriptive re-derivation",
           "source": "l138-battery-results.json (F0-passed), "
                     "l138-strata.json, frozen exp-042 records"}

    tr = list(RES["trained"])
    rn = list(RES["random"])
    t13_nc = [t for t in tr if RES["trained"][t]["task"] in ("pwl3", "fold")
              and RES["trained"][t]["W"] > 0]
    t4_nc = [t for t in tr if RES["trained"][t]["task"] == "bump"
             and RES["trained"][t]["W"] > 0]
    t2_nc = [t for t in tr if RES["trained"][t]["task"] == "xor4"
             and RES["trained"][t]["W"] > 0]
    ctl_nc = rn        # all 9 control nets are non-collapsed

    # ---- L3: the bars, re-read exactly as frozen --------------------
    t13_sip = [t for t in t13_nc if true_stratum(t) == "structural-in-pocket"]
    t4_sip = [t for t in t4_nc if true_stratum(t) == "structural-in-pocket"]
    ctl_sip = [t for t in ctl_nc
               if true_stratum(t) == "structural-in-pocket"]
    ctl_walls = sum(BAT["nets"][t]["W"] for t in ctl_nc)
    ctl_true_ck = sum(BAT["nets"][t]["true_ck"] for t in ctl_nc)
    ctl_rec_ck = sum(BAT["nets"][t]["rec_ck"] for t in ctl_nc)
    ctl_strict_ck = sum(census_strict_ck(t) for t in ctl_nc)

    bar1_frac = len(t13_sip) / len(t13_nc)
    bar2_frac = len(t4_sip) / len(t4_nc)
    ctl_sip_frac = len(ctl_sip) / len(ctl_nc)
    out["L3"] = {
        "BAR1": {
            "pool": "non-collapsed T1U3 (pwl3+fold)", "n": len(t13_nc),
            "sip_nets_TRUE": t13_sip, "frac_TRUE": bar1_frac,
            "frac_recorded": 1 / len(t13_nc),
            "bar_ge_2thirds": bar1_frac >= 2 / 3,
            "bar_gt_control": bar1_frac > ctl_sip_frac,
            "PASSES": (bar1_frac >= 2 / 3
                       and bar1_frac > ctl_sip_frac),
            "recorded_passed": False,
        },
        "BAR2": {
            "pool": "non-collapsed T4 (bump)", "n": len(t4_nc),
            "t4_sip_TRUE": t4_sip, "frac_TRUE": bar2_frac,
            "frac_recorded": 0.0,
            "PASSES": bar1_frac > bar2_frac,
            "recorded_passed": True,
        },
        "BAR3": {
            "pool": "random control walls",
            "walls": ctl_walls,
            "rec_CK_recorded": ctl_rec_ck,
            "true_CK_battery_rule": ctl_true_ck,
            "frac_battery_rule": ctl_true_ck / ctl_walls,
            "true_CK_census_strict": ctl_strict_ck,
            "frac_census_strict": ctl_strict_ck / ctl_walls,
            "PASSES_both_conventions": (ctl_true_ck / ctl_walls < F(1, 2)
                                        and ctl_strict_ck / ctl_walls < F(1, 2)),
            "recorded_passed": True,
        },
        "control_sip_fraction": ctl_sip_frac,
        "falsifiers": {
            "A_no_tilt": bar1_frac <= ctl_sip_frac,
            "B_training_generic": bar1_frac == bar2_frac,
            "C_universe_artifact": not (ctl_true_ck / ctl_walls < F(1, 2)),
        },
        "descriptives": {
            "collapsed_counts": RES["bars"]["collapsed_counts"],
            "sheaf_nets_noncollapsed_TRUE": {
                task: [t for t in pool if is_sheaf_net(t)]
                for task, pool in (("pwl3", [t for t in tr if RES["trained"][t]["task"] == "pwl3" and RES["trained"][t]["W"] > 0]),
                                   ("fold", [t for t in tr if RES["trained"][t]["task"] == "fold" and RES["trained"][t]["W"] > 0]),
                                   ("bump", t4_nc), ("xor4", t2_nc),
                                   ("ctl", ctl_nc))},
            "learned_subset_t13_TRUE": {
                "threshold_mse": 0.1,
                "nets": [t for t in t13_nc
                         if RES["trained"][t]["final_mse"] < 0.1],
                "sip_nets": [t for t in t13_nc
                             if RES["trained"][t]["final_mse"] < 0.1
                             and true_stratum(t) == "structural-in-pocket"],
            },
        },
    }
    ls = out["L3"]["descriptives"]["learned_subset_t13_TRUE"]
    ls["n"] = len(ls["nets"])
    ls["n_sip"] = len(ls["sip_nets"])

    # ---- L4: H019 per-notion flat rates under TRUE classes ----------
    conc = [t for t in t13_nc if BAT["nets"][t]["npts"] > 0]
    constcell = [t for t in t13_nc if STR[t]["flat_cells_box2"] > 0]
    pocket = [t for t in t13_nc
              if true_stratum(t) == "structural-in-pocket"
              and STR[t]["flat_cells_box2"] > 0]
    out["L4"] = {
        "pool": "non-collapsed T1U3 (n=%d)" % len(t13_nc),
        "notions": {
            "concurrence_point": {
                "nets": conc, "rate": f"{len(conc)}/{len(t13_nc)}",
                "recorded": "8/14 (λ94 stage-1 + battery, matched box ±4)"},
            "constant_cell": {
                "nets": constcell,
                "rate": f"{len(constcell)}/{len(t13_nc)}",
                "recorded": "12/14 (λ94 z1_box2)"},
            "pocket_restricted": {
                "nets": pocket,
                "rate": f"{len(pocket)}/{len(t13_nc)}",
                "recorded": "1/14 (H019's sip measure: fold-a0-s0)"},
        },
        "disjointness": {
            "concurrence_vs_constant_cell":
                [t for t in conc if t in constcell],
            "pocket_vs_concurrence":
                [t for t in pocket if t in conc],
            "pocket_vs_constant_cell":
                [t for t in pocket if t in constcell],
            "note": "H019's landing layer treated the notions as "
                    "disjoint on the cohort (the recorded sip net "
                    "fold-a0-s0 has 2 walls and cannot concur). Under "
                    "TRUE classes the pocket-restricted notion overlaps "
                    "both others if fold-a2-s2 is admitted — recorded "
                    "here; the H019 correction layer lands separately.",
        },
    }

    with open(os.path.join(HERE, "l138-bars-l34.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out["L3"]["BAR1"], indent=1))
    print(json.dumps(out["L3"]["BAR2"], indent=1))
    b3 = out["L3"]["BAR3"]
    print(f"BAR3: walls={b3['walls']} recorded_CK={b3['rec_CK_recorded']} "
          f"battery-rule={b3['true_CK_battery_rule']}/94 "
          f"census-strict={b3['true_CK_census_strict']}/94 "
          f"passes-both={b3['PASSES_both_conventions']}")
    print("control sip fraction:", out["L3"]["control_sip_fraction"])
    print("falsifiers:", out["L3"]["falsifiers"])
    ds = out["L3"]["descriptives"]
    print("sheaf nets per task:", {k: v for k, v in
                                   ds["sheaf_nets_noncollapsed_TRUE"].items()})
    print("learned subset:", ds["learned_subset_t13_TRUE"]["n"], "nets;",
          "sip:", ds["learned_subset_t13_TRUE"]["sip_nets"])
    l4 = out["L4"]["notions"]
    print("L4 concurrence:", l4["concurrence_point"]["rate"],
          "constant-cell:", l4["constant_cell"]["rate"],
          "pocket-restricted:", l4["pocket_restricted"]["rate"])
    print("L4 overlaps:", out["L4"]["disjointness"][
        "pocket_vs_concurrence"], out["L4"]["disjointness"][
        "pocket_vs_constant_cell"])


if __name__ == "__main__":
    main()
