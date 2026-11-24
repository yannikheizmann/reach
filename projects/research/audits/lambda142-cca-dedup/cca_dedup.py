#!/usr/bin/env python3
# λ142 (unit 158) — C-2 CCA measurement executor.
#
# Provenance (dated 2026-11-22):
#   - Phase 0/1 substrate loading + the F2 batteries: the λ141
#     committed kf_join.py pattern (audits/lambda141-kf-class-structure/),
#     inherited per the firing prompt; the λ141 reproduction duty is my
#     prompt's F2.
#   - Phase 2 builder: IMPORTS audits/lambda126-canon-eval/sc1_machinery.py
#     (λ126's Phase-A module — the λ112 SC1 builder copied verbatim with
#     declared adaptations; importable: loads only the guarded exp-028
#     run_fc1 loader at module level). build_sc1_form(net, nid, rep).
#   - lcg/make_net/net_n/net_to_params/sha/ser/deser: COPIED VERBATIM from
#     audits/lambda109-gauge-orbit-atlas/atlas_census.py l.72-150 (itself
#     copied verbatim from audits/l78-fg-p1-verify2.py l.26-68 — the
#     module-level-executing original NEVER imported).
#   - ser1_bytes_SC1 / ser2_bytes_SC1 / fmt_frac: COPIED VERBATIM from
#     audits/lambda112-bytes-sc1-census/l112_bytes_sc1_census.py l.649-699
#     (the frozen FING-SC1 two-serializer convention).
#   - eval_form: a plain-Fraction copy of λ126's engine2.e2_eval_sc1
#     evaluation SHAPE (no counting wrapper; the L3 kill-bar evaluator).
#   - ops_sc1_count: a structural site counter implementing λ126's frozen
#     counting table C1-C4 (report §3), regression-anchored at supp=0 -> 4.
#
# F1 discipline: exact integer/Fraction arithmetic in EVERY bar decision
# path. Floats appear ONLY in the F2 substrate-verification steps
# (registered entropies, tolerance 1e-9) and declared descriptives.
# Read-only outside the lane dir. NEVER imports probe_l92.py or
# l78-fg-p1-verify2.py.

import importlib.util
import json
import math
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
LANE = ROOT + "/audits/lambda142-cca-dedup"
KEYS = ROOT + "/audits/scratch-l87/replaytree/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"
SWEEP = ROOT + "/audits/scratch-l92/integrity-sweep-results.json"
BAT = ROOT + "/experiments/exp-018-exact-rep-efficiency/battery-r1r3-cohort-results.json"
ATLAS = ROOT + "/audits/lambda114-stratum-atlas/atlas-join.json"
CENSUS = ROOT + "/audits/lambda105-census-base-rate/census-records.jsonl"
L112 = ROOT + "/audits/lambda112-bytes-sc1-census/results-l112.json"
L109 = ROOT + "/audits/lambda109-gauge-orbit-atlas/results.json"

out = []
def P(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s, flush=True)

def frac_str(f):
    return f"{f.numerator}/{f.denominator}"

T0 = time.time()
def CPU():
    return time.process_time()

def ent(counter, total):
    """Shannon entropy in bits (float; substrate-verification ONLY)."""
    h = 0.0
    for c in counter.values():
        p = c / total
        h -= p * math.log2(p)
    return h

# =====================================================================
# PHASE 0 — substrates + F2 batteries (the λ141 kf_join.py pattern)
# =====================================================================
P(f"[t+{time.time()-T0:.1f}s] PHASE 0: substrates + F2 batteries")

keys = json.load(open(KEYS))
assert len(keys) == 10000
stored = {}
parkey = {}
for r in keys:
    stored[r["n"]] = r["func"]
    parkey[r["n"]] = r["par"]
survivors = sorted(n for n, k in stored.items() if k is not None)
assert len(survivors) == 9860
assert all(len(stored[n]) == 64 for n in survivors)   # full-64 convention

sweep = json.load(open(SWEEP))
corrupt_ids = set(e["n"] for e in sweep["corrupt"])
assert len(corrupt_ids) == 247
assert corrupt_ids <= set(survivors)
L = sorted(set(survivors) - corrupt_ids)
assert len(L) == 9613, len(L)
Lset = set(L)

bat = json.load(open(BAT))
sliver = {e["n"]: e for e in bat["sliver_corrupt"]}
gcorr = {e["n"]: e for e in bat["gcorrupt"]}
assert len(sliver) == 32 and len(gcorr) == 247
for n, e in sliver.items():
    assert e["stored"] == stored[n], f"sliver stored mismatch n={n}"
    assert len(e["func"]) == 64
for n, e in gcorr.items():
    assert e["stored"] == stored[n], f"gcorrupt stored mismatch n={n}"
    assert len(e["func"]) == 64
assert set(sliver) <= Lset and set(sliver).isdisjoint(corrupt_ids)
assert set(gcorr) == corrupt_ids

atlas = {r["net"]: r for r in json.load(open(ATLAS))}
assert len(atlas) == 10000
census = {}
for line in open(CENSUS):
    r = json.loads(line)
    census[r["net"]] = r
assert len(census) == 10000

# join integrity (coverage duty)
nf_m = fr_m = pm_m = 0
one_sided = 0
for n in range(1, 10001):
    arow, crow = atlas[n], census[n]
    has_a = "n_functional" in arow
    has_c = "census" in crow and "n_functional" in crow["census"]
    if has_a != has_c:
        one_sided += 1
        continue
    if not has_a:
        continue
    if arow["n_functional"] != crow["census"]["n_functional"]: nf_m += 1
    if arow["flat_rich"] != crow["census"]["flat_rich"]: fr_m += 1
    if arow["piece_merge"] != crow["census"]["piece_merge_net"]: pm_m += 1
P(f"[coverage] one-sided absences: {one_sided}; mismatches nf/fr/pm: {nf_m}/{fr_m}/{pm_m}")
assert one_sided == 0 and nf_m == fr_m == pm_m == 0

# columns
colA_full = {n: stored[n] for n in survivors}
colB_full = dict(colA_full)
for n, e in gcorr.items():
    colB_full[n] = e["func"]
for n, e in sliver.items():
    colB_full[n] = e["func"]
assert len(colB_full) == 9860
colA = {n: stored[n] for n in L}
colB = {n: colB_full[n] for n in L}
assert len(colA) == len(colB) == 9613

# --- F2 battery (a) ---
P("\n=== F2 SUBSTRATE CHECK (a): stored column over 9,860 survivors ===")
cntA_full = Counter(colA_full.values())
assert len(cntA_full) == 7930, len(cntA_full)
assert max(cntA_full.values()) == 1503
H_par = ent(Counter(parkey.values()), 10000)
assert abs(H_par - 13.287712379549449) < 1e-9
H_A = ent(cntA_full, 9860)
ratio_A = H_A / H_par
P(f"distinct stored = {len(cntA_full)} (reg 7,930); top = 1503 share = 1503/9860 = "
  f"{float(F(1503, 9860)):.10f} (reg 0.1524340770791075)")
P(f"H_func = {H_A!r} (reg 11.52910086205841); ratio = {ratio_A!r} (reg 0.8676512956287613)")
assert abs(H_A - 11.52910086205841) < 1e-9
assert abs(ratio_A - 0.8676512956287613) < 1e-9
cntA_L = Counter(colA.values())
H_Ac = ent(cntA_L, 9613)
assert len(cntA_L) == 7684
assert abs(H_Ac - 11.448044216985602) < 1e-9
P(f"clean-scope (a): distinct = {len(cntA_L)} (sweep reg 7,684); H_func_clean = {H_Ac!r} OK")

# --- F2 battery (b) ---
P("\n=== F2 SUBSTRATE CHECK (b): post-repair full column ===")
cntB_full = Counter(colB_full.values())
assert len(cntB_full) == 7923, len(cntB_full)
H_B = ent(cntB_full, 9860)
ratio_B = H_B / H_par
P(f"distinct post-repair = {len(cntB_full)} (reg 7,923); H_func = {H_B!r} "
  f"(reg 11.527527862565071); ratio = {ratio_B!r} (reg 0.8675329156210965)")
assert abs(H_B - 11.527527862565071) < 1e-9
assert abs(ratio_B - 0.8675329156210965) < 1e-9
MERGERS = [[357, 1410], [458, 224], [2228, 6017], [2307, 3420, 8425], [3092, 4981],
           [6616, 3048, 5791], [8128, 7646], [8981, 8244]]
for grp in MERGERS:
    assert len({colB_full[n] for n in grp}) == 1, f"merger {grp} not merged"
P("8 registered mergers reproduce byte-identically: OK")

# --- λ141 reproduction duty (my prompt's F2) ---
cntB_L = Counter(colB.values())
nsA = sum(1 for n in L if cntA_L[colA[n]] >= 2)
nsB = sum(1 for n in L if cntB_L[colB[n]] >= 2)
P(f"\n=== λ141 reproduction: clean-scoped distinct (a)={len(cntA_L)} (λ141: 7,684), "
  f"(b)={len(cntB_L)} (λ141: 7,683); non-singleton (a)={nsA} (λ141: 2,177), "
  f"(b)={nsB} (λ141: 2,179) ===")
assert len(cntA_L) == 7684 and len(cntB_L) == 7683
assert nsA == 2177 and nsB == 2179
P("F2 batteries ALL PASS (incl. the λ141 two-route-confirmed numbers).")

# strata (λ141's group_of, verbatim)
nf = {n: census[n]["census"]["n_functional"] for n in L}
flat = {n: bool(census[n]["census"]["flat_rich"]) for n in L}
def group_of(n):
    if nf[n] == 0: return "DEGENERATE"
    if nf[n] in (1, 2): return "LOW-WALL"
    if flat[n]: return "FLAT-RICH"
    return "GENERIC"
SYS4 = defaultdict(list)
for n in L:
    SYS4[group_of(n)].append(n)
for g in ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]:
    SYS4.setdefault(g, [])
P(f"SYS-4 sizes: " + ", ".join(f"{g}={len(SYS4[g])}" for g in
  ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]))

# =====================================================================
# PHASE 1 — the corpus dedup byte table (both columns, strata, live side)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 1: corpus dedup byte table")

# λ112 medians pinned first-hand
l112 = json.load(open(L112))
recs112 = l112["records"]
bs = sorted(r["bytes_SC1"] for r in recs112)
br = sorted(r["bytes_region"] for r in recs112)
SEED_LO, SEED_HI = bs[0], bs[-1]
assert (bs[13] + bs[14]) % 2 == 0, "λ112 SC1 median not integer"
SEED_MED = (bs[13] + bs[14]) // 2
REG_LO, REG_HI = br[0], br[-1]
REG_MED = (br[13] + br[14]) // 2
assert (br[13] + br[14]) % 2 == 0
P(f"λ112 pinned: bytes_SC1 min/med/max = {SEED_LO}/{SEED_MED}/{SEED_HI}; "
  f"bytes_region = {REG_LO}/{REG_MED}/{REG_HI} (verified vs the frozen JSON)")
assert (SEED_LO, SEED_MED, SEED_HI) == (85, 141, 180)
assert (REG_LO, REG_MED, REG_HI) == (304, 656, 904)

SEVENTEEN_TWENTIETHS = F(17, 20)
P_PTR = 8   # PRIMARY pointer cost (pre-committed: 64-bit class index)

def cca_bytes(n_nets, n_classes, P_):
    return n_classes * SEED_MED + (n_nets - n_classes) * P_

def breakeven(n_nets, n_classes, baseline_total):
    """Largest integer P with CCA(P) <= (17/20)*baseline; None = unbounded."""
    dup = n_nets - n_classes
    rhs = SEVENTEEN_TWENTIETHS * baseline_total - n_classes * SEED_MED
    if dup == 0:
        return None if rhs >= 0 else -1
    return math.floor(rhs / dup)   # rhs is a Fraction; floor exact

def dedup_stats(col, scope):
    """Exact per-scope class structure + byte table."""
    cnt = Counter(col[n] for n in scope)
    members = defaultdict(list)
    for n in scope:
        members[col[n]].append(n)
    reps = {k: min(v) for k, v in members.items()}   # smallest-net-id rule
    return cnt, members, reps

def ratio_table(col, scope, label):
    cnt, members, reps = dedup_stats(col, scope)
    n_nets, n_classes = len(scope), len(cnt)
    CCA = cca_bytes(n_nets, n_classes, P_PTR)
    B_reg = n_nets * REG_MED
    B_sc1 = n_nets * SEED_MED
    r1 = F(CCA, B_reg)
    r2 = F(CCA, B_sc1)
    P(f"\n--- {label}: |scope|={n_nets}, classes={n_classes}, "
      f"pointers={n_nets - n_classes} ---")
    P(f"S1 (register-frozen): CCA={CCA} / B_region={B_reg} = {frac_str(r1)} ≈ {float(r1):.6f}"
      f"  ≤ 17/20? {'YES — FIRES' if r1 <= SEVENTEEN_TWENTIETHS else 'NO — does NOT fire'}")
    P(f"S2 (dedup-isolating): CCA / B_SC1={B_sc1} = {frac_str(r2)} ≈ {float(r2):.6f}"
      f"  ≤ 17/20? {'YES — FIRES' if r2 <= SEVENTEEN_TWENTIETHS else 'NO — does NOT fire'}")
    P(f"count-only: {n_classes}/{n_nets} = {frac_str(F(n_classes, n_nets))} ≈ {float(F(n_classes, n_nets)):.6f}")
    P(f"break-even P*: vs B_region = {breakeven(n_nets, n_classes, B_reg)}, "
      f"vs B_SC1 = {breakeven(n_nets, n_classes, B_sc1)} bytes/pointer")
    for p in [0, 4, 8, 16, 32, 64]:
        cc = cca_bytes(n_nets, n_classes, p)
        P(f"  P={p:>2}: CCA={cc}, S1={float(F(cc, B_reg)):.6f}, S2={float(F(cc, B_sc1)):.6f}")
    # +8-per-class structural overhead variant (sensitivity)
    cc8 = CCA + 8 * n_classes
    P(f"  +8/class overhead variant: CCA={cc8}, S1={float(F(cc8, B_reg)):.6f}, "
      f"S2={float(F(cc8, B_sc1)):.6f}")
    # seed min/max sensitivity (S1 and S2 at P=8)
    for sv in (SEED_LO, SEED_HI):
        for bv, bname in ((REG_MED, "B_region"), (SEED_MED, "B_SC1")):
            base = n_nets * bv
            ccx = n_classes * sv + (n_nets - n_classes) * P_PTR
            P(f"  seed={sv} vs {bname}: ratio={float(F(ccx, base)):.6f}")
    return cnt, members, reps

res = {}
for colname, col in [("a_stored", colA), ("b_postrepair", colB)]:
    P(f"\n================ COLUMN ({colname}) — corpus dedup ================")
    cnt, members, reps = ratio_table(col, L, f"CORPUS ({colname})")

    # class stratum-uniformity check
    spanning = []
    for k, mem in members.items():
        gset = {group_of(n) for n in mem}
        if len(gset) > 1:
            spanning.append((k, sorted(mem), sorted(gset)))
    if colname == "a_stored":
        # CHECKED + REPORTED, never silently resolved (amended pre-run per F4:
        # region-key byte-identity => census-field identity is an EMPIRAL
        # question — the (b)-column 8981<->8244 datum shows key-equality can
        # cross n_functional; the pre-committed attribution rule handles any
        # spanning classes either way).
        if spanning:
            P(f"FIRST-HAND DATUM: {len(spanning)} (a)-column class(es) SPAN strata "
              f"(region-key byte-identity does NOT force census-field identity): "
              + "; ".join(f"members={s[1]} strata={s[2]}" for s in spanning[:10]))
        else:
            P("class stratum-uniformity under (a): VERIFIED (0 spanning classes)")
    else:
        P(f"spanning classes under (b): {len(spanning)} "
          + (f"— {[('n=' + str(s[1]), s[2]) for s in spanning]}" if spanning else ""))
        assert len(spanning) == 1 and 8981 in spanning[0][1] and 8244 in spanning[0][1], \
            "the (b) spanning structure differs from λ141's registered 8981<->8244 datum"

    # per-stratum table
    P(f"\nSYS-4 stratum decomposition ({colname}):")
    P(f"{'group':>12} {'n':>6} {'classes':>8} {'wholly-in':>9} {'nonsing':>8} "
      f"{'CCA':>8} {'S1':>9} {'S2':>9} {'P*_reg':>7} {'P*_sc1':>7}")
    strat_res = {}
    for g in ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]:
        s = SYS4[g]
        seed_classes = [k for k in members if reps[k] in set(s)]
        n_cls = len(seed_classes)
        ptr_count = sum(1 for n in s if n != reps[col[n]])
        CCA_s = n_cls * SEED_MED + ptr_count * P_PTR
        B_reg_s = len(s) * REG_MED
        B_sc1_s = len(s) * SEED_MED
        r1 = F(CCA_s, B_reg_s)
        r2 = F(CCA_s, B_sc1_s)
        wholly = sum(1 for k in seed_classes if all(group_of(n) == g for n in members[k]))
        nsing = sum(1 for n in s if cnt[col[n]] >= 2)
        p_reg = breakeven(len(s), n_cls, B_reg_s)
        p_sc1 = breakeven(len(s), n_cls, B_sc1_s)
        P(f"{g:>12} {len(s):>6} {n_cls:>8} {wholly:>9} {nsing:>8} {CCA_s:>8} "
          f"{float(r1):>9.6f} {float(r2):>9.6f} {str(p_reg):>7} {str(p_sc1):>7}")
        strat_res[g] = {"n": len(s), "classes_attributed": n_cls, "wholly_inside": wholly,
                        "pointers": ptr_count, "cca": CCA_s,
                        "S1": [r1.numerator, r1.denominator],
                        "S2": [r2.numerator, r2.denominator],
                        "Pstar_region": p_reg, "Pstar_sc1": p_sc1}
    # decomposition sum check (exact)
    tot = sum(strat_res[g]["cca"] for g in strat_res)
    cca_tot = cca_bytes(len(L), len(cnt), P_PTR)
    assert tot == cca_tot, (tot, cca_tot)
    P(f"stratum CCA sums to the corpus CCA exactly: {tot} == {cca_tot} OK")

    # live side (nf >= 1)
    live = [n for n in L if nf[n] >= 1]
    cnt_l, members_l, reps_l = ratio_table(col, live, f"LIVE SIDE nf>=1 ({colname})")

    # live-side decomposition: live nets by group (LOW-WALL/FLAT-RICH/GENERIC)
    P(f"live nets by group: " + ", ".join(f"{g}={sum(1 for n in live if group_of(n) == g)}"
      for g in ["LOW-WALL", "FLAT-RICH", "GENERIC"]))
    live_cls_by_g = Counter(group_of(reps_l[k]) for k in cnt_l)
    P(f"live classes by rep stratum: {dict(live_cls_by_g)}")

    # top classes per stratum (descriptive)
    P(f"top-5 classes by clean-scoped size, with stratum:")
    for k, c in sorted(cnt.items(), key=lambda kv: -kv[1])[:5]:
        P(f"  size {c:>5}: stratum profile {dict(Counter(group_of(n) for n in members[k]))}")

    res[colname] = {
        "corpus": {"nets": len(L), "classes": len(cnt),
                   "cca_P8": cca_bytes(len(L), len(cnt), P_PTR),
                   "B_region": len(L) * REG_MED, "B_sc1": len(L) * SEED_MED,
                   "S1": None, "S2": None,
                   "Pstar_region": breakeven(len(L), len(cnt), len(L) * REG_MED),
                   "Pstar_sc1": breakeven(len(L), len(cnt), len(L) * SEED_MED)},
        "strata": strat_res,
        "live": {"nets": len(live), "classes": len(cnt_l),
                 "cca_P8": cca_bytes(len(live), len(cnt_l), P_PTR),
                 "B_region": len(live) * REG_MED, "B_sc1": len(live) * SEED_MED,
                 "Pstar_region": breakeven(len(live), len(cnt_l), len(live) * REG_MED),
                 "Pstar_sc1": breakeven(len(live), len(cnt_l), len(live) * SEED_MED)},
        "spanning": [[s[1], s[2]] for s in spanning],
    }
    # fill exact fractions
    c1 = cca_bytes(len(L), len(cnt), P_PTR)
    res[colname]["corpus"]["S1"] = [F(c1, len(L) * REG_MED).numerator, F(c1, len(L) * REG_MED).denominator]
    res[colname]["corpus"]["S2"] = [F(c1, len(L) * SEED_MED).numerator, F(c1, len(L) * SEED_MED).denominator]
    cl = cca_bytes(len(live), len(cnt_l), P_PTR)
    res[colname]["live"]["S1"] = [F(cl, len(live) * REG_MED).numerator, F(cl, len(live) * REG_MED).denominator]
    res[colname]["live"]["S2"] = [F(cl, len(live) * SEED_MED).numerator, F(cl, len(live) * SEED_MED).denominator]

# =====================================================================
# PHASE 2 — the chain byte race + member SC1 forms (BAR-CCA-CHAIN-LOSE)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 2: machinery load")
tcpu0 = CPU()

sys.path.insert(0, ROOT + "/audits/lambda126-canon-eval")
import sc1_machinery as sm           # λ126 Phase-A module (import-safe; provenance in-file)

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

fd27 = _load("fd27_142", ROOT + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
P(f"[t+{time.time()-T0:.1f}s] fd27 loaded (rp); sm.reps available: {hasattr(sm, 'reps')}")

# ---- copied verbatim from λ109 atlas_census.py l.72-96 (← l78-fg-p1-verify2.py l.26-45) ----
def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def make_net(g):
    def v(): return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])

def net_n(seed, n):
    g = lcg(seed)
    net = None
    for i in range(1, n + 1):
        net = make_net(g)
    return net

# ---- copied verbatim from λ109 atlas_census.py l.119-150 ----
import hashlib
def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

def net_to_params(net):
    (W1, b1), (W2, b2), (outw_rows, ob) = net.layers
    W1 = [[x for x in r] for r in W1]
    outw = [x for x in outw_rows[0]]
    return (W1, list(b1), W2, list(b2), outw)

def deser(s):
    def conv(o):
        if isinstance(o, list):
            return [conv(x) for x in o]
        return F(o)
    return tuple(conv(json.loads(s)))

def params_equal(p1, p2):
    """Exact structural equality of nested param tuples/lists of Fractions."""
    if isinstance(p1, list) or isinstance(p2, list):
        return (isinstance(p1, list) and isinstance(p2, list)
                and len(p1) == len(p2)
                and all(params_equal(a, b) for a, b in zip(p1, p2)))
    if isinstance(p1, tuple) or isinstance(p2, tuple):
        return (isinstance(p1, tuple) and isinstance(p2, tuple)
                and len(p1) == len(p2)
                and all(params_equal(a, b) for a, b in zip(p1, p2)))
    return p1 == p2

# ---- copied verbatim from λ112 l112_bytes_sc1_census.py l.649-699 ----
def fmt_frac(q):
    q = F(q)
    n, d = q.numerator, q.denominator
    if d == 1:
        return str(n)
    return "%d/%d" % (n, d)

def ser1_bytes_SC1(nid, M, walls, aff, gam, flat_entries):
    ls = ";".join(",".join(str(v) for v in w) for w in walls)
    af = ",".join(str(v) for v in aff)
    gs = ";".join(str(v) for v in gam)
    fs = ";".join("%d,%d,%d=%s" % (i, j, m, str(b))
                  for (i, j, m, b) in flat_entries)
    s = "SC1:%s|%s|%s|%s|%s|%s" % (nid, str(M), ls, af, gs, fs)
    return len(s.encode("utf-8")), s

def ser2_bytes_SC1(nid, M, walls, aff, gam, flat_entries):
    total = 4
    total += len(nid)
    total += 5
    total += len(fmt_frac(M))
    nw = len(walls)
    for w in walls:
        total += len(fmt_frac(w[0])) + 1 + len(fmt_frac(w[1])) + 1 \
            + len(fmt_frac(w[2]))
    if nw:
        total += (nw - 1)
    total += len(fmt_frac(aff[0])) + 1 + len(fmt_frac(aff[1])) + 1 \
        + len(fmt_frac(aff[2]))
    for g in gam:
        total += len(fmt_frac(g))
    if nw:
        total += (nw - 1)
    for (i, j, m, b) in flat_entries:
        total += len(str(i)) + 1 + len(str(j)) + 1 + len(str(m)) \
            + 1 + len(fmt_frac(b))
    if flat_entries:
        total += (len(flat_entries) - 1)
    return total

# ---- chain byte encodings (pre-committed §4.4) ----
ADDR = "0123456789ABCD"
def flatten_params(p):
    """Canonical 14-slot flatten: W1 r-major(4), b1(2), W2 r-major(4), b2(2), outw(2)."""
    W1, b1, W2, b2, outw = p
    flat = [x for r in W1 for x in r] + list(b1) \
         + [x for r in W2 for x in r] + list(b2) + list(outw)
    assert len(flat) == 14, len(flat)
    return flat

def chain_bytes_min(steps):
    """CH-MIN (PRIMARY): per changed entry 1 address byte + str(Fraction(new))
    + 1 comma; steps joined by ';'. No tag, no header."""
    total = 0
    for k, st in enumerate(steps):
        b = flatten_params(deser(st["b"]))
        a = flatten_params(deser(st["a"]))
        changed = [(i, a[i]) for i in range(14) if a[i] != b[i]]
        assert changed, f"step {k} changes nothing"
        total += sum(1 + len(str(v)) for _, v in changed)
        total += (len(changed) - 1)          # commas within the step
    if len(steps) > 1:
        total += len(steps) - 1             # semicolons between steps
    return total

def chain_bytes_tag(steps):
    total = 0
    for k, st in enumerate(steps):
        total += len(st["t"]) + 1            # move-type tag + separator
        b = flatten_params(deser(st["b"]))
        a = flatten_params(deser(st["a"]))
        changed = [(i, a[i]) for i in range(14) if a[i] != b[i]]
        total += sum(1 + len(str(v)) for _, v in changed)
        total += (len(changed) - 1)
    if len(steps) > 1:
        total += len(steps) - 1
    return total

def chain_bytes_fulljson(steps):
    return sum(len(st["a"]) for st in steps)

# ---- load the frozen chains ----
l109 = json.load(open(L109))
pairs = l109["pairs"]
chained = [q for q in pairs if q.get("chain")]
P(f"frozen λ109 chains: {len(chained)} (tiers {Counter(q['chain_tier'] for q in chained)})")
assert len(chained) == 70
assert all(q["l78_exactly_equal"] for q in chained), "a chained pair without λ78-proven equality"

SEED_OF = {"frozen-sub": 20261120, "fresh": 20261122}
def nid_of(m):
    return ("fs-" if m[0] == "frozen-sub" else "fr-") + str(m[1])

member_ids = []
for q in chained:
    member_ids.append(tuple(q["rep"]))
    member_ids.append(tuple(q["vs"]))
member_ids = sorted(set(member_ids))
P(f"distinct members to build: {len(member_ids)}; distinct reps: "
  f"{len(set(tuple(q['rep']) for q in chained))}")

# ---- build all members: rep dict + fk cross-check + SC1 form + bytes ----
P(f"\n[t+{time.time()-T0:.1f}s] building {len(member_ids)} member forms "
  f"(reps.build + SC1 solve + two-serializer bytes)...")
forms = {}
net_objs = {}
fk_check = {"checked": 0, "match": 0}
rider_events = []
for idx, m in enumerate(member_ids):
    net = net_n(SEED_OF[m[0]], m[1])
    net_objs[m] = net
    rep_d = sm.reps.build(net)
    fk = sha(rep_d["region"])
    # λ109 fk cross-check. DATED-RIDER EVENT (the exp-039 integrity sweep +
    # λ97 repair, the register's inherited F2): for sweep-corrupt members
    # (frozen-sub n in the 247) λ109's PRE-SWEEP fk column carries the old
    # STORED (defective) key; the authoritative key is the λ97 repaired
    # emission — verified first-hand (my rebuild == the repaired key for
    # fs-891 == the sweep's rebuild). Expected rider count among the 79
    # members: exactly one (('frozen-sub', 891), the vs of pair 44).
    for q in chained:
        if tuple(q["rep"]) == m:
            if m[0] == "frozen-sub" and m[1] in corrupt_ids:
                assert fk == gcorr[m[1]]["func"], \
                    f"corrupt-member rep {m}: rebuild != repaired key"
                assert q["fk_rep"] == stored[m[1]], \
                    f"corrupt-member rep {m}: λ109 fk != old stored key"
                rider_events.append((q["i"], "rep", m))
            else:
                assert fk == q["fk_rep"], f"fk_rep mismatch {m}: {fk} vs {q['fk_rep']}"
            fk_check["checked"] += 1
            fk_check["match"] += 1
        if tuple(q["vs"]) == m:
            if m[0] == "frozen-sub" and m[1] in corrupt_ids:
                assert fk == gcorr[m[1]]["func"], \
                    f"corrupt-member vs {m}: rebuild != repaired key"
                assert q["fk_vs"] == stored[m[1]], \
                    f"corrupt-member vs {m}: λ109 fk != old stored key"
                rider_events.append((q["i"], "vs", m))
            else:
                assert fk == q["fk_vs"], f"fk_vs mismatch {m}: {fk} vs {q['fk_vs']}"
            fk_check["checked"] += 1
            fk_check["match"] += 1
    nid = nid_of(m)
    rec, walls = sm.build_sc1_form(net, nid, rep_d)
    form = rec["form"]
    n_w = len(walls)
    ngens = len(form["gens"])
    flat_entries = []
    for gi, g in enumerate(form["gens"]):
        b = F(rec["coeffs"]["flats"][gi])
        flat_entries.append((g["sub_walls"][0], g["sub_walls"][1],
                             g["sub_walls"][2], b))
    b1_, s1_ = ser1_bytes_SC1(nid, form["M"], walls, form["affine"],
                               form["hinges"], flat_entries)
    b2_ = ser2_bytes_SC1(nid, form["M"], walls, form["affine"],
                         form["hinges"], flat_entries)
    assert b1_ == b2_, f"{nid}: serializer disagreement {b1_} vs {b2_}"
    A16 = 16 * (1 + 3 * n_w + 3 + n_w + ngens) + 3 * ngens + 8
    forms[m] = {"nid": nid, "bytes_SC1": b1_, "nid_term": len(nid),
                "bytes_SC1_A16": A16, "n_walls": n_w, "n_gens": ngens,
                "M": str(form["M"]), "kge4_any": rec["kge4_any"],
                "rescaled_any": rec["rescaled_any"], "v2a": rec["v2a"],
                "form": form}
    if idx % 10 == 0:
        P(f"  [{idx + 1}/{len(member_ids)}] {nid}: bytes_SC1={b1_}, n_walls={n_w}, "
          f"gens={ngens}, M={form['M']}")
P(f"member builds complete. fk cross-check: {fk_check['match']}/{fk_check['checked']} "
  f"match (expect 140 = 70 chains x 2 endpoints)")
assert fk_check["checked"] == 140 and fk_check["match"] == 140
P(f"DATED-RIDER EVENTS (sweep-corrupt members; λ109 pre-sweep column = old stored key, "
  f"my rebuild = the λ97 repaired key, both asserted): {rider_events}")

# ---- chain integrity (register F1, kill-grade) ----
P(f"\n[t+{time.time()-T0:.1f}s] chain integrity battery (register F1 + this lane's added checks)...")
integrity_fail = []      # KILL-grade: endpoint/fk falsifications of the shared-member wiring
continuity_fail = []     # recorded cross-instrument data defects (skeleton §4.4 amendment)
for q in chained:
    ch = q["chain"]
    repm, vsm = tuple(q["rep"]), tuple(q["vs"])
    # endpoints (kill-grade)
    if not params_equal(deser(ch[0]["b"]), net_to_params(net_objs[repm])):
        integrity_fail.append((q["i"], "rep endpoint"))
    if not params_equal(deser(ch[-1]["a"]), net_to_params(net_objs[vsm])):
        integrity_fail.append((q["i"], "vs endpoint"))
    # step continuity (recorded; see the dated §4.4 amendment)
    for k in range(len(ch) - 1):
        if not params_equal(deser(ch[k]["a"]), deser(ch[k + 1]["b"])):
            continuity_fail.append((q["i"], k))
P(f"chain integrity: {len(integrity_fail)} endpoint failures "
  f"{'— KILL (register F1)' if integrity_fail else '(all 140 endpoints verified)'}; "
  f"{len(continuity_fail)} step-continuity defects "
  f"{'(recorded as CROSS-INSTRUMENT DATA DEFECTS, race reported both ways)' if continuity_fail else '(all junctions param-continuous)'}")
if continuity_fail:
    for (pi, k) in continuity_fail:
        P(f"  pair {pi}: junction step {k}->{k+1} NOT param-continuous — recorded; "
          f"the pair's shared-member f-identity stands by λ78/E3 and the L3 grid below")
assert not integrity_fail, integrity_fail[:5]

# ---- the race ----
P(f"\n[t+{time.time()-T0:.1f}s] THE RACE (BAR-CCA-CHAIN-LOSE, R-BYTE):")
def mean(xs):
    return F(sum(xs), len(xs))

race = {"chain_min": [], "chain_tag": [], "chain_fulljson": [],
        "form": [], "form_nonid": [], "lens": []}
for q in chained:
    ch = q["chain"]
    vsm = tuple(q["vs"])
    race["chain_min"].append(chain_bytes_min(ch))
    race["chain_tag"].append(chain_bytes_tag(ch))
    race["chain_fulljson"].append(chain_bytes_fulljson(ch))
    race["form"].append(forms[vsm]["bytes_SC1"])
    race["form_nonid"].append(forms[vsm]["bytes_SC1"] - forms[vsm]["nid_term"])
    race["lens"].append(len(ch))

mc, mf = mean(race["chain_min"]), mean(race["form"])
mf_nonid = mean(race["form_nonid"])
P(f"members (vs) = {len(chained)}; chain lengths min/max/Σ = "
  f"{min(race['lens'])}/{max(race['lens'])}/{sum(race['lens'])}")
P(f"CH-MIN (PRIMARY): mean chain bytes = {frac_str(mc)} ≈ {float(mc):.4f}")
P(f"mean member SC1-form bytes = {frac_str(mf)} ≈ {float(mf):.4f} "
  f"(nid-normalized: {frac_str(mf_nonid)} ≈ {float(mf_nonid):.4f})")
P(f"R-BYTE VERDICT: mean chain > mean form? "
  f"{'YES — BAR-CCA-CHAIN-LOSE FIRES (chains LOSE; CCA narrows to key-level dedup)' if mc > mf else 'NO — chains are the leaner member encoding'}")
if mc > mf_nonid != (mc > mf):
    P("  [nid-normalized reading flips the verdict — reported as a split]")
P(f"CH-TAG sensitivity: mean = {float(mean(race['chain_tag'])):.4f} -> "
  f"{'LOSES' if mean(race['chain_tag']) > mf else 'leaner'}")
P(f"CH-FULLJSON upper bound: mean = {float(mean(race['chain_fulljson'])):.4f} -> "
  f"{'LOSES' if mean(race['chain_fulljson']) > mf else 'leaner'}")
# C-tier-31 sensitivity
ctier = [i for i, q in enumerate(chained) if q["chain_tier"] == "C"]
mcC = mean([race["chain_min"][i] for i in ctier])
mfC = mean([race["form"][i] for i in ctier])
P(f"C-tier-31 subset: mean chain {frac_str(mcC)} ≈ {float(mcC):.4f} vs mean form "
  f"{frac_str(mfC)} ≈ {float(mfC):.4f} -> "
  f"{'LOSES' if mcC > mfC else 'leaner'}")
# integrity-clean subset sensitivity (never silent; §4.4 amendment)
defect_pairs = {pi for pi, _ in continuity_fail}
clean_idx = [i for i, q in enumerate(chained) if q["i"] not in defect_pairs]
if defect_pairs:
    mcN = mean([race["chain_min"][i] for i in clean_idx])
    mfN = mean([race["form"][i] for i in clean_idx])
    P(f"integrity-clean subset ({len(clean_idx)} chains, pair(s) {sorted(defect_pairs)} "
      f"excluded, reported not dropped): mean chain {frac_str(mcN)} ≈ {float(mcN):.4f} "
      f"vs mean form {frac_str(mfN)} ≈ {float(mfN):.4f} -> "
      f"{'LOSES' if mcN > mfN else 'leaner'}")
# per-member split (third branch honesty)
wins = sum(1 for c, f_ in zip(race["chain_min"], race["form"]) if c < f_)
ties = sum(1 for c, f_ in zip(race["chain_min"], race["form"]) if c == f_)
P(f"per-member split (CH-MIN): chains leaner on {wins}/70, ties {ties}/70, "
  f"forms leaner on {70 - wins - ties}/70")
# per-rational byte datum (the register's ~3-6 bytes/rational guess)
rat_bytes = []
for q in chained:
    for st in q["chain"]:
        b = flatten_params(deser(st["b"]))
        a = flatten_params(deser(st["a"]))
        for i in range(14):
            if a[i] != b[i]:
                rat_bytes.append(len(str(a[i])))
P(f"changed-entry str(Fraction) byte distribution: n={len(rat_bytes)}, "
  f"min/mean/max = {min(rat_bytes)}/{float(F(sum(rat_bytes), len(rat_bytes))):.3f}/{max(rat_bytes)} "
  f"(register guess ~3-6 bytes/rational)")
# certified-sample CCA descriptive (9 group seeds + 70 chains vs 79 forms)
seed_bytes = sum(forms[tuple(q["rep"])]["bytes_SC1"] for q in
                 {tuple(v["rep"]): v for v in chained}.values())
P(f"certified-sample CCA descriptive: Σ 9 seed forms = {seed_bytes} B + Σ 70 chains "
  f"(CH-MIN) = {sum(race['chain_min'])} B -> total {seed_bytes + sum(race['chain_min'])} B "
  f"vs Σ 79 member forms = {sum(forms[m]['bytes_SC1'] for m in member_ids)} B")

# =====================================================================
# PHASE 3 — BAR-CCA-EVAL kill-bar (L3 shared-seed grid integrity)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 3: the kill-bar grid battery")

def eval_form(form, x1, x2):
    """Plain-Fraction copy of λ126's e2_eval_sc1 evaluation shape (no counting)."""
    walls = form["walls"]
    aff = form["affine"]
    hinges = form["hinges"]
    gens = form["gens"]
    live_h = [i for i in range(len(hinges)) if hinges[i] != 0]
    live_g = [g for g in gens if g["beta_eff"] != 0]
    used = set(live_h)
    for g in live_g:
        used.add(g["wi"]); used.add(g["wj"])
    lv = {}
    for w in used:
        a, b_, c = walls[w]
        lv[w] = a * x1 + b_ * x2 + c
    acc = aff[0] + aff[1] * x1 + aff[2] * x2
    for i in live_h:
        u = lv[i] if lv[i] > 0 else -lv[i]
        acc = acc + hinges[i] * u
    for g in live_g:
        def scaled(w, K):
            t = lv[w]
            return t if K == 1 else (-t if K == -1 else t * K)
        u = scaled(g["wi"], g["ki"])
        v = scaled(g["wj"], g["kj"])
        m = u if u > v else v
        phi = m if m > 0 else F(0)
        acc = acc + g["beta_eff"] * phi
    return acc

GRID = [(F(kx - 8, 4), F(ky - 8, 4)) for kx in range(17) for ky in range(17)]
assert len(GRID) == 289
P(f"grid: 17x17 = {len(GRID)} exact points on [-2,2]^2 (pre-committed)")

seed_grid = {}
for q in chained:
    repm = tuple(q["rep"])
    if repm not in seed_grid:
        seed_grid[repm] = [eval_form(forms[repm]["form"], x, y) for x, y in GRID]
member_grid = {}
for m in member_ids:
    member_grid[m] = [sm.reps.net_eval(net_objs[m], (x, y)) for x, y in GRID]

kill_failures = []
for q in chained:
    repm, vsm = tuple(q["rep"]), tuple(q["vs"])
    sg = seed_grid[repm]
    for mm in (repm, vsm):
        bad = sum(1 for i in range(289) if sg[i] != member_grid[mm][i])
        if bad:
            kill_failures.append((q["i"], mm, bad))
P(f"BAL-CCA-EVAL kill-bar: {len(kill_failures)} divergences over "
  f"{len(chained) * 2} member checks x 289 points "
  f"({len(chained) * 2 * 289} exact comparisons)")
if kill_failures:
    P("*** KILL — BAR-CCA-EVAL FIRES: shared-seed evaluation is NOT exact ***")
    for f_ in kill_failures[:10]:
        P(f"   pair {f_[0]}, member {f_[1]}, {f_[2]}/289 mismatches")
else:
    P("KILL-BAR CLEAN: shared-seed evaluation integrity 100% on all 70 certified "
      "pairs (both endpoints), 289/289 exact points each — BAR-CCA-EVAL does NOT fire")

# =====================================================================
# PHASE 4 — R-EVAL (the eval-chain accounting; λ126 crossover composition)
# =====================================================================
P(f"\n[t+{time.time()-T0:.1f}s] PHASE 4: R-EVAL eval-chain accounting")

def ops_sc1_count(form):
    """Structural site counter implementing λ126's frozen table (C1-C4)."""
    hinges = form["hinges"]
    gens = form["gens"]
    live_h = [i for i in range(len(hinges)) if hinges[i] != 0]
    live_g = [g for g in gens if g["beta_eff"] != 0]
    used = set(live_h)
    for g in live_g:
        used.add(g["wi"]); used.add(g["wj"])
    ops = 4 * len(used)          # C1 line values (2 mul + 2 add each)
    ops += 4                      # affine (unconditional)
    ops += 3 * len(live_h)       # 1 cmp + 1 mul + 1 add per live hinge
    for g in live_g:
        ops += 4                  # 2 cmp + 1 mul + 1 add
        if g["rescaled"]:
            ops += 2              # C3 scaled inputs
    supp = len(live_h) + len(live_g)
    return ops, supp

P("per-seed first-hand op counts (the 9 certified-sample seeds) + the regression anchor:")
seed_ops = {}
for repm in sorted(seed_grid):
    ops, supp = ops_sc1_count(forms[repm]["form"])
    if supp == 0:
        assert ops == 4, f"supp=0 anchor violated: {repm} ops={ops}"
    seed_ops[repm] = {"ops": ops, "supp": supp, "nid": forms[repm]["nid"]}
    P(f"  {forms[repm]['nid']}: ops_SC1={ops}, supp={supp} -> vs ops_D=24: "
      f"{'WIN' if ops < 24 else ('TIE' if ops == 24 else 'LOSE')}")
n_anchor = sum(1 for v in seed_ops.values() if v["supp"] == 0)
P(f"supp=0 -> ops=4 regression anchor: asserted on {n_anchor} seed(s) — "
  f"{'PASS' if all(v['ops'] == 4 for v in seed_ops.values() if v['supp'] == 0) else 'FAIL'}")

# corpus-side composition (exact where decidable; law-grade elsewhere)
P("\ncorpus eval-chain composition (per stratum, per-query ops):")
for colname, col in [("a_stored", colA), ("b_postrepair", colB)]:
    cnt_c, members_c, reps_c = dedup_stats(col, L)
    deg_cls = sum(1 for k in members_c if all(group_of(n) == "DEGENERATE" for n in members_c[k]))
    P(f"  ({colname}): DEGENERATE classes = {deg_cls} (each: shared eval = 4 ops "
      f"vs per-net form-eval 24 -> 6x per-query win, EXACT by the supp=0 identity); "
      f"live classes = {len(cnt_c) - deg_cls} (supp >= 1; per λ126's crossover law "
      f"supp* ≈ 2.9: mixed at supp 3-4, uniform loss from supp 5; ~all singletons "
      f"per λ141 -> no sharing to amortize)")
P(f"\nops_D = 7w+10 = 24 uniformly on the [2,2,2,1] ensemble (λ126's frozen D column; "
  f"w=2). The shared-structure eval win and the dedup win coincide exactly on the "
  f"DEGENERATE stratum (λ141: 100% of big-class mass).")

# =====================================================================
# output
# =====================================================================
results = {
    "phase0_F2": "ALL PASS (7,930 / 1,503 / 0.867651... ; 7,923 / 11.527528... / "
                 "0.867533... + 8 mergers; λ141 reproduction 7,684/7,683 + 2,177/2,179)",
    "lambda112_pinned": {"bytes_SC1": [SEED_LO, SEED_MED, SEED_HI],
                          "bytes_region": [REG_LO, REG_MED, REG_HI]},
    "corpus": res,
    "race": {
        "members": len(chained),
        "chain_lens": {"min": min(race["lens"]), "max": max(race["lens"]),
                       "sum": sum(race["lens"])},
        "mean_chain_min": [mc.numerator, mc.denominator],
        "mean_form": [mf.numerator, mf.denominator],
        "mean_form_nonid": [mf_nonid.numerator, mf_nonid.denominator],
        "mean_chain_tag": [mean(race['chain_tag']).numerator, mean(race['chain_tag']).denominator],
        "mean_chain_fulljson": [mean(race['chain_fulljson']).numerator, mean(race['chain_fulljson']).denominator],
        "verdict_R_BYTE": "FIRES (chains LOSE)" if mc > mf else "DOES NOT FIRE (chains leaner)",
        "per_member": {"chains_leaner": wins, "ties": ties, "forms_leaner": 70 - wins - ties},
        "continuity_defect_pairs": sorted(defect_pairs),
        "rational_bytes": {"n": len(rat_bytes), "min": min(rat_bytes), "max": max(rat_bytes)},
    },
    "kill_bar": {
        "pairs": len(chained), "member_checks": len(chained) * 2,
        "points_per_check": 289, "failures": len(kill_failures),
        "verdict": "KILL" if kill_failures else "CLEAN (100% integrity)",
        "fk_crosscheck": fk_check,
        "rider_events": [[e[0], e[1], [e[2][0], e[2][1]]] for e in rider_events],
        "endpoint_integrity_failures": len(integrity_fail),
        "continuity_defects": [[pi, k] for pi, k in continuity_fail],
    },
    "member_forms": {forms[m]["nid"]: {"bytes_SC1": forms[m]["bytes_SC1"],
                                        "nid_term": forms[m]["nid_term"],
                                        "bytes_SC1_A16": forms[m]["bytes_SC1_A16"],
                                        "n_walls": forms[m]["n_walls"],
                                        "n_gens": forms[m]["n_gens"],
                                        "M": forms[m]["M"]}
                      for m in member_ids},
    "seed_ops": {v["nid"]: v for v in seed_ops.values()},
}
json.dump(results, open(LANE + "/results-l142.json", "w"), indent=1)
open(LANE + "/run-output-l142.txt", "w").write("\n".join(out) + "\n")
P(f"\n[t+{time.time()-T0:.1f}s] wall; CPU this phase: {CPU() - tcpu0:.1f}s")
P("DONE — results-l142.json + run-output-l142.txt written.")
