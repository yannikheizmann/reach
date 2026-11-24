#!/usr/bin/env python3
# λ141 (unit 157) — C-5 CLASS-STRUCTURE (κ_f): the clean-scoped
# func_key class ↔ stratum join. Two columns: (a) stored, (b)
# post-repair (32 sliver keys corrected), both clean-list-scoped.
# All BAR decisions: exact integer/Fraction arithmetic (F1).
# Floats appear ONLY in the F2 substrate-verification step
# (recomputing the registered entropies, tolerance 1e-9) and in the
# declared descriptives. Read-only outside the lane dir.
# NEVER imports probe_l92.py / l78-fg-p1-verify2.py.

import json, math, sys
from collections import Counter, defaultdict
from fractions import Fraction

ROOT = "/Users/yannikheizmann/github/research"
KEYS = ROOT + "/audits/scratch-l87/replaytree/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"
SWEEP = ROOT + "/audits/scratch-l92/integrity-sweep-results.json"
BAT = ROOT + "/experiments/exp-018-exact-rep-efficiency/battery-r1r3-cohort-results.json"
ATLAS = ROOT + "/audits/lambda114-stratum-atlas/atlas-join.json"
CENSUS = ROOT + "/audits/lambda105-census-base-rate/census-records.jsonl"

out = []
def P(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)

def ent(counter, total):
    """Shannon entropy in bits of an exact count distribution (float,
    descriptive/substrate-verification ONLY)."""
    h = 0.0
    for c in counter.values():
        p = c / total
        h -= p * math.log2(p)
    return h

def frac_str(f):
    return f"{f.numerator}/{f.denominator}"

# ---------- load substrates ----------
keys = json.load(open(KEYS))
assert len(keys) == 10000
stored = {}      # n -> stored func key (None for skips)
parkey = {}
for r in keys:
    stored[r["n"]] = r["func"]
    parkey[r["n"]] = r["par"]
survivors = sorted(n for n, k in stored.items() if k is not None)
assert len(survivors) == 9860, len(survivors)
assert all(len(stored[n]) == 64 for n in survivors)  # full-64 convention

sweep = json.load(open(SWEEP))
corrupt_ids = set(e["n"] for e in sweep["corrupt"])
assert len(corrupt_ids) == 247
assert corrupt_ids <= set(survivors)
L = sorted(set(survivors) - corrupt_ids)   # clean list, 9,613
assert len(L) == 9613, len(L)
Lset = set(L)

bat = json.load(open(BAT))
sliver = {e["n"]: e for e in bat["sliver_corrupt"]}
gcorr = {e["n"]: e for e in bat["gcorrupt"]}
assert len(sliver) == 32 and len(gcorr) == 247
# byte-exact assembly checks (binding)
for n, e in sliver.items():
    assert e["stored"] == stored[n], f"sliver stored mismatch n={n}"
    assert len(e["func"]) == 64
for n, e in gcorr.items():
    assert e["stored"] == stored[n], f"gcorrupt stored mismatch n={n}"
    assert len(e["func"]) == 64
assert set(sliver) <= Lset, "sliver nets must be sweep-clean"
assert set(sliver).isdisjoint(corrupt_ids)
assert set(gcorr) == corrupt_ids

atlas = {r["net"]: r for r in json.load(open(ATLAS))}
assert len(atlas) == 10000

census = {}
for line in open(CENSUS):
    r = json.loads(line)
    census[r["net"]] = r
assert len(census) == 10000

# join integrity: census vs atlas on every net (coverage duty)
# NOTE (pinned first-hand): the 140 atlas 'build_fail' rows carry NO
# census fields (no census block exists for them) — these are
# exactly the 140 exp-039 skips, outside the join scope by
# construction (they carry no func keys). Reported, not dropped.
nf_mismatch = fr_mismatch = pm_mismatch = 0
no_census_both = 0
for n in range(1, 10001):
    arow, crow = atlas[n], census[n]
    has_a = "n_functional" in arow
    has_c = "census" in crow and "n_functional" in crow["census"]
    if has_a != has_c:
        no_census_both += 1  # one-sided absence = integrity failure, counted below
        continue
    if not has_a:
        continue
    if arow["n_functional"] != crow["census"]["n_functional"]:
        nf_mismatch += 1
    if arow["flat_rich"] != crow["census"]["flat_rich"]:
        fr_mismatch += 1
    if arow["piece_merge"] != crow["census"]["piece_merge_net"]:
        pm_mismatch += 1
one_sided = sum(1 for n in range(1, 10001)
                if (("n_functional" in atlas[n]) != ("census" in census[n] and "n_functional" in census[n]["census"])))
P(f"[coverage] atlas rows without census fields: {sum(1 for n in range(1,10001) if 'n_functional' not in atlas[n])} "
  f"(= the 140 build-fail/skip rows, out of scope by construction); one-sided absences: {one_sided}")
P(f"[coverage] atlas==census on the field-bearing rows: n_functional mismatches {nf_mismatch}, "
  f"flat_rich mismatches {fr_mismatch}, piece_merge mismatches {pm_mismatch}")
assert one_sided == 0, "one-sided census-field absence (coverage duty)"
assert nf_mismatch == fr_mismatch == pm_mismatch == 0, "join integrity FAIL (coverage duty: reported, not dropped)"

# ---------- columns ----------
# (a) stored full survivor column
colA_full = {n: stored[n] for n in survivors}
# (b) post-repair full survivor column: 9,581 stored + 279 repaired
colB_full = dict(colA_full)
for n, e in gcorr.items():
    colB_full[n] = e["func"]
for n, e in sliver.items():
    colB_full[n] = e["func"]
assert len(colB_full) == 9860
# clean-scoped columns
colA = {n: stored[n] for n in L}
colB = {n: colB_full[n] for n in L}
assert len(colA) == len(colB) == 9613

# ---------- F2 SUBSTRATE CHECKS (registered float tolerance 1e-9) ----------
P("\n=== F2 SUBSTRATE CHECK (a): stored column over 9,860 survivors ===")
cntA = Counter(colA_full.values())
assert len(cntA) == 7930, f"distinct stored {len(cntA)} != 7930"
topsize = max(cntA.values())
assert topsize == 1503, f"top class {topsize} != 1503"
assert cntA.most_common(1)[0][1] == 1503
top_share = Fraction(1503, 9860)
P(f"distinct stored keys = {len(cntA)}  (registered 7,930) OK")
P(f"top class = {topsize}, share = {frac_str(top_share)} = {float(top_share):.10f}"
  f"  (registered top_func_share 0.1524340770791075 = 15.24%) OK")
H_func_A = ent(cntA, 9860)
# H_par convention (registered): 10,000 distinct parameter tuples over ALL nets
parcnt = Counter(parkey.values())
assert len(parcnt) == 10000
H_par = ent(parcnt, 10000)
reg_Hpar = 13.287712379549449
assert abs(H_par - reg_Hpar) < 1e-9, H_par
ratio_A = H_func_A / H_par
P(f"H_func stored = {H_func_A!r} (registered 11.52910086205841)")
P(f"H_par = {H_par!r} (registered {reg_Hpar})")
P(f"ratio = {ratio_A!r} (registered 0.8676512956287613, ~0.868)")
assert abs(H_func_A - 11.52910086205841) < 1e-9
assert abs(ratio_A - 0.8676512956287613) < 1e-9
# clean-scope cross-check vs the sweep's registered numbers
cntA_L = Counter(colA.values())
P(f"[cross] clean-scope (a): distinct = {len(cntA_L)} (sweep registered distinct_func_clean 7,684)")
H_func_A_clean = ent(cntA_L, 9613)
P(f"[cross] H_func_clean = {H_func_A_clean!r} (sweep registered 11.448044216985602)")
assert len(cntA_L) == 7684
assert abs(H_func_A_clean - 11.448044216985602) < 1e-9
P("F2(a): PASS — stored column reproduces the registered headline numbers exactly.")

P("\n=== F2 SUBSTRATE CHECK (b): post-repair full column (9,581 stored + 279 repaired) ===")
cntB = Counter(colB_full.values())
P(f"distinct post-repair keys = {len(cntB)}  (registered 7,923)")
assert len(cntB) == 7923, len(cntB)
H_func_B = ent(cntB, 9860)
ratio_B = H_func_B / H_par
P(f"H_func post-repair = {H_func_B!r} (registered 11.527527862565071)")
P(f"ratio post-repair = {ratio_B!r} (registered 0.8675329156210965)")
assert abs(H_func_B - 11.527527862565071) < 1e-9
assert abs(ratio_B - 0.8675329156210965) < 1e-9
# the 8 registered mergers must be byte-identical key equalities
MERGERS = [[357,1410],[458,224],[2228,6017],[2307,3420,8425],[3092,4981],
           [6616,3048,5791],[8128,7646],[8981,8244]]
for grp in MERGERS:
    ks = {colB_full[n] for n in grp}
    assert len(ks) == 1, f"merger {grp} not merged: {ks}"
P("8 registered mergers reproduce as byte-identical post-repair key equalities: OK")
P("F2(b): PASS — assembled post-repair column reproduces the registered numbers exactly.")

# ---------- strata ----------
nf = {n: census[n]["census"]["n_functional"] for n in L}
flat = {n: bool(census[n]["census"]["flat_rich"]) for n in L}
pm = {n: bool(census[n]["census"]["piece_merge_net"]) for n in L}
incomplete = {n: bool(census[n]["census"]["census_box_exceeds_certified"]) for n in L}
M = {n: atlas[n]["M"] for n in L}

SYS1 = defaultdict(list)          # n_functional levels
for n in L: SYS1[nf[n]].append(n)
SYS2 = {
    "flat_rich":      [n for n in L if flat[n]],
    "~flat_rich":     [n for n in L if not flat[n]],
    "piece_merge":    [n for n in L if pm[n]],
    "~piece_merge":   [n for n in L if not pm[n]],
    "census_incomplete":      [n for n in L if incomplete[n]],
    "~census_incomplete":     [n for n in L if not incomplete[n]],
}
SYS3 = defaultdict(list)
for n in L: SYS3[M[n]].append(n)
def group_of(n):
    if nf[n] == 0: return "DEGENERATE"
    if nf[n] in (1, 2): return "LOW-WALL"
    if flat[n]: return "FLAT-RICH"
    return "GENERIC"
SYS4 = defaultdict(list)
for n in L: SYS4[group_of(n)].append(n)
for g in ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]:
    if g not in SYS4: SYS4[g] = []

# ---------- class machinery (exact) ----------
def stats(colL):
    size = {}
    cnt = Counter(colL.values())
    for n, k in colL.items():
        size[n] = cnt[k]
    return cnt, size

def NS(members, size):
    ns = sum(1 for n in members if size[n] >= 2)
    return Fraction(ns, len(members)), ns

def BIG(members, size):
    b = sum(1 for n in members if size[n] >= 10)
    return Fraction(b, len(members)), b

def MCS(members, size):
    return Fraction(sum(size[n] for n in members), len(members))

results = {}
for colname, col in [("a_stored", colA), ("b_postrepair", colB)]:
    P(f"\n================ COLUMN ({colname}) — clean-scoped join, |L| = {len(L)} ================")
    cnt, size = stats(col)
    nsC, nsC_n = NS(L, size)
    bigC, bigC_n = BIG(L, size)
    P(f"distinct clean-scoped keys = {len(cnt)}; non-singleton nets = {nsC_n}/9613 = {frac_str(nsC)} ≈ {float(nsC):.6f}")
    P(f"big-class (size>=10) nets = {bigC_n}/9613 = {frac_str(bigC)} ≈ {float(bigC):.6f}; "
      f"big classes = {sum(1 for c in cnt.values() if c >= 10)}; top clean-scoped class = {max(cnt.values())}")
    res = {"distinct": len(cnt), "nonsingleton": [nsC.numerator, nsC.denominator],
           "big_nets": [bigC.numerator, bigC.denominator],
           "big_classes": sum(1 for c in cnt.values() if c >= 10),
           "top_class": max(cnt.values()), "strata": {}, "levels": {}}

    # SYS-1 table
    P(f"\n--- SYS-1 (n_functional levels) — NS / MCS / BIG per level ---")
    P(f"{'nf':>3} {'n':>6} {'NS':>12} {'NS_float':>9} {'MCS':>10} {'BIG_n':>6}")
    lvl_NS = {}
    for lv in sorted(SYS1):
        mem = SYS1[lv]
        f, k = NS(mem, size)
        lvl_NS[lv] = f
        P(f"{lv:>3} {len(mem):>6} {frac_str(f):>12} {float(f):>9.6f} {float(MCS(mem, size)):>10.4f} {BIG(mem, size)[1]:>6}")
        res["levels"][str(lv)] = {"n": len(mem), "ns": [f.numerator, f.denominator],
                                  "mcs": [MCS(mem, size).numerator, MCS(mem, size).denominator],
                                  "big": BIG(mem, size)[1]}
    # SYS-4 table
    P(f"\n--- SYS-4 (register's named groups) ---")
    P(f"{'group':>12} {'n':>6} {'NS':>12} {'NS_float':>9} {'MCS':>10} {'BIG_n':>6} {'nonsing_n':>9}")
    g4_NS = {}
    for g in ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]:
        mem = SYS4[g]
        if not mem:
            P(f"{g:>12} {0:>6}  (empty band — reported, not dropped)")
            g4_NS[g] = None
            continue
        f, k = NS(mem, size)
        g4_NS[g] = f
        P(f"{g:>12} {len(mem):>6} {frac_str(f):>12} {float(f):>9.6f} {float(MCS(mem, size)):>10.4f} {BIG(mem, size)[1]:>6} {k:>9}")
        res["strata"][g] = {"n": len(mem), "ns": [f.numerator, f.denominator], "nonsing_n": k,
                            "mcs": [MCS(mem, size).numerator, MCS(mem, size).denominator],
                            "big": BIG(mem, size)[1]}
    # SYS-3 + SYS-2 (NS only, tabular)
    P(f"\n--- SYS-3 (λ114 M-class) / SYS-2 (census booleans) ---")
    for name, mem in sorted(SYS3.items()) + sorted(SYS2.items()):
        f, k = NS(mem, size)
        P(f"{name:>22} n={len(mem):>6}  NS={frac_str(f):>12} ≈ {float(f):.6f}  (nonsing {k})")
        res["strata"][name] = {"n": len(mem), "ns": [f.numerator, f.denominator], "nonsing_n": k}

    # ---------- BARS (exact) ----------
    P(f"\n--- BAR-STRUCTURED readings ---")
    deglow = SYS4["DEGENERATE"] + SYS4["LOW-WALL"]
    ns_dg, k_dg = NS(deglow, size)
    ns_gen = g4_NS.get("GENERIC")
    r1a = (ns_gen is not None and len(SYS4["GENERIC"]) > 0 and
           ns_dg >= 2 * ns_gen)
    r1a_caveat = ""
    if ns_gen is not None and ns_gen == 0:
        ns_deg, _ = NS(SYS4["DEGENERATE"], size)
        ns_low, _ = NS(SYS4["LOW-WALL"], size)
        r1a_caveat = (" [DEGENERATE COMPARATOR: NS(GENERIC) = 0 exactly — the multiplicative "
                      "bar is trivially cleared; substantive margins reported additively and "
                      f"via DEG-vs-LOW (both nonzero): NS(DEG)={frac_str(ns_deg)} vs NS(LOW)={frac_str(ns_low)},"
                      f" ratio {float(ns_deg/ns_low):.4f}; DEG∪LOW minus GENERIC spread = {frac_str(ns_dg)}]")
    P(f"R1a (PRIMARY): NS(DEG∪LOW) = {k_dg}/{len(deglow)} = {frac_str(ns_dg)} ≈ {float(ns_dg):.6f}"
      + (f"  vs  2×NS(GENERIC) = 2×{frac_str(ns_gen)} = {frac_str(2*ns_gen)} ≈ {float(2*ns_gen):.6f}" if ns_gen is not None else "  (GENERIC empty)")
      + f"  -> {'FIRES' if r1a else 'does NOT fire'}" + r1a_caveat)
    bigs20 = [lv for lv in sorted(SYS1) if len(SYS1[lv]) >= 20]
    ns_max = max(lvl_NS[lv] for lv in bigs20); ns_min = min(lvl_NS[lv] for lv in bigs20)
    r1b = ns_max >= 2 * ns_min
    lvmax = [lv for lv in bigs20 if lvl_NS[lv] == ns_max][0]
    lvmin = [lv for lv in bigs20 if lvl_NS[lv] == ns_min][0]
    if ns_min > 0:
        r1b_disp = f"ratio = {frac_str(ns_max/ns_min)} ≈ {float(ns_max/ns_min):.4f}"
    else:
        r1b_disp = ("DEGENERATE MIN: min NS = 0, the multiplicative reading is trivially "
                    "satisfied for any max >= 0 — reported as such, NOT a substantive margin; "
                    "additive spread max-min = " + frac_str(ns_max - ns_min) + f" ≈ {float(ns_max - ns_min):.6f}")
    P(f"R1b (spread, |s|>=20 levels {bigs20}): max NS = {frac_str(ns_max)} (nf={lvmax})"
      f" vs min NS = {frac_str(ns_min)} (nf={lvmin}); {r1b_disp}"
      f"  -> {'FIRES' if r1b else 'does NOT fire'}"
      + (" [with the degenerate-min caveat: min NS = 0 exactly]" if ns_min == 0 else ""))
    ns_all_max = max(lvl_NS.values()); ns_all_min = min(lvl_NS.values())
    if ns_all_min > 0:
        P(f"R1b-raw (all levels): max {frac_str(ns_all_max)} vs min {frac_str(ns_all_min)},"
          f" ratio = {float(ns_all_max/ns_all_min):.4f} (reported; tiny-strata caveat applies)")
    else:
        P(f"R1b-raw (all levels): max {frac_str(ns_all_max)} vs min {frac_str(ns_all_min)} = 0 —"
          f" degenerate multiplicative reading (reported as such); additive spread = {frac_str(ns_all_max - ns_all_min)}")
    hits = []
    for name, mem in sorted(SYS3.items()) + sorted(SYS2.items()):
        if len(mem) < 20: continue
        f, k = NS(mem, size)
        if f >= 2 * nsC: hits.append((name, len(mem), frac_str(f)))
    for lv in bigs20:
        f = lvl_NS[lv]
        if f >= 2 * nsC: hits.append((f"nf={lv}", len(SYS1[lv]), frac_str(f)))
    r1c = len(hits) > 0
    P(f"R1c (vs corpus mean NS={frac_str(nsC)}): strata with NS >= 2×corpus: "
      + (", ".join(f"{h[0]}(n={h[1]}, NS={h[2]})" for h in hits) if hits else "NONE")
      + f"  -> {'FIRES' if r1c else 'does NOT fire'}")
    bigs = {k: c for k, c in cnt.items() if c >= 10}
    big_nets_by_key = defaultdict(list)
    for n in L:
        if size[n] >= 10: big_nets_by_key[col[n]].append(n)
    r2_hits = []
    for g in ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]:
        mem = SYS4[g]
        if not mem: continue
        bg, bgn = BIG(mem, size)
        if bg >= 2 * bigC:
            r2_hits.append((g, bgn, len(mem), frac_str(bg)))
    r2 = len(r2_hits) > 0
    SYS4sets = {g: set(SYS4[g]) for g in SYS4}
    P(f"R2 (big-class enrichment vs corpus BIG={frac_str(bigC)} ≈ {float(bigC):.6f}): "
      + (", ".join(f"{h[0]}: {h[1]}/{h[2]} = {h[3]}" for h in r2_hits) if r2_hits else "NONE")
      + f"  -> {'FIRES' if r2 else 'does NOT fire'}")
    # per-class enrichment (declared): SYS-4 groups, classes with some share >= 2x marginal
    enr_classes = []
    top10 = sorted(bigs.items(), key=lambda kv: -kv[1])[:10]
    for k, c in sorted(bigs.items(), key=lambda kv: -kv[1]):
        members = big_nets_by_key[k]
        shares = {g: Fraction(sum(1 for n in members if n in SYS4sets[g]), c) for g in SYS4}
        for g, sh in shares.items():
            marg = Fraction(len(SYS4[g]), len(L))
            if len(SYS4[g]) > 0 and sh >= 2 * marg:
                enr_classes.append((c, g, frac_str(sh), frac_str(marg)))
                break
    P(f"per-class enrichment: {len(enr_classes)}/{len(bigs)} big classes have some SYS-4 stratum share >= 2x its corpus marginal")
    P("top-10 clean-scoped classes (size; SYS-4 profile | SYS-1 profile):")
    for k, c in top10:
        members = big_nets_by_key[k]
        gprof = Counter(group_of(n) for n in members)
        lprof = Counter(nf[n] for n in members)
        P(f"  size {c:>5}: " + ", ".join(f"{g}={v} ({frac_str(Fraction(v,c))} vs marg {frac_str(Fraction(len(SYS4[g]),len(L)))})" for g, v in sorted(gprof.items(), key=lambda x: -x[1]))
          + " | nf: " + ", ".join(f"{lv}:{v}" for lv, v in sorted(lprof.items())))

    P(f"\n--- BAR-UNIFORM readings (±20% band around corpus mean NS = {frac_str(nsC)} ≈ {float(nsC):.6f}) ---")
    lo, hi = Fraction(4,5)*nsC, Fraction(6,5)*nsC
    u1_bad = [(lv, frac_str(lvl_NS[lv]), len(SYS1[lv])) for lv in sorted(SYS1) if not (lo <= lvl_NS[lv] <= hi)]
    P(f"U1 (all SYS-1 levels in [{frac_str(lo)}, {frac_str(hi)}]): "
      + ("ALL IN BAND" if not u1_bad else "OUT: " + ", ".join(f"nf={lv}(NS={f},n={n})" for lv,f,n in u1_bad)))
    u2_bad = [(g, frac_str(g4_NS[g]), len(SYS4[g])) for g in g4_NS if g4_NS[g] is not None and not (lo <= g4_NS[g] <= hi)]
    P(f"U2 (SYS-4 groups in band): "
      + ("ALL IN BAND" if not u2_bad else "OUT: " + ", ".join(f"{g}(NS={f},n={n})" for g,f,n in u2_bad)))
    u3_bad = [(lv, frac_str(lvl_NS[lv]), len(SYS1[lv])) for lv in bigs20 if not (lo <= lvl_NS[lv] <= hi)]
    P(f"U3 (|s|>=20 levels only): "
      + ("ALL IN BAND" if not u3_bad else "OUT: " + ", ".join(f"nf={lv}(NS={f})" for lv,f,n in u3_bad)))
    u4_bad = [(lv, frac_str(lvl_NS[lv]), len(SYS1[lv])) for lv in sorted(SYS1) if abs(lvl_NS[lv] - nsC) > Fraction(1,5)]
    P(f"U4 (absolute 20pp band |NS(s)-NS_corpus|<=1/5): "
      + ("ALL IN BAND" if not u4_bad else "OUT: " + ", ".join(f"nf={lv}(NS={f},n={n})" for lv,f,n in u4_bad)))
    um3_bad = []
    for name, mem in sorted(SYS3.items()):
        f, _ = NS(mem, size)
        if not (lo <= f <= hi): um3_bad.append((name, frac_str(f), len(mem)))
    P(f"U-M3 (SYS-3 M-classes in band): "
      + ("ALL IN BAND" if not um3_bad else "OUT: " + ", ".join(f"{g}(NS={f},n={n})" for g,f,n in um3_bad)))

    # ---------- verdict (pre-committed rule) ----------
    verdict = "STRUCTURED" if r1a else ("UNIFORM" if (not u1_bad and not u2_bad) else "THIRD-BRANCH")
    P(f"\nVERDICT (pre-committed rule: STRUCTURED iff R1a; UNIFORM iff U1 and U2; else third branch): {verdict}")

    # ---------- descriptives (floats allowed, NOT decisions) ----------
    P(f"\n--- descriptives ---")
    Hf = ent(cnt, len(L))
    P(f"H(func) clean-scoped = {Hf!r} bits")
    wsum = 0.0
    for g in ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]:
        mem = SYS4[g]
        if not mem: continue
        sub = Counter(col[n] for n in mem)
        Hg = ent(sub, len(mem))
        wsum += (len(mem)/len(L)) * Hg
        P(f"H(func | {g}) = {Hg:.6f} bits (n={len(mem)})")
    P(f"chain-rule H(func | SYS-4) = {wsum:.6f} bits vs H(func) = {Hf:.6f} bits")
    # non-singleton / big mass by group (CCA composition datum)
    P(f"CCA composition: non-singleton net mass by SYS-4 group "
      + ", ".join(f"{g}={sum(1 for n in SYS4[g] if size[n]>=2)}" for g in ["DEGENERATE","LOW-WALL","FLAT-RICH","GENERIC"]))
    P(f"CCA composition: big-class net mass by SYS-4 group "
      + ", ".join(f"{g}={sum(1 for n in SYS4[g] if size[n]>=10)}" for g in ["DEGENERATE","LOW-WALL","FLAT-RICH","GENERIC"]))
    res["verdict"] = verdict
    res["H_func_clean_scoped"] = Hf
    results[colname] = res

# ---------- the 8 mergers: clean-scope note ----------
P("\n=== the 8 registered cross-net mergers — clean-scope membership + in-scope effect ===")
sliver_in_L = set(sliver) & Lset
P(f"merger left-sides (repaired nets): in clean scope: 8981 (sliver) only — "
  f"the other 7 (357, 458, 2228, 2307, 3092, 6616, 8128) are sweep-corrupt, OUTSIDE L")
for grp in MERGERS:
    repaired = [n for n in grp if n in set(gcorr) | set(sliver)]
    partners = [n for n in grp if n not in set(gcorr) | set(sliver)]
    inL = [n for n in grp if n in Lset]
    P(f"  {grp}: repaired={repaired}, partners={partners}, all-in-clean-scope={sorted(inL)}")
n8981, n8244 = 8981, 8244
P(f"8981 (sliver, in L) vs 8244 (stored): 8244 in L = {8244 in Lset}")
P(f"under (a): key(8981)={colA[n8981][:16]}..., key(8244)={colA[n8244][:16]}... equal={colA[n8981]==colA[n8244]}")
P(f"under (b): key(8981)={colB[n8981][:16]}..., key(8244)={colB[n8244][:16]}... equal={colB[n8981]==colB[n8244]}")
# any other in-scope (b) change: 32 sliver keys replaced; which change class identity in L?
changed = []
cntA_L = Counter(colA[x] for x in L)
cntB_L = Counter(colB[x] for x in L)
for n in sorted(sliver_in_L):
    same_under_a = cntA_L[colA[n]]   # class size incl. self
    same_under_b = cntB_L[colB[n]]
    if same_under_a != same_under_b:
        changed.append((n, same_under_a, same_under_b))
P(f"sliver nets whose in-scope class size CHANGES (a)->(b) [was, now]: {changed}")
P(f"(count = {len(changed)} of 32)")

json.dump({"results": results,
           "L_size": 9613,
           "merger_note": {"sliver_in_L": sorted(sliver_in_L),
                           "b8244_in_L": 8244 in Lset,
                           "changed_membership": changed}},
          open(ROOT + "/audits/lambda141-kf-class-structure/results-l141.json", "w"), indent=1)
open(ROOT + "/audits/lambda141-kf-class-structure/run-output-l141.txt", "w").write("\n".join(out) + "\n")
P("\nDONE — results-l141.json + run-output-l141.txt written.")
