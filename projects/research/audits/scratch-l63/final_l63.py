#!/usr/bin/env python3
"""L63 final checks:
(A) fb1b's recorded first-direction `mech` == my rerun's first-direction
    fine diff (mapped back to fb1b token names), all 144 points.
(B) UNION-law verification from my rerun (the note's calibration section).
(C) corrected union sliver separator check.
(D) coarseness inventory (which of the 4 glued counts ever move).
"""
import json, re
from fractions import Fraction as F
from collections import Counter

EXP = 'experiments/exp-026-wall-corner-locus-equality'
fb1b = json.load(open(EXP + '/fb1b-results.json'))
rr = json.load(open('audits/scratch-l63/l63-rerun.json'))


def parse(s):
    return tuple(F(int(a), int(b)) for a, b in
                 re.findall(r"Fraction\((-?\d+), (\d+)\)", s))


pts = {parse(k): v for k, v in fb1b['points'].items()}
rr = {parse(k): v for k, v in rr.items()}


def strata(w, d, nu):
    W = abs(w); st = []
    if nu == 0: st.append("reader-sign")
    if nu == 1: st.append("kink-cancel")
    if d == 2 * W: st.append("edge+")
    if d == -2 * W: st.append("edge-")
    if d == 2 * nu + 2 * W and nu > 0: st.append("tilted")
    if d == 2 * nu + 2 * W and nu < 0: st.append("tilted-shadowed")
    if d == -(2 * nu + 2 * W): st.append("shadowed-corner")
    return st


def fine_firstdir(p):
    for dn in ("w+", "w-", "d+", "d-", "n+", "n-"):
        df = rr[p]["diffs"][dn]
        if df:
            return {t.replace(" ", "") for t in df}
    return set()


def fine_union(p):
    u = set()
    for df in rr[p]["diffs"].values():
        u |= {t.replace(" ", "") for t in df}
    return u


def fb1b_norm(mech):
    out = set()
    for m in mech:
        m = m.replace(" ", "")
        if m.startswith("small_glob"):
            out.add("small_glob")
        elif m.startswith("big_glob"):
            out.add("big_glob")
        else:
            out.add(m)
    return out


def to_fb1b_tokens(fine):
    out = set()
    for t in fine:
        if t.startswith("small.") or t.startswith("big."):
            out.add(t.split(".")[0] + "_glob")
        elif t.endswith("!presence"):
            out.add(t)
        else:
            head, field = t.rsplit(".", 1)
            field = {"cells_P": "cells", "cells_Q": "cells"}.get(field, field)
            out.add(head.replace("p(", "parent(") + "." + field)
    return out


J = sorted(p for p, v in rr.items() if v["jump"])
print("(A) fb1b mech == my rerun first-direction diff (all 144):")
bad = []
for p in J:
    if to_fb1b_tokens(fine_firstdir(p)) != fb1b_norm(pts[p]["mech"]):
        bad.append((p, sorted(pts[p]["mech"]), sorted(fine_firstdir(p))))
print("   mismatches:", len(bad))
for b in bad[:5]:
    print("   ", b)

print("\n(D) coarseness inventory: which fine tokens ever move (union):")
cnt = Counter(t for p in J for t in fine_union(p))
for t, c in sorted(cnt.items()):
    print(f"   {t}: {c}")
print("   f_B ever moves?  small.f_B:", cnt.get("small.f_B", 0),
      " big.f_B:", cnt.get("big.f_B", 0))
print("   ref_B: small", cnt.get("small.ref_B", 0),
      " big", cnt.get("big.ref_B", 0))

print("\n(C) UNION sliver separator (reader-sign, nu=0, all 51):")
RS = [p for p in J if "reader-sign" in strata(*p)]
dev = [(p, abs(p[1]) <= 2 * abs(p[0]),
        any(t.startswith("p(1,1).cells") for t in fine_union(p)))
       for p in RS]
bad = [d for d in dev if d[1] != d[2]]
print("   deviations:", len(bad), bad)
n_with = sum(1 for d in dev if d[2])
print("   with cells:", n_with, " without:", len(RS) - n_with)
RSpure = [p for p in RS if strata(*p) == ["reader-sign"]]
print("   pure reader:", len(RSpure),
      " small_glob(union) at all pure:",
      all(any(t.startswith("small.") for t in fine_union(p)) for p in RSpure))
devp = [p for p in RSpure
        if (abs(p[1]) <= 2 * abs(p[0]))
        != any(t.startswith("p(1,1).cells") for t in fine_union(p))]
print("   pure-reader sliver deviations (union):", len(devp))
n_withp = sum(1 for p in RSpure
              if any(t.startswith("p(1,1).cells") for t in fine_union(p)))
print("   pure reader: cells with/without:", n_withp, "/", len(RSpure) - n_withp)

print("\n(B) full UNION LAW check (all 144):")


def union_pattern(p):
    w, d, nu = p
    W = abs(w); st = strata(*p); out = set()
    if "edge+" in st:
        out |= {"parent(0,0).cells", "parent(0,1).cells", "small_glob"}
    if "edge-" in st:
        out |= {"parent(1,0).cells", "parent(1,1).cells", "small_glob"}
    if "tilted" in st:
        out |= {"parent(1,1).cells", "small_glob"}
    if "reader-sign" in st:
        out |= {"big_glob", "parent(0,1).survP", "parent(0,1).survQ",
                "parent(1,1).survP", "parent(1,1).survQ", "small_glob"}
        if abs(d) <= 2 * W:
            out.add("parent(1,1).cells")
    if "kink-cancel" in st:
        out.add("big_glob")
        if d > -2 * W:
            out.add("small_glob")
    return out


viol = []
for p in J:
    if to_fb1b_tokens(fine_union(p)) != union_pattern(p):
        viol.append((p, strata(*p), sorted(to_fb1b_tokens(fine_union(p))),
                     sorted(union_pattern(p))))
print("   UNION-law violations over the 144 jump points:", len(viol))
for v in viol[:10]:
    print("   ", v)
# non-jump points must be calm under KEY2 (already in item 1) and their
# union diff must be empty
calm_bad = [p for p, v in rr.items() if not v["jump"] and fine_union(p)]
print("   non-jump points with nonempty fine union diff:", len(calm_bad))

print("\n   kink u1-live under union (pure, 41):")
KCp = [p for p in J if strata(*p) == ["kink-cancel"]]
bad = [p for p in KCp
       if (p[1] > -2 * abs(p[0]))
       != any(t.startswith("small.") for t in fine_union(p))]
print("     deviations:", len(bad))
bad = [p for p in KCp if not any(t.startswith("big.") for t in fine_union(p))]
print("     pure kink without big_glob(union):", len(bad))

print("\n   kink∧tilted under union (2 points):")
KT = [p for p in J if "kink-cancel" in strata(*p) and "tilted" in strata(*p)]
for p in KT:
    print("     ", p, sorted(fine_union(p)))
print("\n   tilted-pure (6) under union:")
for p in J:
    if strata(*p) == ["tilted"]:
        print("     ", p, sorted(fine_union(p)))

print("\n(E) edge-superposed reader-sign points, FIRST-DIRECTION detail:")
for p in sorted(RS):
    if "edge+" in strata(*p) or "edge-" in strata(*p):
        print("   ", p, strata(*p), "sliver(|d|<=2W):",
              abs(p[1]) <= 2 * abs(p[0]), "fb1b mech:", pts[p]["mech"],
              "dirs:", pts[p]["dirs"])
