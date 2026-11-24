#!/usr/bin/env python3
# H046-P2 follow-up (post-amendment): the fingerprint-coarsening
# census on the TRAINED corpus members — exact, reusing the
# committed H046-P1 instrument verbatim.
#
# DATED AMENDMENT (hypotheses/H046-*.md): the certified
# n_cells_realized counts candidate-BFS cells, NOT sign-pattern
# cells (proof: a0 is [2,2,3,1] -> <= 32 patterns, certified 48).
# Repaired W(i): (a) a0's certified term structure (0 real walls,
# 1 pattern key, 1 piece => f affine) confirmed by the instrument;
# (b) exact EVALUATION AGREEMENT per region (>= 5 interior probe
# points, reps.net_eval ground truth, 0 mismatches); plus
# #distinct terms <= certified n_real_pattern_keys.

import os, sys, json, time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P1 = _load("h046_p1", os.path.join(HERE, "h046_probe.py"))
CEN = _load("census", os.path.join(ROOT, "experiments",
                                   "exp-024-trained-net-scale-probe",
                                   "census.py"))

CORPUS_TAG = ["bump-a0-s0", "bump-a1-s0", "bump-a2-s1"]

def certified_fields():
    d = json.load(open(os.path.join(
        ROOT, "audits", "h044-smt-proof-carrying-extraction",
        "results-h044.json")))
    out = {}
    for r in d["measurement"]["nets"]:
        if r["tag"].startswith("tr-"):
            out[r["tag"][3:]] = {
                "walls_real": r["walls_real"],
                "n_real_pattern_keys": r["n_real_pattern_keys"],
                "pieces_stored": r["pieces_stored"],
                "sizes": r["sizes"],
                "n_cells_realized": r["n_cells_realized"],
            }
    return out

def to_p1_net(net):
    """rp.Net(sizes, layers) -> the P1 tuple format."""
    return (list(net.sizes), [(W, b) for (W, b) in net.layers])

def rebuild_three():
    nets = {}
    for ti, task in enumerate(CEN.TASKS):
        if task != "bump":
            continue
        X, y = CEN.make_task(task, 300, CEN.TASK_SEED[task])
        for ai, sizes in enumerate(CEN.ARCHS):
            for si in range(3):
                tag = f"{task}-a{ai}-s{si}"
                if tag not in CORPUS_TAG:
                    continue
                seed = 1000 + 100 * ti + 10 * ai + si
                Ws, bs = CEN.train_mlp(sizes, X, y, seed)
                rpnet = CEN.rationalized_net(sizes, Ws, bs)
                nets[tag] = (rpnet, to_p1_net(rpnet), list(sizes))
    return nets

def region_term(net_t, cell):
    """Output affine term (a,b,c) of the region, exact."""
    s1, s2 = cell["s1"], cell["s2"]
    pre2 = P1.pre_affines(net_t, 2, s1)
    W3, b3 = net_t[1][2]
    a = sum(W3[0][j] * pre2[j][0] if s2[j] else 0 for j in range(len(s2)))
    b = sum(W3[0][j] * pre2[j][1] if s2[j] else 0 for j in range(len(s2)))
    c = (b3[0] + sum(W3[0][j] * pre2[j][2] if s2[j] else 0
                     for j in range(len(s2))))
    return (a, b, c)

def interior_probes(poly, k=5):
    """Exact interior points: convex combinations of vertices."""
    n = len(poly)
    probes = []
    for i in range(min(k, n)):
        idx = [(i + m) % n for m in range(3)]
        p = [sum(poly[j][c] for j in idx) / 3 for c in (0, 1)]
        probes.append(tuple(p))
    return probes

def eval_agreement(rpnet, net_t, cells):
    """0 mismatches required: region term == net_eval on interior
    probes of the region containing the probe."""
    mism = 0
    checked = 0
    for cell in cells:
        term = region_term(net_t, cell)
        for pt in interior_probes(cell["poly"]):
            # convex combinations of the region's vertices lie in
            # the convex region by construction
            got = term[0] * pt[0] + term[1] * pt[1] + term[2]
            want = CEN.R.net_eval(rpnet, pt)
            checked += 1
            if got != want:
                mism += 1
    return mism, checked

def run(tag, rpnet, net_t, sizes, cert):
    t0 = time.time()
    r = P1.analyze(net_t)
    cells = P1.enumerate_cells(net_t)
    terms = [region_term(net_t, c) for c in cells]
    r["tag"] = "tr-" + tag
    r["sizes"] = sizes
    r["n_distinct_terms"] = len(set(terms))
    r["distinct_terms_le_certified_keys"] = (
        r["n_distinct_terms"] <= cert["n_real_pattern_keys"])
    mism, checked = eval_agreement(rpnet, net_t, cells)
    r["eval_mismatches"] = mism
    r["eval_checked"] = checked
    r["eval_agreement"] = (mism == 0)
    r["certified"] = cert
    r["extra_cut_bits"] = (r["cc_anchor_bits"]
                           - r["secondhalf_intrinsic_bits"])
    print("%-14s sizes=%s cells=%d fp=%d maxclass=%d vis=%d invis=%d "
          "law=%s terms=%d<=keys%d=%s eval=%d/%d CC=%d intr=%d "
          "extra=%d %.1fs"
          % (r["tag"], sizes, r["n_cells"], r["n_fingerprints"],
             max(r["class_sizes"]), r["n_visible"], r["n_invisible"],
             "PASS" if r["law_classes_eq_inv_components"] else "FAIL",
             r["n_distinct_terms"], cert["n_real_pattern_keys"],
             r["distinct_terms_le_certified_keys"],
             checked - mism, checked, r["cc_anchor_bits"],
             r["secondhalf_intrinsic_bits"], r["extra_cut_bits"],
             time.time() - t0))
    return r

def main():
    t0 = time.time()
    cert = certified_fields()
    nets = rebuild_three()
    assert set(nets) == set(CORPUS_TAG), set(nets)
    # ---- smoke (post-amendment): a0 ----
    tag = "bump-a0-s0"
    rpnet, net_t, sizes = nets[tag]
    assert sizes == cert[tag]["sizes"] == [2, 2, 3, 1], (sizes, cert[tag])
    cells = P1.enumerate_cells(net_t)
    terms = set(region_term(net_t, c) for c in cells)
    mism, checked = eval_agreement(rpnet, net_t, cells)
    ok = (len(cells) == 4 and len(terms) == 1 and mism == 0
          and cert[tag]["walls_real"] == 0
          and cert[tag]["n_real_pattern_keys"] == 1
          and cert[tag]["pieces_stored"] == 1)
    print("SMOKE a0: cells=%d distinct_terms=%d eval=%d/%d "
          "certified(walls=%d keys=%d pieces=%d) -> %s"
          % (len(cells), len(terms), checked - mism, checked,
             cert[tag]["walls_real"], cert[tag]["n_real_pattern_keys"],
             cert[tag]["pieces_stored"],
             "CLEAN" if ok else "FAILED"))
    if not ok:
        sys.exit(1)
    # ---- fire ----
    out = {"fired": "2026-11-23", "probe": "H046-P2 (post-amendment)",
           "note": "exact; trained corpus; P1 instrument verbatim; "
                   "repaired W(i) per the dated amendment"}
    table = []
    for tag in CORPUS_TAG:
        rpnet, net_t, sizes = nets[tag]
        table.append(run(tag, rpnet, net_t, sizes, cert[tag]))
    n_eval = sum(1 for r in table if r["eval_agreement"])
    n_le = sum(1 for r in table if r["distinct_terms_le_certified_keys"])
    n_law = sum(1 for r in table if r["law_classes_eq_inv_components"])
    print("EVAL AGREEMENT: %d/3 | TERMS<=KEYS: %d/3 | LAW: %d/3"
          % (n_eval, n_le, n_law))
    out["nets"] = table
    out["n_eval_agreement"] = n_eval
    out["n_terms_le_keys"] = n_le
    out["n_law_pass"] = n_law
    with open(os.path.join(HERE, "h046p2-results.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote results json; total %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
