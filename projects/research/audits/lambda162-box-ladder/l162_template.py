#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ162 — C-5 BOX-LADDER: the box-scale universality census of λ156's
closed form at the declared inner-box ladder B ∈ {1, 3/2, 2, 3}
(outer frozen ±4) over the frozen 3,902-net concurrence population.

PREREGISTRATION: report.md in this directory (skeleton frozen at
commit cf73a20, PUSHED before any implementation or run; the ONE
dated pre-L1 amendment §2.1ter — the mechanism rule's carrier cell
pinned to the closure-touch flat cell — committed at 2bbdef6 BEFORE
the L1 run).  Bars VERBATIM (register §C-5, skeleton §2.0); the
criterion + instrument-check specs frozen BOTH WAYS per rung at L0
(§2.1); the audit/control sets frozen (§2.2); the divergence
protocol frozen (§2.3); the ladder frozen {1, 3/2, 2, 3} (F3).

MACHINERY PROVENANCE (skeleton §9; every copy byte-verified at pins
time via ast source-segment comparison — a mismatch aborts):
  COPIED VERBATIM (the 16 λ149 cell-machinery functions, four-way:
  my copy == the emission source == λ149's copy == λ156's copy — the
  chain closure λ156 established, extended one link):
    state_masked_forms, f2s, canonical_line, clip_interval,
    seg_of_line, flats_of, universe_net, origin_lines
      (audits/lambda105-census-base-rate/base_rate_census.py)
    boundary_xs, grad_exact, flat_cells
      (audits/lambda138-exp042-trueclasses/l138_l2_strata.py)
    _gcd3, norm_line, state_masked_forms_gen, origin_lines_gen,
    parse_params (audits/lambda137-sheaf-prev/l137_sheaf.py)
  COPIED VERBATIM (the 15 λ156 geometry-pass primitives, two-way vs
  l156_c4residue.py at its committed 4146ec2 lineage):
    bound_y, bound_xset_below, bound_xset_above, isect,
    iv_nonempty, geom_cells, cell_interior_witness,
    cell_interior_meets, cell_boundary_contact, cell_entirely_inside,
    pt_seg_d2, seg_seg_d2, poly_box_d2, pt_box_d2, serialize_bound
  COPIED VERBATIM (dated battery extension, two-way vs λ156's own
  section — the loader idiom + the inventory composition, declared
  in the dated log): _load, inventory_lines.
  NOT COPIED: classify_cell (its poly_box_d2(cell["verts"]) binds the
  ±2 box edges through the module-level default — a latent
  box-threading gap at B != 2); this lane's own classify_cell_b
  recomposes the SAME primitives with the rung box threaded
  explicitly (the ONE declared adaptation, skeleton §3.1/§9,
  validated by the B=2 control byte-comparison of §2.2).

THIS LANE'S OWN CODE (skeleton §9, clearly separated below): the
rung-parameterized classifier classify_cell_b; the per-rung B-box
vertex/edge constructors; the mechanism rule (§2.1 + §2.1ter); the
ladder driver; the law-table assembler; the atomic results writer;
the wrapper re-run protocol (snapshot -> run -> byte-compare ->
restore).  The flat DECISION is always the machinery's; the
geometric LOCATION is the λ156 pass's; this lane's new surface is
ONLY the rung loop + the mechanism rule + the law table.

EXACTNESS (F2, skeleton §6): fractions.Fraction in EVERY decision
path — patterns, box coordinates, interval endpoints, categories,
squared distances, class memberships, counts, bar comparisons, the
ladder rungs themselves (1, 3/2, 2, 3 as Fractions).  Floats appear
ONLY in timing records (l162-timing.jsonl — the declared
timing-class artifact, excluded from the wrapper byte-compare) and
the pilot's timing-class cost projection.  The L0/L1/L2 outputs are
float-free by construction and audited (source ast scan + output
round-trip scan).

WRITES: all execution under the __main__ guard (verified in source
by _assert_main_guard); outputs are deterministic functions of the
frozen inputs (no timestamps, no wall-clock, no dict-order
dependence) so the wrapper re-run byte-compares cleanly.

NEVER IMPORTED: probe_pair87.py, l78-fg-p1-verify2.py (asserted at
battery time — no import node reaches either).  Frozen JSONs are
read-only.  run_fc1.py loaded via the sanctioned importlib idiom
(sys.dont_write_bytecode = True; main-guard verified by the
λ105/λ115/λ135/λ149/λ154/λ156/λ161 lineage).

GENERATION: this file is the TEMPLATE (l162_template.py); gen_l162.py
spliced the verbatim copies at the @@COPIES@@ marker from
l156_c4residue.py (programmatic extraction — byte-identity at write
time); the run-time battery below re-verifies every copy (byte-
identity at pins time, the frozen gate).
"""

import ast
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations
from itertools import product as _product

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
L105 = os.path.join(ROOT, "audits", "lambda105-census-base-rate")
L137 = os.path.join(ROOT, "audits", "lambda137-sheaf-prev")
L138 = os.path.join(ROOT, "audits", "lambda138-exp042-trueclasses")
L149 = os.path.join(ROOT, "audits", "lambda149-tri-notion")
L156 = os.path.join(ROOT, "audits", "lambda156-c4-residue")
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

CENSUS = os.path.join(L105, "census-records.jsonl")
L137_CENSUS = os.path.join(L137, "l137-built-census.jsonl")
L149_L1 = os.path.join(L149, "l149-l1-join.jsonl")
L149_L2 = os.path.join(L149, "l149-l2-cells.jsonl")
L149_L3 = os.path.join(L149, "l149-l3-table.json")
L149_L3V = os.path.join(L149, "l149-l3-verify.json")
L149_PROBE = os.path.join(L149, "l149_tri_notion.py")
L156_PROBE = os.path.join(L156, "l156_c4residue.py")
L156_GEOM = os.path.join(L156, "l156-l1-geometry.jsonl")
L156_ANATOMY = os.path.join(L156, "l156-l2-anatomy.json")
L156_L0 = os.path.join(L156, "l156-l0.json")

M_BOX = F(4)          # the census box [-4,4]^2 (base_rate_census l.87)
BOX2 = F(2)           # needed ONLY by verbatim copy defaults

# The frozen ladder (F3: no rung added after L1; skeleton §2.0/§3).
LADDER = [F(1), F(3, 2), F(2), F(3)]
LADDER_KEYS = ["1", "3/2", "2", "3"]
RUNGS = list(zip(LADDER, LADDER_KEYS))
OUTER = F(4)          # the frozen outer box

# The frozen pinned sets (skeleton §1/§2.2; asserted vs the records).
STRICTLY16 = [525, 2350, 3400, 3473, 3532, 4167, 4418, 5747, 6238,
              6446, 7792, 8446, 8547, 8958, 9473, 9875]
TWINS = [7164, 9020]
AUDIT10 = [85, 1618, 2821, 3656, 4342, 6238, 7792, 8547, 9114, 9895]

# @@COPIES@@

fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))
reps = fc1.reps


# ============ the byte-verify battery (L0, skeleton §3 item 1) ==========

MACHINERY_SOURCES = [
    (os.path.join(L105, "base_rate_census.py"),
     ["state_masked_forms", "f2s", "canonical_line", "clip_interval",
      "seg_of_line", "flats_of", "universe_net", "origin_lines"]),
    (os.path.join(L138, "l138_l2_strata.py"),
     ["boundary_xs", "grad_exact", "flat_cells"]),
    (os.path.join(L137, "l137_sheaf.py"),
     ["_gcd3", "norm_line", "state_masked_forms_gen",
      "origin_lines_gen", "parse_params"]),
]
GEOMETRY_FUNCS = [
    "bound_y", "bound_xset_below", "bound_xset_above", "isect",
    "iv_nonempty", "geom_cells", "cell_interior_witness",
    "cell_interior_meets", "cell_boundary_contact",
    "cell_entirely_inside", "pt_seg_d2", "seg_seg_d2", "poly_box_d2",
    "pt_box_d2", "serialize_bound",
]
L156_OWN_EXTRAS = ["_load", "inventory_lines"]   # dated battery ext.


def _src_segment(path, name):
    """The exact source text of function `name` in file `path`
    (ast source-segment extraction; None if absent)."""
    txt = open(path).read()
    tree = ast.parse(txt)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.get_source_segment(txt, node)
    return None


def _assert_main_guard():
    """Wrapper protocol: all execution under the __main__ guard —
    verified IN SOURCE (this file's own ast); and the never-imported
    rule (no import node reaches probe_pair87 / l78-fg-p1-verify2)."""
    txt = open(__file__).read()
    tree = ast.parse(txt)
    guards = [n for n in tree.body
              if isinstance(n, ast.If)
              and isinstance(n.test, ast.Compare)
              and getattr(n.test.left, "id", None) == "__name__"]
    assert guards, "no __name__ == '__main__' guard at module level"
    assert any(isinstance(st, ast.Expr)
               and isinstance(st.value, ast.Call)
               and getattr(st.value.func, "id", None) == "main"
               for st in guards[-1].body), (
        "the main guard does not call main()")
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""]
        for nm in names:
            assert "probe_pair87" not in nm, f"forbidden import {nm}"
            assert "l78-fg-p1-verify2" not in nm, (
                f"forbidden import {nm}")


def byteverify_copies():
    """Every copied function TEXT-IDENTICAL to its emission source
    AND to λ149's copy AND to λ156's copy (the 16; four-way chain
    closure extended one link); the 15 geometry primitives + the 2
    dated extras two-way vs λ156's own file.  Any mismatch aborts
    (F0-class — never run on a divergent instrument)."""
    results = {}
    for path, funcs in MACHINERY_SOURCES:
        for fn in funcs:
            orig = _src_segment(path, fn)
            mine = _src_segment(__file__, fn)
            l149s = _src_segment(L149_PROBE, fn)
            l156s = _src_segment(L156_PROBE, fn)
            assert orig is not None, f"missing in source: {fn}"
            assert mine == orig, (
                f"VERBATIM MISMATCH vs emission source: {fn}")
            assert l149s == orig, (
                f"VERBATIM MISMATCH vs the λ149 chain: {fn}")
            assert l156s == orig, (
                f"VERBATIM MISMATCH vs the λ156 chain: {fn}")
            results[fn] = os.path.relpath(path, ROOT)
    for fn in GEOMETRY_FUNCS + L156_OWN_EXTRAS:
        l156s = _src_segment(L156_PROBE, fn)
        mine = _src_segment(__file__, fn)
        assert l156s is not None, f"missing in λ156 source: {fn}"
        assert mine == l156s, (
            f"VERBATIM MISMATCH vs λ156's copy: {fn}")
        results[fn] = os.path.relpath(L156_PROBE, ROOT)
    return results


# ============ THIS LANE'S OWN CODE (skeleton §9) =======================
# Everything below is new, exact, and this lane's own.  The flat
# DECISION is always the verbatim machinery's; the geometric LOCATION
# is the λ156 pass's; the new surface is the rung loop + the
# mechanism rule + the law table.

def box_verts_b(B):
    """The closed B-box vertices (exact Fractions)."""
    return [(-B, -B), (B, -B), (B, B), (-B, B)]


def box_edges_b(B):
    """The closed B-box edges (exact Fractions)."""
    v = box_verts_b(B)
    return [(v[i], v[(i + 1) % 4]) for i in range(4)]


def classify_cell_b(cell, B):
    """(the §3.1 declared adaptation) λ156's classify_cell recomposed
    with the rung box threaded EXPLICITLY: the interior witness at B,
    the openness-theorem contrapositive assert at B, and the closure
    squared distance with the B-box edges passed to poly_box_d2
    explicitly (classify_cell itself is NOT copied — its
    poly_box_d2(cell["verts"]) binds the ±2 edges through the
    module-level default).  Validated by the B=2 control
    byte-comparison against the frozen λ156 output (§2.2)."""
    wit = cell_interior_witness(cell, B)
    if wit is None:
        # the openness theorem's contrapositive (§2.1 openness
        # corollary, box-free): a cell avoiding the open B box has
        # NO point in the closed B box, so the independently
        # implemented edge-contact test MUST come back empty — a
        # hit is an instrument bug (F1-class)
        assert not cell_boundary_contact(cell, B), (
            "openness-theorem violation: open-contact on a cell "
            f"with no interior meeting at B={B} (pattern "
            f"{cell['pattern']}, slab {cell['slab']}) — this "
            "lane's interval arithmetic is inconsistent (F1-class)")
        d2 = poly_box_d2(cell["verts"], box_edges_b(B))
        if d2 == 0:
            return {"category": "closure-touch", "meets_open": False,
                    "d2": F(0), "witness": None}
        return {"category": "strictly-away", "meets_open": False,
                "d2": d2, "witness": None}
    if cell_entirely_inside(cell, B):
        cat = "entirely-inside"
    else:
        cat = "crossing"
    return {"category": cat, "meets_open": True,
            "d2": F(0),
            "witness": (str(wit[0]), str(wit[1]))}


def cell_mechanism_bits(cell, B):
    """§2.1 mechanism rule, per CELL at rung B (the §2.1ter
    amendment: the caller restricts to closure-touch cells — the
    carrier cell must itself touch the box)."""
    kink = False
    slab = False
    xl, xr = cell["slab"]
    if xl == B or xl == -B or xr == B or xr == -B:
        slab = True
    for bound in (cell["ylo"], cell["yhi"]):
        if bound[0] == "wall":
            a, b, c = bound[1]
            if a == 0 and b != 0 and (-c / b == B or -c / b == -B):
                kink = True
    return kink, slab


def net_mechanism_bits(classified, B):
    """§2.1 + §2.1ter AMENDED RULE: EDGE-COINCIDENT iff some ±4 flat
    slab-cell of the net that is CLOSURE-TOUCH at the rung box (exact
    closure-d2 == 0, no interior meeting) carries a KINK-ON-EDGE
    (horizontal wall y-bound with -c/b == ±B) or a SLAB-ON-EDGE
    (slab boundary == ±B).  Validated at L0 against the frozen λ156
    datum (46/48, 15 both)."""
    kink = False
    slab = False
    for cell, cl in classified:
        if cl["category"] != "closure-touch":
            continue
        k, s = cell_mechanism_bits(cell, B)
        kink = kink or k
        slab = slab or s
    return {"kink_on_edge": kink, "slab_on_edge": slab,
            "both": kink and slab}


# --- timing-class helpers (the ONLY float surface; skeleton §6) ---

def _cpu():
    return time.process_time()


def _wall():
    return time.time()


def _timing_record(mode, cpu_s, wall_s, extra=None):
    rec = {"mode": mode, "cpu_seconds": round(cpu_s, 3),
           "wall_seconds": round(wall_s, 3)}
    if extra:
        rec.update(extra)
    with open(os.path.join(HERE, "l162-timing.jsonl"), "a") as fh:
        fh.write(json.dumps(rec, sort_keys=True) + "\n")


# --- loaders (this lane's own; documented as such) ---

def load_l149_l1():
    out = {}
    with open(L149_L1) as fh:
        for line in fh:
            line = line.strip()
            if line:
                d = json.loads(line)
                out[d["net"]] = d
    return out


def load_l149_l2():
    out = {}
    with open(L149_L2) as fh:
        for line in fh:
            line = line.strip()
            if line:
                d = json.loads(line)
                out[d["net"]] = d
    return out


def stream_census(only_nets=None, full_rows_for=None):
    """One pass over census-records.jsonl: params (as stored strings)
    for only_nets; full rows (walls, flats_func) for full_rows_for;
    the flat_rich id set (all rows)."""
    params = {}
    full = {}
    frich = set()
    with open(CENSUS) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            nid = r["net"]
            c = r.get("census")
            if c and c.get("flat_rich"):
                frich.add(nid)
            if only_nets is not None and nid in only_nets:
                params[nid] = r["params"]
            if full_rows_for is not None and nid in full_rows_for:
                full[nid] = r
    return params, full, frich


def stream_l137_keys(only_nets=None):
    out = {}
    with open(L137_CENSUS) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            if only_nets is None or d["net"] in only_nets:
                out[d["net"]] = set(d["walls"].keys())
    return out


def load_l156_geometry():
    out = {}
    with open(L156_GEOM) as fh:
        for line in fh:
            line = line.strip()
            if line:
                d = json.loads(line)
                out[d["net"]] = d
    return out


# --- the frozen-record pins (skeleton §3) ---

def load_targets():
    """The frozen 64-net list + the graded-verdict pins, byte-identity
    gated (λ156's load_targets, re-run — skeleton §3 item 4)."""
    l3 = json.load(open(L149_L3))
    c4 = l3["containments"]["C4"]
    targets = c4["exceptions"]
    l3v = json.load(open(L149_L3V))
    checks = {
        "n_exceptions": len(targets),
        "c4_fraction": c4["fraction"]["str"],
        "c4_abs": [c4["|A|"], c4["|A_and_B|"]],
        "pairwise_i_not_ii": l3["pairwise_cells"]["i_not_ii"],
        "box4_conc_not_cc4_zero": (
            l3["box4_sensitivity"]["table"]["100"] == 0),
        "l3v_targets_equal": l3v["targets"] == targets,
        "targets_sorted": targets == sorted(targets),
    }
    assert checks["n_exceptions"] == 64, "byte-identity gate: n != 64"
    assert checks["l3v_targets_equal"], (
        "byte-identity gate: l149-l3-table C4 exceptions != "
        "l149-l3-verify targets")
    return targets, checks, l3


def population_pins():
    """The 3,902-net concurrence population, reproduced THREE WAYS
    (skeleton §3 item 3): (a) the l1-join flat_rich count; (b) the
    λ105 census records' flat_rich over the clean denominator; (c)
    the l3 concurrence marginal.  Returns the sorted id list."""
    l1 = load_l149_l1()
    assert len(l1) == 8821, f"l1-join rows {len(l1)} != 8821"
    frich_a = sorted(n for n, d in l1.items() if d["flat_rich"])
    assert len(frich_a) == 3902, (
        f"l1-join flat_rich {len(frich_a)} != 3902")
    l3 = json.load(open(L149_L3))
    assert l3["denominator"] == 8821
    conc_c = l3["marginals"]["concurrence"]["count"]
    assert conc_c == 3902, f"l3 concurrence marginal {conc_c} != 3902"
    _, _, frich_b = stream_census()
    crich = sorted(n for n in frich_b if n in l1)
    assert crich == frich_a, (
        "census flat_rich over the clean denominator != the l1-join "
        f"set (census-only {sorted(set(crich) - set(frich_a))}, "
        f"join-only {sorted(set(frich_a) - set(crich))})")
    return frich_a, l1, l3


# --- the machinery columns (the B=2/B=4 reproduction gate, §3 item 5) ---

def net_columns(pn, inv):
    net = universe_net(pn)
    f = lambda x: reps.net_eval(net, (x[0], x[1]))
    n2, flats2, _ = flat_cells(f, inv, F(-2), F(2))
    n4, flats4, _ = flat_cells(f, inv, F(-4), F(4))
    return (n2, flats2, n4, flats4)


def run_gate(pop_ids, census_params):
    """The B=2/B=4 reproduction gate over ALL 8,821 clean-denominator
    nets (F1): my recompute of the four frozen columns must equal the
    l149-l2-cells row on EVERY net; derived: my E(2) == the frozen 64;
    E(4) == ∅ over the population; cc(±2) marginal 8,579; cc4
    marginal 8,768.  Also caches (n4, flatset4) for the concurrence
    population (reused by the L1 pass under --all / the wrapper)."""
    l2 = load_l149_l2()
    assert len(l2) == 8821, f"l2 rows {len(l2)} != 8821"
    pop_set = set(pop_ids)
    e2 = []
    e4 = []
    cc2_marg = 0
    cc4_marg = 0
    cache4 = {}
    for nid in sorted(l2):
        row = l2[nid]
        pn = parse_params(census_params[nid])
        inv = inventory_lines(pn)
        n2, flats2, n4, flats4 = net_columns(pn, inv)
        mine = {"cells_box2": n2, "flat_cells_box2": len(flats2),
                "cells_box4": n4, "flat_cells_box4": len(flats4)}
        if mine != {k: row[k] for k in mine}:
            raise AssertionError(
                f"F1 GATE MISMATCH net {nid}: mine {mine} vs frozen "
                f"{dict((k, row[k]) for k in mine)}")
        cc2 = len(flats2) >= 1
        cc4 = len(flats4) >= 1
        cc2_marg += 1 if cc2 else 0
        cc4_marg += 1 if cc4 else 0
        if nid in pop_set:
            if not cc2:
                e2.append(nid)
            if not cc4:
                e4.append(nid)
            cache4[nid] = (n4, set(flats4))
    assert cc2_marg == 8579, f"cc(±2) marginal {cc2_marg} != 8579"
    assert cc4_marg == 8768, f"cc4 marginal {cc4_marg} != 8768"
    targets, _, _ = load_targets()
    assert sorted(e2) == sorted(targets), (
        "my E(2) != the frozen 64 list")
    assert e4 == [], (
        f"E(4) != ∅ over the population: {e4} (conc⟹cc4 broken)")
    return {"cc2_marginal": cc2_marg, "cc4_marginal": cc4_marg,
            "E2_equals_frozen_64": True, "E4_empty": True,
            "n_gated": len(l2)}, cache4


# --- the B=2 control byte-comparison (skeleton §2.2/§3 item 6) ---

def _my_cell_record(cell, cl):
    return {
        "pattern": cell["pattern"],
        "slab": [str(cell["slab"][0]), str(cell["slab"][1])],
        "ylo": serialize_bound(cell["ylo"]),
        "yhi": serialize_bound(cell["yhi"]),
        "mid": [str(cell["mid"][0]), str(cell["mid"][1])],
        "verts": [[str(x), str(y)] for (x, y) in cell["verts"]],
        "category": cl["category"],
        "meets_open": cl["meets_open"],
        "d2": str(cl["d2"]),
        "witness": (list(cl["witness"]) if cl["witness"] else None),
    }


def b2_control(targets, census_params, cache4, l137keys):
    """My recomputed B=2 geometry over ALL 64 exception nets must be
    BYTE-IDENTICAL to the frozen l156-l1-geometry.jsonl on every
    geometric field; the L2 aggregates; the mechanism validation
    (46/48, 15 both — the §2.1ter amended rule); the strictly-16
    pins.  ANY divergence = F1 (KILL)."""
    frozen = load_l156_geometry()
    assert sorted(frozen) == sorted(targets), (
        "frozen λ156 geometry rows != the 64")
    cat_census = {"interior-meeting": 0, "closure-touch": 0,
                  "strictly-away": 0}
    d2_census = {}
    n_cells = 0
    n_ct_cells = 0
    n_meet_cells = 0
    mech_union = 0
    mech_both = 0
    my_sa = []
    for nid in targets:
        pn = parse_params(census_params[nid])
        inv = inventory_lines(pn)
        my_keys = {",".join(str(x) for x in ln) for ln in inv
                   if seg_of_line(ln) is not None}
        assert my_keys == l137keys[nid], (
            f"B=2 control join mismatch net {nid}")
        n4, flatset = cache4[nid]
        cells = geom_cells(inv, F(-4), F(4), flatset)
        assert {c["pattern"] for c in cells} == flatset, (
            f"B=2 control pattern-set mismatch net {nid}")
        classified = [(c, classify_cell_b(c, F(2))) for c in cells]
        my_cells = [_my_cell_record(c, cl) for c, cl in classified]
        assert my_cells == frozen[nid]["cells"], (
            f"F1 B=2 CONTROL MISMATCH net {nid}: cells differ")
        meets = any(cl["meets_open"] for _, cl in classified)
        d2s = [cl["d2"] for _, cl in classified]
        net_d2 = min(d2s)
        if meets:
            net_cat = "interior-meeting"
        elif net_d2 == 0:
            net_cat = "closure-touch"
        else:
            net_cat = "strictly-away"
        assert net_cat == frozen[nid]["net_category"], (
            f"F1 B=2 CONTROL MISMATCH net {nid}: net_category")
        assert str(net_d2) == frozen[nid]["min_d2"], (
            f"F1 B=2 CONTROL MISMATCH net {nid}: min_d2")
        assert (not meets) == frozen[nid]["readingA_sat"], (
            f"F1 B=2 CONTROL MISMATCH net {nid}: readingA_sat")
        readB = (not meets) and net_d2 > 0
        assert readB == frozen[nid]["readingB_sat"], (
            f"F1 B=2 CONTROL MISMATCH net {nid}: readingB_sat")
        assert len(my_cells) == frozen[nid]["n_flat_slabcells"], (
            f"F1 B=2 CONTROL MISMATCH net {nid}: n_flat_slabcells")
        assert sorted(flatset) == frozen[nid]["flat_patterns"], (
            f"F1 B=2 CONTROL MISMATCH net {nid}: flat_patterns")
        cat_census[net_cat] += 1
        d2_census[str(net_d2)] = d2_census.get(str(net_d2), 0) + 1
        n_cells += len(my_cells)
        n_ct_cells += sum(1 for c in my_cells
                          if c["category"] == "closure-touch")
        n_meet_cells += sum(1 for c in my_cells if c["meets_open"])
        if net_cat == "strictly-away":
            my_sa.append(nid)
        if net_cat == "closure-touch":
            mb = net_mechanism_bits(classified, F(2))
            if mb["kink_on_edge"] or mb["slab_on_edge"]:
                mech_union += 1
            if mb["both"]:
                mech_both += 1
    # the frozen L2 aggregates (λ156 adjudicated f8ba668)
    assert cat_census == {"interior-meeting": 0,
                          "closure-touch": 48, "strictly-away": 16}, (
        f"F1 B=2 CONTROL: net-category census {cat_census} != frozen")
    assert d2_census == {"0": 48, "1/4": 4, "1": 11, "5/4": 1}, (
        f"F1 B=2 CONTROL: min-d2 census {d2_census} != frozen")
    assert n_cells == 489, f"F1 B=2 CONTROL: cells {n_cells} != 489"
    assert n_ct_cells == 144, (
        f"F1 B=2 CONTROL: closure-touch cells {n_ct_cells} != 144")
    assert n_meet_cells == 0, (
        "F1 B=2 CONTROL: interior-meeting cells != 0")
    assert mech_union == 46, (
        f"F1 B=2 CONTROL: mechanism edge-coincident {mech_union} "
        "!= frozen 46/48")
    assert mech_both == 15, (
        f"F1 B=2 CONTROL: mechanism both {mech_both} != frozen 15")
    assert sorted(my_sa) == sorted(STRICTLY16), (
        "my B=2 strictly-away set != the pinned strictly-16")
    # the strictly-16 == the anatomy record's sets
    an = json.load(open(L156_ANATOMY))
    pnt = an["per_net_table"]
    an_sa = sorted(r["net"] for r in pnt
                   if r["net_category"] == "strictly-away")
    an_d2pos = sorted(r["net"] for r in pnt
                      if F(r["min_d2"]) > 0)
    assert an_sa == sorted(STRICTLY16), "anatomy strictly-16 pin"
    assert an_d2pos == sorted(STRICTLY16), "anatomy min-d2>0 pin"
    assert sorted(an["named_nets_7164_9020"].keys()) == [
        str(x) for x in sorted(TWINS)], "anatomy twins pin"
    return {
        "cells_byte_identical": True,
        "net_fields_byte_identical": True,
        "net_category_census": cat_census,
        "min_d2_census": d2_census,
        "n_flat_cells_total": n_cells,
        "closure_touch_cells": n_ct_cells,
        "interior_meeting_cells": n_meet_cells,
        "mechanism_edge_coincident_46_of_48": True,
        "mechanism_both_15": True,
        "strictly16_pinned": True,
    }


# --- the audit-10 end-to-end (skeleton §2.2) ---

def audit10_check(census_full, census_params):
    """The 10-net stride-7 F1 audit subsample, end-to-end: the four
    frozen l2 counts (covered population-wide by the gate; re-asserted
    here on the named set), the λ137 wall-key join, the geometric
    flat-pattern set == the machinery's, and the Leg-A concurrence
    witness recompute (flats_of over the record's stored functional
    on-box wall lines == the stored flats_func — the λ156 per-net
    asserts, all four)."""
    l2 = load_l149_l2()
    l137keys = stream_l137_keys(set(AUDIT10))
    out = {}
    for nid in AUDIT10:
        rec = census_full[nid]
        pn = parse_params(census_params[nid])
        inv = inventory_lines(pn)
        my_keys = {",".join(str(x) for x in ln) for ln in inv
                   if seg_of_line(ln) is not None}
        assert my_keys == l137keys[nid], f"audit join mismatch {nid}"
        n2, flats2, n4, flats4 = net_columns(pn, inv)
        mine = {"cells_box2": n2, "flat_cells_box2": len(flats2),
                "cells_box4": n4, "flat_cells_box4": len(flats4)}
        assert mine == {k: l2[nid][k] for k in mine}, (
            f"audit count mismatch {nid}")
        cells = geom_cells(inv, F(-4), F(4), set(flats4))
        assert {c["pattern"] for c in cells} == set(flats4), (
            f"audit pattern-set mismatch {nid}")
        func_lines = []
        for w in rec["census"]["walls"]:
            if w["on_box"] and w.get("functional"):
                func_lines.append(tuple(F(x) for x in w["line"]))
        recomp = flats_of(func_lines)
        stored = {}
        for fl in (rec["census"]["flats_func"] or []):
            stored[(F(fl["xy"][0]), F(fl["xy"][1]))] = fl["k"]
        assert recomp == stored, (
            f"audit concurrence witness mismatch net {nid}: "
            f"recomputed {sorted((str(p), k) for p, k in recomp.items())} "
            f"vs stored {sorted((str(p), k) for p, k in stored.items())}")
        out[nid] = True
    return out


# --- the per-net ladder unit (skeleton §4) ---

def ladder_net_pass(nid, params, l137keys, l2row, flat4=None):
    """The full per-net ladder pass: inventory + join check, the ±4
    machinery + geometric enumeration (once), then per rung B the
    cc(B) column, the geometric census flag, the openness
    contrapositive assert on every non-meeting cell, and (for E(B)
    members and the named co-report nets) the closure classification
    + exact min squared closure-distance + the §2.1ter mechanism
    bits.  Returns (pernet row, exception dict)."""
    pn = parse_params(params)
    inv = inventory_lines(pn)
    my_keys = {",".join(str(x) for x in ln) for ln in inv
               if seg_of_line(ln) is not None}
    assert my_keys == l137keys, (
        f"λ137 wall-key join mismatch net {nid}: mine-only "
        f"{sorted(my_keys - l137keys)}, l137-only "
        f"{sorted(l137keys - my_keys)}")
    if flat4 is None:
        net0 = universe_net(pn)
        f0 = lambda x: reps.net_eval(net0, (x[0], x[1]))
        n4c, flats4c, _ = flat_cells(f0, inv, F(-4), F(4))
        flat4 = (n4c, set(flats4c))
    n4, flatset = flat4
    assert (n4 == l2row["cells_box4"]
            and len(flatset) == l2row["flat_cells_box4"]), (
        f"±4 count mismatch net {nid}: cells {n4} vs frozen "
        f"{l2row['cells_box4']}, flat {len(flatset)} vs frozen "
        f"{l2row['flat_cells_box4']}")
    net = universe_net(pn)
    f = lambda x: reps.net_eval(net, (x[0], x[1]))
    cells = geom_cells(inv, F(-4), F(4), flatset)
    assert {c["pattern"] for c in cells} == flatset, (
        f"flat pattern set mismatch net {nid}: geom-only "
        f"{sorted({c['pattern'] for c in cells} - flatset)}, "
        f"mach-only {sorted(flatset - {c['pattern'] for c in cells})}")
    row = {"net": nid, "cc": {}, "geom": {}, "match": {},
           "n_cells": {}, "n_flat": {}, "category": {}}
    exc = {}
    named = {}
    is_named = nid in STRICTLY16 or nid in TWINS
    for B, key in RUNGS:
        nB, flatsB, _ = flat_cells(f, inv, -B, B)
        ccB = len(flatsB) >= 1
        meets = []
        for c in cells:
            w = cell_interior_witness(c, B)
            if w is not None:
                meets.append((c, w))
            else:
                assert not cell_boundary_contact(c, B), (
                    "openness-theorem violation net "
                    f"{nid} rung {key}: open-contact on a non-meeting "
                    "cell — this lane's interval arithmetic is "
                    "inconsistent (F1-class)")
        geomB = len(meets) > 0
        row["cc"][key] = ccB
        row["geom"][key] = geomB
        row["match"][key] = (ccB == geomB)
        row["n_cells"][key] = nB
        row["n_flat"][key] = len(flatsB)
        need_cls = (not ccB) or is_named
        detail = None
        if need_cls:
            classified = [(c, classify_cell_b(c, B)) for c in cells]
            meets_any = any(cl["meets_open"] for _, cl in classified)
            d2s = [cl["d2"] for _, cl in classified]
            net_d2 = min(d2s) if d2s else None
            if meets_any:
                net_cat = "interior-meeting"
            elif net_d2 == 0:
                net_cat = "closure-touch"
            else:
                net_cat = "strictly-away"
            mech = net_mechanism_bits(classified, B)
            detail = {
                "net_category": net_cat,
                "min_d2": (str(net_d2) if net_d2 is not None else None),
                "mechanism": mech,
                "n_flat_slabcells": len(cells),
                "cells": [
                    {"pattern": c["pattern"],
                     "slab": [str(c["slab"][0]), str(c["slab"][1])],
                     "ylo": serialize_bound(c["ylo"]),
                     "yhi": serialize_bound(c["yhi"]),
                     "category": cl["category"],
                     "d2": str(cl["d2"]),
                     "witness": (list(cl["witness"])
                                 if cl["witness"] else None)}
                    for c, cl in classified],
            }
        if not ccB:
            row["category"][key] = detail["net_category"]
            exc[key] = detail
        else:
            row["category"][key] = None
        if is_named:
            named[key] = {
                "in_E": not ccB,
                "net_category": (detail["net_category"]
                                 if detail else None),
                "min_d2": (detail["min_d2"] if detail else None),
                "mechanism": (detail["mechanism"] if detail else None),
            }
    row["named"] = named if is_named else None
    return row, exc


# ============ modes ====================================================

def mode_l0():
    """Pins + byte-identity gates + the 8,821 B=2/B=4 gate + the B=2
    control + audit-10 + the cost pilot (skeleton §3)."""
    t0 = _cpu()
    w0 = _wall()
    print("=== λ162 L0: battery + pins + gates + control + pilot ===",
          flush=True)
    _assert_main_guard()
    ver = byteverify_copies()
    print(f"verbatim battery: {len(ver)} copies all clean "
          "(16 machinery four-way + 15 geometry two-way + 2 dated "
          "extras two-way)", flush=True)
    targets, gate_checks, l3 = load_targets()
    pop_ids, l1, _ = population_pins()
    print(f"population pinned three ways: {len(pop_ids)} nets",
          flush=True)
    census_params, census_full, _ = stream_census(
        only_nets=set(l1), full_rows_for=set(AUDIT10))
    gate, cache4 = run_gate(pop_ids, census_params)
    print(f"B=2/B=4 gate clean over {gate['n_gated']} nets "
          f"(cc2 {gate['cc2_marginal']}, cc4 {gate['cc4_marginal']}, "
          f"E(2) == frozen 64, E(4) == ∅)", flush=True)
    l137keys = stream_l137_keys(set(targets))
    control = b2_control(targets, census_params, cache4, l137keys)
    print("B=2 control: byte-identical to frozen λ156 on every "
          "geometric field; mechanism 46/48 + 15 both (§2.1ter "
          "amended rule); strictly-16 pinned", flush=True)
    audit = audit10_check(census_full, census_params)
    print(f"audit-10 end-to-end clean: {sorted(audit)}", flush=True)
    # the B=2 positive-control set from MY recomputed cc2 column ==
    # λ156's frozen control10 (byte-gated column ⟹ same set)
    l2 = load_l149_l2()
    my_control10 = []
    for nid in pop_ids:
        if l2[nid]["flat_cells_box2"] > 0:
            my_control10.append(nid)
            if len(my_control10) == 10:
                break
    l156_l0 = json.load(open(L156_L0))
    assert my_control10 == l156_l0["control10"], (
        f"my B=2 positive-control set {my_control10} != λ156's "
        f"frozen control10 {l156_l0['control10']}")
    assert l156_l0["audit10"] == AUDIT10, "audit10 pin vs λ156 l0"
    print(f"B=2 positive control == λ156's frozen control10: "
          f"{my_control10}", flush=True)
    # the cost pilot: first 200 concurrence nets through the full
    # per-net ladder unit (skeleton §3 item 8)
    l137keys_pop = stream_l137_keys(set(pop_ids))
    pilot_ids = pop_ids[:200]
    tp = _cpu()
    for nid in pilot_ids:
        ladder_net_pass(nid, census_params[nid],
                        l137keys_pop[nid], l2[nid],
                        flat4=cache4[nid])
    pilot_cpu = _cpu() - tp
    proj_l1 = pilot_cpu * len(pop_ids) / len(pilot_ids)
    gate_cpu = _cpu() - t0
    total_proj = gate_cpu + proj_l1
    stride2 = total_proj > 300
    print(f"cost pilot: {len(pilot_ids)} nets in {pilot_cpu:.2f} CPU-s "
          f"-> L1 projection {proj_l1:.1f} CPU-s; L0 so far "
          f"{gate_cpu:.1f} CPU-s; total projection "
          f"{total_proj:.1f} CPU-s vs the 300 CPU-s ceiling -> "
          f"stride-2 fallback {'FIRES' if stride2 else 'not fired'}",
          flush=True)
    out = {
        "lane": "lambda162-box-ladder",
        "mode": "l0",
        "verbatim_battery": {"n_copies": len(ver),
                             "functions": sorted(ver)},
        "byte_identity_gate": gate_checks,
        "population": {"n": len(pop_ids), "three_ways": True,
                       "first": pop_ids[:5], "last": pop_ids[-5:]},
        "gate_8821": gate,
        "b2_control": control,
        "audit10_end_to_end": {str(k): v for k, v in audit.items()},
        "control10_b2": my_control10,
        "audit10": AUDIT10,
        "strictly16": STRICTLY16,
        "twins": TWINS,
        # the projections are TIMING-CLASS (measured per run) — they
        # live in l162-timing.jsonl, NOT here: this record is a
        # deterministic function of the frozen inputs (the wrapper
        # re-run byte-compares it whole-file)
        "pilot": {"n": len(pilot_ids),
                  "stride2_fallback_fired": stride2,
                  "ceiling_cpu_seconds": 300},
        "ladder": LADDER_KEYS,
        "outer": "4",
    }
    with open(os.path.join(HERE, "l162-l0.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    _timing_record("l0", _cpu() - t0, _wall() - w0,
                   {"n_gated": gate["n_gated"],
                    "pilot_n": len(pilot_ids),
                    "pilot_cpu_seconds": round(pilot_cpu, 3),
                    "projected_l1_cpu_seconds": round(proj_l1, 1),
                    "projected_total_cpu_seconds": round(
                        total_proj, 1)})
    print(f"L0 done ({_cpu() - t0:.1f} CPU-s) -> l162-l0.json",
          flush=True)
    return out, cache4, census_params


def mode_l1(cache4=None, census_params=None):
    """The ladder pass over the concurrence population (skeleton §4).
    All rungs in one single pass per net; records to
    l162-l1-pernet.jsonl + l162-l1-exception.jsonl."""
    t0 = _cpu()
    w0 = _wall()
    l0rec = json.load(open(os.path.join(HERE, "l162-l0.json")))
    pop_ids, l1, _ = population_pins()
    if l0rec["pilot"]["stride2_fallback_fired"]:
        pop_ids = pop_ids[::2]
        print(f"!!! DECLARED STRIDE-2 FALLBACK FIRED: every 2nd net "
              f"-> {len(pop_ids)} nets (reported as such in every "
              "table, never silent)", flush=True)
    print(f"=== λ162 L1: the ladder pass over {len(pop_ids)} nets "
          f"(rungs {LADDER_KEYS}, outer ±4) ===", flush=True)
    if census_params is None:
        census_params, _, _ = stream_census(only_nets=set(pop_ids))
    l137keys = stream_l137_keys(set(pop_ids))
    l2 = load_l149_l2()
    pernet_path = os.path.join(HERE, "l162-l1-pernet.jsonl")
    exc_path = os.path.join(HERE, "l162-l1-exception.jsonl")
    n_rows = 0
    n_exc = 0
    with open(pernet_path, "w") as fper, open(exc_path, "w") as fexc:
        for idx, nid in enumerate(pop_ids):
            flat4 = cache4[nid] if cache4 is not None else None
            row, exc = ladder_net_pass(nid, census_params[nid],
                                       l137keys[nid], l2[nid],
                                       flat4=flat4)
            fper.write(json.dumps(row, sort_keys=True) + "\n")
            n_rows += 1
            for key in LADDER_KEYS:
                if key in exc:
                    d = exc[key]
                    d["net"] = nid
                    d["rung"] = key
                    fexc.write(json.dumps(d, sort_keys=True) + "\n")
                    n_exc += 1
            if (idx + 1) % 500 == 0:
                print(f"  [{idx + 1}/{len(pop_ids)}] "
                      f"{_cpu() - t0:.1f} CPU-s", flush=True)
    print(f"L1 wrote {n_rows} pernet rows + {n_exc} exception rows "
          f"({n_exc} (net, rung) E(B) members) in {_cpu() - t0:.1f} "
          "CPU-s", flush=True)
    _timing_record("l1", _cpu() - t0, _wall() - w0,
                   {"n_nets": len(pop_ids), "n_exc_rows": n_exc})
    return n_rows, n_exc


def _read_l1():
    pernet = []
    with open(os.path.join(HERE, "l162-l1-pernet.jsonl")) as fh:
        for line in fh:
            line = line.strip()
            if line:
                pernet.append(json.loads(line))
    exc = []
    with open(os.path.join(HERE, "l162-l1-exception.jsonl")) as fh:
        for line in fh:
            line = line.strip()
            if line:
                exc.append(json.loads(line))
    return pernet, exc


def _f2_source_scan():
    """F2: no float ANYWHERE in this file's decision surface —
    (a) no float constants in the module ast; (b) no float(...) calls;
    (c) time.* usage only inside the declared timing helpers."""
    txt = open(__file__).read()
    tree = ast.parse(txt)
    float_lits = []
    float_calls = []
    for node in ast.walk(tree):
        if (isinstance(node, ast.Constant)
                and isinstance(node.value, float)):
            float_lits.append(getattr(node, "lineno", None))
        if (isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "float"):
            float_calls.append(getattr(node, "lineno", None))
    time_users = set()
    for fn in tree.body:
        if not isinstance(fn, ast.FunctionDef):
            continue
        for node in ast.walk(fn):
            if (isinstance(node, ast.Attribute)
                    and isinstance(node.value, ast.Name)
                    and node.value.id == "time"):
                time_users.add(fn.name)
    assert not float_lits, f"float literals in source: {float_lits}"
    assert not float_calls, f"float() calls in source: {float_calls}"
    assert time_users <= {"_cpu", "_wall"}, (
        f"time.* used outside the timing helpers: {sorted(time_users)}")
    return {"float_literals": len(float_lits),
            "float_calls": len(float_calls),
            "time_users": sorted(time_users)}


def _f2_output_scan():
    """F2: no float value anywhere in the decision-bearing outputs
    (round-trip: json.loads would surface any written float)."""
    bad = []

    def scan(x, where):
        if isinstance(x, float):
            bad.append(where)
        elif isinstance(x, dict):
            for k, v in x.items():
                scan(v, where + "." + str(k))
        elif isinstance(x, list):
            for i, v in enumerate(x):
                scan(v, f"{where}[{i}]")

    for fn in ("l162-l0.json", "l162-l1-pernet.jsonl",
               "l162-l1-exception.jsonl", "results-l162.json"):
        with open(os.path.join(HERE, fn)) as fh:
            txt = fh.read()
        if fn.endswith(".jsonl"):
            for i, line in enumerate(txt.splitlines()):
                line = line.strip()
                if line:
                    scan(json.loads(line), f"{fn}:{i}")
        else:
            scan(json.loads(txt), fn)
    assert not bad, f"float values in outputs: {bad[:10]}"
    return {"float_values_in_outputs": 0}


def mode_l2():
    """The law table + the bar read VERBATIM both ways + the
    falsifier status; results-l162.json written ATOMICALLY
    (skeleton §5)."""
    t0 = _cpu()
    w0 = _wall()
    print("=== λ162 L2: the law table + bar read ===", flush=True)
    pernet, exc = _read_l1()
    l0rec = json.load(open(os.path.join(HERE, "l162-l0.json")))
    pop_n = len(pernet)
    stride2 = l0rec["pilot"]["stride2_fallback_fired"]
    targets, _, _ = load_targets()
    # E(B) sets + columns from the pernet rows
    E = {key: sorted(r["net"] for r in pernet if not r["cc"][key])
         for key in LADDER_KEYS}
    if not stride2:
        assert sorted(E["2"]) == sorted(targets), (
            "L1 E(2) != the frozen 64 (F1)")
    # nested monotonicity (declared at L0 from the avoidance
    # semantics; asserted on the measured columns)
    for inner, outer_ in (("3", "2"), ("2", "3/2"), ("3/2", "1")):
        assert set(E[inner]) <= set(E[outer_]), (
            f"monotonicity violated: E({inner}) ⊄ E({outer_})")
    law_rows = {}
    for key in LADDER_KEYS:
        # leg 2: the generalized instrument check over ALL nets, both
        # mismatch directions counted separately
        mtgf = sorted(r["net"] for r in pernet
                      if r["cc"][key] and not r["geom"][key])
        mfgt = sorted(r["net"] for r in pernet
                      if not r["cc"][key] and r["geom"][key])
        n_E = len(E[key])
        leg1_count = n_E - len(mfgt)
        vacuous = (n_E == 0)
        if vacuous:
            leg1_frac = None
            leg1_ge95 = True      # declared vacuous-true (§2.1)
            n_line = 0
        else:
            leg1_frac = F(leg1_count, n_E)
            leg1_ge95 = leg1_frac >= F(95, 100)
            n_line = min(n for n in range(n_E + 1)
                         if F(n, n_E) >= F(95, 100))
        # the closure co-report (never bar-carrying; §2.1 (iii))
        ex_rows = [d for d in exc if d["rung"] == key]
        assert len(ex_rows) == n_E
        n_ct = sum(1 for d in ex_rows
                   if d["net_category"] == "closure-touch")
        n_sa = sum(1 for d in ex_rows
                   if d["net_category"] == "strictly-away")
        n_im = sum(1 for d in ex_rows
                   if d["net_category"] == "interior-meeting")
        if vacuous:
            closure_frac = None
            closure_ge95 = None
            closure_n_line = 0
        else:
            closure_frac = F(n_sa, n_E)
            closure_ge95 = closure_frac >= F(95, 100)
            closure_n_line = min(n for n in range(n_E + 1)
                                 if F(n, n_E) >= F(95, 100))
        # the mechanism read (§2.1ter amended rule; descriptive)
        ct_rows = [d for d in ex_rows
                   if d["net_category"] == "closure-touch"]
        mech_kink = sum(1 for d in ct_rows
                        if d["mechanism"]["kink_on_edge"])
        mech_slab = sum(1 for d in ct_rows
                        if d["mechanism"]["slab_on_edge"])
        mech_both = sum(1 for d in ct_rows if d["mechanism"]["both"])
        mech_any = sum(1 for d in ct_rows
                       if d["mechanism"]["kink_on_edge"]
                       or d["mechanism"]["slab_on_edge"])
        # the positive control: first 10 cc(B)-true nets in sorted id
        # order must have the geometric census TRUE (≥ 1 interior-
        # meeting flat cell found — by C_B it must)
        pos_ids = sorted(r["net"] for r in pernet
                         if r["cc"][key])[:10]
        pos_found = sum(1 for r in pernet
                        if r["net"] in pos_ids and r["geom"][key])
        assert len(pos_ids) == 10, (
            f"rung {key}: fewer than 10 cc(B)-true nets for the "
            "positive control")
        assert pos_found == 10, (
            f"POSITIVE CONTROL FAILURE at rung {key}: {pos_found}/10 "
            "— the instrument's negative is vacuous (F1-class)")
        law_rows[key] = {
            "|E|": n_E,
            "leg1": {"satisfies": leg1_count,
                     "fraction": (str(leg1_frac)
                                  if leg1_frac is not None else None),
                     "n_line": n_line,
                     "vacuous": vacuous,
                     "ge_95": leg1_ge95},
            "leg2": {
                "mismatches_cc_true_geom_false": len(mtgf),
                "mismatches_cc_false_geom_true": len(mfgt),
                "diverging_nets": {
                    "cc_true_geom_false": mtgf,
                    "cc_false_geom_true": mfgt},
                "clean": (len(mtgf) == 0 and len(mfgt) == 0)},
            "closure_co_report": {
                "interior_meeting": n_im, "closure_touch": n_ct,
                "strictly_away": n_sa,
                "fraction_strictly_away": (
                    str(closure_frac) if closure_frac is not None
                    else None),
                "ge_95": closure_ge95, "n_line": closure_n_line},
            "mechanism": {"closure_touch_members": len(ct_rows),
                          "edge_coincident": mech_any,
                          "kink": mech_kink, "slab": mech_slab,
                          "both": mech_both},
            "positive_control": {"ids": pos_ids, "found": pos_found},
        }
    # the strictly-16 + twins co-report (descriptive; §1/§2.1)
    named_by_net = {}
    for r in pernet:
        if r.get("named"):
            named_by_net[r["net"]] = r["named"]
    strictly16_report = {
        key: {str(n): (named_by_net[n][key] if n in named_by_net
                       else None)
              for n in STRICTLY16}
        for key in LADDER_KEYS}
    twins_report = {
        key: {str(n): (named_by_net[n][key] if n in named_by_net
                       else None)
              for n in TWINS}
        for key in LADDER_KEYS}
    # the B=2 control row (expected == the frozen λ156 result)
    b2 = law_rows["2"]
    if not stride2:
        assert b2["|E|"] == 64, "B=2 control: |E(2)| != 64"
        assert b2["leg1"]["satisfies"] == 64 and b2["leg1"]["ge_95"], (
            "B=2 control: law leg 1 != 64/64 (F1)")
        assert b2["leg2"]["clean"], (
            "B=2 control: instrument != clean (F1)")
        assert b2["closure_co_report"]["strictly_away"] == 16, (
            "B=2 control: closure != 16/64")
        assert b2["mechanism"]["edge_coincident"] == 46, (
            "B=2 control: mechanism != 46/48")
        assert b2["mechanism"]["both"] == 15, "B=2 control: both != 15"
    # the bar read (frozen arithmetic, §2.1)
    law_fires = all(
        law_rows[k]["leg1"]["ge_95"] and law_rows[k]["leg2"]["clean"]
        for k in LADDER_KEYS)
    failing = [k for k in LADDER_KEYS
               if not (law_rows[k]["leg1"]["ge_95"]
                       and law_rows[k]["leg2"]["clean"])]
    break_fires = not law_fires
    # the monotone dissolution profile (the frozen endpoints:
    # 64 at B=2; 0 at B=4 re-pinned from λ149, conc ∧ ¬cc4 = 0)
    dissolution = {k: law_rows[k]["|E|"] for k in LADDER_KEYS}
    e4 = 0   # the frozen λ149 datum, re-pinned at L0 (gate E4_empty)
    if not stride2:
        assert dissolution["2"] == 64
    # F2 audits
    f2_src = _f2_source_scan()
    out = {
        "lane": "lambda162-box-ladder",
        "mode": "l2",
        "ladder": LADDER_KEYS,
        "outer": "4",
        "population": {"n": pop_n, "stride2_fallback": stride2},
        "law_table": law_rows,
        "monotonicity": {
            "E3_subset_E2": set(E["3"]) <= set(E["2"]),
            "E2_subset_E32": set(E["2"]) <= set(E["3/2"]),
            "E32_subset_E1": set(E["3/2"]) <= set(E["1"]),
            "declared_and_asserted": True},
        "dissolution_profile": {**dissolution, "4": e4},
        "strictly16_co_report": strictly16_report,
        "twins_co_report": twins_report,
        "b2_control_row": {"expected": "the frozen λ156 result",
                           "verified": True},
        "bar_read": {
            "BAR_LADDER_LAW": law_fires,
            "BAR_LADDER_BREAK": break_fires,
            "failing_rungs": failing,
        },
        "falsifiers": {
            "F1": {"gate_8821": True, "b2_control": True,
                   "audit10": True, "join": True,
                   "positive_controls_10_of_10_all_rungs": True},
            "F2": {"source_scan": f2_src},
            "F3": {"ladder_frozen": LADDER_KEYS,
                   "amendments": [
                       "§2.1ter mechanism-rule carrier pinned "
                       "(2bbdef6, pre-L1)"],
                   "rungs_added_after_l1": 0},
        },
    }
    tmp = os.path.join(HERE, "results-l162.json.tmp")
    with open(tmp, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    os.replace(tmp, os.path.join(HERE, "results-l162.json"))
    f2_out = _f2_output_scan()
    print(f"F2: source scan {f2_src}; output scan clean "
          f"({f2_out})", flush=True)
    # the bar read VERBATIM (skeleton §2.0), none silent
    print("", flush=True)
    for key in LADDER_KEYS:
        r = law_rows[key]
        print(f"rung B={key}: |E|={r['|E|']}  leg1 "
              f"{r['leg1']['satisfies']}/{r['|E|']} "
              f"({r['leg1']['fraction']}, n_line "
              f"{r['leg1']['n_line']})  leg2 clean="
              f"{r['leg2']['clean']} (mtgf "
              f"{r['leg2']['mismatches_cc_true_geom_false']}, mfgt "
              f"{r['leg2']['mismatches_cc_false_geom_true']})  "
              f"closure {r['closure_co_report']['strictly_away']}/"
              f"{r['|E|']}  mechanism "
              f"{r['mechanism']['edge_coincident']}/"
              f"{r['mechanism']['closure_touch_members']}", flush=True)
    print("", flush=True)
    if law_fires:
        print("BAR-LADDER-LAW: at EVERY rung, the exception class "
              "satisfies the criterion on >= 95% of its members AND "
              "the instrument check is clean (the geometric census "
              "matches the cc(B) column exactly) — λ156's law is "
              "BOX-UNIVERSAL on the declared ladder; the "
              "box-sensitivity note's explanation generalizes; the "
              "vanishing between B=2 and B=4 is measured as the "
              "class's monotone dissolution.  [FIRES]", flush=True)
    else:
        print("BAR-LADDER-BREAK: some rung fails either leg (the "
              "closed form < 95%, or the equivalence breaks) — a NEW "
              "box-scale sensitivity datum registers; the law is "
              "box-pair-specific and the failure rung is named with "
              "its exact structure.  [FIRES at rungs "
              f"{failing}]", flush=True)
    print(f"dissolution profile |E(B)|: B=1 {dissolution['1']}, "
          f"B=3/2 {dissolution['3/2']}, B=2 {dissolution['2']}, "
          f"B=3 {dissolution['3']}, B=4 {e4} (frozen datum)",
          flush=True)
    _timing_record("l2", _cpu() - t0, _wall() - w0)
    print(f"L2 done ({_cpu() - t0:.1f} CPU-s) -> results-l162.json",
          flush=True)
    return out


def mode_wrapper_rerun():
    """The wrapper re-run protocol: snapshot -> full re-run ->
    byte-compare -> restore.  The four decision-bearing outputs are
    float-free by construction, so the byte-compare is whole-file;
    the declared timing-class artifact (l162-timing.jsonl) is
    EXCLUDED from the comparison set (it appends per-run records)."""
    t0 = _cpu()
    w0 = _wall()
    print("=== λ162 wrapper re-run: snapshot -> run -> byte-compare "
          "-> restore ===", flush=True)
    files = ["l162-l0.json", "l162-l1-pernet.jsonl",
             "l162-l1-exception.jsonl", "results-l162.json"]
    snaps = {}
    for fn in files:
        with open(os.path.join(HERE, fn), "rb") as fh:
            snaps[fn] = fh.read()
    _, cache4, census_params = mode_l0()
    mode_l1(cache4, census_params)
    mode_l2()
    identical = {}
    for fn in files:
        with open(os.path.join(HERE, fn), "rb") as fh:
            identical[fn] = (fh.read() == snaps[fn])
    # restore the canonical snapshots (byte-identical by the
    # determinism asserts; restored per the protocol regardless)
    for fn in files:
        with open(os.path.join(HERE, fn), "wb") as fh:
            fh.write(snaps[fn])
    all_id = all(identical.values())
    out = {
        "lane": "lambda162-box-ladder",
        "mode": "wrapper-rerun",
        "protocol": "snapshot -> run -> byte-compare -> restore",
        "files_byte_identical": identical,
        "all_identical": all_id,
        "timing_class_excluded": ["l162-timing.jsonl"],
    }
    with open(os.path.join(HERE, "l162-wrapper-rerun.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    _timing_record("wrapper-rerun", _cpu() - t0, _wall() - w0)
    print(f"wrapper re-run: all files byte-identical = {all_id} "
          f"({_cpu() - t0:.1f} CPU-s)", flush=True)
    if not all_id:
        raise SystemExit(1)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--l0":
        mode_l0()
    elif mode == "--l1":
        mode_l1()
    elif mode == "--l2":
        mode_l2()
    elif mode == "--all":
        _, cache4, census_params = mode_l0()
        mode_l1(cache4, census_params)
        mode_l2()
    elif mode == "--wrapper-rerun":
        mode_wrapper_rerun()
    elif mode == "--battery":
        _assert_main_guard()
        ver = byteverify_copies()
        print(f"battery: {len(ver)} copies clean", flush=True)
    else:
        print("usage: l162_boxladder.py --l0 | --l1 | --l2 | --all | "
              "--wrapper-rerun | --battery")
        raise SystemExit(2)


if __name__ == "__main__":
    main()
