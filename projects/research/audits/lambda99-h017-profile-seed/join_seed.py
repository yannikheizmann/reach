#!/usr/bin/env python3
"""λ99 — H017 seed-test join battery (J1–J4).

Worker lane under the §28 two-hands regime; results PROVISIONAL until
the orchestrator adjudicates. All arithmetic EXACT (fractions.Fraction);
no floats in any verdict path.

Frozen artifacts (READ ONLY — never written by this script):
  - audits/scratch-l92/probe-l92-results.json   (λ92 ground truth)
  - audits/scratch-l92/probe-l92-followup.txt   (λ92 P2b builder probes)
  - experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json (10k keys)

PROVENANCE (dated 2026-11-21). probe_l92.py is NOT imported (worker
prompt WARNING: it executes at module level and would overwrite the
frozen JSON). Copied VERBATIM from it, with line references:
  - _load machinery block    probe_l92.py l.42-54 (pattern; loads the
    frozen exp-018/027 stack read-only)
  - mknet                    probe_l92.py l.165-168
  - sample                   probe_l92.py l.559-563
The parameter-level arithmetic (lcg stream, prop_ratio, class_sums,
norm_line, masked-form formula, Phase-D detector defs, par_key) lives in
profile.py with its own verbatim provenance notes.

NOT copied: probe_l92.py's instrument() (l.172-349). The two gluing
union-finds below are REIMPLEMENTED from the λ92 §1.1 documented
semantics (audits/lambda92-gluing-stratum-characterization.md l.27-56)
using the official machinery APIs (tropics.subset_cells, e2b, e4),
making the J1 join an independent re-derivation rather than a copy:
  - tropics f_B: unrestricted pairwise enumeration; edge iff equal
    f-term AND dim2d(consA+consB) in {1,2} (λ92 §1.1 l.29-35);
  - reps pieces: same-parent pairs whose combos differ in EXACTLY ONE
    bit, then cross-parent pairs from HAMMING-1 parent states only;
    equal term -> union (λ92 §1.1 l.37-49, cross-checked against
    reps.py:181-208 read during this session).
"""

import importlib.util
import json
import os
import re
import sys
import time
from collections import defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
R = "/Users/yannikheizmann/github/research"
L92JSON = os.path.join(R, "audits/scratch-l92/probe-l92-results.json")
FOLLOWUP = os.path.join(R, "audits/scratch-l92/probe-l92-followup.txt")
KEYS = os.path.join(R, "experiments/exp-039-fg1-entropy-headroom",
                    "keys-fg-p1b.json")


def _load(name, path):
    # machinery loader, pattern copied verbatim from probe_l92.py
    # l.42-46 (importlib spec loading of read-only frozen modules)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


reps = _load("reps", os.path.join(
    R, "experiments/exp-018-exact-rep-efficiency/reps.py"))
tropics = reps.tropics
rp = tropics.rp
e2b = tropics.e2b
e4 = tropics.e4
P = _load("profile99", os.path.join(HERE, "profile.py"))

t0 = time.time()
ANOMALIES = []   # honest loud records; never silenced


def say(*a):
    print(*a, flush=True)


def jnorm(x):
    """JSON-normalize (Fractions -> strings, tuples -> lists) for exact
    comparison against the frozen JSON."""
    return json.loads(json.dumps(x, default=str))


# ------------------------------------------------------------- stream --

say("[0] building the pinned LCG stream (seed 20261120) ...")
params = P.build_params()
stored = json.load(open(KEYS))
par_mismatch = 0
for i, (W1, b1, W2, b2, outw) in enumerate(params):
    row = stored[i]
    assert row["n"] == i + 1, f"row order mismatch at {i}"
    if P.par_key(W1, b1, W2, b2, outw) != row["par"]:
        par_mismatch += 1
skip_idx = [r["n"] for r in stored if r["func"] is None]
skip_set = set(skip_idx)
say(f"[0] par_key reproduction: {10000 - par_mismatch}/10000 match; "
    f"stored skip nets: {len(skip_idx)}")

frozen = json.load(open(L92JSON))
frecs = {r["n"]: r for r in frozen["phaseB"]["records"]}


def mknet(i):
    # copied verbatim from probe_l92.py l.165-168
    W1, b1, W2, b2, outw = params[i]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])


def sample(ns, cap):
    # copied verbatim from probe_l92.py l.559-563
    if len(ns) <= cap:
        return ns
    step = len(ns) / cap
    return [ns[int(k * step)] for k in range(cap)]


def netparams(i):
    return params[i]


# --------------------------------------- independent λ92 §1.1 reimpl. --

def uf_find(uf, a):
    while uf[a] != a:
        uf[a] = uf[uf[a]]
        a = uf[a]
    return a


def cell_scaffold(net):
    """The live-cell list on the certified box, in machinery order
    (λ92 §1.1: same cell list as reps.build / tropics.tropical_box)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n2 = net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    cells = []
    by_parent = defaultdict(list)
    rd_of = {}
    for s in sorted(forms_all.keys()):
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, rd = tropics.subset_cells(forms_all[s], live, wF, cons1)
        rd_of[s] = rd
        for c in cL:
            c = dict(c)
            c["s"] = s
            c["idx"] = len(cells)
            cells.append(c)
            by_parent[s].append(c)
    return {"cells": cells, "by_parent": by_parent, "rd_of": rd_of,
            "forms": forms_all, "live": live, "outw": outw}


def instrument99(net):
    """f_B (tropics: unrestricted pairwise equal-term gluing) vs
    pieces (reps: one-bit same-parent + hamming-1 cross-parent), on the
    same cells; missed edges = tropics-glued-but-reps-split."""
    sc = cell_scaffold(net)
    cells = sc["cells"]
    n_cells = len(cells)
    by_parent = sc["by_parent"]

    uf_t = list(range(n_cells))
    uf_r = list(range(n_cells))
    trop_edges = []
    for a in range(n_cells):
        for b in range(a + 1, n_cells):
            if cells[a]["term"] != cells[b]["term"]:
                continue
            dd = e4.dim2d(cells[a]["cons"] + cells[b]["cons"])
            if dd == 1 or dd == 2:
                trop_edges.append((a, b, dd))
                ra, rb = uf_find(uf_t, a), uf_find(uf_t, b)
                if ra != rb:
                    uf_t[ra] = rb
    f_B = len({uf_find(uf_t, i) for i in range(n_cells)})

    for s, cs in by_parent.items():
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                diff = [d for d in range(len(ca["combo"]))
                        if ca["combo"][d] != cb["combo"][d]]
                if len(diff) != 1:
                    continue
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        ra = uf_find(uf_r, ca["idx"])
                        rb = uf_find(uf_r, cb["idx"])
                        if ra != rb:
                            uf_r[ra] = rb
    states = sorted(by_parent.keys())
    for i in range(len(states)):
        for j in range(i + 1, len(states)):
            sa, sb = states[i], states[j]
            if sum(1 for x, y in zip(sa, sb) if x != y) != 1:
                continue
            for ca in by_parent[sa]:
                for cb in by_parent[sb]:
                    if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                        if ca["term"] == cb["term"]:
                            ra = uf_find(uf_r, ca["idx"])
                            rb = uf_find(uf_r, cb["idx"])
                            if ra != rb:
                                uf_r[ra] = rb
    pieces = len({uf_find(uf_r, i) for i in range(n_cells)})

    missed = [(a, b, dd) for (a, b, dd) in trop_edges
              if uf_find(uf_r, a) != uf_find(uf_r, b)]
    comp_pairs = {(uf_find(uf_r, a), uf_find(uf_r, b))
                  for (a, b, dd) in missed}
    sc.update({"f_B": f_B, "pieces": pieces, "n_cells": n_cells,
               "n_trop_edges": len(trop_edges),
               "n_missed_edges": len(missed),
               "n_missed_component_merges": len(comp_pairs),
               "excess_pieces": pieces - f_B,
               "trop_edges": trop_edges, "missed": missed,
               "uf_r": uf_r})
    return sc


# ------------------------------------------- profile-anchored helpers --

def my_term(np_, sc, s, combo):
    """A cell's f-term computed from the PROFILE's masked forms (exact;
    cross-checked against the machinery's cell terms per net)."""
    W1, b1, W2, b2, outw = np_
    fs = P.state_masked_forms(W1, b1, W2, b2, s)
    rd = sc["rd_of"][s]
    t0 = F(0); t1 = F(0); tb = F(0)
    for j in sc["live"]:
        d = rd[j]
        if d is None or combo[d] != 1:
            continue
        w = F(outw[j]); z = fs[j]
        t0 += w * z[0]; t1 += w * z[1]; tb += w * z[2]
    return ((t0, t1), tb)


def validate_profile_vs_machinery(np_, sc, where):
    """Per-net fidelity: (i) my masked forms == machinery forms per
    state; (ii) my_term == the machinery's cell term on every cell."""
    W1, b1, W2, b2, outw = np_
    for s in sorted(sc["forms"].keys()):
        mine = P.state_masked_forms(W1, b1, W2, b2, s)
        mach = sc["forms"][s]
        if [((z[0], z[1]), z[2]) for z in mine] != \
                [((F(r[0]), F(r[1])), F(bb)) for (r, bb) in mach]:
            ANOMALIES.append(
                f"{where}: masked-form mismatch at state {s}")
            return False
    for c in sc["cells"]:
        if my_term(np_, sc, c["s"], c["combo"]) != c["term"]:
            ANOMALIES.append(
                f"{where}: my_term != cell term at s={c['s']} "
                f"combo={c['combo']}")
            return False
    return True


def classify_missed_edge(np_, sc, a, b, dd):
    """The per-edge classification, derived from the profile's
    arithmetic (prop_ratio / class_sums / norm_line / level-1 census)
    in the λ92 probe convention, for the frozen-record join."""
    W1, b1, W2, b2, outw = np_
    ca, cb = sc["cells"][a], sc["cells"][b]
    rec = {"cell_a": a, "cell_b": b, "dim": dd,
           "parent_a": list(ca["s"]), "parent_b": list(cb["s"]),
           "combo_a": list(ca["combo"]), "combo_b": list(cb["combo"]),
           "term": [str(x) for x in (ca["term"][0][0], ca["term"][0][1],
                                     ca["term"][1])]}
    if ca["s"] == cb["s"]:
        s = ca["s"]
        D = [d for d in range(len(ca["combo"]))
             if ca["combo"][d] != cb["combo"][d]]
        rd = sc["rd_of"][s]
        rows = {d: [j for j in sc["live"] if rd[j] == d] for d in D}
        forms_D = []
        for d in D:
            (r, bb) = sc["forms"][s][rows[d][0]]
            forms_D.append((r, bb))
        rec["kind"] = "D1-same-parent"
        rec["diff_bits"] = D
        rec["rows"] = {str(d): rows[d] for d in D}
        rec["forms"] = [f"({fm[0][0]},{fm[0][1]},{fm[1]})"
                        for fm in forms_D]
        v0 = (forms_D[0][0][0], forms_D[0][0][1], forms_D[0][1])
        v1 = (forms_D[1][0][0], forms_D[1][0][1], forms_D[1][1])
        lam = P.prop_ratio(v0, v1)
        rec["lambda"] = str(lam) if lam is not None else None
        if lam is not None and len(D) == 2:
            j0 = rows[D[0]][0]
            j1 = rows[D[1]][0]
            w0, w1 = F(outw[j0]), F(outw[j1])
            A, B = P.class_sums(forms_D[0], lam, w0, w1)
            rec["outw_pair"] = (str(w0), str(w1))
            rec["A"], rec["B"] = str(A), str(B)
            if lam < 0:
                rec["face"] = ("D1-lam<0" if w0 == lam * w1
                               else "D1-lam<0-UNEXPLAINED")
            else:
                rec["face"] = ("D1-lam>0" if w0 == -lam * w1
                               else "D1-lam>0-UNEXPLAINED")
            rec["class_line"] = P.norm_line(v0[0], v0[1], v0[2])
            # profile anchoring (loud on any divergence):
            sp = P.state_profile(W1, b1, W2, b2, outw, s)
            cls = [cl for cl in sp["classes"]
                   if j0 in [m["unit"] for m in cl["members"]]]
            if len(cls) != 1:
                ANOMALIES.append(
                    f"edge ({a},{b}) n=? : class lookup failed")
            else:
                cl = cls[0]
                if cl["line"] != rec["class_line"]:
                    ANOMALIES.append(
                        f"edge ({a},{b}): profile class line "
                        f"{cl['line']} != edge class_line "
                        f"{rec['class_line']}")
                if (cl["verdict"] == "GLUE") != (A == B):
                    ANOMALIES.append(
                        f"edge ({a},{b}): profile verdict "
                        f"{cl['verdict']} vs probe A==B {A == B}")
    else:
        sa, sb = ca["s"], cb["s"]
        rec["kind"] = "D2/D3-cross-parent"
        rec["hamming"] = sum(1 for x, y in zip(sa, sb) if x != y)
        lvl = [(F(W1[0][0]), F(W1[0][1]), F(b1[0])),
               (F(W1[1][0]), F(W1[1][1]), F(b1[1]))]
        if all(x == 0 for x in lvl[0]) or all(x == 0 for x in lvl[1]):
            rec["level1"] = "P2b-zero-row"
        else:
            kap = P.prop_ratio(lvl[0], lvl[1])
            if kap is not None:
                rec["level1"] = f"P2a-coincident (kappa={kap})"
            else:
                rec["level1"] = "P2-UNEXPLAINED"
        if not all(x == 0 for x in lvl[0]):
            rec["shared_line"] = P.norm_line(lvl[0][0], lvl[0][1],
                                             lvl[0][2])
        else:
            rec["shared_line"] = P.norm_line(lvl[1][0], lvl[1][1],
                                             lvl[1][2])
        # profile anchoring:
        cen = P.level1_census(W1, b1)
        if rec["level1"] == "P2b-zero-row" and not cen["p2b"]:
            ANOMALIES.append(f"edge ({a},{b}): P2b edge but census no")
        if rec["level1"].startswith("P2a") and cen["p2a"] is None:
            ANOMALIES.append(f"edge ({a},{b}): P2a edge but census no")
        if cen["p2a"] is not None and \
                rec["shared_line"] != cen["p2a"]["line"]:
            ANOMALIES.append(
                f"edge ({a},{b}): shared_line {rec['shared_line']} != "
                f"census p2a line {cen['p2a']['line']}")
    return rec


def predict_missed(np_, sc):
    """PROFILE-DRIVEN prediction of the missed-edge set (λ92 §2.2
    sources): P1 = same-parent class pairs (>=2 distinct forms) with
    the A==B class-sum verdict (equal f-terms, λ92 §2.3); P2 = P2a/P2b
    cross-parent hamming-2 pairs with equal terms (computed from the
    profile's masked forms); both filtered by the geometry contact
    (dim2d in {1,2}) and the not-transitively-merged status. Returns
    the set of (min_idx, max_idx)."""
    W1, b1, W2, b2, outw = np_
    pred = set()
    # --- P1: same-parent proportional-distinct classes, A==B face
    for s, cs in sc["by_parent"].items():
        sp = P.state_profile(W1, b1, W2, b2, outw, s)
        rd = sc["rd_of"][s]
        for cl in sp["classes"]:
            rds = sorted({rd[m["unit"]] for m in cl["members"]})
            if len(rds) < 2:
                continue    # regime-A/singleton classes: one-bit path
            if cl["verdict"] != "GLUE":
                continue    # A!=B: terms differ (§2.3) -> no glue edge
            for i in range(len(cs)):
                for j in range(i + 1, len(cs)):
                    ca, cb = cs[i], cs[j]
                    diff = {d for d in range(len(ca["combo"]))
                            if ca["combo"][d] != cb["combo"][d]}
                    if diff != set(rds):
                        continue
                    if e4.dim2d(ca["cons"] + cb["cons"]) not in (1, 2):
                        continue
                    if uf_find(sc["uf_r"], ca["idx"]) == \
                            uf_find(sc["uf_r"], cb["idx"]):
                        continue    # transitively merged already
                    if ca["term"] != cb["term"]:
                        ANOMALIES.append(
                            "predict: GLUE class but terms differ "
                            f"(s={s}, cells {ca['idx']},{cb['idx']}) "
                            "— §2.3 theorem violation")
                        continue
                    pred.add((ca["idx"], cb["idx"]))
    # --- P2: cross-parent hamming-2, level-1 coincidence census
    cen = P.level1_census(W1, b1)
    if cen["p2a"] is not None or cen["p2b"]:
        states = sorted(sc["by_parent"].keys())
        for i in range(len(states)):
            for j in range(i + 1, len(states)):
                sa, sb = states[i], states[j]
                if sum(1 for x, y in zip(sa, sb) if x != y) != 2:
                    continue
                for ca in sc["by_parent"][sa]:
                    for cb in sc["by_parent"][sb]:
                        if my_term(np_, sc, sa, ca["combo"]) != \
                                my_term(np_, sc, sb, cb["combo"]):
                            continue
                        if e4.dim2d(ca["cons"] + cb["cons"]) \
                                not in (1, 2):
                            continue
                        if uf_find(sc["uf_r"], ca["idx"]) == \
                                uf_find(sc["uf_r"], cb["idx"]):
                            continue
                        pred.add((min(ca["idx"], cb["idx"]),
                                  max(ca["idx"], cb["idx"])))
    return pred


# ================================================================ J1 ==

def run_j1():
    say("\n[J1] 140 skip nets: profile classification + predicted "
        "missed-edge structure vs frozen phaseB ...")
    t = time.time()
    fails = []
    my_kinds = defaultdict(int)
    my_faces = defaultdict(int)
    my_excess = defaultdict(int)
    msg_match = 0
    pred_agree = 0
    nets_ok = 0
    for k, n in enumerate(skip_idx):
        np_ = netparams(n - 1)
        net = mknet(n - 1)
        rec = {"n": n}
        try:
            reps.build(net)
            rec["build"] = "UNEXPECTED-SUCCESS"
        except AssertionError as e:
            rec["build"] = "AssertionError"
            rec["assert_msg"] = str(e)
        except Exception as e:
            rec["build"] = type(e).__name__ + ": " + str(e)
        sc = instrument99(net)
        validate_profile_vs_machinery(np_, sc, f"J1 n={n}")
        my_missed = [classify_missed_edge(np_, sc, a, b, dd)
                     for (a, b, dd) in sc["missed"]]
        inst_set = {(a, b) for (a, b, dd) in sc["missed"]}
        pred_set = predict_missed(np_, sc)
        if pred_set == inst_set:
            pred_agree += 1
        fr = frecs[n]
        # net-level field comparison vs frozen
        mism = []
        if rec["build"] != fr["build"]:
            mism.append(f"build {rec['build']} != {fr['build']}")
        if rec.get("assert_msg") != fr.get("assert_msg"):
            mism.append("assert_msg")
        for fld in ("f_B", "pieces", "n_cells", "n_trop_edges",
                    "n_missed_edges", "n_missed_component_merges",
                    "excess_pieces"):
            if sc[fld] != fr[fld]:
                mism.append(f"{fld} {sc[fld]} != {fr[fld]}")
        if jnorm({"W1": [[P.f2s(x) for x in r] for r in np_[0]],
                  "b1": [P.f2s(x) for x in np_[1]],
                  "W2": [[P.f2s(x) for x in r] for r in np_[2]],
                  "b2": [P.f2s(x) for x in np_[3]],
                  "outw": [P.f2s(x) for x in np_[4]]}) != \
                jnorm(fr["params"]):
            mism.append("params")
        if jnorm(my_missed) != jnorm(fr["missed"]):
            # order-insensitive fallback diagnosis
            if sorted(json.dumps(x, sort_keys=True, default=str)
                      for x in jnorm(my_missed)) == \
                    sorted(json.dumps(x, sort_keys=True, default=str)
                           for x in fr["missed"]):
                mism.append("missed (ORDER only)")
            else:
                mism.append("missed (CONTENT)")
        if mism:
            fails.append((n, mism))
        else:
            nets_ok += 1
        if "assert_msg" in rec and "f_B" in rec["assert_msg"]:
            mm = re.match(r"f_B (\d+) != pieces (\d+)",
                          rec["assert_msg"])
            if mm and int(mm.group(1)) == sc["f_B"] and \
                    int(mm.group(2)) == sc["pieces"]:
                msg_match += 1
        for mrec in my_missed:
            my_kinds[mrec["kind"]] += 1
            if "face" in mrec:
                my_faces[mrec["face"]] += 1
            if "level1" in mrec and mrec["kind"].startswith("D2"):
                my_faces[mrec["level1"].split(" ")[0]] += 1
        my_excess[sc["excess_pieces"]] += 1
        if (k + 1) % 20 == 0:
            say(f"  ... {k + 1}/140 ({time.time() - t:.0f}s)")

    # aggregate comparison (frozen + task-stated constants)
    fk = {k: int(v) for k, v in frozen["phaseB"]["kinds"].items()}
    ff = {k: int(v) for k, v in frozen["phaseB"]["faces"].items()}
    fe = {int(k): int(v) for k, v in
          frozen["phaseB"]["excess_hist"].items()}
    task_kinds = {"D1-same-parent": 70, "D2/D3-cross-parent": 84}
    task_faces = {"D1-lam<0": 65, "P2a-coincident": 84, "D1-lam>0": 5}
    agg_ok = (dict(my_kinds) == fk and dict(my_faces) == ff
              and {int(k): v for k, v in my_excess.items()} == fe
              and dict(my_kinds) == task_kinds
              and dict(my_faces) == task_faces)
    say(f"[J1] per-record 100% join: {nets_ok}/140 nets fully equal "
        f"(mismatched: {len(fails)})")
    say(f"[J1] predicted-edge-set == instrumented-edge-set: "
        f"{pred_agree}/140 nets")
    say(f"[J1] machinery assert-msg (f_B,pieces) agreement: "
        f"{msg_match}/140 (frozen: {frozen['phaseB']['msg_match']})")
    say(f"[J1] my kinds:   {dict(my_kinds)}  (frozen {fk}; task "
        f"{task_kinds})")
    say(f"[J1] my faces:   {dict(my_faces)}  (frozen {ff}; task "
        f"{task_faces})")
    say(f"[J1] my excess:  {dict(my_excess)}  (frozen {fe})")
    for n, mism in fails[:20]:
        say(f"[J1] MISMATCH n={n}: {mism}")
    passed = (nets_ok == 140 and pred_agree == 140 and msg_match == 140
              and agg_ok and not [a for a in ANOMALIES
                                  if a.startswith(("edge", "predict",
                                                  "J1 n="))])
    say(f"[J1] VERDICT: {'PASS' if passed else 'FAIL'} "
        f"({time.time() - t:.0f}s)")
    return passed


# ================================================================ J2 ==

def hazard_scan(np_, sc, rep):
    """Derived flags (declared): kinked coincidence lines with an
    in-box two-sided segment (dim-1 contact between the cells across
    the line), annotated with the coincident-rescue flag (the line is
    already present in the built wall set, normalized)."""
    W1, b1, W2, b2, outw = np_
    walls_norm = set()
    for w in rep["region"]["walls"]:
        u = P.norm_line(F(w[0]), F(w[1]), F(w[2]))
        if u is not None:
            walls_norm.add(u)
    out = []
    # (1) level-2 W-face: KINK classes with >= 2 distinct forms
    for s, cs in sc["by_parent"].items():
        sp = P.state_profile(W1, b1, W2, b2, outw, s)
        rd = sc["rd_of"][s]
        for cl in sp["classes"]:
            if cl["verdict"] != "KINK":
                continue
            rds = sorted({rd[m["unit"]] for m in cl["members"]})
            if len(rds) < 2:
                continue    # fires via reps branch (a) one-bit path
            for i in range(len(cs)):
                for j in range(i + 1, len(cs)):
                    ca, cb = cs[i], cs[j]
                    diff = {d for d in range(len(ca["combo"]))
                            if ca["combo"][d] != cb["combo"][d]}
                    if diff != set(rds):
                        continue
                    if e4.dim2d(ca["cons"] + cb["cons"]) != 1:
                        continue    # no in-box two-sided segment
                    if ca["term"] == cb["term"]:
                        ANOMALIES.append(
                            "hazard: KINK class but terms equal "
                            f"(s={s}) — §2.3 violation")
                        continue
                    out.append({"line": cl["line"],
                                "type": "W-face-class-kink",
                                "parent": list(s),
                                "cells": (ca["idx"], cb["idx"])})
    # (2) level-1 cross-parent kinks at hamming 2 (P2a face; P2b nets
    # included — the rescue/wall check decides)
    cen = P.level1_census(W1, b1)
    shared = None
    if cen["p2a"] is not None:
        shared = cen["p2a"]["line"]
    elif cen["p2b"]:
        for r in cen["rows"]:
            if r["type"] == "line":
                shared = r["line"]
    states = sorted(sc["by_parent"].keys())
    for i in range(len(states)):
        for j in range(i + 1, len(states)):
            sa, sb = states[i], states[j]
            if sum(1 for x, y in zip(sa, sb) if x != y) != 2:
                continue
            for ca in sc["by_parent"][sa]:
                for cb in sc["by_parent"][sb]:
                    if e4.dim2d(ca["cons"] + cb["cons"]) != 1:
                        continue
                    if ca["term"] == cb["term"]:
                        continue
                    out.append({"line": shared,
                                "type": "level1-cross-kink",
                                "parents": (list(sa), list(sb)),
                                "cells": (ca["idx"], cb["idx"])})
    for h in out:
        h["rescued"] = (h["line"] is not None
                        and h["line"] in walls_norm)
    return out, walls_norm


def j2_one(np_, net, frozen_rec):
    sc = cell_scaffold(net)
    rep = reps.build(net)          # all 22 witnesses are builders
    fails = reps.grid_check(net, rep, F(-4), F(4), F(1, 2))
    hz, walls = hazard_scan(np_, sc, rep)
    unrescued = [h for h in hz if not h["rescued"]]
    verdict = "MISROUTE" if unrescued else \
        ("RESCUED-CLEAN" if hz else "CLEAN")
    return {"sc": sc, "rep": rep, "grid_fails": len(fails),
            "hazards": hz, "verdict": verdict,
            "walls_norm": walls}


def run_j2():
    say("\n[J2] 16 grid-probe witnesses (+6 P2b followup supplement) "
        "...")
    t = time.time()
    fails = []
    agree = 0
    total = 0
    rows = []
    gp = frozen["phaseD"]["grid_probes"]
    witnesses = []
    for tag, frec in gp.items():
        m = re.match(r"(.*)-n(\d+)$", tag)
        witnesses.append((tag, m.group(1), int(m.group(2)), frec))
    for tag, wtag, n, frec in sorted(witnesses, key=lambda x: x[2]):
        np_ = netparams(n - 1)
        net = mknet(n - 1)
        res = j2_one(np_, net, frec)
        total += 1
        recorded = "MISROUTE" if frec["grid_fails"] > 0 else "CLEAN"
        ok = (res["verdict"] == recorded
              and frec["build"] == "OK"
              and res["grid_fails"] == frec["grid_fails"])
        if ok:
            agree += 1
        else:
            fails.append((tag, res["verdict"], recorded,
                          res["grid_fails"], frec["grid_fails"]))
        rows.append((wtag, n, res["verdict"], recorded,
                     res["grid_fails"], frec["grid_fails"],
                     len(res["hazards"]),
                     sum(1 for h in res["hazards"] if h["rescued"])))
    say(f"[J2] {'tag':14s} {'n':>5s} {'predicted':>13s} {'recorded':>9s}"
        f" {'mygrid':>7s} {'frgrid':>6s} {'hz':>3s} {'resc':>4s}")
    for r in rows:
        say(f"[J2] {r[0]:14s} {r[1]:5d} {r[2]:>13s} {r[3]:>9s}"
            f" {r[4]:7d} {r[5]:6d} {r[6]:3d} {r[7]:4d}")
    # supplement: the 6 P2b builders from the frozen followup file
    say("[J2] supplement — P2b builders (frozen followup file; the "
        "profile MUST predict rescue/clean here):")
    p2b_ok = 0
    p2b_total = 0
    for line in open(FOLLOWUP):
        m = re.match(r"P2b builder n=(\d+): build=(\S+) "
                     r"grid_fails=(\d+)", line.strip())
        if not m:
            continue
        n = int(m.group(1))
        rec_build, rec_gf = m.group(2), int(m.group(3))
        np_ = netparams(n - 1)
        net = mknet(n - 1)
        res = j2_one(np_, net, {"build": rec_build,
                                "grid_fails": rec_gf})
        p2b_total += 1
        ok = (res["verdict"] in ("CLEAN", "RESCUED-CLEAN")
              and res["grid_fails"] == rec_gf == 0)
        if ok:
            p2b_ok += 1
        else:
            fails.append((f"P2b-n{n}", res["verdict"], "CLEAN",
                          res["grid_fails"], rec_gf))
        say(f"[J2] P2b n={n}: predicted {res['verdict']}, my grid "
            f"{res['grid_fails']}, frozen {rec_gf} "
            f"{'OK' if ok else 'MISMATCH'}")
    say(f"[J2] 16-witness agreement: {agree}/16; P2b supplement "
        f"clean-rescue prediction: {p2b_ok}/{p2b_total}")
    for f in fails:
        say(f"[J2] MISMATCH {f}")
    passed = (agree == 16 and p2b_ok == p2b_total)
    say(f"[J2] VERDICT: {'PASS' if passed else 'FAIL'} "
        f"({time.time() - t:.0f}s)")
    return passed


# ================================================================ J3 ==

def run_j3():
    say("\n[J3] detector census over all 10,000 nets + 500 clean "
        "controls ...")
    t = time.time()
    scan = []
    for i in range(10000):
        scan.append(P.detectors_l92(*params[i]))
    rb2_nets = [i + 1 for i, e in enumerate(scan) if e["rb2"]]
    rb2_AeqB = [n for n in rb2_nets
                if any(c["AeqB"] for c in scan[n - 1]["rb2"])]
    rb2_AneB = [n for n in rb2_nets
                if any(not c["AeqB"] for c in scan[n - 1]["rb2"])]
    lvl1_nets = [i + 1 for i, e in enumerate(scan) if e["lvl1"]]
    p2a_nets = [n for n in lvl1_nets
                if scan[n - 1]["lvl1"].startswith("P2a")]
    p2b_nets = [n for n in lvl1_nets
                if scan[n - 1]["lvl1"] == "P2b-zero-row"]
    lam_faces = defaultdict(int)
    for e in scan:
        for c in e["rb2"]:
            face = ("lam<0" if F(c["lam"]) < 0 else "lam>0") + \
                   (" A==B" if c["AeqB"] else " A!=B")
            lam_faces[face] += 1
    wbuilders = [n for n in rb2_AneB if n not in skip_set]
    p2a_builders = [n for n in p2a_nets if n not in skip_set]
    pd = frozen["phaseD"]
    checks = [
        ("rb2_candidate_nets", len(rb2_nets), pd["rb2_candidate_nets"],
         828),
        ("rb2_AeqB", len(rb2_AeqB), pd["rb2_AeqB"], 161),
        ("rb2_AneB", len(rb2_AneB), pd["rb2_AneB"], 683),
        ("lam_faces", dict(lam_faces), pd["lam_faces"],
         {"lam<0 A!=B": 561, "lam<0 A==B": 160,
          "lam>0 A!=B": 254, "lam>0 A==B": 30}),
        ("lvl1_nets", len(lvl1_nets), pd["lvl1_nets"], 375),
        ("P2a nets", len(p2a_nets), 203, 203),
        ("P2b nets", len(p2b_nets), 172, 172),
        ("wbuilder_count", len(wbuilders), pd["wbuilder_count"], 679),
        ("p2a_builder_count", len(p2a_builders),
         pd["p2a_builder_count"], 118),
        ("skip_overlap AeqB",
         sum(1 for n in rb2_AeqB if n in skip_set),
         pd["skip_overlap"]["AeqB"], 56),
        ("skip_overlap AneB",
         sum(1 for n in rb2_AneB if n in skip_set),
         pd["skip_overlap"]["AneB"], 4),
        ("skip_overlap lvl1",
         sum(1 for n in lvl1_nets if n in skip_set),
         pd["skip_overlap"]["lvl1"], 85),
    ]
    census_ok = True
    for name, mine, frz, taskv in checks:
        ok = (mine == frz == taskv)
        census_ok = census_ok and ok
        say(f"[J3] {name}: mine={mine} frozen={frz} task={taskv} "
            f"{'OK' if ok else 'MISMATCH'}")
    say(f"[J3] census time {time.time() - t:.0f}s")

    # dangerous profiles: all 140 skips must be NONempty
    t2 = time.time()
    nonempty = sum(1 for n in skip_idx if P.dangerous(scan[n - 1]))
    say(f"[J3] skip nets with NONempty dangerous profiles: "
        f"{nonempty}/140 (bar: 100%)")

    # 500 empty-profile controls
    empties = []
    for i in range(10000):
        if P.empty_profile(*params[i]):
            empties.append(i + 1)
    controls = empties[:500]
    say(f"[J3] empty-profile nets in stream: {len(empties)}; taking "
        f"the first 500 as controls")
    inter = [n for n in controls if n in skip_set]
    say(f"[J3] controls ∩ skip set: {len(inter)} (bar: 0)")

    # 20 sampled controls: build + exact 17x17 grid probe
    t3 = time.time()
    grid_ok = 0
    for n in sample(controls, 20):
        net = mknet(n - 1)
        try:
            rep = reps.build(net)
            gf = len(reps.grid_check(net, rep, F(-4), F(4), F(1, 2)))
            buildst = "OK"
        except Exception as e:
            buildst = type(e).__name__ + ": " + str(e)
            gf = -1
        ok = (buildst == "OK" and gf == 0)
        grid_ok += ok
        say(f"[J3] control n={n}: build={buildst} grid_fails={gf} "
            f"{'OK' if ok else 'MISMATCH'}")
    say(f"[J3] 20-control clean-build+grid: {grid_ok}/20 "
        f"({time.time() - t3:.0f}s)")

    passed = (census_ok and nonempty == 140 and len(inter) == 0
              and grid_ok == 20)
    say(f"[J3] VERDICT: {'PASS' if passed else 'FAIL'} "
        f"(total {time.time() - t:.0f}s)")
    return passed


# ================================================================ J4 ==

def f_equal_on_grid(net_a, net_b, lo, hi, step):
    """Exact f-equality of two nets on a rational grid (all points)."""
    n = int((hi - lo) / step)
    bad = []
    for i in range(n + 1):
        for j in range(n + 1):
            x = (lo + i * step, lo + j * step)
            if reps.net_eval(net_a, x) != reps.net_eval(net_b, x):
                bad.append((x, reps.net_eval(net_a, x),
                            reps.net_eval(net_b, x)))
    return bad


def run_j4():
    say("\n[J4] f-equal twins: n=2193 (rescaling gauge) + n=175 "
        "(permutation gauge) ...")
    t = time.time()
    fails = []

    # ---- (i) n=2193: class-row rescaling gauge, mu=3 on unit 1
    n = 2193
    W1, b1, W2, b2, outw = netparams(n - 1)
    # frozen cross-check of params + the parent-(1,0) class
    fr = frecs[n]
    assert jnorm({"W1": [[P.f2s(x) for x in r] for r in W1],
                 "b1": [P.f2s(x) for x in b1],
                 "W2": [[P.f2s(x) for x in r] for r in W2],
                 "b2": [P.f2s(x) for x in b2],
                 "outw": [P.f2s(x) for x in outw]}) == \
        jnorm(fr["params"]), "n=2193 params != frozen"
    fs10 = P.state_masked_forms(W1, b1, W2, b2, (1, 0))
    say(f"[J4] n=2193 parent-(1,0) forms: {fs10} "
        f"(frozen: {fr['missed'][0]['forms']}, "
        f"lambda {fr['missed'][0]['lambda']})")
    MU = F(3)
    W2t = [list(W2[0]), [MU * x for x in W2[1]]]
    b2t = [b2[0], MU * b2[1]]
    outwt = [outw[0], outw[1] / MU]
    net0 = mknet(n - 1)
    net1 = rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2t, b2t), ([outwt], [F(0)])])
    k0 = P.kappa_key(P.profile(W1, b1, W2, b2, outw))
    k1 = P.kappa_key(P.profile(W1, b1, W2t, b2t, outwt))
    pk0 = P.par_key(W1, b1, W2, b2, outw)
    pk1 = P.par_key(W1, b1, W2t, b2t, outwt)
    bad17 = f_equal_on_grid(net0, net1, F(-4), F(4), F(1, 2))
    bad33 = f_equal_on_grid(net0, net1, F(-4), F(4), F(1, 4))
    say(f"[J4] n=2193 twin (mu=3 on unit 1): f-equal on 17x17 grid: "
        f"{len(bad17)} mismatches; on 33x33 grid: {len(bad33)} "
        f"mismatches")
    say(f"[J4] n=2193 kappa(N)={k0[:16]}.. kappa(N')={k1[:16]}.. "
        f"{'EQUAL' if k0 == k1 else 'DIVERGED'}; par_key differs: "
        f"{'YES' if pk0 != pk1 else 'NO'}")
    fs10t = P.state_masked_forms(W1, b1, W2t, b2t, (1, 0))
    sp0 = P.state_profile(W1, b1, W2, b2, outw, (1, 0))
    sp1 = P.state_profile(W1, b1, W2t, b2t, outwt, (1, 0))
    say(f"[J4] n=2193 twin forms at (1,0): {fs10t}; class verdicts: "
        f"{[(cl['verdict'], cl['A'], cl['B']) for cl in sp0['classes']]}"
        f" -> {[(cl['verdict'], cl['A'], cl['B']) for cl in sp1['classes']]}")
    if k0 != k1:
        fails.append(("n=2193", "KAPPA DIVERGED on f-equal pair — KILL"))
    if pk0 == pk1:
        fails.append(("n=2193", "par_key did not change"))
    if bad17 or bad33:
        fails.append(("n=2193", f"f-equality failed "
                               f"({len(bad17)}+{len(bad33)} points)"))

    # ---- (ii) n=175: permutation gauge on the identical level-1 units
    n = 175
    W1, b1, W2, b2, outw = netparams(n - 1)
    fr = frecs[n]
    assert jnorm({"W1": [[P.f2s(x) for x in r] for r in W1],
                 "b1": [P.f2s(x) for x in b1],
                 "W2": [[P.f2s(x) for x in r] for r in W2],
                 "b2": [P.f2s(x) for x in b2],
                 "outw": [P.f2s(x) for x in outw]}) == \
        jnorm(fr["params"]), "n=175 params != frozen"
    # primary twin: swap the identical level-1 units' rows + biases +
    # downstream W2 columns (the f-preserving permutation gauge)
    W1p = [list(W1[1]), list(W1[0])]
    b1p = [b1[1], b1[0]]
    W2p = [[r[1], r[0]] for r in W2]
    net0 = mknet(n - 1)
    netp = rp.Net([2, 2, 2, 1],
                  [(W1p, b1p), (W2p, b2), ([outw], [F(0)])])
    kp0 = P.kappa_key(P.profile(W1, b1, W2, b2, outw))
    kp1 = P.kappa_key(P.profile(W1p, b1p, W2p, b2, outw))
    ppk0 = P.par_key(W1, b1, W2, b2, outw)
    ppk1 = P.par_key(W1p, b1p, W2p, b2, outw)
    badp17 = f_equal_on_grid(net0, netp, F(-4), F(4), F(1, 2))
    badp33 = f_equal_on_grid(net0, netp, F(-4), F(4), F(1, 4))
    say(f"[J4] n=175 twin (columns swapped): f-equal 17x17: "
        f"{len(badp17)}; 33x33: {len(badp33)} mismatches")
    say(f"[J4] n=175 kappa(N)={kp0[:16]}.. kappa(N')={kp1[:16]}.. "
        f"{'EQUAL' if kp0 == kp1 else 'DIVERGED'}; par_key differs: "
        f"{'YES' if ppk0 != ppk1 else 'NO'}")
    if kp0 != kp1:
        fails.append(("n=175", "KAPPA DIVERGED on f-equal pair — KILL"))
    if ppk0 == ppk1:
        fails.append(("n=175", "par_key did not change"))
    if badp17 or badp33:
        fails.append(("n=175", f"f-equality failed "
                                f"({len(badp17)}+{len(badp33)})"))
    # literal prompt construction (columns AND outw swapped) — recorded
    # as an erratum check; NOT f-preserving (outw indexes level-2)
    outw_lit = [outw[1], outw[0]]
    net_lit = rp.Net([2, 2, 2, 1],
                     [(W1p, b1p), (W2p, b2), ([outw_lit], [F(0)])])
    badlit = f_equal_on_grid(net0, net_lit, F(-4), F(4), F(1, 2))
    say(f"[J4] n=175 LITERAL prompt twin (columns AND outw swapped): "
        f"f-equal 17x17: {len(badlit)} mismatches "
        f"({'f-equal' if not badlit else 'NOT f-equal — prompt-text erratum confirmed'}"
        f"{'; first: ' + str(badlit[0]) if badlit else ''})")

    passed = not fails
    for f in fails:
        say(f"[J4] FAIL {f}")
    say(f"[J4] VERDICT: {'PASS' if passed else 'FAIL'} "
        f"({time.time() - t:.0f}s)")
    return passed


# ================================================================ main --

if __name__ == "__main__":
    say(f"λ99 H017 seed battery — {time.strftime('%Y-%m-%d %H:%M:%S')}")
    say(f"exact Fractions; floats nowhere in verdict paths")
    results = {}
    results["J1"] = run_j1()
    results["J2"] = run_j2()
    results["J3"] = run_j3()
    results["J4"] = run_j4()
    if ANOMALIES:
        say("\nANOMALIES (recorded loudly, never silenced):")
        for a in ANOMALIES:
            say(f"  ! {a}")
    say("\n================ FINAL BAR SUMMARY ================")
    for bar, ok in results.items():
        say(f"  {bar}: {'PASS' if ok else 'FAIL'}")
    say(f"total {time.time() - t0:.0f}s")
    sys.exit(0 if all(results.values()) else 1)
