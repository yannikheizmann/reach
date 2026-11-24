#!/usr/bin/env python3
"""λ153 SUPPLEMENT (dated 2026-11-22, post-b318d97): the confound-table
read under the ORCHESTRATOR'S W reading (census total n_walls), not the
lane's registered W (census n_onbox).

WHY THIS EXISTS. The orchestrator's dated correction layer (b318d97, in
audits/lambda152-creative-candidates/report.md) pins, first-hand from
the frozen λ149 join: W==nf on 8,447/8,821 (95.75%), W>nf on 374 — and
is BINDING on the λ153 adjudication: "check the lane's L0 W-definition
pin FIRST (census n_walls vs λ126 stream walls vs κ_v on-box walls are
three distinct columns) ... λ153's L2 confound table must be read with
this prior."

The lane's L0 pin (skeleton §1.3 item 3, frozen at b22595b BEFORE the
run) is W := census n_onbox (the form's wall count — the wall set the
K-C form is actually built from), with census total n_walls carried as
the secondary descriptive column `sec_n_walls_census`. Under that pin
the decoupled stratum is 358 nets. The orchestrator's 374 is the SAME
corpus under the TOTAL-walls reading. This supplement runs the IDENTI-
CAL confound machinery (λ150's key_structure_test, consumed verbatim,
sha-pinned) with the stratum and the W key re-defined to total walls,
so the results layer can report the confound read BOTH ways. The regis-
tered bar read (358-stratum) is untouched — bars stand VERBATIM; this
is the prior-reading supplement the correction calls for, not a re-run.

NO new regime measurements: winners/ops come from the frozen pass
records (pass-l153.json). Exact Fractions in every decision path
(fractions-as-counts); no floats. CPU cost: seconds.
"""

import hashlib
import importlib.util
import json
import os
import sys
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
L150 = os.path.join(ROOT, "audits", "lambda150-regime-key")
PIN_L150 = ("4af18a4e10681303673a0d94b0e861462e152f5c4b1bf6431"
            "9045bab10e701d0")


def _load():
    h = hashlib.sha256(open(os.path.join(L150, "l150_regimekey.py"),
                            "rb").read()).hexdigest()
    if h != PIN_L150:
        raise SystemExit("SHA256 PIN MISMATCH l150_regimekey.py: %s" % h)
    spec = importlib.util.spec_from_file_location(
        "l150_regimekey_l153supp",
        os.path.join(L150, "l150_regimekey.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["l150_regimekey_l153supp"] = mod
    spec.loader.exec_module(mod)
    return mod


l150 = _load()
D_OPS = 24

per = json.load(open(os.path.join(HERE, "pass-l153.json")))["per_net"]
assert len(per) == 8821, len(per)

cells = []
for r in per:
    cells.append({
        "id": "net%d" % r["net"], "net": r["net"], "slice": 0,
        "totals": {k: F(v) for k, v in
                   (("form-eval", F(r["ops_sc1"])),
                    ("D", F(D_OPS)), ("R", F(r["R_ops"])))},
        "winners": set(r["winners"]), "rep": r["rep"],
    })

# keys under the TOTAL-W reading: n_walls := sec_n_walls_census
keys_tot = {}
for r in per:
    k = dict(r["keys"])
    k["n_walls"] = r["keys"]["sec_n_walls_census"]
    keys_tot[r["net"]] = k

keydefs = ["n_functional", "n_walls", "supp", "c_geo",
           ("n_functional", "n_walls"), ("n_functional", "supp"),
           ("n_functional", "c_geo"), ("n_walls", "supp"),
           ("n_walls", "c_geo"), ("supp", "c_geo")]


def kname(kd):
    return "+".join(kd) if isinstance(kd, tuple) else kd


def stratum_test(stratum, tag):
    if not stratum:
        return {"stratum": tag, "n": 0}
    ids = {r["net"] for r in stratum}
    cells_s = [c for c in cells if c["net"] in ids]
    keys_s = {r["net"]: keys_tot[r["net"]] for r in stratum}
    t = l150.key_structure_test(cells_s, keys_s, keydefs,
                                lambda c: c["slice"])
    return {"stratum": tag, "n": len(stratum),
            "fractions": {kname(k): {"lenient": v["fraction_lenient"],
                                      "strict": v["fraction_strict"],
                                      "matched": v["matched_lenient"],
                                      "cells": v["cells"]}
                          for k, v in t.items()},
            "realized_rules": {kname(k): v["realized_rule"]
                               for k, v in t.items()}}


# ---- strata under the TOTAL-W reading --------------------------------
dec_tot = [r for r in per
           if r["keys"]["sec_n_walls_census"] > r["nf"]]
cpl_tot = [r for r in per
           if r["keys"]["sec_n_walls_census"] == r["nf"]]
lt_tot = [r for r in per
          if r["keys"]["sec_n_walls_census"] < r["nf"]]
assert len(dec_tot) == 374 and len(cpl_tot) == 8447 and not lt_tot

conf_tot = {"decoupled_Wtot_gt_nf": stratum_test(dec_tot, "Wtot>nf"),
            "coupled_Wtot_eq_nf": stratum_test(cpl_tot, "Wtot=nf"),
            "decoupled_n": len(dec_tot), "coupled_n": len(cpl_tot)}

# ---- the 16-net off-box boundary inventory ----------------------------
# nets where TOTAL W > nf but ON-BOX W == nf (the stratum difference):
# all their walls sit OFF the census box, so the built form sees W=nf.
b16 = [r for r in per
       if (r["keys"]["sec_n_walls_census"] > r["nf"])
       != (r["W"] > r["nf"])]
assert len(b16) == 16, len(b16)
assert all(r["keys"]["sec_n_walls_census"] > r["nf"] and
           r["W"] == r["nf"] for r in b16)
boundary16 = [{"net": r["net"], "nf": r["nf"], "W_onbox": r["W"],
               "W_total": r["keys"]["sec_n_walls_census"],
               "winners": r["winners"], "rep": r["rep"],
               "ops_sc1": r["ops_sc1"], "R_ops": r["R_ops"]}
              for r in sorted(b16, key=lambda r: r["net"])]

# ---- the bar read under the TOTAL-W reading (supplement only) ---------
d = conf_tot["decoupled_Wtot_gt_nf"]
nf_fr = F(d["fractions"]["n_functional"]["matched"],
          d["fractions"]["n_functional"]["cells"])
w_fr = F(d["fractions"]["n_walls"]["matched"],
         d["fractions"]["n_walls"]["cells"])
bars_tot = {"BAR-KEY-CONFOUND-RESOLVED_under_Wtot":
            {"nf_fraction": "%d/%d" % (nf_fr.numerator, nf_fr.denominator),
             "w_fraction": "%d/%d" % (w_fr.numerator, w_fr.denominator),
             "nf_ge95": nf_fr >= F(95, 100),
             "w_ge95": w_fr >= F(95, 100),
             "fires": (nf_fr >= F(95, 100) and w_fr >= F(95, 100))}}

# ---- reconciliation table (both readings, side by side) ---------------
rec = {
    "corpus": {"N": 8821, "sum_nf": sum(r["nf"] for r in per),
               "nf_eq_0": sum(1 for r in per if r["nf"] == 0)},
    "W_onbox_reading": {
        "W_definition": "census n_onbox (the lane's REGISTERED W, "
                        "skeleton §1.3 item 3, frozen b22595b)",
        "W_eq_nf": sum(1 for r in per if r["W"] == r["nf"]),
        "W_gt_nf": sum(1 for r in per if r["W"] > r["nf"]),
        "W_lt_nf": sum(1 for r in per if r["W"] < r["nf"]),
        "W_eq_0_nf_eq_0": sum(1 for r in per
                              if r["W"] == 0 and r["nf"] == 0),
    },
    "W_total_reading": {
        "W_definition": "census total n_walls (the orchestrator's "
                        "b318d97 pin; the lane's sec_n_walls_census "
                        "secondary column)",
        "W_eq_nf": 8447, "W_gt_nf": 374, "W_lt_nf": 0,
        "note": "matches the correction's pin exactly "
                "(8,447 / 374 / Σnf 23,180 / nf=0 1,572)",
    },
    "stratum_gap": {
        "n_nets_decoupled_only_under_total": len(b16),
        "why": "off-box walls only: census total n_walls > nf while the "
               "on-box wall count (the built form's W) == nf",
        "nf_eq0_with_W_onbox_gt0":
            sum(1 for r in per if r["nf"] == 0 and r["W"] > 0),
        "note_1552_vs_1572": "nf=0 on 1,572 nets (both readings); of "
                             "those, 1,552 have on-box W=0 as well — "
                             "the 20 with nf=0, W>0 lie INSIDE the "
                             "decoupled stratum under both readings; "
                             "no 1,552/1,572 contradiction exists",
    },
}

out = {"mode": "supplement-wtotal",
       "trigger": "orchestrator dated correction b318d97 (binding on "
                  "the λ153 adjudication)",
       "registered_read_unchanged":
           "pass-l153.json / map-l153.json (W := census n_onbox, "
           "decoupled n=358); bars stand VERBATIM as frozen",
       "reconciliation": rec,
       "confound_under_Wtotal": conf_tot,
       "bar_read_under_Wtotal": bars_tot,
       "boundary16_offbox_only": boundary16}

with open(os.path.join(HERE, "supp-wtotal-l153.json"), "w") as f:
    json.dump(out, f, indent=1, default=str)
    f.write("\n")

print("decoupled (Wtot>nf): n=%d" % conf_tot["decoupled_n"])
print("  nf  lenient:", d["fractions"]["n_functional"]["lenient"])
print("  Wtot lenient:", d["fractions"]["n_walls"]["lenient"])
print("bar under Wtot:", bars_tot["BAR-KEY-CONFOUND-RESOLVED_under_Wtot"])
print("boundary16 nets:", [r["net"] for r in boundary16])
print("coupled (Wtot=nf): n=%d" % conf_tot["coupled_n"])
