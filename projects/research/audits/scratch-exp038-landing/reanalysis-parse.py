#!/usr/bin/env python3
"""Parse the 288-line frozen transcript snapshot into structured rung records.

Input (read-only): transcript-snapshot-288lines.txt
Output: JSON to stdout (consumed by reanalysis-exp038-hypotheses.py).

Does NOT count rand18 rung-2 (mid-flight, no certificate/localization).
Every parsed item carries its 1-based snapshot line number.
"""
import json, re
from fractions import Fraction

SNAP = "/Users/yannikheizmann/github/research/audits/scratch-exp038-landing/transcript-snapshot-288lines.txt"

net_re   = re.compile(r"^NET rand(\d+): (\d+) walls, (\d+) triple points$")
form_re  = re.compile(r"^  forms (\d+) \(walls (\d+)\), atoms (\d+)$")
cons_re  = re.compile(r"^  iter (\d+): consistent over (\d+) pts \(rank (\d+)\), ladder fails (\d+) \(([\d.]+)s\)$")
inc_re   = re.compile(r"^  iter (\d+): INCONSISTENT over (\d+) pts \(rank (\d+)\) \(([\d.]+)s\)$")
cell_re  = re.compile(r"^  cell-wise: False over (\d+) cells \((\d+) bad\) \(([\d.]+)s\)$")
cert_re  = re.compile(r"^  certificate: (\d+) weights, (\d+)/(\d+) atoms, integral f = 1, verified=(\w+)$")
loc_re   = re.compile(r"^  localization: \{'support': (\d+), 'd2_min': '([^']+)', 'd2_median': '([^']+)', 'mass_within_quarter': '([^']+)'\}$")

def parse_loc(v):
    return str(Fraction(v))  # exact normalized fraction string

def main():
    with open(SNAP) as f:
        lines = f.read().splitlines()
    assert len(lines) == 288, len(lines)

    nets = []
    net = rung = None
    for idx, raw in enumerate(lines, start=1):
        line = raw.rstrip("\n")
        m = net_re.match(line)
        if m:
            net = {"net": "rand" + m.group(1), "walls": int(m.group(2)),
                   "triples": int(m.group(3)), "net_line": idx, "rungs": []}
            nets.append(net)
            rung = None
            continue
        m = form_re.match(line)
        if m:
            rung = {"forms": int(m.group(1)), "walls": int(m.group(2)),
                    "atoms": int(m.group(3)), "forms_line": idx,
                    "iters": [], "cellwise": [], "resolved": False}
            net["rungs"].append(rung)
            continue
        m = cons_re.match(line)
        if m:
            rung["iters"].append({"k": int(m.group(1)), "type": "consistent",
                                  "pts": int(m.group(2)), "rank": int(m.group(3)),
                                  "fails": int(m.group(4)), "sec": float(m.group(5)),
                                  "line": idx})
            continue
        m = inc_re.match(line)
        if m:
            rung["iters"].append({"k": int(m.group(1)), "type": "INCONSISTENT",
                                  "pts": int(m.group(2)), "rank": int(m.group(3)),
                                  "fails": None, "sec": float(m.group(4)),
                                  "line": idx})
            continue
        m = cell_re.match(line)
        if m:
            rung["cellwise"].append({"cells": int(m.group(1)), "bad": int(m.group(2)),
                                      "sec": float(m.group(3)), "line": idx})
            continue
        m = cert_re.match(line)
        if m:
            rung["cert"] = {"weights": int(m.group(1)), "atoms": int(m.group(2)),
                            "verified": m.group(4) == "True", "line": idx}
            continue
        m = loc_re.match(line)
        if m:
            rung["loc"] = {"support": int(m.group(1)), "d2_min": parse_loc(m.group(2)),
                           "d2_median": parse_loc(m.group(3)),
                           "mass": parse_loc(m.group(4)), "line": idx}
            rung["resolved"] = bool(rung.get("cert") and rung.get("loc")
                                    and rung["cert"]["verified"]
                                    and rung["iters"][-1]["type"] == "INCONSISTENT")
            continue
        if line.strip() == "" or line.startswith("FC-P3") or net is None:
            continue
        raise ValueError(f"unparsed line {idx}: {line!r}")

    # sanity: count resolved rungs
    resolved = [(n["net"], ri) for n in nets for ri, r in enumerate(n["rungs"]) if r["resolved"]]
    print(json.dumps({"nets": nets, "n_resolved_rungs": len(resolved)}, default=str), file=__import__("sys").stderr)
    print(json.dumps({"nets": nets}))

if __name__ == "__main__":
    main()
