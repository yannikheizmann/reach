#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l138_l1_table.py — λ138 L1: the corrected per-net wall-class table.

Derives l138-trueclasses.json from the F0-passed battery output
(l138-battery-results.json) plus the frozen exp-042 records.  Purely
DESCRIPTIVE: per-net, per-wall — line, recorded class, TRUE class,
TRUE fired jump values (distinct nonzero lam, exact Fractions),
recorded segment/sample counts — and the full miss table stratified
by miss direction (L1 spec, report.md):

  * not-live -> functional   (DEAD/NO-SEG/NO-SAMPLE -> CK/SHEAF)
  * functional -> not-live   (CK/SHEAF -> DEAD/NO-SEG)
  * live -> live relabels     (SHEAF <-> CK-const)
  * taxonomy-only relabels    (NO-SEG -> OFFBOX; not-live -> not-live)

No classes are recomputed here (the battery is the single source);
exact Fractions throughout; read-only outside this lane directory.
"""
import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
RES_PATH = os.path.join(ROOT, "experiments", "exp-042-h008-pocket-tilt",
                        "results", "exp042-results.json")
BAT_PATH = os.path.join(HERE, "l138-battery-results.json")
OUT_PATH = os.path.join(HERE, "l138-trueclasses.json")

RES = json.load(open(RES_PATH))
BAT = json.load(open(BAT_PATH))

LIVE = ("CK-const", "SHEAF", "OFFBOX")


def miss_direction(rec, true):
    if rec == true:
        return None
    rl, tl = rec in LIVE, true in LIVE
    if true == "OFFBOX":
        return "taxonomy-only: NO-SEG->OFFBOX"
    if not rl and tl:
        return "not-live->functional"
    if rl and not tl:
        return "functional->not-live"
    if rl and tl:
        return "live->live"
    return "taxonomy-only: not-live->not-live"


def main():
    out = {"lane": "lambda138-exp042-trueclasses",
           "layer": "L1 corrected wall-class table",
           "source": "l138-battery-results.json (F0-passed battery)",
           "records": "experiments/exp-042-h008-pocket-tilt/results/"
                      "exp042-results.json (FROZEN, tainted, kept)",
           "conventions": {
               "CK-const": "all FIRED subsegments share one jump "
                           "(dead subsegments do not break constancy)",
               "SHEAF": ">= 2 distinct fired jump values",
               "DEAD": "never fires on the +-4 census box",
               "NO-SEG": "no on-box segment (or beyond-box wall "
                         "that never fires in the certified box)",
               "OFFBOX": "no +-4 segment; fires along its "
                         "certified-box segment (live, off-census)",
           },
           "nets": {}, "miss_table": {}}
    table = {}
    order = [(t, False) for t in RES["trained"]] + \
            [(t, True) for t in RES["random"]]
    for tag, is_random in order:
        b = BAT["nets"][tag]
        stored = (RES["random"] if is_random else RES["trained"])[tag]
        walls = []
        for i, det in enumerate(b["walls"]):
            lams = sorted(set(s["lam"] for s in (det["subsegs"] or [])
                              if s["lam"] is not None
                              and F(s["lam"]) != 0))
            wst = stored["walls"][i]
            walls.append({
                "wall": i, "line": det["line"],
                "rec": det["rec"], "true": det["true"],
                "true_lams": lams,
                "n_segs": wst["n_segs"], "n_sampled": wst["n_sampled"],
                "miss_direction": miss_direction(det["rec"], det["true"]),
            })
        entry = {
            "is_random": is_random, "task": stored["task"],
            "W": b["W"],
            "rec_stratum": stored["stratum"],
            "rec_counts": {c: b["rec_classes"].count(c)
                           for c in set(b["rec_classes"])},
            "true_counts": {c: b["true_classes"].count(c)
                            for c in set(b["true_classes"])},
            "rec_ck": b["rec_ck"], "true_ck": b["true_ck"],
            "true_func": b["true_func"], "npts": b["npts"],
            "walls": walls,
        }
        out["nets"][tag] = entry
        for w in walls:
            md = w["miss_direction"]
            if md:
                table.setdefault(md, []).append(
                    {"net": tag, "wall": w["wall"],
                     "rec": w["rec"], "true": w["true"],
                     "n_segs": w["n_segs"], "n_sampled": w["n_sampled"]})

    for md, rows in table.items():
        for r in rows:
            r["cohort"] = ("T1U3" if out["nets"][r["net"]]["task"]
                           in ("pwl3", "fold")
                           else "T4" if out["nets"][r["net"]]["task"]
                           in ("bump", "xor4") else "ctl")
    out["miss_table"] = {md: {"count": len(rows), "walls": rows}
                         for md, rows in sorted(table.items())}
    with open(OUT_PATH, "w") as fh:
        json.dump(out, fh, indent=1)
    for md, blk in out["miss_table"].items():
        print(f"{md}: {blk['count']}")
    print("wrote", OUT_PATH)


if __name__ == "__main__":
    main()
