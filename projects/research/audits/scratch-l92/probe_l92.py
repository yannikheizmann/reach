#!/usr/bin/env python3
"""λ92 probe — M011 regime-B gluing-stratum characterization.

READ-ONLY wrt frozen machinery (imports reps.py/tropics.py unmodified).
Gate policy honored: single nice-19 job; ps-audited before launch
(1 concurrent minutes-scale job at launch: exp-042).

Phases:
  A. Reproduce the FG-P1b census LCG stream (seed 20261120, exact
     Fractions, draw order W1,b1,W2,b2,outw) and verify ALL 10,000
     par_keys byte-match the frozen keys-fg-p1b.json.
  B. Instrument every one of the 140 stored assert-skip nets
     (func == null in the frozen artifact): replicate reps.build's
     restricted union-find vs tropics' unrestricted glue_count on the
     SAME cell list; dump every tropics-glued-but-reps-split component
     merge with full classification (D1 level-2 regime-B: parent, rows,
     forms, lambda, A/B class sums, which face of the term-equality
     condition; D2/D3 cross-parent hamming-2: level-1 coincidence type).
     Cross-check pieces/f_B against the actual reps.build assert message.
  C. Hand exhibits M1 / M1b (M011 proof-draft §8 caveat 6) — verify
     M1 raises f_B 7 != pieces 8; verify M1b builds, and grid_check it
     (predicted: SILENT MISROUTE — regime-B kink line x2=1 never fires
     as a wall).
  D. W-stratum scan over all 10,000 nets (cheap parameter-level
     detectors): level-2 regime-B classes (proportional-distinct masked
     forms, r != 0), classified A==B (skip-candidate) vs A!=B
     (W-candidate: predicted missing wall); level-1 coincidence configs
     (P2a proportional rows incl. bias; P2b zero row with zero bias).
     Cross-tab against skip membership; grid_check a sample of builder
     W-candidates and builder P2a nets.
Output: audits/scratch-l92/probe-l92-results.json + stdout summary.
"""
import importlib.util, os, json, hashlib, sys, time
from fractions import Fraction as F
from collections import defaultdict
from itertools import product

R = "/Users/yannikheizmann/github/research"
SCRATCH = os.path.join(R, "audits/scratch-l92")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


reps = _load("reps", os.path.join(
    R, "experiments/exp-018-exact-rep-efficiency/reps.py"))
tropics = reps.tropics
rp = tropics.rp
e4 = tropics.e4
e2b = tropics.e2b

# ------------------------------------------------------------ helpers --

def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def prop_ratio(v0, v1):
    """If 3-vectors v0, v1 are proportional (v1 = lam*v0), return lam,
    else None. v0 must be nonzero."""
    if all(x == 0 for x in v0) or all(x == 0 for x in v1):
        return None
    if any(x != 0 for x in cross3(v0, v1)):
        return None
    for i in range(3):
        if v0[i] != 0:
            return v1[i] / v0[i]
    return None


def class_sums(base_form, lam, w0, w1):
    """A = sum_{c_d>0} w_d c_d, B = sum_{c_d<0} w_d c_d for the class
    {z_0 = u, z_1 = lam*u} (c_0 = 1, c_1 = lam), outw (w0, w1)."""
    cs = [(F(1), w0), (lam, w1)]
    A = sum(w * c for c, w in cs if c > 0)
    B = sum(w * c for c, w in cs if c < 0)
    return A, B


def norm_line(a1, a2, c):
    """Geometric line canonical form, scale-invariant: first nonzero of
    (a1,a2) normalized to +1."""
    if a1 != 0:
        s = a1
    elif a2 != 0:
        s = a2
    else:
        return None
    a1, a2, c = a1 / s, a2 / s, c / s
    if a1 < 0 or (a1 == 0 and a2 < 0):
        a1, a2, c = -a1, -a2, -c
    return (a1, a2, c)


def f2s(x):
    return str(F(x))


def fmt_form(fm):
    (r, bb) = fm
    return f"({r[0]},{r[1]},{bb})"

# ------------------------------------------------- Phase A: the stream --

print("[A] reproducing the census LCG stream (seed 20261120) ...",
      flush=True)
t0 = time.time()


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


_g = lcg(20261120)


def v():
    return F(next(_g) % 5 - 2)


params = []  # 0-based index -> (W1, b1, W2, b2, outw) exact Fractions
for _ in range(10000):
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    params.append((W1, b1, W2, b2, outw))


def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


stored = json.load(open(os.path.join(
    R, "experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json")))
par_mismatch = 0
for i, (W1, b1, W2, b2, outw) in enumerate(params):
    row = stored[i]
    assert row["n"] == i + 1, f"row order mismatch at {i}"
    pk = sha([[[f2s(x) for x in r] for r in W1], [f2s(x) for x in b1],
              [[f2s(x) for x in r] for r in W2], [f2s(x) for x in b2],
              [f2s(x) for x in outw]])
    if pk != row["par"]:
        par_mismatch += 1
        if par_mismatch <= 3:
            print(f"  par_key MISMATCH at n={i+1}", flush=True)
print(f"[A] par_key reproduction: {10000 - par_mismatch}/10000 match "
      f"({time.time() - t0:.0f}s)", flush=True)

skip_idx = [r["n"] for r in stored if r["func"] is None]
skip_set = set(skip_idx)
print(f"[A] stored skip nets: {len(skip_idx)} "
      f"(first: {skip_idx[:10]})", flush=True)


def mknet(i):
    W1, b1, W2, b2, outw = params[i]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])

# --------------------------------------- Phase B: instrument the skips --

def instrument(net):
    """Replicate reps.build's cell/pieces construction + tropics' f_B
    glue on the same cells, logging every tropics-edge that reps'
    union-find fails to merge. Returns analysis dict (no assert)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}

    cells = []
    by_parent = defaultdict(list)
    rd_of = {}          # parent -> rd (row -> distinct idx or None)
    distinct_of = {}    # parent -> distinct form list
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, rd = tropics.subset_cells(forms, live, wF, cons1)
        k = len(set(d for d in rd.values() if d is not None))
        distinct = [None] * k
        for j in live:
            if rd[j] is not None:
                distinct[rd[j]] = forms[j]
        rd_of[s] = rd
        distinct_of[s] = distinct
        for c in cL:
            c = dict(c)
            c["s"] = s
            c["idx"] = len(cells)
            cells.append(c)
            by_parent[s].append(c)
    n_cells = len(cells)

    # tropics f_B gluing: ALL pairs, equal term, dim in {1,2}
    uf_t = list(range(n_cells))

    def find_t(a):
        while uf_t[a] != a:
            uf_t[a] = uf_t[uf_t[a]]
            a = uf_t[a]
        return a

    trop_edges = []
    for a in range(n_cells):
        for b in range(a + 1, n_cells):
            if cells[a]["term"] != cells[b]["term"]:
                continue
            dd = e4.dim2d(cells[a]["cons"] + cells[b]["cons"])
            if dd == 1 or dd == 2:
                trop_edges.append((a, b, dd))
                ra, rb = find_t(a), find_t(b)
                if ra != rb:
                    uf_t[ra] = rb
    f_B = len({find_t(i) for i in range(n_cells)})

    # reps restricted gluing: (a) one-bit same-parent; (b) hamming-1
    uf_r = list(range(n_cells))

    def find_r(a):
        while uf_r[a] != a:
            uf_r[a] = uf_r[uf_r[a]]
            a = uf_r[a]
        return a

    reps_pairs_examined = 0
    for s, cs in by_parent.items():
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                diff = [d for d in range(len(ca["combo"]))
                        if ca["combo"][d] != cb["combo"][d]]
                if len(diff) != 1:
                    continue
                reps_pairs_examined += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        ra, rb = find_r(ca["idx"]), find_r(cb["idx"])
                        if ra != rb:
                            uf_r[ra] = rb
    states = sorted(by_parent.keys())

    def hamming(sa, sb):
        return sum(1 for x, y in zip(sa, sb) if x != y)

    cross_pairs_seen = 0
    for i in range(len(states)):
        for j in range(i + 1, len(states)):
            sa, sb = states[i], states[j]
            if hamming(sa, sb) != 1:
                continue
            for ca in by_parent[sa]:
                for cb in by_parent[sb]:
                    cross_pairs_seen += 1
                    if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                        if ca["term"] == cb["term"]:
                            ra, rb = find_r(ca["idx"]), find_r(cb["idx"])
                            if ra != rb:
                                uf_r[ra] = rb
    pieces = len({find_r(i) for i in range(n_cells)})

    # every tropics edge NOT merged by reps
    missed = []
    for (a, b, dd) in trop_edges:
        if find_r(a) != find_r(b):
            ca, cb = cells[a], cells[b]
            rec = {"cell_a": a, "cell_b": b, "dim": dd,
                   "parent_a": ca["s"], "parent_b": cb["s"],
                   "combo_a": list(ca["combo"]), "combo_b": list(cb["combo"]),
                   "term": [str(x) for x in
                            (ca["term"][0][0], ca["term"][0][1],
                             ca["term"][1])]}
            if ca["s"] == cb["s"]:
                s = ca["s"]
                D = [d for d in range(len(ca["combo"]))
                     if ca["combo"][d] != cb["combo"][d]]
                rd = rd_of[s]
                rows = {d: [j for j in live if rd[j] == d] for d in D}
                forms_D = [distinct_of[s][d] for d in D]
                rec["kind"] = "D1-same-parent"
                rec["diff_bits"] = D
                rec["rows"] = {str(d): rows[d] for d in D}
                rec["forms"] = [fmt_form(fm) for fm in forms_D]
                # proportionality + lambda (base = first differing row)
                v0 = (forms_D[0][0][0], forms_D[0][0][1], forms_D[0][1])
                v1 = (forms_D[1][0][0], forms_D[1][0][1], forms_D[1][1])
                lam = prop_ratio(v0, v1)
                rec["lambda"] = str(lam) if lam is not None else None
                if lam is not None and len(D) == 2:
                    j0 = rows[D[0]][0]
                    j1 = rows[D[1]][0]
                    w0, w1 = outw[j0], outw[j1]
                    A, B = class_sums(forms_D[0], lam, w0, w1)
                    rec["outw_pair"] = (str(w0), str(w1))
                    rec["A"], rec["B"] = str(A), str(B)
                    if lam < 0:
                        rec["face"] = ("D1-lam<0" if w0 == lam * w1
                                       else "D1-lam<0-UNEXPLAINED")
                    else:
                        rec["face"] = ("D1-lam>0" if w0 == -lam * w1
                                       else "D1-lam>0-UNEXPLAINED")
                    rec["class_line"] = norm_line(v0[0], v0[1], v0[2])
            else:
                sa, sb = ca["s"], cb["s"]
                rec["kind"] = "D2/D3-cross-parent"
                rec["hamming"] = hamming(sa, sb)
                lvl = []
                for i2 in range(n1):
                    lvl.append((W1[i2][0], W1[i2][1], b1[i2]))
                v0, v1 = lvl[0], lvl[1]
                if all(x == 0 for x in v0) or all(x == 0 for x in v1):
                    rec["level1"] = "P2b-zero-row"
                else:
                    kap = prop_ratio(v0, v1)
                    if kap is not None:
                        rec["level1"] = f"P2a-coincident (kappa={kap})"
                    else:
                        rec["level1"] = "P2-UNEXPLAINED"
                rec["shared_line"] = norm_line(v0[0], v0[1], v0[2]) \
                    if not all(x == 0 for x in v0) else \
                    norm_line(v1[0], v1[1], v1[2])
            missed.append(rec)

    # distinct reps-component merges missed
    comp_pairs = set()
    for rec in missed:
        comp_pairs.add((find_r(cells[rec["cell_a"]]["idx"]),
                        find_r(cells[rec["cell_b"]]["idx"])))
    return {"f_B": f_B, "pieces": pieces,
            "n_cells": n_cells, "n_trop_edges": len(trop_edges),
            "n_missed_edges": len(missed),
            "n_missed_component_merges": len(comp_pairs),
            "excess_pieces": pieces - f_B,
            "missed": missed}


print("[B] instrumenting all 140 skip nets ...", flush=True)
tB = time.time()
skip_records = []
for n in skip_idx:
    net = mknet(n - 1)
    rec = {"n": n}
    # actual machinery behavior (message = ground truth)
    try:
        reps.build(net)
        rec["build"] = "UNEXPECTED-SUCCESS"
    except AssertionError as e:
        rec["build"] = "AssertionError"
        rec["assert_msg"] = str(e)
    except Exception as e:
        rec["build"] = type(e).__name__ + ": " + str(e)
    W1, b1, W2, b2, outw = params[n - 1]
    rec["params"] = {"W1": [[f2s(x) for x in r] for r in W1],
                     "b1": [f2s(x) for x in b1],
                     "W2": [[f2s(x) for x in r] for r in W2],
                     "b2": [f2s(x) for x in b2],
                     "outw": [f2s(x) for x in outw]}
    try:
        ana = instrument(net)
        rec.update(ana)
    except Exception as e:
        rec["instrument_error"] = f"{type(e).__name__}: {e}"
    skip_records.append(rec)
    if len(skip_records) % 20 == 0:
        print(f"  ... {len(skip_records)}/140 ({time.time() - tB:.0f}s)",
              flush=True)

ok = [r for r in skip_records if "instrument_error" not in r]
print(f"[B] instrumented: {len(ok)} ok, "
      f"{len(skip_records) - len(ok)} errors "
      f"({time.time() - tB:.0f}s)", flush=True)

# classify
kinds = defaultdict(int)
faces = defaultdict(int)
excess_hist = defaultdict(int)
msg_match = 0
for r in ok:
    for mrec in r["missed"]:
        kinds[mrec["kind"]] += 1
        if "face" in mrec:
            faces[mrec["face"]] += 1
        if "level1" in mrec and mrec["kind"].startswith("D2"):
            faces[mrec["level1"].split(" ")[0]] += 1
    excess_hist[r["excess_pieces"]] += 1
    if "assert_msg" in r and "f_B" in r["assert_msg"]:
        import re
        mm = re.match(r"f_B (\d+) != pieces (\d+)", r["assert_msg"])
        if mm and int(mm.group(1)) == r["f_B"] and \
                int(mm.group(2)) == r["pieces"]:
            msg_match += 1
print(f"[B] machinery-vs-instrumentation agreement on "
      f"(f_B, pieces): {msg_match}/{len(ok)}", flush=True)
print(f"[B] missed-edge kinds: {dict(kinds)}", flush=True)
print(f"[B] faces/level-1: {dict(faces)}", flush=True)
print(f"[B] excess_pieces histogram: {dict(excess_hist)}", flush=True)

# --------------------------------------------- Phase C: exhibits M1/M1b --

print("[C] exhibits M1 / M1b ...", flush=True)


def exhibit(W2rows, b2v, outwv):
    W1x = [[F(1), F(0)], [F(0), F(1)]]
    b1x = [F(0), F(0)]
    return rp.Net([2, 2, 2, 1], [(W1x, b1x),
                                  ([[F(x) for x in W2rows[0]],
                                   [F(x) for x in W2rows[1]]],
                                   [F(x) for x in b2v]),
                                  ([[F(x) for x in outwv]], [F(0)])])


m1 = exhibit([(1, -1), (1, 1)], (1, -1), (1, -1))
m1_res = {}
try:
    reps.build(m1)
    m1_res["build"] = "UNEXPECTED-SUCCESS"
except AssertionError as e:
    m1_res["build"] = "AssertionError: " + str(e)
ana = instrument(m1)
m1_res["f_B"] = ana["f_B"]; m1_res["pieces"] = ana["pieces"]
m1_res["missed"] = ana["missed"]
print(f"[C] M1: {m1_res['build']} | instrument f_B={m1_res['f_B']} "
      f"pieces={m1_res['pieces']}", flush=True)

m1b = exhibit([(1, -1), (1, 1)], (1, -1), (1, 1))
m1b_res = {"params": "W2 rows (1,-1)/(1,1), b1=(0,0), b2=(1,-1), "
                     "outw=(1,1)"}
try:
    rep = reps.build(m1b)
    m1b_res["build"] = "OK"
    m1b_res["W"] = len(rep["region"]["walls"])
    m1b_res["walls"] = [tuple(str(x) for x in w)
                        for w in rep["region"]["walls"]]
    m1b_res["pieces"] = rep["region"]["pieces"]
    fails = reps.grid_check(m1b, rep, F(-4), F(4), F(1, 2))
    m1b_res["grid_fails"] = len(fails)
    m1b_res["grid_first_fails"] = [
        {"x": [str(c) for c in x], "routed": (str(g) if g is not None
                                              else None), "true": str(w)}
        for (x, g, w) in fails[:5]]
    # the predicted class line x2 = 1 (normalized (0,1,-1)... line
    # x2 - 1 = 0 -> norm (0,1,-1))
    walls_norm = [norm_line(F(w[0]), F(w[1]), F(w[2]))
                  for w in rep["region"]["walls"]]
    m1b_res["class_line_in_walls"] = (F(0), F(1), F(-1)) in walls_norm
    # explicit probe point
    for pt in [(F(-2), F(1, 2)), (F(-2), F(3, 2))]:
        got = reps.route_eval(m1b, rep, pt)
        want = reps.net_eval(m1b, pt)
        m1b_res[f"probe_{pt[0]}_{pt[1]}"] = {
            "routed": str(got) if got is not None else None,
            "true": str(want), "match": got == want}
    fB = tropics.tropical_box(m1b, rep["big"], with_paths=False)
    m1b_res["f_B"] = fB["f_B"]
except AssertionError as e:
    m1b_res["build"] = "AssertionError: " + str(e)
print(f"[C] M1b: build={m1b_res.get('build')} "
      f"W={m1b_res.get('W')} pieces={m1b_res.get('pieces')} "
      f"f_B={m1b_res.get('f_B')} "
      f"grid_fails={m1b_res.get('grid_fails')} "
      f"class_line_in_walls={m1b_res.get('class_line_in_walls')}",
      flush=True)

# ------------------------------------------ Phase D: W-stratum scan ------

print("[D] parameter-level stratum scan over all 10,000 nets ...",
      flush=True)
tD = time.time()
scan = []
for i in range(10000):
    W1, b1, W2, b2, outw = params[i]
    entry = {"n": i + 1, "rb2": [], "lvl1": None}
    # level-2 regime-B candidates per parent (cheap, no box/full-dim)
    # masked forms computed directly (masked_forms_direct needs a net;
    # compute inline for speed, same formula)
    for s in product((0, 1), repeat=2):
        fs = []
        for j in range(2):
            r0 = F(0); r1 = F(0); bb = F(b2[j])
            for ii in range(2):
                if s[ii] == 1:
                    w = F(W2[j][ii])
                    r0 += w * F(W1[ii][0])
                    r1 += w * F(W1[ii][1])
                    bb += w * F(b1[ii])
            fs.append((r0, r1, bb))
        if any(x != 0 for x in fs[0]) and any(x != 0 for x in fs[1]) \
                and fs[0][:2] != (F(0), F(0)) \
                and fs[1][:2] != (F(0), F(0)):
            lam = prop_ratio(fs[0], fs[1])
            if lam is not None and lam != 1 and outw[0] != 0 \
                    and outw[1] != 0:
                A, B = class_sums((fs[0][0], fs[0][1]), lam,
                                  outw[0], outw[1])
                entry["rb2"].append({"s": s, "lam": str(lam),
                                      "AeqB": (A == B)})
    # level-1 coincidence configs
    lv = [(F(W1[0][0]), F(W1[0][1]), F(b1[0])),
          (F(W1[1][0]), F(W1[1][1]), F(b1[1]))]
    if all(x == 0 for x in lv[0]) or all(x == 0 for x in lv[1]):
        entry["lvl1"] = "P2b-zero-row"
    else:
        kap = prop_ratio(lv[0], lv[1])
        if kap is not None:
            entry["lvl1"] = f"P2a kappa={kap}"
    scan.append(entry)

rb2_nets = [e for e in scan if e["rb2"]]
rb2_AeqB = [e for e in rb2_nets if any(c["AeqB"] for c in e["rb2"])]
rb2_AneB = [e for e in rb2_nets if any(not c["AeqB"] for c in e["rb2"])]
lvl1_nets = [e for e in scan if e["lvl1"]]
print(f"[D] nets with level-2 regime-B class candidates: "
      f"{len(rb2_nets)} (A==B: {len(rb2_AeqB)}, A!=B: {len(rb2_AneB)})",
      flush=True)
print(f"[D] nets with level-1 coincidence configs: {len(lvl1_nets)} "
      f"({sum(1 for e in lvl1_nets if e['lvl1'].startswith('P2a'))} P2a, "
      f"{sum(1 for e in lvl1_nets if e['lvl1'] == 'P2b-zero-row')} P2b)",
      flush=True)
skA = sum(1 for e in rb2_AeqB if e["n"] in skip_set)
skB = sum(1 for e in rb2_AneB if e["n"] in skip_set)
skL = sum(1 for e in lvl1_nets if e["n"] in skip_set)
print(f"[D] skip overlap: A==B candidates in skips {skA}/"
      f"{len(rb2_AeqB)}; A!=B candidates in skips {skB}/{len(rb2_AneB)}; "
      f"level-1 configs in skips {skL}/{len(lvl1_nets)}", flush=True)

# lambda-sign faces among skip nets' classes
lam_faces = defaultdict(int)
for e in rb2_nets:
    for c in e["rb2"]:
        lam = F(c["lam"])
        face = ("lam<0" if lam < 0 else "lam>0") + \
               (" A==B" if c["AeqB"] else " A!=B")
        lam_faces[face] += 1
print(f"[D] class-candidate faces (all nets): {dict(lam_faces)}",
      flush=True)

# builder W-candidates (A!=B, not skip) — grid-check sample
wbuilders = [e["n"] for e in rb2_AneB if e["n"] not in skip_set]
p2a_builders = [e["n"] for e in lvl1_nets
                if e["lvl1"].startswith("P2a") and e["n"] not in skip_set]


def sample(ns, cap):
    if len(ns) <= cap:
        return ns
    step = len(ns) / cap
    return [ns[int(k * step)] for k in range(cap)]


grid_probes = {}
for tag, cand in (("W-rb2-AneB", sample(wbuilders, 10)),
                  ("P2a", sample(p2a_builders, 6))):
    for n in cand:
        net = mknet(n - 1)
        rec = {}
        try:
            rep = reps.build(net)
            fails = reps.grid_check(net, rep, F(-4), F(4), F(1, 2))
            rec["build"] = "OK"
            rec["pieces"] = rep["region"]["pieces"]
            rec["W"] = len(rep["region"]["walls"])
            rec["grid_fails"] = len(fails)
            rec["grid_first"] = [
                {"x": [str(c) for c in x],
                 "routed": (str(g) if g is not None else None),
                 "true": str(w)} for (x, g, w) in fails[:3]]
        except AssertionError as e:
            rec["build"] = "AssertionError: " + str(e)
        except Exception as e:
            rec["build"] = f"{type(e).__name__}: {e}"
        grid_probes[f"{tag}-n{n}"] = rec
        print(f"[D] grid probe {tag} n={n}: build={rec.get('build')} "
              f"grid_fails={rec.get('grid_fails')}", flush=True)
print(f"[D] scan total {time.time() - tD:.0f}s", flush=True)

# ------------------------------------------------------------ output --

out = {"phaseA": {"par_key_matches": 10000 - par_mismatch,
                  "skip_count": len(skip_idx)},
       "phaseB": {"records": skip_records,
                  "kinds": dict(kinds), "faces": dict(faces),
                  "excess_hist": dict(excess_hist),
                  "msg_match": msg_match},
       "phaseC": {"M1": {k: m1_res[k] for k in
                         ("build", "f_B", "pieces")},
                  "M1_missed": m1_res["missed"],
                  "M1b": m1b_res},
       "phaseD": {"rb2_candidate_nets": len(rb2_nets),
                  "rb2_AeqB": len(rb2_AeqB), "rb2_AneB": len(rb2_AneB),
                  "skip_overlap": {"AeqB": skA, "AneB": skB,
                                   "lvl1": skL},
                  "lam_faces": dict(lam_faces),
                  "lvl1_nets": len(lvl1_nets),
                  "wbuilder_count": len(wbuilders),
                  "p2a_builder_count": len(p2a_builders),
                  "grid_probes": grid_probes},
       "seconds_total": time.time() - t0}
with open(os.path.join(SCRATCH, "probe-l92-results.json"), "w") as fh:
    json.dump(out, fh, indent=1, default=str)
print(f"[done] total {time.time() - t0:.0f}s; results at "
      f"{SCRATCH}/probe-l92-results.json", flush=True)
