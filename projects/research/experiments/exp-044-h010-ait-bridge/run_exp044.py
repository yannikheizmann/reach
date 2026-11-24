"""exp-044 REGISTERED executor (H010 / the AIT byte-frequency
bridge). Prereg frozen BEFORE this file was run:
knowledge/frontiers/FG/PREREGISTRATION-H010-EXP044.md (2026-11-20
evening). NOT LAUNCHED — serial queue, after exp-043 lands.

DATED AMENDMENT (2026-11-21, pre-launch; see the README's dated
amendment layer): the JOIN target is corrected to the POST-REPAIR
AUTHORITATIVE func_key column
(exp-043/results/postrepair-func-column-exp043.json; the
keys-fg-p1b.json stored column is KNOWN-DEFECTIVE post-λ97:
279 wrong keys + 140 nulls; provenance bfefeda/f8babd1/bd98b15;
this lane re-verified the column byte-identical against its two
sources BEFORE this run — verify_postrepair_column.py, ALL CHECKS
PASS). The diff is join-target lines ONLY: the frequency table,
the candidate/class construction, the net-7 cross-check, the
representative pass, and the P1/P2/P3 statistics are untouched.

Implements the prereg verbatim:
  1. JOIN path: reads FG-P1b's keys-fg-p1b.json (per-net rows);
     fail-loud integrity (10,000 rows, >= 9,800 func_keys).
  2. Frequency table -> candidate classes (freq >= 3).
  3. Representatives = lowest net index per class; nets
     reconstructed by replaying the frozen LCG stream
     (fg_p1_entropy.py's generator verbatim).
  4. reps.build per representative -> walls/pieces/bytes_region;
     per-class bit-exactness (sha(region) == class key) enforced.
  5. TRIVIAL stratum (walls == 0) excluded from the headline;
     reported separately.
  6. P1 Zipf fit (descriptive); P2 Spearman + permutation test
     (1,000 shuffles, fixed seed); P3 wall-count strata.
  7. Falsifiers A (join absent/short), B (|R| < 30 ->
     POPULATION_COLLAPSE, report-and-close), C (net-7
     bit-exactness cross-check vs the slice smoke: sha prefix
     2417dec8a6, walls 0, bytes 57).
"""
import importlib.util, os, json, hashlib, math, time, random
from collections import Counter
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
# DATED AMENDMENT 2026-11-21: join target = the post-repair column
# (see the README's dated amendment layer); the keys-fg-p1b.json
# stored func column is KNOWN-DEFECTIVE post-λ97 (279 + 140).
KEYS = os.path.join(R, "experiments/exp-043-h007-decoration-gap",
                    "results", "postrepair-func-column-exp043.json")
OUT = os.path.join(HERE, "results", "exp044-results.json")
SEED = 20261120


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp = fd27.rp
reps = fd27.reps


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True,
                                     default=str).encode()).hexdigest()


def make_net(n, offset):
    """Replay the frozen stream to net index n (1-based semantics:
    the (n+offset)-th 14-value block; offset resolved by the
    cross-check below)."""
    x = SEED
    target = (n - 1 + offset) * 14
    for _ in range(target):
        x = (1664525 * x + 1013904223) % (2 ** 32)
    vals = []
    for _ in range(14):
        x = (1664525 * x + 1013904223) % (2 ** 32)
        vals.append(F(x % 5 - 2))
    W1 = [[vals[0], vals[1]], [vals[2], vals[3]]]
    b1 = [vals[4], vals[5]]
    W2 = [[vals[6], vals[7]], [vals[8], vals[9]]]
    b2 = [vals[10], vals[11]]
    outw = [vals[12], vals[13]]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])


def spearman(xs, ys):
    def ranks(a):
        order = sorted(range(len(a)), key=lambda i: a[i])
        out = [0.0] * len(a)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and a[order[j + 1]] == a[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                out[order[k]] = avg
            i = j + 1
        return out
    rx, ry = ranks(xs), ranks(ys)
    mx = sum(rx) / len(rx)
    my = sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) *
                    sum((b - my) ** 2 for b in ry))
    return num / den if den else float("nan")


def ols(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((a - mx) ** 2 for a in xs)
    sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    b = sxy / sxx
    a = my - b * mx
    syy = sum((y - my) ** 2 for y in ys)
    r2 = (sxy * sxy) / (sxx * syy) if sxx and syy else float("nan")
    return a, b, r2


def main():
    t0 = time.time()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)

    # ---- falsifier A: the join must exist and be whole ----------
    if not os.path.exists(KEYS):
        print("FALSIFIER A: keys-fg-p1b.json absent (FG-P1b has "
              "not landed — ordering violation). ABORT.")
        return
    # DATED AMENDMENT 2026-11-21: the join reads the post-repair
    # column's dict rows (n, func, stratum) and adapts them to the
    # join's (n, ·, func_key) shape; 0 nulls by construction (the
    # 140 sweep-skip nets carry G-140-emitted keys). Downstream
    # lines (freq table, first_n, cross-check) are UNTOUCHED.
    col = json.load(open(KEYS))
    if len(col) != 10000:
        print("FALSIFIER A: post-repair column has %d rows (expected "
              "10000). ABORT." % len(col))
        return
    fk_count = sum(1 for r in col if r["func"] is not None)
    if fk_count < 9800:
        print("FALSIFIER A: only %d non-None func_keys (expected "
              ">= 9800). Machinery anomaly. ABORT." % fk_count)
        return
    rows = [(r["n"], None, r["func"]) for r in col]
    print("JOIN OK: %d rows, %d func_keys (post-repair column)"
          % (len(rows), fk_count))

    # ---- stream-offset resolution + falsifier C -----------------
    n0 = rows[0][0]
    assert n0 in (0, 1), "unexpected net indexing: %r" % n0
    offset = 1 - n0            # rows 0-based -> shift by one block
    net7 = make_net(7, offset)
    rep7 = reps.build(net7)
    if (sha(rep7["region"]).startswith("2417dec8a6") and
            len(rep7["region"]["walls"]) == 0 and
            rep7["region"]["bytes"] == 57):
        print("CROSS-CHECK OK: net 7 = top smoke class "
              "(2417dec8a6..., walls 0, bytes 57)")
    else:
        print("FALSIFIER C: net-7 cross-check FAILED "
              "(sha=%s walls=%d bytes=%s). Machinery anomaly. "
              "ABORT — no results written."
              % (sha(rep7["region"])[:10],
                 len(rep7["region"]["walls"]),
                 rep7["region"]["bytes"]))
        return

    # ---- frequency table + candidate population -----------------
    freq = Counter(r[2] for r in rows if r[2] is not None)
    total = sum(freq.values())
    cands = sorted((fk for fk, c in freq.items() if c >= 3),
                   key=lambda fk: (-freq[fk], fk))
    print("distinct classes: %d | candidates (freq>=3): %d "
          "(mass %.4f)" % (len(freq), len(cands),
                           sum(freq[fk] for fk in cands) / total))

    # lowest net index per candidate class (rows are net-ordered)
    first_n = {}
    for r in rows:
        fk = r[2]
        if fk in freq and freq[fk] >= 3 and fk not in first_n:
            first_n[fk] = r[0]

    # ---- representative pass: bytes + triviality -----------------
    R_pop = []                  # (fk, n, freq, walls, bytes)
    trivial = {"classes": 0, "nets": 0, "mass": 0}
    for fk in cands:
        n = first_n[fk]
        net = make_net(n, offset)
        rep = reps.build(net)
        got = sha(rep["region"])
        if got != fk:
            print("FALSIFIER C: class bit-exactness FAILED at net "
                  "%d (%s != %s). ABORT." % (n, got[:10], fk[:10]))
            return
        walls = len(rep["region"]["walls"])
        by = rep["region"]["bytes"]
        if walls == 0:
            trivial["classes"] += 1
            trivial["nets"] += freq[fk]
            trivial["mass"] += freq[fk] / total
        else:
            R_pop.append((fk, n, freq[fk], walls, by))
    print("trivial stratum (excluded): %d classes, %d nets, "
          "%.4f mass" % (trivial["classes"], trivial["nets"],
                         trivial["mass"]))
    print("R population: %d non-trivial classes, mass coverage "
          "%.4f" % (len(R_pop),
                    sum(f for _, _, f, _, _ in R_pop) / total))

    # ---- falsifier B ---------------------------------------------
    if len(R_pop) < 30:
        res = {"status": "POPULATION_COLLAPSE",
               "R": len(R_pop),
               "trivial": trivial,
               "seconds": round(time.time() - t0, 1)}
        json.dump(res, open(OUT, "w"), indent=1)
        print("FALSIFIER B: |R| = %d < 30 — POPULATION COLLAPSE. "
              "Reported and closed exploratory (the exact-"
              "continuous Zipf head is the trivial stratum)." %
              len(R_pop))
        return

    fs = [math.log2(f) for _, _, f, _, _ in R_pop]
    bys = [b for _, _, _, _, b in R_pop]

    # ---- P1: Zipf (descriptive) ----------------------------------
    order = sorted(R_pop, key=lambda t: (-t[2], t[0]))
    ranks = [math.log2(i + 1) for i in range(len(order))]
    lz = [math.log2(t[2]) for t in order]
    za, zb, zr2 = ols(ranks, lz)
    zipf_like = (-2.0 <= zb <= -0.5)
    print("P1 Zipf: slope %.4f (R^2 %.4f) — %s"
          % (zb, zr2, "Zipf-like" if zipf_like else "non-Zipf"))

    # ---- P2: the bridge (headline) --------------------------------
    rho = spearman(fs, bys)
    rng = random.Random(SEED)
    shuf = bys[:]
    more_extreme = 0
    for _ in range(1000):
        rng.shuffle(shuf)
        s = spearman(fs, shuf)
        if s <= rho:
            more_extreme += 1
    pval = (more_extreme + 1) / 1001
    oa, ob, or2 = ols(bys, fs)
    if rho <= -0.3 and pval < 0.01 and len(R_pop) >= 30:
        verdict = "SUPPORT"
    elif abs(rho) < 0.1 or pval >= 0.01:
        verdict = "REFUTED"
    else:
        verdict = "MEASURED-MIDDLE"
    print("P2 bridge: Spearman rho(log2 freq, bytes) = %.4f, "
          "perm-p = %.4f (one-sided) -> %s"
          % (rho, pval, verdict))
    print("     OLS: log2(freq) ~ %.4f + %.4f*bytes (R^2 %.4f)"
          % (oa, ob, or2))

    # ---- P3: wall-count strata (secondary, no bar) ----------------
    strata = {}
    for label, sel in (("1-wall", 1), ("multi-wall", None)):
        sub = [(f, b) for _, _, f, w, b in R_pop
               if (w == 1 if sel == 1 else w > 1)]
        if len(sub) >= 5:
            sr = spearman([math.log2(f) for f, _ in sub],
                          [b for _, b in sub])
            strata[label] = {"n": len(sub), "rho": round(sr, 4)}
    print("P3 strata: %s" % strata)

    # ---- secondaries ------------------------------------------------
    top10 = [{"fk": fk[:10], "n": n, "freq": f, "walls": w,
              "bytes_region": b}
             for fk, n, f, w, b in R_pop[:10]]

    res = {"status": "OK",
           "R": len(R_pop),
           "R_mass_coverage": round(sum(f for _, _, f, _, _ in
                                        R_pop) / total, 4),
           "trivial": trivial,
           "candidates_freq_ge3": len(cands),
           "P1_zipf": {"slope": round(zb, 4),
                       "r2": round(zr2, 4),
                       "zipf_like": zipf_like},
           "P2_bridge": {"spearman": round(rho, 4),
                         "perm_p": round(pval, 4),
                         "ols_slope_bytes": round(ob, 4),
                         "ols_r2": round(or2, 4),
                         "verdict": verdict},
           "P3_strata": strata,
           "top10_nontrivial": top10,
           "seconds": round(time.time() - t0, 1)}
    json.dump(res, open(OUT, "w"), indent=1)
    print("wrote %s (%.0fs)" % (OUT, res["seconds"]))


if __name__ == "__main__":
    main()
