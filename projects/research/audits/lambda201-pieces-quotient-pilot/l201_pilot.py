#!/usr/bin/env python3
"""λ201 (unit 217) — W15-A PIECES-QUOTIENT-VALIDATION · THE PILOT ONLY.

PREREGISTRATION: report.md in this directory (frozen at commit e0b8002,
BEFORE this implementation existed; the amended register §A1 bars
transcribed VERBATIM there).  This file implements exactly that prereg:
3 fresh draws (seed 20261123, block positions 1..3, the λ181 LCG draw
machinery), the parameter-side 8-key vectors, the class lookup, the
pieces comparison (clause (a)), the coverage read (clause (b)), the
per-draw compile cost measurement, and the derived full draw count
arithmetic.  THE FULL DRAW SET IS NEVER RUN HERE (a separate lane/stage
consumes this pilot's numbers).

MACHINERY PROVENANCE (all sha256-pinned at load, the λ190/λ199 idiom;
every pin computed first-hand this session, report §5):
  - audits/lambda134-wallkey-kv/kv_probe.py   — kv_census (n_functional,
    n_walls_onbox, the kv wall lines)
  - audits/lambda127-cell-census/cellcensus.py — canon_lines /
    count_incremental / box_cons (λ127 Engine 1: c_geo at the census box,
    c_geo_walls at the certified box)
  - audits/lambda148-func-stream/l148_func_stream.py — enumerate_flats +
    build_reduced_form + dim_S (the λ112 form-from-net pipeline: the
    fresh-draw route to aff/hinges/entries)
  - audits/lambda158-piece-glue/l158_piece_glue.py — parse_stream,
    build_stream, rederive_cells, derive_structure, make_ctx,
    composite_skip, _tot (the registered compile: composite_skip(st,
    wrap=True) → phases["pieces"]["cnt"] — the exact machinery that
    produced the λ171/λ183/λ190 pieces columns); internally asserts the
    λ157 module + results pins and loads fc1/reps read-only
  - audits/lambda178-value-ladder4/l178_grid_census.py — build_params
    (the λ181 universe regeneration, freshness control only)

COPIED VERBATIM (provenance in-line; never reimplemented):
  - lcg_stream          ~ l178_grid_census.py l.94-99 (== profile.py
                         l.112-116, the pinned λ92/universe stream)
  - the 14-value draw order + v() = F(next(g) % 11 - 5)
                       ~ l178_grid_census.py l.102-121 (λ178's ONE
                         declared 11-value-grid change — λ181's machinery)
  - universe_net        ~ l178_grid_census.py l.311-320
  - f2s / psha / par_key ~ l178_grid_census.py l.179-192 (the λ105
                         parameter serialization)

EXACTNESS (F3/F1-float): exact Fractions everywhere in keys, counts,
pieces values, and bar decisions; floats ONLY in timing fields (the
declared timing-class leaves for the wrapper).  f226537
never-structural-identity: every byte-match claim below is byte-identity
against a pinned file, never structural identity.  identity-grade ≠
cost-grade (λ190): the pieces values are COST-GRADE pipeline-phase op
counts, never piece counts of the function.

probe_pair87.py / l78-fg-p1-verify2.py NEVER imported (asserted at end).
audits/lambda200-carrier-persistence/ NEVER opened (the in-flight W15-C
lane).  exp-045 NEVER touched.
"""
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

# ---------------------------------------------------------------- sha pins
PINS = {
    "audits/lambda134-wallkey-kv/kv_probe.py":
        "7f0024026478a7f50be159439f39bdab2c01b887df66eeedab17f0827221a320",
    "audits/lambda127-cell-census/cellcensus.py":
        "18f7c247da783ab36d2b6585f7333d8b724bd5a114314e5e84c8ea20a5973e91",
    "audits/lambda148-func-stream/l148_func_stream.py":
        "72ba28241c4f972a001dad834726c47dfafd9ae6e67c5213015de6e75ae5067e",
    "audits/lambda158-piece-glue/l158_piece_glue.py":
        "8ebc0ea7ee55e255ff5bfdaf96132b7df43514e0be59df3ad3e1867b48aeccc1",
    "audits/lambda178-value-ladder4/l178_grid_census.py":
        "179f9eec6a711016116af1f7df77b0c1a8acc4a74b3ddf5dd0e55d17a73b2fbb",
    "experiments/exp-028-hinge-expansions/run_fc1.py":
        "a1e7fffbc4d15c6336070dca001c7d9f9bb11b7c2661938ee23bcd204c8152be",
    "audits/lambda157-derive-skip/l157_derive_skip.py":
        "41ba22c0cb66cc003b52a0022f3bcc288b37ccdf17df21ddeef5cda53b393f38",
    "audits/lambda157-derive-skip/results-l157.json":
        "da0f042cf2714abef59c68b6aee03b7f52d25c1e397f7df6256303fa0bc5e651",
    "audits/lambda190-pieces-closed/results-l190.json":
        "04f57b5c04098725e3684648a8e124af23303676cb7062b24cc0ee18e950d080",
    "audits/lambda150-regime-key/results-l150.json":
        "0b4f92a5bc15f159d6cf1116cfaac015f705b4e23a20ac203c2541aaa08bb1ff",
    "audits/lambda112-bytes-sc1-census/results-l112.json":
        "c47864c778a97f1739d5c706ffcb3fc86f42d1c3a7515c94769c5b09915d1105",
    "audits/lambda115-point-location/results-pointloc.json":
        "b5efb6878da324c28a9544b54010a1ed46c231c0ea28cdd38d991f457d85a583",
    "audits/lambda135-s-form/results-l135.json":
        "24f6b6fbf1bc69e8bca2c7677b593bf9170839b36221dfcb94bbdd09454ab1f4",
    "audits/lambda105-census-base-rate/census-records.jsonl":
        "8b45c6258a9015c0938b949309a880c8a5b59de7db6f7fd7fd4fdcca69626fdd",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


PINS_VERIFIED = {}
for _p, _pin in PINS.items():
    _got = sha256_file(os.path.join(ROOT, _p))
    assert _got == _pin, f"SHA PIN FAIL {_p}: got {_got} want {_pin}"
    PINS_VERIFIED[_p] = _got


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


kv = _load("kv_l134", os.path.join(ROOT, "audits", "lambda134-wallkey-kv",
                                   "kv_probe.py"))
cc = _load("cc_l127", os.path.join(ROOT, "audits", "lambda127-cell-census",
                                   "cellcensus.py"))
l148 = _load("l148", os.path.join(ROOT, "audits", "lambda148-func-stream",
                                  "l148_func_stream.py"))
l158 = _load("l158", os.path.join(ROOT, "audits", "lambda158-piece-glue",
                                 "l158_piece_glue.py"))
l178 = _load("l178", os.path.join(ROOT, "audits", "lambda178-value-ladder4",
                                  "l178_grid_census.py"))

reps = l158.reps          # == fc1.reps (transitively pinned at l158 load)
R112 = l158.R112          # the frozen λ112 records (anchor control only)
L158_fc1 = l158.fc1        # random_net for the 28 cohort anchors

with open(os.path.join(ROOT, "audits", "lambda190-pieces-closed",
                       "results-l190.json")) as fh:
    L190 = json.load(fh)
with open(os.path.join(ROOT, "audits", "lambda150-regime-key",
                       "results-l150.json")) as fh:
    L150 = json.load(fh)

CLASS_MAP = L190["t23_quotient"]["class_map"]
KEYS150 = L150["keys"]
N_DISTINCT_PIECES = len(set(v for c in CLASS_MAP
                            for v in c["pieces_values"]))
assert len(CLASS_MAP) == 23, "the frozen class map must carry 23 classes"
assert N_DISTINCT_PIECES == 9, "the frozen image must be 9 distinct values"

# λ190 ORIG8 (l.114-123) — the frozen 8-key vector definition, VERBATIM
ORIG8 = [
    ("n_functional", "n_functional"),
    ("W", "sec_n_walls_l126"),
    ("supp", "supp"),
    ("c_geo", "c_geo"),
    ("n_walls_onbox", "n_walls_onbox_kv"),
    ("n_cells", "sec_n_cells_l115"),
    ("derived_cells", "sec_derived_cells_l135"),
    ("c_geo_walls", "sec_c_geo_walls_l127"),
]
ORIG8_NAMES = [n for n, _ in ORIG8]
ORIG8_FIELDS = [f for _, f in ORIG8]

FRESH_SEED = 20261123            # pinned at freeze (report §4.2)
N_DRAWS = 3                      # the pilot's registered draw count
CEILING_CPU_S = 60.0             # the pilot's ≤ 1 CPU-min registered-run bar
FULL_CEILING_CPU_S = 600.0       # the full run's ≤ 10 CPU-min frame
PREREG_COMMIT = "e0b8002"

DATE_STAMP = subprocess.run(["date"], capture_output=True,
                            text=True).stdout.strip()

SMOKE = ("smoke" in sys.argv)
RERUN = os.environ.get("L201_RERUN") == "1"
OUT_NAME = os.environ.get("L201_OUT", "results-l201.json")
LEDGER_NAME = os.environ.get("L201_LEDGER", "l201-cost.jsonl")

CPU0 = time.process_time()
WALL0 = time.time()


def ledger(stage, cpu_s, wall_s, notes=""):
    rec = {"stage": stage, "cpu_s": round(cpu_s, 6),
           "wall_s": round(wall_s, 6), "notes": notes,
           "date_stamp": DATE_STAMP}
    with open(os.path.join(HERE, LEDGER_NAME), "a") as fh:
        fh.write(json.dumps(rec, sort_keys=True) + "\n")


# ------------------------------------------------ copied VERBATIM (λ178)
def lcg_stream(seed):
    """l178_grid_census.py l.94-99, verbatim (profile.py l.112-116)."""
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def draw_params(g):
    """The λ181 draw machinery's per-net body — l178_grid_census.py
    l.109-120 VERBATIM (λ178's declared 11-value-grid change, report
    §3): 14 values in the pinned order, v = F(next(g) % 11 - 5)."""
    def v():
        return F(next(g) % 11 - 5)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return (W1, b1, W2, b2, outw)


def universe_net(params_n):
    """l178_grid_census.py l.311-320, verbatim — the [2,2,2,1] Net
    construction matching fc1.random_net's layer layout."""
    W1, b1, W2, b2, outw = params_n
    return reps.rp.Net([2, 2, 2, 1], [
        ([[F(W1[0][0]), F(W1[0][1])], [F(W1[1][0]), F(W1[1][1])]],
         [F(b1[0]), F(b1[1])]),
        ([[F(W2[0][0]), F(W2[0][1])], [F(W2[1][0]), F(W2[1][1])]],
         [F(b2[0]), F(b2[1])]),
        ([[F(outw[0]), F(outw[1])]], [F(0)]),
    ])


def f2s(x):
    """l178_grid_census.py l.179-180, verbatim."""
    return str(F(x))


def psha(obj):
    """l178_grid_census.py l.183-185, verbatim."""
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def par_key_of(params_n):
    """l178_grid_census.py l.188-192, verbatim (the λ105 serialization)
    — unpacked to the (W1, b1, W2, b2, outw) parameter format."""
    W1, b1, W2, b2, outw = params_n
    return psha([[[f2s(x) for x in r] for r in W1], [f2s(x) for x in b1],
                 [[f2s(x) for x in r] for r in W2], [f2s(x) for x in b2],
                 [f2s(x) for x in outw]])


def params_str(params_n):
    """The census parameter-string format (l178 census_net's rec)."""
    W1, b1, W2, b2, outw = params_n
    return [[[f2s(x) for x in r] for r in W1], [f2s(x) for x in b1],
            [[f2s(x) for x in r] for r in W2], [f2s(x) for x in b2],
            [f2s(x) for x in outw]]


def flat14(pstr):
    """Flatten the nested parameter-string format to the 14-string tuple
    (the freshness-control identity key; W1(4), b1(2), W2(4), b2(2),
    outw(2))."""
    W1, b1, W2, b2, outw = pstr
    return (tuple(W1[0]), tuple(W1[1]), tuple(b1),
            tuple(W2[0]), tuple(W2[1]), tuple(b2), tuple(outw))


def params_of_net(net):
    """λ150 l282-292, verbatim — the [W1,b1,W2,b2,outw] string format
    from a Net object (kv_census coerces F() itself)."""
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    out, _ = net.layers[2]
    return [[[str(x) for x in row] for row in W1],
            [str(x) for x in b1],
            [[str(x) for x in row] for row in W2],
            [str(x) for x in b2],
            [str(x) for x in out[0]]]


# ------------------------------------------------------- the per-draw probe
def probe_net(nid, net, pstr, rec112=None):
    """The full per-draw pipeline (report §4.1).  rec112 set ⇒ the
    anchor route (F1b: the form's serialized stream byte-compared against
    the frozen λ112 record's own stream via l158.build_stream).  Every
    stage timed (process_time); machinery failures captured as the
    draw's failure class (report §4.4) — never silent."""
    rec = {"nid": nid, "status": None, "fail_stage": None, "fail": None,
           "stages_cpu_s": {}, "keys": None, "pieces": None,
           "class_match": None, "class_pieces_values": None,
           "pieces_consistent": None, "M": None, "extra": {}}
    t_cpu = {}

    def stage(name):
        t_cpu[name] = time.process_time()

    def endstage(name):
        rec["stages_cpu_s"][name] = round(
            time.process_time() - t_cpu[name], 6)

    # -- 1. kv_census (n_functional, n_walls_onbox, the kv wall lines)
    stage("kv_census")
    try:
        kvr = kv.kv_census(pstr)
    except AssertionError as e:
        rec.update(status="kv_fail", fail_stage="kv_census", fail=str(e))
        endstage("kv_census")
        return rec
    endstage("kv_census")
    # -- 2. c_geo at the census box over the kv on-box walls (λ150 route)
    stage("c_geo")
    try:
        kv_lines, _skip = cc.canon_lines(list(kvr["walls"]))
        c_geo = int(cc.count_incremental(kv_lines, cc.box_cons(F(4))))
    except AssertionError as e:
        rec.update(status="cgeo_fail", fail_stage="c_geo", fail=str(e))
        endstage("c_geo")
        return rec
    endstage("c_geo")
    # -- 3. the build (certified box M + the rep wall list)
    stage("build")
    try:
        rep = reps.build(net)
    except AssertionError as e:
        rec.update(status="build_fail", fail_stage="build", fail=str(e))
        endstage("build")
        return rec
    M = rep["M"]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    rec["M"] = str(M)
    endstage("build")
    # -- 4. the SC1 form from the net (the λ112 pipeline via λ148)
    stage("form")
    try:
        flats = l148.enumerate_flats(walls, M)
        brf = l148.build_reduced_form(net, nid, walls, M)
        if brf.get("kill"):
            rec.update(status="form_kill", fail_stage="form",
                       fail=json.dumps(brf["kill"], sort_keys=True,
                                       default=str))
            endstage("form")
            return rec
    except AssertionError as e:
        rec.update(status="form_fail", fail_stage="form", fail=str(e))
        endstage("form")
        return rec
    endstage("form")
    # -- 5. the stream (serialization -> parse round trip, λ157)
    stage("stream")
    try:
        st = l158.parse_stream(brf["s"])
        if rec112 is not None:
            # F1b (anchor route): my form's serialized stream must be
            # BYTE-EQUAL the frozen record's own stream (rebuilt by the
            # frozen machinery from the frozen record + my rep walls;
            # build_stream's internal asserts re-verify the frozen
            # record's anchors — bytes_SC1, flat points, k>=4 guard).
            srec = l158.build_stream(nid, rec112, walls, M)
            rec["extra"]["f1b_stream_byte_equal"] = bool(
                srec["s"] == brf["s"])
    except AssertionError as e:
        rec.update(status="stream_fail", fail_stage="stream", fail=str(e))
        endstage("stream")
        return rec
    endstage("stream")
    supp_hinges = sum(1 for h in st["hinges"] if h != 0)
    supp = supp_hinges + len(flats)
    W = len(st["walls"])
    # -- 6. n_cells (λ115's own route) + derived_cells (λ135's own route)
    stage("cells")
    try:
        cells115, M115 = l158.rederive_cells(net)
        n_cells = len(cells115)
        dstruct, _g135, _f135, _ncombos = l158.derive_structure(st)
        derived_cells = len(dstruct["cells"])
        _dim, ncell_dimS, _nedge = l148.dim_S(walls, l148.box_cons(M))
        assert str(M115) == str(M), "λ115 box != certified box"
    except AssertionError as e:
        rec.update(status="cells_fail", fail_stage="cells", fail=str(e))
        endstage("cells")
        return rec
    endstage("cells")
    # -- 7. c_geo_walls at the certified box (λ127 calibrate route)
    stage("c_geo_walls")
    try:
        wl, _skip2 = cc.canon_lines(walls)
        c_geo_walls = int(cc.count_incremental(wl, cc.box_cons(M)))
    except AssertionError as e:
        rec.update(status="cgeowalls_fail", fail_stage="c_geo_walls",
                   fail=str(e))
        endstage("c_geo_walls")
        return rec
    endstage("c_geo_walls")
    # -- 8. the keys (the frozen ORIG8 order)
    rec["keys"] = {
        "n_functional": kvr["n_functional"],
        "W": W,
        "supp": supp,
        "c_geo": c_geo,
        "n_walls_onbox": kvr["n_walls_onbox"],
        "n_cells": n_cells,
        "derived_cells": derived_cells,
        "c_geo_walls": c_geo_walls,
    }
    rec["extra"].update({
        "supp_hinges": supp_hinges, "n_flats": len(flats),
        "delta": brf["delta"], "dim_S": brf["dim_S"],
        "ncell_dimS_control": ncell_dimS,
        "dimS_vs_derived_cells_equal": ncell_dimS == derived_cells,
    })
    # -- 9. THE COMPILE (λ158 composite_skip, the registered machinery)
    stage("compile")
    try:
        l158.CTX_PLAIN = l158.make_ctx(st)
        comp = l158.composite_skip(st, wrap=True)
        pieces_val = int(l158._tot(comp["phases"]["pieces"]["cnt"]))
    except AssertionError as e:
        rec.update(status="compile_fail", fail_stage="compile", fail=str(e))
        endstage("compile")
        return rec
    endstage("compile")
    rec["pieces"] = pieces_val
    # -- 10. the class lookup + the pieces comparison (clause (a))
    kv8 = [rec["keys"][n] for n in ORIG8_NAMES]
    matched = None
    for c in CLASS_MAP:
        if kv8 == c["class_vector"]:
            matched = c
            break
    if matched is not None:
        rec["class_match"] = matched["class_vector"]
        rec["class_pieces_values"] = matched["pieces_values"]
        rec["pieces_consistent"] = pieces_val in matched["pieces_values"]
    rec["status"] = "ok"
    return rec


# ------------------------------------------------------------- F1 battery
def f1a_classmap_vs_l150():
    """F1a: the 23 frozen class vectors byte-match the λ150 keys for
    every member net (pure JSON; f226537: byte-identity, never
    structural)."""
    bad = []
    for c in CLASS_MAP:
        for n in c["nets"]:
            got = [KEYS150[n][f] for f in ORIG8_FIELDS]
            if got != c["class_vector"]:
                bad.append({"net": n, "got": got,
                            "want": c["class_vector"]})
    return {"n_classes": len(CLASS_MAP),
            "n_member_nets": sum(len(c["nets"]) for c in CLASS_MAP),
            "n_distinct_pieces_values": N_DISTINCT_PIECES,
            "mismatches": bad, "pass": not bad}


def anchor_probe(k):
    """F1b/c/d on one cohort anchor: the form route byte-matches the
    frozen λ112 stream; the keys byte-match λ150; the compile reproduces
    the frozen class pieces value (the clause-(a) statistic exercised
    end-to-end, control-only, non-fresh data)."""
    nid = "rand%02d" % k
    out = {"nid": nid, "checks": {}, "pass": True}
    net, pstr = None, None
    net, _pars = L158_fc1.random_net(k)
    pstr = params_of_net(net)
    want_class = None
    for c in CLASS_MAP:
        if nid in c["nets"]:
            want_class = c
            break
    assert want_class is not None, f"{nid} not in the frozen class map"
    t0 = time.process_time()
    rec = probe_net(nid, net, pstr, rec112=R112[nid])
    out["cpu_s"] = round(time.process_time() - t0, 6)
    out["probe"] = rec
    if rec["status"] != "ok":
        out["pass"] = False
        out["checks"]["probe_status"] = rec["status"]
        return out
    # F1b: the form route's stream byte-equality (byte-identity claim)
    out["checks"]["f1b_stream_byte_equal"] = \
        bool(rec["extra"].get("f1b_stream_byte_equal"))
    # F1c: the keys route byte-matches the frozen λ150 keys
    got_keys = [rec["keys"][n] for n in ORIG8_NAMES]
    want_keys = [KEYS150[nid][f] for f in ORIG8_FIELDS]
    out["checks"]["f1c_keys_byte_equal"] = bool(got_keys == want_keys)
    out["checks"]["keys_got"] = got_keys
    # F1d: the compile reproduces the frozen class pieces value
    want_pieces = want_class["pieces_values"]
    out["checks"]["f1d_pieces_value"] = rec["pieces"]
    out["checks"]["f1d_want_class_values"] = want_pieces
    out["checks"]["f1d_pieces_in_class_values"] = \
        bool(rec["pieces"] in want_pieces)
    # the end-to-end clause-(a) statistic on the anchor (control-only):
    rec["class_match"] = want_class["class_vector"]
    rec["class_pieces_values"] = want_pieces
    rec["pieces_consistent"] = rec["pieces"] in want_pieces
    out["pass"] = all([
        out["checks"]["f1b_stream_byte_equal"],
        out["checks"]["f1c_keys_byte_equal"],
        out["checks"]["f1d_pieces_in_class_values"],
    ])
    return out


def freshness_control(draw_pstrs):
    """F1e: the 3 fresh draws' parameter tuples must be outside EVERY
    frozen parameter population: (i) the λ181 machinery's own frozen
    10,000-net universe (regenerated VERBATIM from the pinned seed
    20261120 stream via l178.build_params — read-only); (ii) the λ105
    census universe (census-records.jsonl, the old-grid 10,000); (iii)
    the 28 cohort nets (random_net).  Byte-tuple identity (f226537)."""
    out = {"collisions": [], "pass": True}
    t0 = time.process_time()
    # (i) the λ181 grid11 universe — the pinned machinery's own stream
    universe = l178.build_params()
    grid11_set = set()
    for pn in universe:
        W1, b1, W2, b2, outw = pn
        grid11_set.add((tuple(f2s(x) for x in W1[0]),
                        tuple(f2s(x) for x in W1[1]),
                        tuple(f2s(x) for x in b1),
                        tuple(f2s(x) for x in W2[0]),
                        tuple(f2s(x) for x in W2[1]),
                        tuple(f2s(x) for x in b2),
                        tuple(f2s(x) for x in outw)))
    out["n_grid11_universe"] = len(grid11_set)
    # (ii) the λ105 census universe (read-only, pinned sha)
    l105_set = set()
    with open(os.path.join(ROOT, "audits", "lambda105-census-base-rate",
                           "census-records.jsonl")) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            l105_set.add(flat14(r["params"]))
    out["n_l105_universe"] = len(l105_set)
    # (iii) the 28 cohort nets
    cohort_set = set()
    for k in [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
              16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]:
        net, _pars = L158_fc1.random_net(k)
        cohort_set.add(flat14(params_of_net(net)))
    out["n_cohort"] = len(cohort_set)
    # the draws
    seen = set()
    for i, ps in enumerate(draw_pstrs):
        t = flat14(ps)
        hits = []
        if t in grid11_set:
            hits.append("grid11_universe")
        if t in l105_set:
            hits.append("l105_universe")
        if t in cohort_set:
            hits.append("cohort28")
        if t in seen:
            hits.append("self_duplicate")
        seen.add(t)
        if hits:
            out["collisions"].append({"draw": i + 1, "in": hits})
    out["pass"] = not out["collisions"]
    out["cpu_s"] = round(time.process_time() - t0, 6)
    return out


# ------------------------------------------------------------------ main
def draw_the_three():
    """The pinned fresh seed block: positions 1..3 of
    lcg_stream(20261123) under the λ181 draw machinery."""
    g = lcg_stream(FRESH_SEED)
    draws = []
    for i in range(N_DRAWS):
        pn = draw_params(g)
        draws.append(pn)
    return draws


def main():
    print(f"λ201 pilot probe — date stamp: {DATE_STAMP}", flush=True)
    print(f"pins verified: {len(PINS)}/{len(PINS)}", flush=True)

    # ---- F1a (pure JSON)
    f1a = f1a_classmap_vs_l150()
    print(f"F1a class-map vs L150 keys: "
          f"{'PASS' if f1a['pass'] else 'FAIL'} "
          f"({f1a['n_classes']} classes, {f1a['n_member_nets']} member "
          f"nets, {f1a['n_distinct_pieces_values']} distinct pieces "
          f"values)", flush=True)
    assert f1a["pass"], "F1a KILL"

    # ---- the fresh seed block (drawn ONCE; positional)
    t0 = time.process_time()
    draws = draw_the_three()
    draw_pstrs = [params_str(pn) for pn in draws]
    draw_parkeys = [par_key_of(pn) for pn in draws]
    print(f"fresh block drawn: seed {FRESH_SEED}, positions 1.."
          f"{N_DRAWS} ({time.process_time() - t0:.3f} s)", flush=True)

    # ---- F1e freshness (L0 control; ledgered separately)
    f1e = freshness_control(draw_pstrs)
    print(f"F1e freshness: {'PASS' if f1e['pass'] else 'COLLISIONS'} "
          f"(grid11 {f1e['n_grid11_universe']}, l105 "
          f"{f1e['n_l105_universe']}, cohort {f1e['n_cohort']}; "
          f"{f1e['cpu_s']} s)", flush=True)
    ledger("L0_freshness", f1e["cpu_s"], 0.0,
           "the 3 draws vs grid11/l105/cohort byte-tuple identity")

    if SMOKE:
        a = anchor_probe(2)
        print("SMOKE rand02:", json.dumps(
            {k: v for k, v in a["checks"].items()
             if k != "keys_got"}, sort_keys=True), flush=True)
        print("SMOKE rand02 probe status:", a["probe"]["status"],
              "pieces:", a["probe"]["pieces"], flush=True)
        assert a["pass"], "SMOKE FAIL"
        print("SMOKE PASS", flush=True)
        return

    # ---- F1b/c/d anchors (L0 control; ledgered separately)
    anchors = {}
    for k in (2, 14):
        t1 = time.process_time()
        a = anchor_probe(k)
        a["cpu_s"] = round(a.get("cpu_s", 0.0), 6)
        anchors[a["nid"]] = a
        print(f"anchor {a['nid']}: "
              f"{'PASS' if a['pass'] else 'FAIL'} "
              f"(stream_byte_equal="
              f"{a['checks'].get('f1b_stream_byte_equal')}, keys_byte_"
              f"equal={a['checks'].get('f1c_keys_byte_equal')}, pieces="
              f"{a['checks'].get('f1d_pieces_value')} in "
              f"{a['checks'].get('f1d_want_class_values')})", flush=True)
        assert a["pass"], f"anchor {a['nid']} KILL"
        ledger(f"L0_anchor_{a['nid']}", a["cpu_s"], 0.0,
               "F1b/c/d: form stream byte-equal; keys byte-equal; "
               "compile == frozen class value")
    f1_anchors_pass = all(a["pass"] for a in anchors.values())

    # ---- THE REGISTERED RUN: the 3 fresh draws (≤ 60 CPU-s ceiling;
    #      the TRAP clause: if the budget would blow, STOP + record)
    draw_recs = []
    reg_cpu0 = time.process_time()
    for i, pn in enumerate(draws):
        pstr = draw_pstrs[i]
        net = universe_net(pn)
        nid = f"fresh{FRESH_SEED}#{i + 1}"
        t2 = time.process_time()
        rec = probe_net(nid, net, pstr)
        c_i = time.process_time() - t2
        rec["position"] = i + 1
        rec["seed"] = FRESH_SEED
        rec["params"] = pstr
        rec["par_key"] = draw_parkeys[i]
        rec["draw_cpu_s"] = round(c_i, 6)
        draw_recs.append(rec)
        print(f"draw {i + 1}: status={rec['status']} "
              f"keys={rec['keys']} pieces={rec['pieces']} "
              f"match={rec['class_match']} "
              f"consistent={rec['pieces_consistent']} "
              f"cpu={c_i:.3f}s", flush=True)
        ledger(f"draw_{i + 1}", c_i, 0.0,
               f"status={rec['status']} "
               f"pieces={rec['pieces']} "
               f"match={'yes' if rec['class_match'] else 'no'}")
        if (time.process_time() - reg_cpu0) > CEILING_CPU_S:
            print(f"TRAP: the registered-run budget exceeded after "
                  f"draw {i + 1} — STOPPING (the conditional "
                  f"re-adjudication idiom; the measured cost recorded)",
                  flush=True)
            break
    reg_cpu = time.process_time() - reg_cpu0
    print(f"registered run: {len(draw_recs)} draws, {reg_cpu:.3f} CPU-s "
          f"(ceiling {CEILING_CPU_S})", flush=True)

    # ---- the derived full draw count (report §4.5, frozen arithmetic)
    per_draw = [r["draw_cpu_s"] for r in draw_recs]
    c_max = max(per_draw) if per_draw else None
    c_mean = (sum(per_draw) / len(per_draw)) if per_draw else None
    n_full = int(FULL_CEILING_CPU_S // c_max) if c_max else None
    n_mean = int(FULL_CEILING_CPU_S // c_mean) if c_mean else None
    n_wrap = int(FULL_CEILING_CPU_S // (2 * c_max)) if c_max else None
    arithmetic = (
        f"N_full = floor({int(FULL_CEILING_CPU_S)} CPU-s / c_max) = "
        f"floor({int(FULL_CEILING_CPU_S)} / {c_max}) = {n_full} draws; "
        f"c_max = max per-draw CPU over the {len(per_draw)} pilot draws "
        f"{per_draw}; co-reported N_mean = floor({int(FULL_CEILING_CPU_S)}"
        f" / {c_mean:.6f}) = {n_mean}; wrapper-inclusive guidance "
        f"N_wrap = floor({int(FULL_CEILING_CPU_S)} / (2*{c_max})) = "
        f"{n_wrap} for a full-run lane whose wrapper re-run must fit the "
        f"same 10-CPU-min ceiling.")

    # ---- the bar reads (mechanical, exact integers)
    ok_draws = [r for r in draw_recs if r["status"] == "ok"]
    failed = [r for r in draw_recs if r["status"] != "ok"]
    matched = [r for r in ok_draws if r["class_match"] is not None]
    unmatched = [r for r in ok_draws if r["class_match"] is None]
    mismatches = [r for r in matched if not r["pieces_consistent"]]
    falsifier_class = [
        {"nid": r["nid"], "class": r["class_match"], "fail": r["fail"]}
        for r in failed if r["class_match"] is not None]
    clause_a = {
        "n_draws_run": len(draw_recs),
        "n_ok": len(ok_draws),
        "n_matched": len(matched),
        "n_mismatches": len(mismatches),
        "read": (
            "0 mismatches over 0 matched draws at the 3-draw sample — "
            "the clause's statistic is PRODUCIBLE (the anchor control "
            "exercised the exact match->compile->compare statistic "
            "end-to-end) and its 0-mismatch branch reads "
            "vacuously-clean at this size; the coverage clause carries "
            "the informative load" if not matched and not mismatches
            else ("CONSISTENT at the pilot sample: 0 mismatches over "
                  f"{len(matched)} matched draws" if not mismatches
                  else f"FALSIFIED at the pilot sample: "
                  f"{len(mismatches)} mismatch(es)")),
    }
    clause_b = {
        "n_draws_run": len(draw_recs),
        "n_ok": len(ok_draws),
        "n_in_no_frozen_class": len(unmatched),
        "n_failed_excluded": len(failed),
        "failed_classes": [
            {"nid": r["nid"], "stage": r["fail_stage"],
             "status": r["status"]} for r in failed],
        "read": (
            f"{len(unmatched)} fresh draw(s) land in NO frozen class ⇒ "
            "new key-vector classes exist at the 3-draw sample "
            "(report-only disposition, informative either way, never a "
            "failure)" if unmatched else
            "0 fresh draws outside the frozen classes at the sample — "
            "the 23 classes cover the 3-draw sample"),
    }

    # ---- the results record (atomic write; wrapper-ready)
    results = {
        "lane": "lambda201", "unit": 217,
        "prereg_commit": PREREG_COMMIT,
        "mode": "rerun" if RERUN else "registered-pilot",
        "date_stamp": DATE_STAMP,
        "pins_verified": PINS_VERIFIED,
        "orig8_order": ORIG8_NAMES,
        "frozen_class_map_digest": {
            "n_classes": len(CLASS_MAP),
            "n_distinct_pieces_values": N_DISTINCT_PIECES,
            "class_vectors": [c["class_vector"] for c in CLASS_MAP],
            "pieces_values": [c["pieces_values"] for c in CLASS_MAP],
        },
        "seed_block": {
            "seed": FRESH_SEED, "positions": list(range(1, N_DRAWS + 1)),
            "machinery": ("lcg_stream + the 14-value draw order "
                          "(l178_grid_census.py l.94-121, the λ181 "
                          "machinery; v = F(next(g) % 11 - 5))"),
            "block_note": ("seed 20261123 verified unused repo-wide at "
                           "freeze (report §4.2)"),
        },
        "f1": {
            "f1a_classmap_vs_l150": f1a,
            "f1e_freshness": f1e,
            "anchors_pass": bool(f1_anchors_pass),
            "anchors": anchors,
        },
        "draws": draw_recs,
        "cost": {
            "per_draw_cpu_s": per_draw,
            "c_max": c_max, "c_mean": round(c_mean, 6) if c_mean else None,
            "registered_run_cpu_s": round(reg_cpu, 6),
            "ceiling_cpu_s": CEILING_CPU_S,
            "budget_stop_fired": len(draw_recs) < N_DRAWS,
        },
        "derived_full_draw_count": {
            "N_full": n_full, "N_mean": n_mean, "N_wrap": n_wrap,
            "arithmetic": arithmetic,
            "frame": ("the FULL run's ≤ 10 CPU-min = 600 CPU-s; the "
                      "derivation is the pilot's registered deliverable "
                      "— the freeze decision belongs to the full-run "
                      "lane's firing prompt"),
        },
        "bars": {"clause_a": clause_a, "clause_b": clause_b,
                 "falsifier_class_events": falsifier_class},
        "cpu_seconds": round(time.process_time() - CPU0, 6),
        "wallclock_s": round(time.time() - WALL0, 6),
    }
    out_path = os.path.join(HERE, OUT_NAME)
    tmp = out_path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
    os.replace(tmp, out_path)
    print(f"wrote {out_path}", flush=True)
    print(f"clause (a): {clause_a['read']}", flush=True)
    print(f"clause (b): {clause_b['read']}", flush=True)
    print(f"derived full draw count: {arithmetic}", flush=True)
    ledger("probe_all", results["cpu_seconds"], results["wallclock_s"],
           "the whole probe process (incl. L0 controls)")

    # hygiene asserts (the λ158 convention)
    assert "probe_pair87" not in sys.modules, "probe_pair87 imported!"
    assert "l78-fg-p1-verify2" not in {
        m.split(".")[0] for m in sys.modules}, "l78 verify imported!"


if __name__ == "__main__":
    main()
