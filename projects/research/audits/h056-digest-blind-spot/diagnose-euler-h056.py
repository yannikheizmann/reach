"""X-H56 first-hand diagnosis (2026-11-24, finalization-window
landing adjudication; the P-S40 X-diagnosis precedent): why does
the Euler battery (V-E+F=1, a theorem for any disk subdivision)
fail on tr-bump-a1-s0 and 6 of its mutants?

Hypothesis to verify instrumentally: arrangement_numbers() counts
edges as len(walls) + len(split_pts) + len(boundary), but
split_pts is appended INSIDE the pairwise crossing loop — a
point where >= 3 walls concur appends the same (wall, point)
split once per pair (vertices dedup via a set; split entries do
not).  Read-only diagnostic: no bars, no prereg implications.
Prints, per honest net and per a1-s0 mutant: raw E, deduped E,
the duplicate split entries with their wall concurrency, and
the corrected Euler.  Diagnosis confirmed iff every corrected
Euler == 1 and the duplicate count equals the raw deficit.
"""
import os
import sys
from collections import Counter
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h056p1_probe as P


def instrumented(fc):
    walls = fc["walls"]
    pts = set(P.CORNERS)
    ivs = []
    for (line, cp, (tlo, thi)) in walls:
        rec = (line, tlo, thi,
               P.line_point(line, tlo), P.line_point(line, thi))
        ivs.append(rec)
        pts.add(rec[3])
        pts.add(rec[4])
    split_list = []
    for a in range(len(ivs)):
        for b in range(a + 1, len(ivs)):
            la, lb = ivs[a][0], ivs[b][0]
            if la == lb:
                continue
            A1, B1, C1 = la
            A2, B2, C2 = lb
            det = A1 * B2 - A2 * B1
            if det == 0:
                continue
            x = F(-(C1 * B2 - C2 * B1), det)
            y = F(-(A1 * C2 - A2 * C1), det)
            if abs(x) > 2 or abs(y) > 2:
                continue
            pt = (x, y)
            for w in (a, b):
                line, tlo, thi = ivs[w][0], ivs[w][1], ivs[w][2]
                t = P.tparam(line, pt)
                if tlo < t < thi:
                    pts.add(pt)
                    split_list.append((w, pt))
    cnt = Counter(split_list)
    dupes = {k: v for k, v in cnt.items() if v > 1}
    boundary = {p for p in pts
                if (p[0] in (F(-2), F(2)) and abs(p[1]) <= 2)
                or (p[1] in (F(-2), F(2)) and abs(p[0]) <= 2)}
    V = len(pts)
    E_raw = len(walls) + len(split_list) + len(boundary)
    E_fix = len(walls) + len(cnt) + len(boundary)
    return {"V": V, "E_raw": E_raw, "E_fix": E_fix,
            "n_dup_entries": len(split_list) - len(cnt),
            "dupes": dupes, "ivs": ivs, "F": fc["n_pieces"]}


def walls_through(ivs, pt):
    """Walls whose closed interval contains pt (concurrency)."""
    out = []
    for k, (line, tlo, thi, _, _) in enumerate(ivs):
        t = P.tparam(line, pt)
        if tlo <= t <= thi:
            out.append((k, tuple(str(v) for v in line)))
    return out


def main():
    nets, ok = P.load_universe()
    print("loader_ok:", ok)
    tags = list(P.HONEST_ORDER)
    base = P.build_base(nets, tags)
    print("== honest nets ==")
    a1 = None
    for tag in tags:
        fc = P.function_complex(list(base[tag].cells),
                                list(base[tag].terms))
        r = instrumented(fc)
        er = r["V"] - r["E_raw"] + r["F"]
        ef = r["V"] - r["E_fix"] + r["F"]
        print("%-15s V=%d E_raw=%d E_fix=%d F=%d "
              "euler_raw=%d euler_fix=%d dup_entries=%d"
              % (tag, r["V"], r["E_raw"], r["E_fix"], r["F"],
                 er, ef, r["n_dup_entries"]))
        if tag == "tr-bump-a1-s0":
            a1 = r
    print()
    print("== offending points on tr-bump-a1-s0 ==")
    for (w, pt), mult in sorted(a1["dupes"].items()):
        thru = walls_through(a1["ivs"], pt)
        print("point %s: wall %d split x%d; %d walls through: %s"
              % (pt, w, mult, len(thru), thru))
    print()
    print("== a1-s0 mutants ==")
    muts = P.mutant_instances(base)
    for inst in sorted(muts, key=lambda z: z["id"]):
        if "tr-bump-a1-s0" not in inst["id"]:
            continue
        fc = P.function_complex(list(inst["art"].cells),
                                list(inst["art"].terms))
        r = instrumented(fc)
        er = r["V"] - r["E_raw"] + r["F"]
        ef = r["V"] - r["E_fix"] + r["F"]
        flag = "OK" if ef == 1 else "STILL-BROKEN"
        print("%-32s euler_raw=%d euler_fix=%d dup=%d %s"
              % (inst["id"], er, ef,
                 r["n_dup_entries"], flag))
    print()
    print("diagnosis: split_pts double-counts under >=3-wall "
          "concurrency (pairwise appends); dedup restores "
          "Euler=1 everywhere iff all euler_fix above are 1.")


if __name__ == "__main__":
    main()
