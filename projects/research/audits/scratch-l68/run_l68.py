"""λ68 second-hand audit — independent re-execution of exp-031.

Universe and prediction are RE-DERIVED from the prereg text
(knowledge/frontiers/FB/PREREGISTRATION-FB-P2.md), not copied from
run_exp031.py.  Machinery: frozen exp-026 run_fb1b.py, imported
UNMODIFIED.  All key computations go through fb.key_at (clears
_dp_cache per call — recurring-error class 10 guardrail).  All
outputs written to this scratch dir; no frozen file is touched.
"""
import ast
import importlib.util
import json
import time
from fractions import Fraction as F

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
E031 = "/Users/yannikheizmann/github/research/experiments/exp-031-type-side-correspondence-outofsample"
HERE = "/Users/yannikheizmann/github/research/audits/scratch-l68"

spec = importlib.util.spec_from_file_location("fb1b", E026 + "/run_fb1b.py")
fb = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(fb)
except SystemExit:
    pass
assert fb.EPS == F(1, 256), "EPS drifted"

SMALL = "small_globP_B/Q_B/ref_B/f_B"
BIG = "big_globP_R2/Q_R2/ref_R2/f_R2"
VOCAB = {SMALL, BIG,
         "parent(0, 0).cells", "parent(0, 1).cells",
         "parent(1, 0).cells", "parent(1, 1).cells",
         "parent(0, 1).survP", "parent(0, 1).survQ",
         "parent(1, 1).survP", "parent(1, 1).survQ"}


# ---- Union Law, transcribed from PREREGISTRATION-FB-P2.md lines 19-27 ----
def predicted(w, d, nu):
    W = abs(w)
    st = set()
    if d == 2 * W:
        st |= {"parent(0, 0).cells", "parent(0, 1).cells", SMALL}
    if d == -2 * W:
        st |= {"parent(1, 0).cells", "parent(1, 1).cells", SMALL}
    if d == 2 * nu + 2 * W and nu > 0:
        st |= {"parent(1, 1).cells", SMALL}
    if nu == 0:
        st |= {BIG, "parent(0, 1).survP", "parent(0, 1).survQ",
               "parent(1, 1).survP", "parent(1, 1).survQ", SMALL}
        if abs(d) <= 2 * W:
            st |= {"parent(1, 1).cells"}
    if nu == 1:
        st |= {BIG}
        if d > -2 * W:
            st |= {SMALL}
    return st


def stratify(w, d, nu):
    """Stratum tags, derived from the prereg loci definitions."""
    W = abs(w)
    tags = []
    if d == 2 * W: tags.append("edge+")
    if d == -2 * W: tags.append("edge-")
    if d == 2 * nu + 2 * W and nu > 0: tags.append("tilted")
    if nu == 0: tags.append("reader")
    if nu == 1: tags.append("kink")
    if d == -(2 * nu + 2 * W): tags.append("shadowed-corner")
    if d == 2 * nu + 2 * W and nu < 0: tags.append("tilted-shadowed")
    return tags


# ---- universe, re-derived from prereg lines 35-46 ----
WS = [F(3), F(1, 2), F(-1, 2), F(-3)]
points = []
for w in WS:
    W = abs(w)
    for nu in [F(1, 3), F(3), F(4)]:
        for d in [-2 * W, 2 * W, 2 * nu + 2 * W, -(2 * nu + 2 * W), F(0),
                  2 * nu + 2 * W + 3]:
            points.append((w, d, nu))
    nu = F(-1, 3)
    for d in [-2 * W, 2 * W, 2 * nu + 2 * W, -(2 * nu + 2 * W), F(0), 2 * W + 3]:
        points.append((w, d, nu))
    nu = F(0)
    for d in [-2 * W, 2 * W, F(0), 3 * W, 4 * W + 1]:
        points.append((w, d, nu))
    nu = F(1)
    for d in [-2 * W, 2 * W, 2 + 2 * W, -(2 + 2 * W), F(0), -3 * W, 4 * W + 2]:
        points.append((w, d, nu))
assert len(points) == 144
assert len({(str(a), str(b), str(c)) for a, b, c in points}) == 144, "dups"

# executor universe (from the frozen per-point results, without importing
# the executor, which would re-run and overwrite frozen files)
frozen = json.load(open(E031 + "/results-e031.json"))
exec_universe = set()
for k in frozen["points"]:
    exec_universe.add(tuple(ast.literal_eval(k)))
mine = {(str(a), str(b), str(c)) for a, b, c in points}
print("ITEM 1: universe re-derived from prereg lists:",
      "MATCHES executor's 144 exactly" if mine == exec_universe else "MISMATCH")

# predicted-class census from the list (adjudicates the prose counts)
from collections import Counter
cls = Counter()
for (w, d, nu) in points:
    W = abs(w)
    t = stratify(w, d, nu)
    jump = bool(predicted(w, d, nu))
    if not jump:
        cls["calm"] += 1
        continue
    name = "+".join(sorted(x for x in t if x in ("edge+", "edge-", "tilted",
                                                 "reader", "kink")))
    if name == "reader":
        name += "-sliver" if abs(d) <= 2 * W else "-nonsliver"
    if name == "kink":
        name += "-live" if d > -2 * W else "-dead"
    cls[name] += 1
print("ITEM 1: predicted-class census from the LIST:")
for k, v in sorted(cls.items()):
    print(f"   {k:24s} {v}")
print("   jump pts:", sum(v for k, v in cls.items() if k != "calm"),
      " calm:", cls["calm"])

# ---- ITEM 2/4/5: the fresh run, own process ----
t0 = time.time()
k1 = k2 = k3 = k4 = exact = 0
vocab_seen = set()
my_results = {}
strict_sliver_mismatch = []
for p in points:
    w, d, nu = p
    W = abs(w)
    k0 = fb.key_at(w, d, nu)
    per_dir = {}
    union = []
    for idx, sgn in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)):
        q = list(p)
        q[idx] += sgn * fb.EPS
        kq = fb.key_at(*q)
        if fb.canonical(kq) != fb.canonical(k0):
            parts, _ = fb.diff_parts(k0, kq)
            per_dir["wdn"[idx] + ("+" if sgn > 0 else "-")] = parts
            union.extend(parts)
            vocab_seen |= set(parts)
    union = sorted(set(union))
    pred = sorted(predicted(w, d, nu))
    if union != pred: k1 += 1
    if union and not pred: k2 += 1
    if pred and not union: k3 += 1
    if set(union) - VOCAB: k4 += 1
    if union == pred: exact += 1
    # sliver strictness probe: would strict |delta| < 2W also hold?
    if nu == 0:
        strict = set(predicted(w, d, nu))
        if abs(d) < 2 * W:
            strict |= {"parent(1, 1).cells"}
        if sorted(strict) != union:
            strict_sliver_mismatch.append((str(p), sorted(strict), union))
    my_results[str([str(x) for x in p])] = {
        "pred": pred, "obs": union, "per_dir": per_dir,
        "strata": stratify(w, d, nu)}
json.dump(my_results, open(HERE + "/my-results-e031.json", "w"), indent=1)
print(f"\nITEM 2/5: MY re-execution of the 144 fresh-w points "
      f"({time.time()-t0:.0f}s):")
print(f"   exact {exact}/144   K1={k1} K2={k2} K3={k3} K4={k4}")
print("ITEM 5: vocabulary ever emitted (all dirs, all points):")
for v in sorted(vocab_seen):
    print("   ", v, "IN-VOCAB" if v in VOCAB else "OUTSIDE!!!")

# cross-check against the frozen run's per-point observed unions
mis = 0
for k, v in my_results.items():
    if v["obs"] != frozen["points"][k]["observed"]:
        mis += 1
        print("   frozen-vs-mine mismatch at", k)
print("   frozen results-e031.json observed unions vs mine:",
      "IDENTICAL (144/144)" if mis == 0 else f"{mis} MISMATCHES")

# also compare my predicted() (transcribed from the PREREG) with the
# executor's frozen per-point 'predicted' fields (item 2 drift check)
pmis = sum(1 for k, v in my_results.items()
           if v["pred"] != frozen["points"][k]["predicted"])
print("   my prereg-transcribed predicted() vs executor's frozen",
      f"'predicted' fields: {'IDENTICAL (144/144)' if pmis == 0 else str(pmis) + ' MISMATCHES'}")

# ---- ITEM 4: sliver conditional load-bearing analysis ----
print("\nITEM 4: sliver conditional |delta| <= 2W at nu=0:")
edge_reader = [(w, d) for (w, d, nu) in points
               if nu == 0 and abs(d) == 2 * abs(w)]
print("   edge+-and-reader nu=0 points:", len(edge_reader),
      "(boundary, |delta|=2W exactly)")
p111_boundary = sum(1 for (w, d) in edge_reader
                     if "parent(1, 1).cells" in
                     my_results[str([str(w), str(d), str(0)])]["obs"])
print(f"   parent(1,1).cells PRESENT at {p111_boundary}/{len(edge_reader)}"
      " boundary points -> non-strict is LOAD-BEARING" if p111_boundary
      else "   absent at boundary -> strict would suffice")
print("   strict-reading counterexample count:", len(strict_sliver_mismatch))
for x in strict_sliver_mismatch[:10]:
    print("     strict fails at:", x[0])

# kink conditional boundary: at nu=1, d=-2W the edge- pattern also
# carries small_glob, so test the kink contribution via the n-axis
# per-direction diffs (the kink/nu-wall components jump on n+-only).
print("   kink u1-live conditional delta > -2W at nu=1:")
for (w, d, nu) in points:
    if nu == 1 and d == -2 * abs(w):
        o = my_results[str([str(w), str(d), str(nu)])]
        print(f"     boundary {w},{d}: small_glob in full union: {SMALL in o['obs']}"
              f"  in n+-/n- dirs: {SMALL in sum(o['per_dir'].values(), [])}")

# ---- ITEM 3: fb2-calibration.json vs the ANALYSIS union-law addendum ----
print("\nITEM 3: fb2-calibration.json consistency (ANALYSIS addendum):")
cal = json.load(open(E031 + "/fb2-calibration.json"))
print("   entries:", len(cal))
ingrid_ok = all(ast.literal_eval(k)[0] in ("1", "-1", "2") for k in cal)
print("   all in-grid w (in e13.WS):", ingrid_ok)
# recompute the law in-grid from the calibration record (frozen per-dir data)
dev = 0
c45 = sliv_with = sliv_without = live = dead = 0
cal_vocab = set()
for k, rec in cal.items():
    w, d, nu = [F(x) for x in ast.literal_eval(k)]
    union = sorted(set(sum(rec["per_dir"].values(), [])))
    cal_vocab |= set(union)
    pred = sorted(predicted(w, d, nu))
    for parts in rec["per_dir"].values():
        cal_vocab |= set(parts)
    if union != pred:
        dev += 1
        print("   in-grid deviation at", k, union, pred)
    if nu == 0 and not any(s in ("edge+", "edge-") for s in stratify(w, d, nu)):
        if SMALL in union: c45 += 1
    if nu == 0:
        if abs(d) <= 2 * abs(w):
            sliv_with += ("parent(1, 1).cells" in union)
        else:
            sliv_without += ("parent(1, 1).cells" not in union)

print(f"   in-grid law deviations (my predicted vs frozen unions): {dev}/144")
print(f"   reader-sign sliver separator: with-correct {sliv_with}, "
      f"without-correct {sliv_without} (ANALYSIS claims 25/20, 0 wrong)")
print(f"   reader pure small_glob-always:", c45, "(ANALYSIS claims 45/45)")
kink_live_ok = kink_dead_ok = 0
for k, rec in cal.items():
    w, d, nu = [F(x) for x in ast.literal_eval(k)]
    if nu == 1:
        union = set(sum(rec["per_dir"].values(), []))
        if d > -2 * abs(w) and SMALL in union: kink_live_ok += 1
        if d <= -2 * abs(w) and SMALL not in union: kink_dead_ok += 1
print(f"   kink u1-live: live-with {kink_live_ok}, dead-without {kink_dead_ok}"
      " (ANALYSIS claims 33/8)")
print("   calibration vocabulary vs 10-name VOCAB:",
      "IDENTICAL" if cal_vocab == VOCAB else
      f"diff extra={cal_vocab - VOCAB} missing={VOCAB - cal_vocab}")
