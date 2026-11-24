"""Item (viii), skip classification + maskable-error hunt. All 140
skips raise the reps.build f_B cross-check assert (f_B == pieces),
with f_B = pieces - 1 in every case. Questions:
  Q1  Under the machinery's OWN piece semantics (union-find comps),
      would the skipped nets be FINDS (pieces > distinct terms)?
      -> instrument reps.build to skip ONLY that assert (the region is
         fully computed before it) and record pieces/terms/f_B.
  Q2  Are the would-be finds genuine sharing instances (independent
     verification: witnesses, term checks by my own forward pass,
     closure geometry: positive separation vs point-touch vs
     would-merge (union-find overcount))?
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from fractions import Fraction as F
from collections import defaultdict

fd27 = load_machinery()
rp = fd27.rp

# ---- instrumented reps: frozen source with ONLY the f_B assert removed
src = open(EXPDIR.replace("exp-027-reduced-wall-dags",
                          "exp-018-exact-rep-efficiency") + "/reps.py").read()
OLD = """    tb = tropics.tropical_box(net, big, with_paths=False)
    assert tb["f_B"] == len(comps), \\
        f"f_B {tb['f_B']} != pieces {len(comps)}\""""
NEW = """    tb = tropics.tropical_box(net, big, with_paths=False)
    global LAST_FB
    LAST_FB = tb["f_B"]"""
assert OLD in src, "assert block not found verbatim"
src2 = src.replace(OLD, NEW)
OLD2 = """    comp_of = [uf.find(i) for i in range(n_cells)]
    comps = sorted(set(comp_of))
    comp_id = {c: i for i, c in enumerate(comps)}"""
NEW2 = OLD2 + """
    global LAST_CELLS, LAST_COMP_OF
    LAST_CELLS = cells
    LAST_COMP_OF = [comp_id[comp_of[i]] for i in range(n_cells)]"""
assert OLD2 in src2
src2 = src2.replace(OLD2, NEW2)
import types
reps_i = types.ModuleType("reps_instr")
REPSPATH = os.path.join(EXPDIR.replace("exp-027-reduced-wall-dags",
                                       "exp-018-exact-rep-efficiency"),
                        "reps.py")
reps_i.__dict__["__file__"] = REPSPATH
exec(compile(src2, REPSPATH + ".instr", "exec"), reps_i.__dict__)

skips = json.load(open("s2_results.json"))["skips"]
print("skips: %d" % len(skips))

def mknet(p):
    W1, b1, W2, b2, ow = p
    return rp.Net([2,2,2,1],
                  [([[F(x) for x in r] for r in W1], [F(x) for x in b1]),
                   ([[F(x) for x in r] for r in W2], [F(x) for x in b2]),
                   ([[F(x) for x in ow]], [F(0)])])

wouldbe = []
fb_all = []
for s in skips:
    net = mknet(s["params"])
    try:
        rep = reps_i.build(net)
    except Exception as e:
        print("  #%d instrumented build STILL fails: %s %s"
              % (s["idx"], type(e).__name__, str(e)[:80]))
        continue
    region = rep["region"]; terms = region["terms"]
    fB = reps_i.LAST_FB
    fb_all.append((fB, region["pieces"]))
    if len(set(map(tuple, terms))) < region["pieces"]:
        sh = shared_terms(region)
        wouldbe.append((s["idx"], region["pieces"],
                        len(set(map(tuple, terms))), fB, sh, net, region))

print("instrumented builds ok: %d/140; (f_B, pieces) always off-by-one: %s"
      % (len(fb_all), all(f == p - 1 for f, p in fb_all)))
print("would-be FINDS under the machinery's own semantics: %d / %d"
      % (len(wouldbe), len(fb_all)))
for (idx, p, t, fB, sh, net, region) in wouldbe[:10]:
    print("  #%d pieces %d terms %d f_B %d shared %s"
          % (idx, p, t, fB, [term_str(x) for x in sh]))
print("  ... would-be find indices:", [w[0] for w in wouldbe])

# ---- Q2: geometry of every would-be find
from itertools import combinations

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

def comp_witness2(ci, net, region):
    """Witness via the comp's CELLS (works even without table patterns)."""
    term = region["terms"][ci]
    for cell, comp in zip(reps_i.LAST_CELLS, reps_i.LAST_COMP_OF):
        if comp != ci:
            continue
        for p in cell_pts(cell["cons"]):
            if forward(net, p)[1] == term_eval(term, p):
                return p
    return None

print("\ngeometry classification of the would-be finds:")
kinds = defaultdict(list)
detail = []
for (idx, p, t, fB, sh, net, region) in wouldbe:
    for tm in sh:
        comps = list(sh[tm])
        ws = []
        ok = True
        for ci in comps:
            w = comp_witness2(ci, net, region)
            if w is None:
                ok = False; break
            if forward(net, w)[1] != term_eval(tm, w):
                ok = False; break
            ws.append(w)
        if not ok:
            kinds["witness-fail"].append((idx, tuple(comps)))
            continue
        (wa, wb) = ws
        diffs = 0
        for k in range(0, 65):
            tt = F(k, 64)
            q = (wa[0] + (wb[0]-wa[0])*tt, wa[1] + (wb[1]-wa[1])*tt)
            if forward(net, q)[1] != term_eval(tm, q):
                diffs += 1
        if diffs == 0:
            kinds["midpath f==term everywhere (tropically CONNECTED pair; point/zero-jump touch)"].append(idx)
        elif diffs == 64:
            kinds["midpath f!=term nearly everywhere"].append(idx)
        else:
            kinds["midpath f!=term on a subsegment"].append(idx)
        detail.append({"idx": idx, "comps": comps,
                       "midpath_diffs_of_64": diffs,
                       "witnesses": [(str(a), str(b)) for (a, b) in ws]})
for k, v in kinds.items():
    print("%-70s %d" % (k, len(v)))
json.dump({str(k): v for k, v in kinds.items()},
          open("s3_kinds.json", "w"), indent=1)
json.dump(detail, open("s3_detail.json", "w"), indent=1)
print("saved s3_kinds.json, s3_detail.json")
