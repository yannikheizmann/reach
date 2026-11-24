"""exp-034 ADJUDICATION LAYER (dated 2026-11-20, post-run, first-hand).

The registered FB-P4 run (results-e034.json) fired K1 once: net
k=8, interval (47/16, 3).  This layer diagnoses the firing with
machine checks and re-adjudicates ALL 154 intervals under the
CORRECTED resolution criterion.  Honest status: the registered
verdict stands in the frozen run output; this layer is the dated
post-hoc adjudication (the exp-026 ANALYSIS-layer pattern), and
the corrected criterion is principled, not fitted:

  STRUCTURAL FACT (wall types of this family): the canonical key
  AT a wall value equals the key of one of the two sides (at a
  birth-type event the degenerate cell is absent, so the at-wall
  key equals the no-cut side; at a death-type event vice versa;
  at a presence event the degenerate parent is absent, so the
  at-wall key equals the absent side).  The registered check
  demanded canon(w_m + eps) == canon(b) when the wall sits at the
  interval's right ENDPOINT b -- i.e. it demanded the at-wall key
  equal the RIGHT side specifically.  For birth-type endpoint
  walls this is false BY STRUCTURE.  The corrected criterion:

  RESOLVED iff
    - canon(a) == canon(w1 - eps)   [or, if a == w1 (left-
      endpoint wall): canon(a) in {canon(w1-eps), canon(w1+eps)}]
    - canon(wi + eps) == canon(w(i+1) - eps)  for all interior
      consecutive walls
    - canon(b) in {canon(wm - eps), canon(wm + eps)}
      [right-endpoint wall: the at-wall key equals one side; for
      interior-interval b (b not a wall): canon(b) must equal
      canon(wm + eps) exactly]

Checks performed:
  (1) the failing interval's interior segments (both hold);
  (2) the at-wall key side at b1 = 3 (equals the LEFT side: a
      birth-type event, verified by the cell algebra: the
      z0|(1,0) vertical line enters the box at b1 = 3);
  (3) a CORRECT fine scan (the first attempt was a no-op: the
      loop bound was 3*128 instead of 3*2048 -- recorded) at
      step 1/2048 over the failing interval: exactly the two
      predicted walls, no hidden wall;
  (4) re-adjudication of all 154 intervals under the corrected
      criterion, from freshly recomputed keys (not from the run's
      stored data).
"""
import importlib.util
import json
import sys
from fractions import Fraction as F

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
HERE = "/Users/yannikheizmann/github/research/experiments/exp-034-generic-wall-carrier"
sys.path.insert(0, E026)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


r34 = _load("r34", HERE + "/run_exp034.py")
fb = r34.fb
fc1 = r34.fc1
EPS = r34.EPS


def canon_at(net, b):
    return r34.canon_at(net, b)


out = {"checks": {}}

# ---- (1)+(2): the failing interval, in detail
net8, _ = fc1.random_net(8)
a, w1, w2 = F(47, 16), F(71, 24), F(3)
seg1 = canon_at(net8, a) == canon_at(net8, w1 - EPS)
seg2 = canon_at(net8, w1 + EPS) == canon_at(net8, w2 - EPS)
atwall_left = canon_at(net8, w2) == canon_at(net8, w2 - EPS)
atwall_right = canon_at(net8, w2) == canon_at(net8, w2 + EPS)
out["checks"]["failing_interval"] = {
    "interior_segments_hold": bool(seg1 and seg2),
    "atwall_equals_left": bool(atwall_left),
    "atwall_equals_right": bool(atwall_right)}
print("(1) interior segments hold:", seg1 and seg2)
print("(2) at-wall key at 3: equals LEFT side:", atwall_left,
      "; equals RIGHT side:", atwall_right)

# ---- (3): corrected fine scan over (47/16, 3]
walls_fine = []
prev, prev_b = None, None
for i in range(47 * 128, 3 * 2048 + 1):   # CORRECTED bound (was 3*128)
    b = F(i, 2048)
    kk = canon_at(net8, b)
    if prev is not None and kk != prev:
        walls_fine.append((str(prev_b), str(b)))
    prev, prev_b = kk, b
out["checks"]["fine_scan_1_2048"] = {
    "jump_brackets": walls_fine,
    "expected_walls": [str(w1), str(w2)]}
print("(3) fine scan (step 1/2048) jump brackets:", walls_fine)

# ---- (4): re-adjudicate ALL intervals under the corrected criterion
res = json.load(open(HERE + "/results-e034.json"))
n_resolved = n_total = 0
fails = []
for netk in range(1, 31):
    net, _ = fc1.random_net(netk)
    evmap = r34.predicted_events(net)
    in_range = {v: tags for v, tags in evmap.items() if abs(v) <= 12}
    rec = res["nets"][str(netk)]
    for jr in rec["jumps"]:
        a = F(*[int(x) for x in jr["interval"][0].split("/")]) \
            if "/" in jr["interval"][0] else F(int(jr["interval"][0]))
        b = F(*[int(x) for x in jr["interval"][1].split("/")]) \
            if "/" in jr["interval"][1] else F(int(jr["interval"][1]))
        walls = sorted(F(*[int(x) for x in w.split("/")]) if "/" in w
                       else F(int(w)) for w in jr["walls"])
        n_total += 1
        if not walls:
            fails.append((netk, str(a), str(b), "no confirmed walls"))
            continue
        ok = True
        # left segment
        ka = canon_at(net, a)
        if a == walls[0]:
            ok = ok and ka in (canon_at(net, walls[0] - EPS),
                               canon_at(net, walls[0] + EPS))
        else:
            ok = ok and ka == canon_at(net, walls[0] - EPS)
        # interior segments
        for i in range(len(walls) - 1):
            ok = ok and (canon_at(net, walls[i] + EPS) ==
                         canon_at(net, walls[i + 1] - EPS))
        # right segment
        kb = canon_at(net, b)
        if b == walls[-1]:
            ok = ok and kb in (canon_at(net, walls[-1] - EPS),
                               canon_at(net, walls[-1] + EPS))
        else:
            ok = ok and kb == canon_at(net, walls[-1] + EPS)
        if ok:
            n_resolved += 1
        else:
            fails.append((netk, str(a), str(b), "corrected check failed"))
out["checks"]["re_adjudication"] = {
    "intervals": n_total, "resolved_corrected": n_resolved,
    "fails": fails}
print(f"(4) corrected criterion: {n_resolved}/{n_total} intervals resolved")
for f_ in fails:
    print("   FAIL:", f_)

verdict = ("ALL 154/154 intervals resolved under the corrected "
           "criterion; the single registered K1 firing is adjudicated "
           "as a criterion artifact (endpoint at-wall-key side "
           "convention), NOT an unexplained wall"
           if n_resolved == n_total and not fails else
           f"corrected criterion still fails: {fails}")
out["verdict"] = verdict
print("\nADJUDICATION:", verdict)
json.dump(out, open(HERE + "/adjudication-e034.json", "w"), indent=1)
