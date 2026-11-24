#!/usr/bin/env python3
"""λ114 — V4: the INDEPENDENT recount of every join number (pre-commit
verification, preregistered report.md §5 V4).

Deliberately separate code path from atlas.py (fresh parse of the frozen
λ105 records; types/strata/cohorts re-derived with independently
structured logic; nothing imported from atlas.py). Same-author caveat:
"independent" here means a second implementation + second parse, not a
second author — the orchestrator's adjudication is the external check.

Recounts, and compares against atlas.py's committed outputs
(atlas-tables.json) and the numbers quoted in report.md's results layer:
  1. total-record integrity (10,000; ids 1..10000; par_keys vs the
     record's own params via profile.py's par_key — read-only use).
  2. M-class sizes; per-M build-fail / census-incomplete counts.
  3. T-type count; top-16 coverage; tail mass.
  4. the flat-rich decomposition (per-T-type within the λ105 primary
     cohort) for every type quoted in the report.
  5. the k-histogram split by M-class (the k=4 ⇒ DUP datum).
  6. the machinery-behavior proxies (KINK hazard-absent; P2A
     lvl1-kink-absent; P2B zero build-fails).
  7. the λ105 headline aggregates (second independent reproduction).
  8. a MECHANISTIC spot-check of the LC structural-zero explanation
     (all built walls of LC|P,P,R,R nets pairwise parallel).
  9. a second profile.py cross-check on a DIFFERENT pinned sample
     (nets 5001..5100 + the report's witness ids).
"""

import json
import sys
from collections import Counter
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
sys.path.insert(0, R + "/audits/lambda99-h017-profile-seed")
import profile as P  # noqa: E402  (safe, read-only use)

FAILS = []


def check(name, got, want):
    ok = got == want
    if not ok:
        FAILS.append((name, got, want))
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got}"
          + ("" if ok else f" want {want}"))


# ---- independent type derivation (different structure from atlas.py) --

def row_kind(W1r, b1i):
    """('ZERO'|'CONST'|'LINE', 3-vector)."""
    v = (F(W1r[0]), F(W1r[1]), F(b1i))
    if v == (F(0), F(0), F(0)):
        return "ZERO", v
    if v[0] == 0 and v[1] == 0:
        return "CONST", v
    return "LINE", v


def l1_code(W1, b1):
    (k0, v0), (k1, v1) = row_kind(W1[0], b1[0]), row_kind(W1[1], b1[1])
    if "ZERO" in (k0, k1):
        other = k0 if k0 != "ZERO" else k1
        return {"LINE": "LZ", "CONST": "CZ", "ZERO": "ZZ"}[other]
    # proportional?
    if k0 == "CONST" and k1 == "CONST":
        return "CC"
    if k0 != k1:
        return "LC"
    # both LINE
    cross = (v0[1] * v1[2] - v0[2] * v1[1],
             v0[2] * v1[0] - v0[0] * v1[2],
             v0[0] * v1[1] - v0[1] * v1[0])
    if cross != (0, 0, 0):
        return "LL"
    kap = v1[0] / v0[0] if v0[0] != 0 else v1[1] / v0[1]
    return "PA1" if kap == 1 else ("PA+" if kap > 0 else "PA-")


def state_code(W1, b1, W2, b2, outw, s):
    """Independent state typing: returns (code, class_line, AeqB, lam)."""
    fs = []
    for j in range(2):
        r0 = F(0)
        r1 = F(0)
        bb = F(b2[j])
        for i in range(2):
            if s[i]:
                r0 += F(W2[j][i]) * F(W1[i][0])
                r1 += F(W2[j][i]) * F(W1[i][1])
                bb += F(W2[j][i]) * F(b1[i])
        fs.append((r0, r1, bb))
    live = [j for j in (0, 1) if F(outw[j]) != 0]
    lines = {}
    for j in live:
        if (fs[j][0], fs[j][1]) != (0, 0):
            u = P.norm_line(fs[j][0], fs[j][1], fs[j][2])
            lines[j] = u
    nl = len(lines)
    if len(live) == 0:
        return "E", None, None, None
    if len(live) == 1:
        return ("M" if nl else "N"), None, None, None
    if nl == 0:
        return "R", None, None, None
    if nl == 1:
        return "Q", None, None, None
    js = sorted(lines)
    if lines[js[0]] != lines[js[1]]:
        return "P", None, None, None
    u = lines[js[0]]
    lam = fs[js[1]][0] / fs[js[0]][0] if fs[js[0]][0] != 0 \
        else fs[js[1]][1] / fs[js[0]][1]
    A = F(0)
    Bv = F(0)
    for j in js:
        c = fs[j][0] / u[0] if u[0] != 0 else fs[j][1] / u[1]
        w = F(outw[j])
        if c > 0:
            A += w * c
        else:
            Bv += w * c
    if lam == 1:
        # D classes carry A/B as data too (verdict either way); the
        # cross-check compares them against profile.py's own D-class A/B.
        return "D", u, A == Bv, 1
    v = "G" if A == Bv else "K"
    return v + ("-" if lam < 0 else "+"), u, A == Bv, lam


def classify2(W1, b1, W2, b2, outw):
    l1 = l1_code(W1, b1)
    sc = [state_code(W1, b1, W2, b2, outw, s)
          for s in ((0, 0), (0, 1), (1, 0), (1, 1))]
    codes = [x[0] for x in sc]
    has = lambda ch: any(c[0] == ch for c in codes)  # noqa: E731
    # detector flags (λ92 convention, independent derivation)
    (k0, v0), (k1, v1) = row_kind(W1[0], b1[0]), row_kind(W1[1], b1[1])
    p2b = "ZERO" in (k0, k1)
    p2a = (not p2b) and k0 in ("LINE", "CONST") and k1 in ("LINE", "CONST") \
        and (v0, v1) != ((0, 0, 0),) * 2 and (
        (v0[1] * v1[2] - v0[2] * v1[1],
         v0[2] * v1[0] - v0[0] * v1[2],
         v0[0] * v1[1] - v0[1] * v1[0]) == (0, 0, 0))
    if has("K"):
        M = "KINK"
    elif has("G"):
        M = "GLUE"
    elif p2a:
        M = "P2A"
    elif p2b:
        M = "P2B"
    elif "D" in codes:
        M = "DUP"
    else:
        M = "CLEAN"
    T = l1 + "|" + ",".join(sorted(codes))
    return M, T, codes, l1, sc


def main():
    recs = {}
    with open(R + "/audits/lambda105-census-base-rate/"
              "census-records.jsonl") as fh:
        for line in fh:
            r = json.loads(line)
            recs[r["net"]] = r
    check("record count", len(recs), 10000)
    check("id set", (min(recs), max(recs), len(set(recs))), (1, 10000, 10000))

    tab = json.load(open(R + "/audits/lambda114-stratum-atlas/"
                         "atlas-tables.json"))

    # ---- classify everything (independent path) + par_key integrity ----
    par_bad = 0
    M_of, T_of, codes_of, sc_of = {}, {}, {}, {}
    Msize = Counter()
    Tsize = Counter()
    for n, r in sorted(recs.items()):
        W1 = [[F(x) for x in row] for row in r["params"][0]]
        b1 = [F(x) for x in r["params"][1]]
        W2 = [[F(x) for x in row] for row in r["params"][2]]
        b2 = [F(x) for x in r["params"][3]]
        outw = [F(x) for x in r["params"][4]]
        if P.par_key(W1, b1, W2, b2, outw) != r["par_key"]:
            par_bad += 1
        M, T, codes, l1, sc = classify2(W1, b1, W2, b2, outw)
        M_of[n] = M
        T_of[n] = T
        codes_of[n] = codes
        sc_of[n] = sc
        Msize[M] += 1
        Tsize[T] += 1
    check("par_key integrity (record params)", par_bad, 0)
    check("M sizes", dict(Msize), tab["counts"]["M_sizes"])
    check("T-type count", len(Tsize), tab["counts"]["types"])
    top16 = sum(v for _, v in Tsize.most_common(16))
    check("top-16 mass", top16, tab["counts"]["top16"])
    check("tail beyond top-16", 10000 - top16, 1125)

    # ---- per-M build-fail / incomplete (headline report numbers) ------
    want_M = {"CLEAN": (0, 1036, 8491, 7455, 3558),
              "KINK": (4, 154, 683, 0, 0),
              "DUP": (0, 31, 330, 299, 179),
              "P2A": (80, 87, 183, 0, 0),
              "P2B": (0, 128, 168, 0, 0),
              "GLUE": (56, 10, 145, 0, 0)}
    for m, (bf, inc, n, prim, fr) in want_M.items():
        nets = [x for x in M_of if M_of[x] == m]
        check(f"M={m} size", len(nets), n)
        got_bf = sum(1 for x in nets if recs[x]["status"] == "build_fail")
        check(f"M={m} build_fail", got_bf, bf)

        def complete(r):
            cc = r.get("census")
            if cc is None:
                return False
            oc = cc["oracle_check"]
            return (cc["n_anomalous_subseg"] == 0
                    and cc["n_undetermined_walls"] == 0
                    and not cc["origin_violations"]
                    and oc["n_checked"] >= 8
                    and oc["n_match"] == oc["n_checked"]
                    and not cc["census_box_exceeds_certified"])
        built = [x for x in nets if recs[x]["status"] == "ok"]
        got_inc = sum(1 for x in built if not complete(recs[x]))
        check(f"M={m} census-incomplete", got_inc, inc)
        gp = [x for x in built if not recs[x]["stratum"]["flagged"]
              and complete(recs[x])]
        check(f"M={m} primary", len(gp), prim)
        check(f"M={m} primary flat_rich",
              sum(1 for x in gp if recs[x]["census"]["flat_rich"]), fr)

    # ---- flat-rich decomposition per T-type (quoted types) ------------
    prim_of = {}
    for n, r in recs.items():
        cc = r.get("census")
        prim_of[n] = (r["status"] == "ok" and cc is not None
                      and not r["stratum"]["flagged"] and (
                          cc["n_anomalous_subseg"] == 0
                          and cc["n_undetermined_walls"] == 0
                          and not cc["origin_violations"]
                          and cc["oracle_check"]["n_checked"] >= 8
                          and cc["oracle_check"]["n_match"]
                          == cc["oracle_check"]["n_checked"]
                          and not cc["census_box_exceeds_certified"]))
    check("primary cohort size", sum(prim_of.values()), 7754)
    check("primary flat_rich",
          sum(1 for n in prim_of if prim_of[n]
              and recs[n]["census"]["flat_rich"]), 3737)
    quoted = {"LL|P,P,P,R": (1604, 1318), "LL|P,P,Q,R": (1857, 1095),
              "LL|M,M,M,N": (1617, 1003), "LL|Q,Q,Q,R": (248, 142),
              "LL|D,P,P,R": (125, 104), "LL|D,P,Q,R": (102, 58),
              "LL|M,M,N,N": (782, 0), "LL|E,E,E,E": (264, 0),
              "LL|P,Q,Q,R": (307, 0), "LL|P,P,R,R": (204, 0),
              "LC|P,P,R,R": (150, 0), "LC|M,M,N,N": (84, 0),
              "LC|Q,Q,R,R": (88, 0), "LL|Q,Q,R,R": (134, 0),
              "LL|N,N,N,N": (89, 0), "LL|D,D,D,R": (41, 17)}
    for tk, (np_, fr) in quoted.items():
        got_np = sum(1 for n in prim_of if prim_of[n] and T_of[n] == tk)
        got_fr = sum(1 for n in prim_of if prim_of[n] and T_of[n] == tk
                     and recs[n]["census"]["flat_rich"])
        check(f"T={tk} primary n", got_np, np_)
        check(f"T={tk} primary flat_rich", got_fr, fr)

    # ---- k-histogram by M (the k=4 ⇒ DUP datum) ------------------------
    kh = Counter()
    for n in prim_of:
        if prim_of[n]:
            for fl in recs[n]["census"]["flats_func"]:
                kh[(M_of[n], fl["k"])] += 1
    check("k-hist CLEAN", {k: v for (m, k), v in kh.items()
                           if m == "CLEAN"}, {3: 5386})
    check("k-hist DUP", {k: v for (m, k), v in kh.items()
                         if m == "DUP"}, {3: 239, 4: 35})
    check("k-hist total", dict(Counter(k for (_, k), v in kh.items()
                                       for _ in range(v))),
          {3: 5625, 4: 35})

    # ---- machinery-behavior proxies --------------------------------------
    def r1(line):
        return P.norm_line(F(line[0]), F(line[1]), F(line[2]))
    kink_haz = kink_nets = 0
    p2a_abs = p2a_nets = 0
    p2b_bf = 0
    for n, r in recs.items():
        if r["status"] != "ok":
            if M_of[n] == "P2B":
                p2b_bf += 1
            continue
        walls = {r1(w["line"]) for w in r["census"]["walls"]}
        if M_of[n] == "KINK":
            kink_nets += 1
            if any(sc[0].startswith("K") and sc[1] is not None
                   and sc[1] not in walls for sc in sc_of[n]):
                kink_haz += 1
        if M_of[n] == "P2A" and codes_of[n] and True:
            # level-1 kink line (non-CC only)
            l1 = T_of[n].split("|")[0]
            if l1 != "CC":
                p2a_nets += 1
                W1 = [[F(x) for x in row] for row in r["params"][0]]
                b1 = [F(x) for x in r["params"][1]]
                u = P.norm_line(F(W1[0][0]), F(W1[0][1]), F(b1[0]))
                if u not in walls:
                    p2a_abs += 1
    check("KINK hazard-absent proxy", (kink_haz, kink_nets), (460, 679))
    check("P2A lvl1-kink-absent proxy", (p2a_abs, p2a_nets), (97, 97))
    check("P2B build-fails (hamming-1 rescue)", p2b_bf, 0)

    # ---- λ105 headlines (second independent reproduction) ---------------
    flg_built = [n for n in recs if recs[n]["status"] == "ok"
                 and recs[n]["stratum"]["flagged"]]
    check("λ105 flagged built", len(flg_built), 1039)
    check("λ105 flagged flat_rich",
          sum(1 for n in flg_built if recs[n]["census"]["flat_rich"]), 393)
    raw_built = [n for n in recs if recs[n]["status"] == "ok"]
    check("λ105 raw built", len(raw_built), 9860)
    check("λ105 raw flat_rich",
          sum(1 for n in raw_built if recs[n]["census"]["flat_rich"]), 4295)
    pm = [n for n in prim_of if prim_of[n]
          and recs[n]["census"]["piece_merge_net"]]
    check("λ105 PM nets", len(pm), 3763)
    check("λ105 PM counterexamples",
          sorted(n for n in pm if not recs[n]["census"]["flat_rich"]),
          tab["lam105_recount"]["pm_counterex"])
    check("λ105 cross-axis",
          (sum(1 for n in prim_of if prim_of[n]
               for fl in recs[n]["census"]["flats_func"]
               if fl["cross_axis"]),
           sum(1 for n in prim_of if prim_of[n]
               for _ in recs[n]["census"]["flats_func"])), (5588, 5660))

    # ---- mechanistic spot-check: LC ridge collapse -----------------------
    nonpar = 0
    lcprr = [n for n in recs if T_of[n] == "LC|P,P,R,R"
             and recs[n]["status"] == "ok"]
    for n in lcprr:
        r = recs[n]
        ws = [(F(w["line"][0]), F(w["line"][1])) for w in r["census"]["walls"]]
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                if ws[i][0] * ws[j][1] - ws[i][1] * ws[j][0] != 0:
                    nonpar += 1
    check("LC|P,P,R,R built walls pairwise parallel (ridge collapse)",
          (nonpar, len(lcprr)), (0, 208))

    # ---- second profile.py cross-check (different sample) ----------------
    bad2 = 0
    sample = list(range(5001, 5101)) + [2193, 175, 243, 968]
    for n in sample:
        r = recs[n]
        W1 = [[F(x) for x in row] for row in r["params"][0]]
        b1 = [F(x) for x in r["params"][1]]
        W2 = [[F(x) for x in row] for row in r["params"][2]]
        b2 = [F(x) for x in r["params"][3]]
        outw = [F(x) for x in r["params"][4]]
        prof = P.profile(W1, b1, W2, b2, outw)
        M, T, codes, l1, sc = classify2(W1, b1, W2, b2, outw)
        pl1 = prof["lvl1"]
        # level-1 consistency
        my_p2b = l1 in ("LZ", "CZ", "ZZ")
        if my_p2b != pl1["p2b"]:
            bad2 += 1
        # per-state class structure consistency
        for si, s in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))):
            ps = prof["states"][s]
            multi = any(len(cl["members"]) == 2 for cl in ps["classes"])
            mine_multi = sc[si][0] in ("D", "G-", "G+", "K-", "K+")
            if multi != mine_multi:
                bad2 += 1
            if mine_multi:
                pcl = next(cl for cl in ps["classes"]
                           if len(cl["members"]) == 2)
                if sc[si][2] != (pcl["A"] == pcl["B"]):
                    bad2 += 1
    check("profile.py 2nd cross-check mismatches (104 nets)", bad2, 0)

    print()
    if FAILS:
        print(f"VERIFICATION FAILED: {len(FAILS)} mismatches")
        sys.exit(1)
    print("VERIFICATION PASSED: every recounted number matches.")


if __name__ == "__main__":
    main()
