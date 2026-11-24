"""s3 phase 2 (corrected): geometry of every would-be find, with the
instrumented build re-run PER find so the exported cells match the
current net. Classification: does the shared-term pair consist of two
genuinely separated comps (a real find under the machinery's own
semantics), or is the 'second comp' an artifact (empty/phantom cells)?
And: tropically-connected (point/zero-jump touch) vs separated."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations

fd27 = load_machinery()
rp = fd27.rp
src = open(EXPDIR.replace("exp-027-reduced-wall-dags",
                          "exp-018-exact-rep-efficiency") + "/reps.py").read()
src = src.replace("""    tb = tropics.tropical_box(net, big, with_paths=False)
    assert tb["f_B"] == len(comps), \\
        f"f_B {tb['f_B']} != pieces {len(comps)}\"""",
"""    tb = tropics.tropical_box(net, big, with_paths=False)
    global LAST_FB
    LAST_FB = tb["f_B"]""")
src = src.replace("""    comp_of = [uf.find(i) for i in range(n_cells)]
    comps = sorted(set(comp_of))
    comp_id = {c: i for i, c in enumerate(comps)}""",
"""    comp_of = [uf.find(i) for i in range(n_cells)]
    comps = sorted(set(comp_of))
    comp_id = {c: i for i, c in enumerate(comps)}
    global LAST_CELLS, LAST_COMP_OF
    LAST_CELLS = cells
    LAST_COMP_OF = [comp_id[comp_of[i]] for i in range(n_cells)]""")
REPSPATH = EXPDIR.replace("exp-027-reduced-wall-dags",
                          "exp-018-exact-rep-efficiency") + "/reps.py"
import types
reps_i = types.ModuleType("reps_instr")
reps_i.__dict__["__file__"] = REPSPATH
exec(compile(src, REPSPATH, "exec"), reps_i.__dict__)

def mknet(p):
    W1, b1, W2, b2, ow = p
    return rp.Net([2,2,2,1],
                  [([[F(x) for x in r] for r in W1], [F(x) for x in b1]),
                   ([[F(x) for x in r] for r in W2], [F(x) for x in b2]),
                   ([[F(x) for x in ow]], [F(0)])])

def cell_pts(cons):
    pts = []
    for (c1, c2) in combinations(cons, 2):
        (a1, b1), (a2, b2) = c1, c2
        det = a1[0]*a2[1] - a1[1]*a2[0]
        if det == 0:
            continue
        px = (b1*a2[1] - a1[1]*b2) / det
        py = (a1[0]*b2 - b1*a2[0]) / det
        if all(q[0][0]*px + q[0][1]*py <= q[1] for q in cons):
            pts.append((px, py))
    return sorted(set(pts))

skips = {s["idx"]: s for s in json.load(open("s2_results.json"))["skips"]}
wouldbe_ids = json.load(open("s3_kinds.json"))  # not needed for ids
ids = [113, 114, 175, 180, 285, 416, 565, 618, 708, 774, 788, 957, 985,
       1040, 1113, 1157, 1238, 1251, 1273, 1299, 1351, 1477, 1512, 1575,
       1650, 1789, 1832, 1840, 1845, 1922, 1942, 1965, 2148, 2193, 2254,
       2265, 2276, 2289, 2305, 2337, 2393, 2426, 2657, 2695, 2920, 2924,
       2945, 2984, 3043, 3170, 3475, 3509, 3511, 3536, 3727, 3778, 3865,
       3869, 3918, 3920, 3998, 4027, 4125, 4164, 4192, 4234, 4253, 4302,
       4354, 4405, 4457, 4598, 4677, 4756, 5012, 5038, 5051, 5064, 5114,
       5138, 5143, 5190, 5387, 5512, 5530, 5755, 5831, 5871, 6036, 6144,
       6151, 6188, 6286, 6354, 6373, 6475, 6495, 6554, 6568, 6619, 6669,
       6790, 6833, 6872, 6929, 7091, 7111, 7180, 7302, 7549, 7596, 7597,
       7603, 7741, 7852, 7916, 7917, 7925, 7954, 8038, 8173, 8258, 8479,
       8641, 8780, 8839, 8934, 9091, 9239, 9330, 9344, 9352, 9445, 9593,
       9666, 9730, 9799, 9814, 9850, 9869]
assert len(ids) == 140

kinds = defaultdict(list)
detail = []
for idx in ids:
    s = skips[idx]
    net = mknet(s["params"])
    region = reps_i.build(net)["region"]
    terms = region["terms"]
    sh = shared_terms(region)
    fB = reps_i.LAST_FB
    # cell sanity: every cell has vertices and f==term at all of them
    phantom = []
    for ci in range(region["pieces"]):
        cells = [(i, c) for i, c in zip(reps_i.LAST_COMP_OF, reps_i.LAST_CELLS)
                 if i == ci]
        ok = False
        for (i, c) in cells:
            pts = cell_pts(c["cons"])
            if pts and all(forward(net, p)[1] == term_eval(c["term"], p)
                           for p in pts):
                ok = True
            if not pts:
                phantom.append((i, len(cells)))
        if not ok:
            kinds["comp-with-no-valid-cell(vertices fail f==term or empty)"].append(idx)
            break
    for tm in sh:
        comps = list(sh[tm])
        ws = []
        for ci in comps:
            w = None
            for (i, c) in zip(reps_i.LAST_COMP_OF, reps_i.LAST_CELLS):
                if i != ci:
                    continue
                for p in cell_pts(c["cons"]):
                    if forward(net, p)[1] == term_eval(tm, p):
                        w = p; break
                if w: break
            ws.append(w)
        if any(w is None for w in ws):
            kinds["witness-fail"].append((idx, comps))
            continue
        (wa, wb) = ws
        diffs = 0
        for k in range(0, 65):
            tt = F(k, 64)
            q = (wa[0] + (wb[0]-wa[0])*tt, wa[1] + (wb[1]-wa[1])*tt)
            if forward(net, q)[1] != term_eval(tm, q):
                diffs += 1
        tag = ("CONNECTED-pair (f==term on whole witness midpath; "
               "tropical f_B merges it)" if diffs == 0 else
               "SEPARATED-pair (f!=term on part of midpath)" if diffs < 64
               else "FAR-pair (f!=term almost everywhere)")
        kinds[tag].append(idx)
        detail.append({"idx": idx, "fB": fB, "pieces": region["pieces"],
                       "nterms": len(set(map(tuple, terms))),
                       "comps": comps, "midpath_diffs_of_64": diffs,
                       "witnesses": [[str(a), str(b)] for (a, b) in ws]})

for k, v in kinds.items():
    print("%-72s %d" % (k, len(v)))
json.dump({str(k): v for k, v in kinds.items()},
          open("s3_kinds2.json", "w"), indent=1)
json.dump(detail, open("s3_detail2.json", "w"), indent=1)
print("saved s3_kinds2.json, s3_detail2.json")
