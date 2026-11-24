#!/usr/bin/env python3
"""λ185 (unit 201) — C-3 COST-MINIMAL PLURALITY probe driver.

PREREGISTRATION: report.md in this directory, frozen + PUSHED at commit
521d840 BEFORE this implementation existed.  The object, the bars, the
L0 pins, F1/F2/F3, the enumeration bound, and the machinery provenance
(§5) are all binding there.  This file implements exactly that frozen
prereg.  ALL results PROVISIONAL §28.

MODES (argv[1]):
  bringup  — the 2-net bring-up smoke (recorded, honest), separate
             out-path results-l185.bringup.json;
  run      — the registered 28-net bounded enumeration, out-path
             results-l185.json;
  wrapper  — the MANDATORY machine wrapper verdict (§4): snapshot the
             registered record sha -> fresh full re-run to the ISOLATED
             out-path results-l185.wrapper.json (the registered record
             is never overwritten; the wrapper's cost ledger writes ONLY
             its own paths) -> byte-compare the two records normalized
             on timing-class fields ONLY -> verify the registered
             record byte-exact + sha unchanged (the restore check).

FROZEN OPERATIONALIZATION RECAP (all pinned at the skeleton, never
shopped here):
  * candidates: S (λ115 compiled), S' (λ135-derived), glued (λ158);
    D / L(S) / R are evaluator benchmarks, never-members by the frozen
    landscape, VERIFIED per net at the run.
  * impl-A (PRIMARY) columns: the λ158-registered instruments
    (L157's eval_S + ops counters) for S'/glued; the λ115 instruments
    (run_pointloc's eval_S + counters) for S; benchmarks via the λ115
    evaluators.  impl-B columns: run_pointloc's eval_SB over
    build_structure_B, for all three members.
  * DUAL COUNTERS on every NEW decision path (skeleton §1): the only
    new measured paths are the impl-B columns of S' and glued — both
    get a FULL CF dual pass (CNT vs site per query + value equality),
    mirroring λ115's registered pass-2 construction (rebuild the member
    struct from CF-wrapped cells, then eval_SB).  S's impl-B column is
    verified == λ115's frozen B column (list equality), whose own CF
    dual pass-2 was registered in λ115 — the agreement transfers with
    the column; recorded, never assumed silently.
  * member line set (L0 pin 3): the distinct canonicalized geometric
    lines of the member's cells' stored cons — each cons row ((a1,a2),b)
    is the line (a1,a2,-b), sign-canonicalized by exp-018's
    canonical_line, degenerate (0,0) rows excluded (the dated addendum),
    deduplicated by the scale-invariant line_norm key keeping the
    MINIMAL canonical triple per key (the deterministic pinned
    representative — recorded here because a member, unlike the region
    rep, has no first-inserted representative), the four box-edge lines
    of the net's certified box EXCLUDED, result sorted.
  * bytes_region(M) = 16*3*(pieces_M + W_M) + 2^W_M + 8, pieces_M = the
    member's own cell count (skeleton §1).
  * bytes_SC1(M) via l185_sc1_lib.build_sc1_form_member over the
    member's line set + the net's certified box; a failing solve is
    RECORDED, never forced (F1(b)).
  * byte-distinct = ANY-convention byte-count inequality (region OR
    SC1); byte-uniform = both identical; the SC1 STRING inequality is
    co-reported as strictly-finer context, never adjudicating the bars.
  * K_C(N) membership at mean grade (exact Fractions); the live bar
    additionally requires FULL per-query (mul,add,cmp) column equality
    at record grade (strict reading PRIMARY, λ170 §11.7; mean-grade
    co-reported).

MACHINERY (skeleton §5, sha-pinned at load below):
  * L158 = audits/lambda158-piece-glue/l158_piece_glue.py (importlib-
    direct; itself sha-pins λ157 which carries the copied λ115/λ135
    machinery verbatim; main-guarded, module-level execution read-only
    — re-verified this date);
  * RP = audits/lambda115-point-location/run_pointloc.py (importlib-
    direct for build_structure_B + eval_SB + eval_L/eval_R/eval_D +
    the CF instruments; main-guarded — re-verified this date);
  * LIB = l185_sc1_lib.py (the λ112 copy, this directory; provenance +
    declared adaptations in ITS header);
  * probe_pair87.py / l78-fg-p1-verify*.py NEVER imported (asserted at
    run end); exp-045 and every other lane's files never opened.

EXACTNESS: exact Fractions in every decision path; floats display-only.
nice 19, single foreground process.  ≤ 10 CPU-min all-in (bringup +
registered + wrapper), reported honestly in the record's cost ledger.
"""
import difflib
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
import traceback
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]          # exp-038
BRINGUP_NETS = [2, 15]     # rand02 (7 walls, 3 flats) + rand15 (a
                           # strictly-coarser tie net: 5 glued vs 6)

OUT_RUN = os.path.join(HERE, "results-l185.json")
OUT_BRINGUP = os.path.join(HERE, "results-l185.bringup.json")
OUT_WRAPPER = os.path.join(HERE, "results-l185.wrapper.json")
OUT_WRAPPER_VERDICT = os.path.join(HERE, "results-l185.wrapper-verdict.json")

PINS = {
    "l158_module":
        "8ebc0ea7ee55e255ff5bfdaf96132b7df43514e0be59df3ad3e1867b48aeccc1",
    "results-l158.json":
        "b471a7a30a03032475379ed5ba4f285f49c169c9986380715d7699d1b10aa906",
    "results-l112.json":
        "c47864c778a97f1739d5c706ffcb3fc86f42d1c3a7515c94769c5b09915d1105",
    "run_pointloc.py":
        "e656a362030253f3454b459e3bbbf3c08d61f5e29759363066f293293d059ef4",
    "results-pointloc.json":
        "b5efb6878da324c28a9544b54010a1ed46c231c0ea28cdd38d991f457d85a583",
    "results-l135.json":
        "24f6b6fbf1bc69e8bca2c7677b593bf9170839b36221dfcb94bbdd09454ab1f4",
    "l185_sc1_lib.py":
        "b3c8f3a8c3e0fa31c8f6dad491deaed7c9a51386a9af25568018df53f828c88f",
    "reps.py":
        "25b56075435dc402a3c11448dcf3c4c090c8a1c63671a17737c39f90cb0ff15a",
    "run_fc1.py":
        "a1e7fffbc4d15c6336070dca001c7d9f9bb11b7c2661938ee23bcd204c8152be",
}


def _sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def _pin(name, path):
    got = _sha(path)
    assert got == PINS[name], f"sha pin FAIL {name}: {got}"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---- pins verified BEFORE any machinery import -------------------------
_pin("l158_module", os.path.join(HERE, "..", "lambda158-piece-glue",
                                 "l158_piece_glue.py"))
_pin("results-l158.json", os.path.join(HERE, "..", "lambda158-piece-glue",
                                        "results-l158.json"))
_pin("results-l112.json", os.path.join(HERE, "..", "lambda112-bytes-sc1-census",
                                       "results-l112.json"))
_pin("run_pointloc.py", os.path.join(HERE, "..", "lambda115-point-location",
                                     "run_pointloc.py"))
_pin("results-pointloc.json", os.path.join(HERE, "..",
                                           "lambda115-point-location",
                                           "results-pointloc.json"))
_pin("results-l135.json", os.path.join(HERE, "..", "lambda135-s-form",
                                       "results-l135.json"))
_pin("l185_sc1_lib.py", os.path.join(HERE, "l185_sc1_lib.py"))
_pin("reps.py", os.path.join(ROOT, "experiments", "exp-018-exact-rep-efficiency",
                             "reps.py"))
_pin("run_fc1.py", os.path.join(ROOT, "experiments",
                                "exp-028-hinge-expansions", "run_fc1.py"))

L158 = _load("l158_piece_glue", os.path.join(
    HERE, "..", "lambda158-piece-glue", "l158_piece_glue.py"))
RP = _load("run_pointloc", os.path.join(
    HERE, "..", "lambda115-point-location", "run_pointloc.py"))
LIB = _load("l185_sc1_lib", os.path.join(HERE, "l185_sc1_lib.py"))

# ---- frozen records (read-only, never rewritten) -----------------------
with open(os.path.join(HERE, "..", "lambda158-piece-glue",
                       "results-l158.json")) as fh:
    R158 = {r["net"]: r for r in json.load(fh)["records"]}
with open(os.path.join(HERE, "..", "lambda112-bytes-sc1-census",
                       "results-l112.json")) as fh:
    R112 = {r["net"]: r for r in json.load(fh)["records"]}
with open(os.path.join(HERE, "..", "lambda115-point-location",
                       "results-pointloc.json")) as fh:
    R115 = json.load(fh)
with open(os.path.join(HERE, "..", "lambda135-s-form",
                       "results-l135.json")) as fh:
    R135 = json.load(fh)["results"]

R50 = LIB.R50     # exp-050 cohort, loaded read-only inside the λ112 copy
R51 = LIB.R51     # exp-051 cohort, loaded read-only inside the λ112 copy

# bound instruments (frozen modules)
fc1 = L158.fc1
reps = RP.reps
canonical_line = reps.canonical_line
line_norm = reps.line_norm
mean_frac = L158.mean_frac

KILL = []          # global F1 kill witnesses (ANY entry -> all bars moot)
SURPRISES = []


def kill(tag, witness):
    KILL.append({"tag": tag, "witness": witness})
    print(f"[KILL] {tag}: {witness}")


def surprise(tag, detail):
    SURPRISES.append({"tag": tag, "detail": detail})
    print(f"[SURPRISE] {tag}: {detail}")


# =====================================================================
# F2 STAGE 0 — the f226537 class RE-VERIFIED at the frozen records,
# BEFORE any byte comparison (skeleton F2; first-hand, exact)
# =====================================================================
def stage_record_verify():
    # BUGFIX (recorded, dated 2026-11-22, found at results-layer compose
    # time from the registered record itself, BEFORE any commit): the
    # first draft's benchmark-landscape screen iterated the WHOLE
    # λ115 record, which also contains the NON-COHORT secondary nets
    # (sec_w3..w5_*, D means 31/38/45) — the D==24 "constant" check
    # false-fired.  Every stage-0 screen is now scoped to the frozen
    # 28-net cohort and computed EXACTLY from the frozen per-query
    # columns (never from display floats, the λ170 §11.7 rule).
    # Zero measurement compute affected: stage 0 is records-only.
    cohort = ["rand%02d" % k for k in NETS]
    out = {}
    ties = sorted(nid for nid in cohort
                  if F(R158[nid]["means"]["glued_exact"])
                  == F(R135[nid]["mean_S_frozen_exact"]))
    coincident = sorted(nid for nid in ties
                        if R158[nid]["n_glued_cells"] == R115[nid]["n_cells"])
    coarser = sorted(nid for nid in ties
                     if R158[nid]["n_glued_cells"] < R115[nid]["n_cells"])
    finer = sorted(nid for nid in ties
                   if R158[nid]["n_glued_cells"] > R115[nid]["n_cells"])
    out["tie_nets"] = ties
    out["tie_count"] = len(ties)
    out["coincident_cellcount"] = [(nid, R158[nid]["n_glued_cells"],
                                    R115[nid]["n_cells"])
                                   for nid in coincident]
    out["coarser_cellcount"] = [(nid, R158[nid]["n_glued_cells"],
                                 R115[nid]["n_cells"]) for nid in coarser]
    out["finer_cellcount"] = [(nid, R158[nid]["n_glued_cells"],
                               R115[nid]["n_cells"]) for nid in finer]
    # the PORTFOLIO l.762 dated correction, VERBATIM facts, re-verified:
    exp_coarser = [("rand12", 7, 8), ("rand15", 5, 6), ("rand23", 7, 8),
                   ("rand25", 5, 6), ("rand26", 8, 9)]
    out["portfolio_correction_reverified"] = (
        out["coarser_cellcount"] == exp_coarser
        and len(ties) == 15 and len(coincident) == 10)
    if not out["portfolio_correction_reverified"]:
        kill("F2-record", f"tie join != PORTFOLIO l.762: "
                         f"ties={ties} coarser={out['coarser_cellcount']}")
    # the glued-vs-S mean landscape (exact, from the records)
    below = sorted(nid for nid in cohort
                   if F(R158[nid]["means"]["glued_exact"])
                   < F(R135[nid]["mean_S_frozen_exact"]))
    above = sorted(nid for nid in cohort
                   if F(R158[nid]["means"]["glued_exact"])
                   > F(R135[nid]["mean_S_frozen_exact"]))
    out["glued_below_S"] = below
    out["glued_above_S"] = above
    out["glued_tie_S"] = ties
    # S'/S strictly > 1 on 28/28 (the §0.6 screen, exact)
    out["Sprime_over_S_all_gt_1"] = all(
        F(R135[nid]["mean_S_derived"])
        > F(R135[nid]["mean_S_frozen_exact"]) for nid in cohort)
    # benchmark landscape (EXACT, from the frozen per-query columns —
    # never from display floats; cohort-scoped)
    def col_mean(nid, name):
        col = R115[nid]["perq_ops"][name]
        return F(sum(t[0] + t[1] + t[2] for t in col),
                 R115[nid]["n_query"])
    smax = max(F(R135[nid]["mean_S_frozen_exact"]) for nid in cohort)
    rmin = min(col_mean(nid, "R") for nid in cohort)
    dmins = sorted({col_mean(nid, "D") for nid in cohort})
    lmin = min(col_mean(nid, "L") for nid in cohort)
    out["S_mean_max_exact"] = str(smax)
    out["R_mean_min_exact"] = str(rmin)
    out["R_min_gt_S_max"] = rmin > smax
    out["D_mean_cohort_exact_values"] = [str(v) for v in dmins]
    out["D_constant_24"] = dmins == [F(24)]
    out["L_mean_min_exact"] = str(lmin)
    return out


# =====================================================================
# member line-set extraction (skeleton L0 pin 3, the frozen rule)
# =====================================================================
def box_edge_keys(M):
    out = set()
    for ln in ((F(1), F(0), -F(M)), (F(1), F(0), F(M)),
               (F(0), F(1), -F(M)), (F(0), F(1), F(M))):
        out.add(line_norm(*ln))
    return out


def extract_lines(cells, M):
    """The member's own stored line set: distinct canonicalized
    geometric lines of the cells' stored cons, degenerate rows
    excluded, deduplicated by line_norm (minimal canonical triple per
    key = the pinned representative), box edges excluded, sorted."""
    bk = box_edge_keys(M)
    by_key = {}
    for cell in cells:
        for (a, b) in cell["cons"]:
            if a[0] == 0 and a[1] == 0:
                continue                       # dated addendum
            ln = canonical_line(a[0], a[1], -b)
            k = line_norm(*ln)
            if k in bk:
                continue
            cur = by_key.get(k)
            if cur is None or ln < cur:
                by_key[k] = ln
    return sorted(by_key.values()), bk


def mean_exact(col):
    tot = sum(t[0] + t[1] + t[2] for t in col)
    return F(tot, len(col))


# =====================================================================
# per-net processing (the bounded enumeration, L0 pin 5)
# =====================================================================
def process_net(k):
    nid = "rand%02d" % k
    t0 = time.process_time()
    T = {"build": 0, "controls": 0, "sc1_members": 0,
         "columns": 0, "dual": 0}
    rec = {"net": nid, "k": k}
    net = fc1.random_net(k)[0]
    rep = reps.build(net)
    M = rep["M"]
    fr = R115[nid]
    r135 = R135[nid]
    rec112 = R112[nid]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]

    # ---- structures -------------------------------------------------
    ta = time.process_time()
    cells115, M115 = L158.rederive_cells(net)
    if len(cells115) != fr["n_cells"] or str(M115) != str(M):
        kill("R2", f"{nid}: cells {len(cells115)}!={fr['n_cells']} "
                   f"or box {M115}!={M}")
    Q, qmeta = RP.make_queries(cells115, M)
    if qmeta != fr["q_counts"] or len(Q) != fr["n_query"]:
        kill("R2-queries", f"{nid}: qmeta {qmeta} != frozen "
                          f"{fr['q_counts']} / n_query {len(Q)} != "
                          f"{fr['n_query']}")
    structA = RP.build_structure(cells115, M)
    RP._B_NODES[0] = 0
    structA["roots"] = RP.build_structure_B(structA)
    structA["nodes"] = RP._B_NODES[0]
    # S' + glued: the λ158 registered pipeline VERBATIM
    srec = L158.build_stream(nid, rec112, walls, M)
    st = L158.parse_stream(srec["s"])
    if st["walls"] != walls \
            or st["aff"] != [F(s) for s in rec112["coeffs"]["affine"]] \
            or str(M) != str(st["M"]):
        kill("stream", f"{nid}: stream anchors disagree")
    struct135, gens135, fstr135, n_combos = L158.derive_structure(st)
    cells135 = struct135["cells"]
    if len(cells135) != rec112["n_cells_dimS"] \
            or len(cells135) != r135["derived_cells"]:
        kill("R4", f"{nid}: derived cells {len(cells135)} != "
                   f"{rec112['n_cells_dimS']} != {r135['derived_cells']}")
    ctx = L158.make_ctx(st)
    L158.CTX_PLAIN = ctx
    gluedP, census, gP = L158.glue_cells(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in cells135], ctx, wrap=False)
    structP = L158.build_structure(
        [{"cons": c["cons"], "combo": c["combo"], "term": c["term"]}
         for c in gluedP], M)
    struct135["roots"] = RP.build_structure_B(struct135)
    structP["roots"] = RP.build_structure_B(structP)
    # λ158 reproduction controls (F1(c), byte-consistent)
    if json.loads(json.dumps(census)) != R158[nid]["census"]:
        kill("F1c-census", f"{nid}: rebuilt census != frozen λ158 census")
    if len(gluedP) != R158[nid]["n_glued_cells"]:
        kill("F1c-nglued", f"{nid}: n_glued {len(gluedP)} != "
                           f"{R158[nid]['n_glued_cells']}")
    T["build"] = time.process_time() - ta

    # ---- NET-level positive controls (skeleton L0 pins 2-3), run
    #      BEFORE any member read --------------------------------------
    ta = time.process_time()
    br1 = 16 * 3 * (rep["region"]["pieces"] + len(walls)) \
        + 2 ** len(walls) + 8
    ctrl_region_bytes = (
        br1 == rep["region"]["bytes"] == fr["bytes_region"]
        == R50[nid]["bytes_region_e018_convention"]
        == R51[nid]["bytes_region_e018_column"])
    if not ctrl_region_bytes:
        kill("ctrl-region-bytes", f"{nid}: {br1} != frozen columns")
    # kink-escape net-level control (verbatim λ112, WHI = frozen W)
    meets_W = False
    for (a, b, c) in walls:
        rng = LIB.WHI * (abs(a) + abs(b))
        if -rng <= -c <= rng:
            meets_W = True
    ctrl_kink = (R50[nid]["kink_escape"] is False and meets_W)
    if not ctrl_kink:
        kill("ctrl-kink-escape", f"{nid}: R50 kink_escape="
                                 f"{R50[nid]['kink_escape']}, "
                                 f"meets_W={meets_W}")
    # region-walls SC1 reconstruction == the frozen λ112 record (the
    # copy validated against the thing it copies, EVERY net)
    reg_sc1 = LIB.build_sc1_form_member(net, nid, M, walls)
    ctrl_sc1_keys = ("bytes_SC1", "dim_S", "n_cells_dimS", "delta",
                     "n_flats", "bytes_SC1_A16", "line_gcd_delta",
                     "coeffs", "flats")
    ctrl_sc1 = all(reg_sc1[kw] == rec112[kw] for kw in ctrl_sc1_keys)
    if not ctrl_sc1:
        bad = [kw for kw in ctrl_sc1_keys
               if reg_sc1[kw] != rec112[kw]]
        kill("ctrl-region-sc1", f"{nid}: region SC1 fields differ: {bad}")
    rec["controls"] = {
        "region_bytes_formula_ok": ctrl_region_bytes,
        "kink_escape_ok": ctrl_kink,
        "region_sc1_reproduces_l112": ctrl_sc1,
        "region_bytes_region": br1,
        "region_bytes_SC1": reg_sc1["bytes_SC1"],
    }
    # net_eval cross-check (the two reps module copies agree)
    if LIB.reps.net_eval(net, Q[0]) != reps.net_eval(net, Q[0]):
        kill("neteval-xcheck", f"{nid}: lib/RP net_eval disagree")
    T["controls"] = time.process_time() - ta

    # ---- member line sets + byte artifacts ----------------------------
    ta = time.process_time()
    LS_S, bkS = extract_lines(structA["cells"], M)
    LS_Sp, _ = extract_lines(cells135, M)
    LS_G, _ = extract_lines(gluedP, M)
    rw_keys = {line_norm(*w) for w in walls}
    rec["line_set_checks"] = {
        "Sp_equals_region_walls": {line_norm(*w) for w in LS_Sp} == rw_keys,
        "G_subset_of_Sp": {line_norm(*w) for w in LS_G}
        <= {line_norm(*w) for w in LS_Sp},
        "region_wall_on_box_edge": bool(rw_keys & bkS),
    }
    if not rec["line_set_checks"]["Sp_equals_region_walls"]:
        surprise("LS-Sp", f"{nid}: S' line set != region walls")
    if not rec["line_set_checks"]["G_subset_of_Sp"]:
        kill("LS-G", f"{nid}: glued line set not a subset of S's")
    if rec["line_set_checks"]["region_wall_on_box_edge"]:
        surprise("box-edge-wall", f"{nid}: a region wall key == a box "
                                 f"edge key (excluded by the frozen rule)")
    pieces = {"S": len(structA["cells"]), "Sp": len(cells135),
              "G": len(gluedP)}
    if pieces["S"] != fr["n_cells"] or pieces["Sp"] != r135["derived_cells"] \
            or pieces["G"] != R158[nid]["n_glued_cells"]:
        kill("pieces", f"{nid}: member cell counts {pieces} != frozen")
    members_byte = {}
    for mname, LS in (("S", LS_S), ("Sp", LS_Sp), ("G", LS_G)):
        W = len(LS)
        mb = {"pieces": pieces[mname], "W": W,
              "lines": [",".join(str(v) for v in w) for w in LS],
              "bytes_region": 16 * 3 * (pieces[mname] + W) + 2 ** W + 8}
        try:
            sc1 = LIB.build_sc1_form_member(net, nid, M, LS)
            mb.update({"sc1_ok": True,
                       "bytes_SC1": sc1["bytes_SC1"],
                       "sc1_string": sc1["sc1_string"],
                       "sc1_dim_S": sc1["dim_S"],
                       "sc1_n_cells_dimS": sc1["n_cells_dimS"],
                       "sc1_delta": sc1["delta"],
                       "sc1_n_flats": sc1["n_flats"],
                       "sc1_line_gcd_delta": sc1["line_gcd_delta"],
                       "sc1_coeffs": sc1["coeffs"]})
        except AssertionError as e:
            mb.update({"sc1_ok": False, "sc1_error": str(e)})
            kill("F1b-sc1", f"{nid}/{mname}: SC1 solve failed: {e}")
        members_byte[mname] = mb
    rec["members_byte"] = members_byte
    T["sc1_members"] = time.process_time() - ta

    # ---- per-query cost columns (bounded enumeration; frozen Q) -------
    ta = time.process_time()
    zero = F(0)
    cols = {"A": {"S": [], "Sp": [], "G": []},
            "B": {"S": [], "Sp": [], "G": []},
            "bench": {"D": [], "L": [], "R": []}}
    vals = {"A": {"S": [], "Sp": [], "G": []},
            "B": {"S": [], "Sp": [], "G": []}}
    mism = {"A": {"S": 0, "Sp": 0, "G": 0},
            "B": {"S": 0, "Sp": 0, "G": 0},
            "bench": {"D": 0, "L": 0, "R": 0}}
    first_bad = {}
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        RP.ops_reset()
        sv, _, _ = RP.eval_S(structA, x1, x2, zero)
        cols["A"]["S"].append(list(RP.ops_snap()))
        RP.ops_reset()
        bv, _, _ = RP.eval_SB(structA, x1, x2, zero)
        cols["B"]["S"].append(list(RP.ops_snap()))
        RP.ops_reset()
        lv, _ = RP.eval_L(structA, x1, x2, zero)
        cols["bench"]["L"].append(list(RP.ops_snap()))
        RP.ops_reset()
        dv = RP.eval_D(net.layers, x1, x2, zero)
        cols["bench"]["D"].append(list(RP.ops_snap()))
        RP.ops_reset()
        rv = RP.eval_R(rep, x1, x2, zero)
        cols["bench"]["R"].append(list(RP.ops_snap()))
        L158.ops_reset()
        v135, _, _ = L158.eval_S(struct135, x1, x2, zero)
        cols["A"]["Sp"].append(list(L158.ops_snap()))
        L158.ops_reset()
        gv, _, _ = L158.eval_S(structP, x1, x2, zero)
        cols["A"]["G"].append(list(L158.ops_snap()))
        RP.ops_reset()
        b135, _, _ = RP.eval_SB(struct135, x1, x2, zero)
        cols["B"]["Sp"].append(list(RP.ops_snap()))
        RP.ops_reset()
        bg, _, _ = RP.eval_SB(structP, x1, x2, zero)
        cols["B"]["G"].append(list(RP.ops_snap()))
        vals["A"]["S"].append(sv)
        vals["A"]["Sp"].append(v135)
        vals["A"]["G"].append(gv)
        vals["B"]["S"].append(bv)
        vals["B"]["Sp"].append(b135)
        vals["B"]["G"].append(bg)
        for cv in ("A", "B"):
            for mn, v in (("S", vals[cv]["S"]), ("Sp", vals[cv]["Sp"]),
                          ("G", vals[cv]["G"])):
                if v[-1] != f_net:
                    mism[cv][mn] += 1
                    first_bad.setdefault(f"{cv}/{mn}",
                                         (str(x1), str(x2), str(v[-1]),
                                          str(f_net)))
        for bn, v in (("L", lv), ("D", dv), ("R", rv)):
            if v != f_net:
                mism["bench"][bn] += 1
                first_bad.setdefault(f"bench/{bn}",
                                     (str(x1), str(x2), str(v), str(f_net)))
    for cv in ("A", "B"):
        for mn in ("S", "Sp", "G"):
            if mism[cv][mn]:
                kill("F1a-eval", f"{nid}: {mism[cv][mn]} value mismatches "
                                 f"at {cv}/{mn}; first {first_bad.get(cv + '/' + mn)}")
    for bn in ("L", "D", "R"):
        if mism["bench"][bn]:
            kill("F1a-bench", f"{nid}: {mism['bench'][bn]} mismatches "
                              f"{bn}; first {first_bad.get('bench/' + bn)}")
    rec["mismatches"] = {"members": mism, "first_bad": first_bad}
    # F1(c) column reproduction controls (record grade, list equality)
    repro = {
        "S_col_equals_l115": cols["A"]["S"] == fr["perq_ops"]["S"],
        "B_col_equals_l115": cols["B"]["S"] == fr["perq_ops"]["B"],
        "Sp_col_equals_l135": cols["A"]["Sp"] == r135["perq_ops_S"],
        "D_col_equals_l115": cols["bench"]["D"] == fr["perq_ops"]["D"],
        "L_col_equals_l115": cols["bench"]["L"] == fr["perq_ops"]["L"],
        "R_col_equals_l115": cols["bench"]["R"] == fr["perq_ops"]["R"],
    }
    meanG = mean_exact(cols["A"]["G"])
    repro["G_mean_equals_l158"] = meanG == F(R158[nid]["means"]["glued_exact"])
    repro["G_max_equals_l158"] = max(t[0] + t[1] + t[2]
                                     for t in cols["A"]["G"]) \
        == R158[nid]["perq_glued_max"]
    repro["Sp_mean_equals_l135"] = mean_exact(cols["A"]["Sp"]) \
        == F(r135["mean_S_derived"])
    for kk, vv in repro.items():
        if not vv:
            kill("F1c-column", f"{nid}: reproduction control {kk} FAILED")
    rec["reproduction_controls"] = repro
    T["columns"] = time.process_time() - ta

    # ---- CF dual pass on the NEW decision paths: impl-B of S', glued
    ta = time.process_time()
    dual = {"Sp": {"site_eq_cnt": 0, "col_eq": 0, "val_bad": 0},
            "G": {"site_eq_cnt": 0, "col_eq": 0, "val_bad": 0}}
    cf_M = RP.CF(M)
    cf_zero = RP.CF(0)
    struct135cf = RP.build_structure(RP.cfify(cells135), cf_M)
    struct135cf["roots"] = RP.build_structure_B(struct135cf)
    structPcf = RP.build_structure(
        RP.cfify([{"cons": c["cons"], "combo": c["combo"],
                   "term": c["term"]} for c in gluedP]), cf_M)
    structPcf["roots"] = RP.build_structure_B(structPcf)
    for mname, stcf in (("Sp", struct135cf), ("G", structPcf)):
        for qi, (x1, x2) in enumerate(Q):
            for kw in RP.CNT:
                RP.CNT[kw] = 0
            RP.ops_reset()
            val = RP.eval_SB(stcf, RP.CF(x1), RP.CF(x2), cf_zero)
            site = (RP.OPS["mul"], RP.OPS["add"], RP.OPS["cmp"])
            arith = (RP.CNT["mul"], RP.CNT["add"], RP.CNT["cmp"])
            if site == arith:
                dual[mname]["site_eq_cnt"] += 1
            if list(site) == cols["B"][mname][qi]:
                dual[mname]["col_eq"] += 1
            if RP.uncf(val[0]) != vals["B"][mname][qi]:
                dual[mname]["val_bad"] += 1
        if dual[mname]["site_eq_cnt"] != len(Q) \
                or dual[mname]["col_eq"] != len(Q) \
                or dual[mname]["val_bad"]:
            kill("F2-dual", f"{nid}/{mname}: CF dual {dual[mname]} "
                            f"over n_query={len(Q)}")
    rec["dual_cf"] = {mn: {kk: vv for kk, vv in d.items()}
                      for mn, d in dual.items()}
    T["dual"] = time.process_time() - ta

    # ---- K membership + means (exact Fractions) -----------------------
    means = {"A": {}, "B": {}}
    for cv in ("A", "B"):
        for mn in ("S", "Sp", "G"):
            means[cv][mn] = str(mean_exact(cols[cv][mn]))
    means["bench"] = {bn: str(mean_exact(cols["bench"][bn]))
                     for bn in ("D", "L", "R")}
    rec["means_exact"] = means
    verdicts = {}
    for cv in ("A", "B"):
        cand_means = {mn: F(means[cv][mn]) for mn in ("S", "Sp", "G")}
        bench_means = {bn: F(means["bench"][bn])
                       for bn in ("D", "L", "R")}
        all_means = dict(cand_means)
        all_means.update(bench_means)
        minv = min(all_means.values())
        KC = sorted(mn for mn, mv in cand_means.items() if mv == minv)
        bench_never_min = {bn: (bv > minv) for bn, bv in bench_means.items()}
        if not all(bench_never_min.values()):
            surprise("bench-min", f"{nid}/{cv}: a benchmark attains the "
                                  f"min {minv}: {bench_means}")
        v = {"K": KC, "min_exact": str(minv), "bench_means": means["bench"],
             "bench_never_min": bench_never_min}
        # per-query-column equality INSIDE K (pin 4; strict PRIMARY)
        if len(KC) >= 2:
            pairs_eq = {}
            for i in range(len(KC)):
                for j in range(i + 1, len(KC)):
                    a, b = KC[i], KC[j]
                    pairs_eq[f"{a}|{b}"] = (cols[cv][a] == cols[cv][b])
            v["pairs_columns_equal"] = pairs_eq
            v["columns_all_equal"] = all(pairs_eq.values())
        else:
            v["pairs_columns_equal"] = {}
            v["columns_all_equal"] = None     # |K| < 2: not applicable
        # byte comparisons INSIDE K (the four-way inputs) + full matrix
        def bart(mn):
            return rec["members_byte"][mn]
        matrix = {}
        for (a, b) in (("S", "Sp"), ("S", "G"), ("Sp", "G")):
            ma, mb = bart(a), bart(b)
            reg_eq = ma["bytes_region"] == mb["bytes_region"]
            sc1_eq = (ma["bytes_SC1"] == mb["bytes_SC1"]
                      if (ma.get("sc1_ok") and mb.get("sc1_ok"))
                      else None)
            s_eq = (ma.get("sc1_string") == mb.get("sc1_string")
                    if (ma.get("sc1_ok") and mb.get("sc1_ok"))
                    else None)
            matrix[f"{a}|{b}"] = {"region_eq": reg_eq,
                                 "sc1_eq": sc1_eq, "string_eq": s_eq}
        v["byte_matrix"] = matrix
        if len(KC) >= 2:
            kmat = {kk: vv for kk, vv in matrix.items()
                    if kk.split("|")[0] in KC and kk.split("|")[1] in KC}
            v["k_region_distinct_pair"] = any(
                not vv["region_eq"] for vv in kmat.values())
            v["k_sc1_distinct_pair"] = any(
                vv["sc1_eq"] is False for vv in kmat.values())
            v["k_string_distinct_pair"] = any(
                vv["string_eq"] is False for vv in kmat.values())
            v["k_anyconvention_distinct_pair"] = (
                v["k_region_distinct_pair"]
                or v["k_sc1_distinct_pair"])
            v["k_all_byte_uniform"] = all(
                vv["region_eq"] and vv["sc1_eq"] is not False
                for vv in kmat.values())
            v["k_sc1_available"] = all(
                rec["members_byte"][mn].get("sc1_ok") for mn in KC)
            # the frozen verdicts (bar-reading protocol §2)
            if not v["columns_all_equal"]:
                v["verdict"] = "middle"     # mean-equal-only class
            elif v["k_anyconvention_distinct_pair"]:
                v["verdict"] = "live"
            else:
                v["verdict"] = "rigid"      # byte-uniform rule
        else:
            v["verdict"] = "rigid"          # singleton K
        verdicts[cv] = v
    rec["verdicts"] = verdicts
    T["total"] = time.process_time() - t0
    rec["times_sec"] = {kk: round(vv, 4) for kk, vv in T.items()}
    rec["n_query"] = len(Q)
    rec["q_counts"] = qmeta
    rec["columns"] = cols
    return rec


# =====================================================================
# aggregation (the four-way table + bar reads, frozen §2)
# =====================================================================
def aggregate(nets_recs, net_ids):
    agg = {"per_net": {}, "counts": {}}
    for cv in ("A", "B"):
        c = {"live": [], "rigid": [], "middle": [],
             "live_region_only": [], "live_sc1_only": [],
             "live_anyconvention": [], "string_context": []}
        for nid in net_ids:
            v = nets_recs[nid]["verdicts"][cv]
            agg["per_net"].setdefault(nid, {})[cv] = {
                "K": v["K"], "verdict": v["verdict"],
                "columns_all_equal": v["columns_all_equal"],
                "k_anyconv_distinct": v.get("k_anyconvention_distinct_pair"),
                "k_region_distinct": v.get("k_region_distinct_pair"),
                "k_sc1_distinct": v.get("k_sc1_distinct_pair"),
                "k_string_distinct": v.get("k_string_distinct_pair"),
                "k_all_byte_uniform": v.get("k_all_byte_uniform")}
            if v["verdict"] == "live":
                c["live"].append(nid)
                if v.get("k_region_distinct_pair"):
                    c["live_region_only"].append(nid)
                if v.get("k_sc1_distinct_pair"):
                    c["live_sc1_only"].append(nid)
                if v.get("k_anyconvention_distinct_pair"):
                    c["live_anyconvention"].append(nid)
                if v.get("k_string_distinct_pair") \
                        and not v.get("k_anyconvention_distinct_pair"):
                    c["string_context"].append(nid)
            elif v["verdict"] == "rigid":
                c["rigid"].append(nid)
            else:
                c["middle"].append(nid)
        c["n_live"] = len(c["live"])
        c["n_rigid"] = len(c["rigid"])
        c["n_middle"] = len(c["middle"])
        c["BAR_CLASS_LIVE"] = c["n_live"] >= 5
        c["BAR_CLASS_RIGID"] = c["n_rigid"] >= 23
        agg["counts"][cv] = c
    return agg


# =====================================================================
# main stages
# =====================================================================
def run_probe(mode, out_path, net_list):
    t_all0 = time.process_time()
    w0 = time.time()
    stamp = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    record_verify = stage_record_verify()
    print(f"[stage0] record verify: ties={record_verify['tie_count']} "
          f"correction_reverified="
          f"{record_verify['portfolio_correction_reverified']}")
    nets = {}
    for k in net_list:
        nid = "rand%02d" % k
        print(f"[net] {nid} ...", flush=True)
        try:
            nets[nid] = process_net(k)
        except Exception:
            tb = traceback.format_exc()
            kill("exception", f"{nid}: {tb}")
            nets[nid] = {"net": nid, "k": k, "net_error": tb}
    net_ids = ["rand%02d" % k for k in net_list]
    agg = aggregate(nets, net_ids)
    cpu = time.process_time() - t_all0
    wall = time.time() - w0
    out = {
        "lane": "lambda185", "unit": 201, "mode": mode,
        "nets_run": net_ids,
        "record_verify": record_verify,
        "nets": nets,
        "aggregate": agg,
        "f1_kill_witnesses": KILL,
        "surprises": SURPRISES,
        "f1_clean": not KILL,
        "cost": {"cpu_s": round(cpu, 3), "wall_s": round(wall, 3)},
        "stamp_clock_read": stamp,
    }
    # hygiene assert: the forbidden modules were never imported
    bad = [m for m in sys.modules
           if "probe_pair87" in m or "l78" in m.lower()]
    assert not bad, f"forbidden modules imported: {bad}"
    with open(out_path, "w") as fh:
        json.dump(out, fh, sort_keys=True, indent=1)
    print(f"[done] mode={mode} cpu={cpu:.2f}s wall={wall:.2f}s "
          f"-> {out_path}")
    print(f"[done] f1_clean={not KILL} kills={len(KILL)} "
          f"surprises={len(SURPRISES)}")
    for cv in ("A", "B"):
        c = agg["counts"][cv]
        print(f"[bars {cv}] live={c['n_live']} rigid={c['n_rigid']} "
              f"middle={c['n_middle']} LIVE_BAR={c['BAR_CLASS_LIVE']} "
              f"RIGID_BAR={c['BAR_CLASS_RIGID']}")
    return out


# Timing-class + run-identity fields normalized out for the wrapper's
# byte-compare (declared, the ONLY normalization: timing-class =
# "cost", per-net "times_sec", the clock stamp; run-identity = "mode"
# — the registered record says "run", the re-run says "wrapper", and
# that label is the ONLY non-timing difference the frozen wrapper text
# permits; everything else must be byte-identical).
TIMING_KEYS_TOP = ("cost", "stamp_clock_read", "mode")


def normalize(rec):
    r = json.loads(json.dumps(rec))
    for kw in TIMING_KEYS_TOP:
        r.pop(kw, None)
    for nid in r.get("nets", {}):
        r["nets"][nid].pop("times_sec", None)
    return r


def run_wrapper():
    reg_path = OUT_RUN
    sha_before = _sha(reg_path)
    with open(reg_path, "rb") as fh:
        raw_before = fh.read()
    print(f"[wrapper] registered record sha256 = {sha_before}")
    out = run_probe("wrapper", OUT_WRAPPER, NETS)
    sha_re = _sha(reg_path)
    with open(reg_path, "rb") as fh:
        raw_after = fh.read()
    restore_ok = (sha_re == sha_before and raw_after == raw_before)
    with open(OUT_RUN) as fh:
        reg = json.load(fh)
    norm_reg = normalize(reg)
    norm_re = normalize(out)
    reg_js = json.dumps(norm_reg, sort_keys=True, indent=1)
    re_js = json.dumps(norm_re, sort_keys=True, indent=1)
    byte_equal = reg_js == re_js
    if not byte_equal:
        witness = "\n".join(list(difflib.unified_diff(
            reg_js.splitlines(), re_js.splitlines()))[:40])
    else:
        witness = None
    verdict = {
        "lane": "lambda185", "unit": 201, "mode": "wrapper-verdict",
        "registered_path": reg_path,
        "registered_sha256_before": sha_before,
        "registered_sha256_after": sha_re,
        "restore_byte_exact": restore_ok,
        "rerun_path": OUT_WRAPPER,
        "normalization_rule": ("stripped top-level keys " +
                               str(TIMING_KEYS_TOP) +
                               " + per-net 'times_sec'; nothing else"),
        "timing_normalized_byte_equal": byte_equal,
        "verdict": ("PASS" if (byte_equal and restore_ok) else "FAIL"),
        "first_divergence": witness,
        "cost": out["cost"],
        "stamp_clock_read": out["stamp_clock_read"],
    }
    with open(OUT_WRAPPER_VERDICT, "w") as fh:
        json.dump(verdict, fh, sort_keys=True, indent=1)
    print(f"[wrapper] timing-normalized byte_equal={byte_equal} "
          f"restore_byte_exact={restore_ok} "
          f"VERDICT={verdict['verdict']}")
    assert verdict["verdict"] == "PASS", "wrapper verdict FAIL"
    return verdict


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "run"
    if mode == "bringup":
        run_probe("bringup", OUT_BRINGUP, BRINGUP_NETS)
    elif mode == "run":
        run_probe("run", OUT_RUN, NETS)
    elif mode == "wrapper":
        run_wrapper()
    else:
        raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    main()
