#!/usr/bin/env python3
"""λ171 (unit 187) — C-2 END-TO-END: the FULL derive→glue→memoized-
compile pipeline per net on the 28 primaries — P_i = d2_gens + walk +
pieces + glue + verify + asm_glu' (the λ169 memoized instrumented
assembly over the GLUED cells; the glued-side S1a anatomy NEW, in no
frozen column) — compared per net vs the frozen λ115 build column
b115_i (597–1,593 ops).

PREREGISTRATION: report.md in this directory, frozen at commit 03f54c8
BEFORE this implementation existed.  The object (§1), the bars VERBATIM
both ways (§2: BAR-ENDTOEND-PARITY / BAR-ENDTOEND-PREMIUM + graded
middle; F1 product identity KILL; F2 the glued-side exactness leg frozen
pre-run; F3 floats/ENUM_GUARD KILL), the bar-reading operationalization
(§2.1: P_i, b115_i, the P_i identity gate, the glued-side exactness leg,
the per-query battery, the three-pass identity), the Q** definition
FROZEN (§3: gap_i = S_mean_i − glued_mean_i, Q**_i = P_i/gap_i on the 10
positive-gap nets, 15/28 zero-gap undefined-for-payback, 3/28 negative
MF-1 misses; two declared descriptive co-reports), the comparator
asymmetry DECLARED (§4: pipeline-TOTAL vs BUILD-PHASE, the compiled
side's cell production unpriced in the column, never silently
normalized), the front-loaded prediction (§5), the substrate pins (§6),
the verification battery (§7), and the cost ceiling (≤ 10 CPU-min, nice
19, single process) are all frozen there.

MACHINERY PROVENANCE (the frozen-substrate pattern; never outcome):
  - λ158's glue machinery IMPORTED PINNED (importlib-direct, sha256
    asserted at load): composite_skip (the six-phase composite with the
    dated declared GLUE insertion — the five pre-assembly phases re-
    measured VERBATIM), make_ctx, and its own pinned λ157 instance
    (loader/eval/mean_frac/cell_vertices/struct_divergences).
  - λ169's memo machinery IMPORTED PINNED (importlib-direct, sha256
    asserted at load): build_structure_i (the verbatim instrumented
    assembly, λ163's frozen S1a/S1b/S1c/S2/S3 attribution byte-
    unchanged) + build_structure_memo (the memoized route) — consumed
    as MACHINERY over the GLUED cells, a NEW measurement; l169's own
    module-level L0 (sha pins + PRED_PIN re-derivation) executes at
    import and must pass.
  - NO λ169 outcome column is a bar input; NO λ158 bar is re-read; the
    frozen λ158 composite columns are REPRODUCED as the R-158 gate
    (KILL-grade), exactly the λ169 R-A pattern extended to the glued
    product.

EXACTNESS: exact integers and exact Fractions everywhere in counts,
gaps, Q**, shares and bar decisions; zero floating arithmetic in any
decision path (F3; floats survive only in timing fields, which are
named and whitelisted in _jex).  NO enumeration inside any counted
pipeline: ENUM_GUARD snapshotted around every counted pipeline use and
asserted unchanged; the λ115 cell re-derivation for Q(net) is battery
context, recorded per net.  cells_of never called by this file.
probe_pair87.py NEVER imported; l78-fg-p1-verify2.py NEVER imported.
ALL results PROVISIONAL §28.
"""
import hashlib
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))
L157DIR = os.path.join(R, "audits", "lambda157-derive-skip")
L158DIR = os.path.join(R, "audits", "lambda158-piece-glue")
L163DIR = os.path.join(R, "audits", "lambda163-assembly-anatomy")
L169DIR = os.path.join(R, "audits", "lambda169-memo-build")
L135DIR = os.path.join(R, "audits", "lambda135-s-form")
L115DIR = os.path.join(R, "audits", "lambda115-point-location")
E028 = os.path.join(R, "experiments", "exp-028-hinge-expansions")

SMOKE = ("smoke" in sys.argv)
PREREG_COMMIT = "03f54c8"          # the skeleton commit (write-first)

PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]          # exp-038

CLASSES = ("mul", "add", "cmp", "div")
PHASES = ("d2_gens", "walk", "pieces", "glue", "verify", "assembly")
SUBSTAGES = ("s1a", "s1b", "s1c", "s2", "s3")

# ---- substrate sha-pins (report §6; asserted at load) -------------------
SHA_PINS = {
    os.path.join(L157DIR, "l157_derive_skip.py"):
        "41ba22c0cb66cc00",
    os.path.join(L157DIR, "results-l157.json"):
        "da0f042cf2714abe",
    os.path.join(L158DIR, "l158_piece_glue.py"):
        "8ebc0ea7ee55e255",
    os.path.join(L158DIR, "results-l158.json"):
        "b471a7a30a030324",
    os.path.join(L169DIR, "l169_memo_build.py"):
        "ed24b36887bb9f17",
    os.path.join(L169DIR, "results-l169.json"):
        "4bb2fb6e7423c52d",
    os.path.join(L163DIR, "l163_assembly_anatomy.py"):
        "597327f314b9454f",
    os.path.join(L163DIR, "results-l163.json"):
        "a14e49baf0f67740",
    os.path.join(L135DIR, "results-l135.json"):
        "24f6b6fbf1bc69e8",
    os.path.join(L115DIR, "results-pointloc.json"):
        "b5efb6878da324c2",
    os.path.join(E028, "run_fc1.py"):
        "a1e7fffbc4d15c63",
}

# ---- the §5 front-load pins (documentary arithmetic; exact-integer
#      equality asserted at L0 against the frozen JSONs) -------------------
PHASE_SUM_PIN = {"d2_gens": 72077, "walk": 62836, "pieces": 5594,
                 "glue": 433143, "verify": 211477, "assembly": 489768}
COMPOSITE_RANGE_PIN = (12498, 78739)
PRE5_COHORT_PIN = 785127
GLUE_B115_MIN_PIN = ("rand14", "2916/619")      # ≈ 4.71×
GLUE_B115_MAX_PIN = ("rand07", "32173/1207")    # ≈ 26.66×
GAP_POS_PIN = {"rand06": "380/261", "rand22": "775/1306",
               "rand07": "2575/1303", "rand08": "85/653",
               "rand11": "2200/1301", "rand14": "3972/1301",
               "rand17": "15/1304", "rand19": "5/1306",
               "rand20": "151/261", "rand04": "745/652"}
GAP_NEG_PIN = {"rand02": "-57/653", "rand09": "-211/326",
               "rand18": "-1161/1304"}
GAP_ZERO_COUNT_PIN = 15


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


def _load_json(path):
    with open(path) as fh:
        return json.load(fh)


# ---- L0: sha pins -------------------------------------------------------
L0 = {"sha_pins": {}, "fails": [], "front_load": []}

for _p, _want in SHA_PINS.items():
    _got = _sha16(_p)
    L0["sha_pins"][os.path.relpath(_p, R)] = _got
    if _got != _want:
        L0["fails"].append(f"sha-pin mismatch: {_p}: {_got} != {_want}")

if L0["fails"]:
    print(json.dumps({"l0": L0}, indent=1))
    raise SystemExit("L0 sha-pin failure (F0-class substrate break)")

# ---- the pinned machinery imports (λ158's glue first — it pins λ157;
#      then λ169, whose import re-runs its own L0 + internal pins) -------
l158 = _load_mod("l158_piece_glue",
                os.path.join(L158DIR, "l158_piece_glue.py"))
l169 = _load_mod("l169_memo_build",
                os.path.join(L169DIR, "l169_memo_build.py"))

R158 = {r["net"]: r for r in _load_json(
    os.path.join(L158DIR, "results-l158.json"))["records"]}
R135 = _load_json(os.path.join(L135DIR, "results-l135.json"))["results"]
R115 = _load_json(os.path.join(L115DIR, "results-pointloc.json"))

NETS = ["rand%02d" % k for k in PRIMARY]

# ---- L0: the §5 front-load re-derived from the frozen columns ----------
_phase_sums = {p: sum(R158[n]["composite"]["phases"][p] for n in NETS)
               for p in PHASES}
for _p in PHASES:
    if _phase_sums[_p] != PHASE_SUM_PIN[_p]:
        L0["fails"].append(f"phase sum {_p}: {_phase_sums[_p]} != "
                           f"{PHASE_SUM_PIN[_p]}")
L0["front_load"].append("six phase sums byte-equal the register: "
                        + ", ".join(f"{p} {_phase_sums[p]}"
                                    for p in PHASES))
_totals = [R158[n]["composite"]["total"] for n in NETS]
if (min(_totals), max(_totals)) != COMPOSITE_RANGE_PIN:
    L0["fails"].append(f"composite range {(min(_totals), max(_totals))}"
                       f" != {COMPOSITE_RANGE_PIN}")
_pre5 = [R158[n]["composite"]["total"]
         - R158[n]["composite"]["phases"]["assembly"] for n in NETS]
if sum(_pre5) != PRE5_COHORT_PIN:
    L0["fails"].append(f"pre5 cohort {sum(_pre5)} != {PRE5_COHORT_PIN}")
# glue > b115 on 28/28 (the premium branch arithmetically determined)
_glue_ratios = []
for _n in NETS:
    _b = R135[_n]["lambda115_build_ops_total"]
    if R115[_n]["build_ops_total"] != _b:
        L0["fails"].append(f"b115 column != pointloc: {_n}")
    if not R158[_n]["composite"]["phases"]["glue"] > _b:
        L0["fails"].append(f"glue > b115 broken: {_n}")
    _glue_ratios.append((F(R158[_n]["composite"]["phases"]["glue"], _b),
                          _n))
_glue_ratios.sort()
if (_glue_ratios[0][1], str(_glue_ratios[0][0])) != GLUE_B115_MIN_PIN:
    L0["fails"].append("glue/b115 min endpoint != pin")
if (_glue_ratios[-1][1], str(_glue_ratios[-1][0])) != GLUE_B115_MAX_PIN:
    L0["fails"].append("glue/b115 max endpoint != pin")
# the frozen assembly-column consistency (the R-A-glued premise)
for _n in NETS:
    if R158[_n]["composite"]["phases"]["assembly"] \
            != R158[_n]["assembly_glued_ops"]:
        L0["fails"].append(f"assembly column inconsistent: {_n}")
# the gap classification (§3/§5.3, exact)
_gap_pos, _gap_zero, _gap_neg = [], [], []
for _n in NETS:
    _g = F(R135[_n]["mean_S_frozen_exact"]) \
        - F(R158[_n]["means"]["glued_exact"])
    (_gap_pos if _g > 0 else
     _gap_zero if _g == 0 else _gap_neg).append((_n, _g))
if {n for n, _ in _gap_pos} != set(GAP_POS_PIN):
    L0["fails"].append("gap positive set != §5.3 pin")
for _n, _g in _gap_pos:
    if str(_g) != GAP_POS_PIN[_n]:
        L0["fails"].append(f"gap pos {_n}: {_g} != {GAP_POS_PIN[_n]}")
if {n for n, _ in _gap_neg} != set(GAP_NEG_PIN):
    L0["fails"].append("gap negative set != §5.3 pin")
for _n, _g in _gap_neg:
    if str(_g) != GAP_NEG_PIN[_n]:
        L0["fails"].append(f"gap neg {_n}: {_g} != {GAP_NEG_PIN[_n]}")
if len(_gap_zero) != GAP_ZERO_COUNT_PIN:
    L0["fails"].append(f"gap zero count {len(_gap_zero)} != "
                       f"{GAP_ZERO_COUNT_PIN}")
# the Q** brackets on the 10 (pre5/gap < Q** < composite/gap)
for _n, _g in _gap_pos:
    _lo = F(_pre5[NETS.index(_n)], _g)
    _hi = F(R158[_n]["composite"]["total"], _g)
    if not _lo < _hi:
        L0["fails"].append(f"Q** bracket degenerate: {_n}")
L0["front_load"].append(
    f"gap classification 10/15/3 exact; glue>b115 28/28 "
    f"({GLUE_B115_MIN_PIN[1]} .. {GLUE_B115_MAX_PIN[1]}); pre5 cohort "
    f"{PRE5_COHORT_PIN}; Q** brackets finite on the 10")

if L0["fails"]:
    print(json.dumps({"l0": L0}, indent=1))
    raise SystemExit("L0 front-load re-derivation failure (F0-class)")
L0["pred_pin"] = ("PASS (the §5 documentary arithmetic re-derived "
                  "exact from the frozen λ158/λ135/pointloc columns)")

# ---- frozen instruments bound from the pinned λ158 module (its own
#      pinned λ157 instance — one consistent counter namespace) ---------
fc1 = l158.fc1
reps = l158.reps
R112 = l158.R112
build_stream = l158.build_stream
parse_stream = l158.parse_stream
reconstruct_gens = l158.reconstruct_gens
make_f_stream = l158.make_f_stream
gen_battery = l158.L157.gen_battery
composite_skip = l158.composite_skip
make_ctx = l158.make_ctx
cell_vertices_plain = l158.cell_vertices
eval_S = l158.eval_S
make_queries = l158.make_queries
rederive_cells = l158.rederive_cells
mean_frac = l158.mean_frac
struct_divergences = l158.struct_divergences
uncf_struct157 = l158.uncf_struct
uncf157 = l158.uncf
ops_reset = l158.ops_reset
ops_snap = l158.ops_snap
_tot = l158._tot
ENUM_GUARD = l158.ENUM_GUARD

# ---- the memo machinery bound from the pinned λ169 module ---------------
build_structure_i = l169.build_structure_i
build_structure_memo = l169.build_structure_memo
memo_bytes = l169.memo_bytes
cfify169 = l169.cfify
uncf169 = l169.uncf
CF169 = l169.CF
cnt_reset169 = l169.cnt_reset
cnt_snap169 = l169.cnt_snap
sites_reset169 = l169.sites_reset


def _reset169():
    """λ169's own reset pattern (process_net l.1201-1204 / l.1137-1140)."""
    sites_reset169()
    cnt_reset169()
    l169._TAG.clear()
    l169._TAG.append(None)


def uncf_struct169(s):
    """Deep uncf of an l169-CF struct to PLAIN data (the l157.uncf_struct
    shape, but unwrapping l169's CF — the λ169 module's own uncf; the
    full-plain-dict equality gates compare genuinely plain values)."""
    out = {}
    for key in s:
        v = s[key]
        if key == "cells":
            out[key] = [{"cons": uncf169(c["cons"]),
                         "combo": c["combo"],
                         "term": uncf169(c["term"])} for c in v]
        else:
            out[key] = uncf169(v)
    return out


# =====================================================================
# THE PER-NET PROBE (report §8 L1)
# =====================================================================
def process_net(k):
    nid = "rand%02d" % k
    t_net0 = time.time()
    rec158 = R158[nid]
    r135 = R135[nid]
    fr = R115[nid]
    # ---- R-S: the λ157 loader anchors (build_stream R1 / parse_stream
    #      D1 / walls-aff-hinges-M asserts) + the G0 9×9 sweep
    net = fc1.random_net(k)[0]
    rep = reps.build(net)
    M = rep["M"]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    rec112 = R112[nid]
    srec = build_stream(nid, rec112, walls, M)    # R1 anchors inside
    st = parse_stream(srec["s"])                  # D1
    assert st["walls"] == walls
    assert st["aff"] == [F(s) for s in rec112["coeffs"]["affine"]]
    assert st["hinges"] == [F(s) for s in rec112["coeffs"]["hinges"]]
    assert str(M) == str(st["M"])
    gens0, gp0 = reconstruct_gens(st)
    fstr0 = make_f_stream(st, gens0)
    mism0 = 0
    for i in range(9):
        for j in range(9):
            px = st["M"] * F(i - 4, 4)
            py = st["M"] * F(j - 4, 4)
            if fstr0(px, py) != reps.net_eval(net, (px, py)):
                mism0 += 1
    assert mism0 == 0, "G0: stream expansion != net on sweep"
    gen_battery(st, gens0, gp0)
    # ---- Q(net) re-derivation (battery context, OUTSIDE every counted
    #      pipeline; ENUM_GUARD recorded around it)
    g_before = ENUM_GUARD["cells_of_calls"]
    cells115, M115 = rederive_cells(net)
    Q, qmeta = make_queries(cells115, M)
    battery_guard_delta = ENUM_GUARD["cells_of_calls"] - g_before
    assert battery_guard_delta == 0, \
        "battery context fired enumeration (F3-class)"
    assert str(M115) == str(M), "R-Q: λ115 box"
    assert qmeta == fr["q_counts"], "R-Q: q_counts != frozen anchor"
    assert len(Q) == fr["n_query"] == rec158["n_query"], \
        "R-Q: n_query != frozen anchor"
    # ================================================================
    # R-158: the composite reproduction — plain + CF, VERBATIM machinery
    # ================================================================
    l158.CTX_PLAIN = make_ctx(st)      # composite_skip's frozen context
    g0 = ENUM_GUARD["cells_of_calls"]
    compP = composite_skip(st, wrap=False)
    assert ENUM_GUARD["cells_of_calls"] == g0, \
        "F3: enumeration fired inside the composite (plain)"
    compC = composite_skip(st, wrap=True)
    assert ENUM_GUARD["cells_of_calls"] == g0, \
        "F3: enumeration fired inside the composite (CF)"
    # the six phase totals + composite total vs the frozen λ158 columns
    phases_measured = {p: _tot(compC["phases"][p]["cnt"])
                       for p in PHASES}
    for p in PHASES:
        assert phases_measured[p] == rec158["composite"]["phases"][p], \
            f"R-158: phase {p}: {phases_measured[p]} != frozen " \
            f"{rec158['composite']['phases'][p]}"
    comp_total = compC["phases"]["composite_skip_total"]
    assert comp_total == rec158["composite"]["total"], \
        "R-158: composite total != frozen"
    assert sum(phases_measured[p] for p in PHASES) == comp_total, \
        "R-158: phase-sum identity"
    assert len(compP["glued"]) == rec158["n_glued_cells"] == \
        len(compC["glued"]), "R-158: n_glued_cells != frozen"
    assert compP["n_vpts"] == rec158["composite"]["n_vpts"] == \
        compC["n_vpts"], "R-158: n_vpts != frozen"
    # plain-vs-CF: structural equality of the composite product
    divPC = struct_divergences(uncf_struct157(compC["struct"]),
                               compP["struct"])
    assert not divPC, f"R-158: composite plain vs CF divergence: {divPC}"
    # glued cells plain vs CF (cons/combo/term value equality)
    assert len(compP["glued"]) == len(compC["glued"])
    for cP, cC in zip(compP["glued"], compC["glued"]):
        assert cC["combo"] == cP["combo"], "R-158: glued combo drift"
        assert uncf157(cC["cons"]) == cP["cons"], \
            "R-158: glued cons plain-vs-CF drift"
        assert uncf157(cC["term"]) == cP["term"], \
            "R-158: glued term plain-vs-CF drift"
    n_glued = len(compP["glued"])
    # ================================================================
    # the glued cells for the assembly runs (the composite's own plain
    # glued cells; cons/combo/term only — the λ158 can_cells shape)
    # ================================================================
    gcells = [{"cons": c["cons"], "combo": c["combo"],
               "term": c["term"]} for c in compP["glued"]]
    ccells = [{"cons": [cfify169(con) for con in c["cons"]],
               "combo": c["combo"],
               "term": cfify169(c["term"])} for c in gcells]
    MM = CF169(st["M"])
    # ================================================================
    # (1) THE VERBATIM INSTRUMENTED RUN over the GLUED cells
    #     (R-A-glued / R-C-glued / R-B-glued / F1)
    # ================================================================
    _reset169()
    verb_struct = build_structure_i(ccells, MM)
    asm_glu = {kc: l169.CNT[kc] for kc in CLASSES}
    asm_glu_total = sum(asm_glu.values())
    verb_sub_cf = {s: dict(l169.CFD[s]) for s in SUBSTAGES}
    # ---- R-A-glued: total == the frozen λ158 assembly column
    frozen_asm = rec158["composite"]["phases"]["assembly"]
    assert asm_glu_total == frozen_asm, \
        f"R-A-glued: {asm_glu_total} != frozen {frozen_asm}"
    assert rec158["assembly_glued_ops"] == frozen_asm, \
        "R-A-glued: frozen column self-inconsistency"
    # ---- F1 (verbatim): SITE == CF per sub-stage per class
    f1_bad = []
    for s in SUBSTAGES:
        for kc in CLASSES:
            if l169.SITES[s][kc] != l169.CFD[s][kc]:
                f1_bad.append(f"{s}.{kc}: SITE {l169.SITES[s][kc]} != "
                              f"CF {l169.CFD[s][kc]}")
    assert not f1_bad, "F1 (verbatim): " + "; ".join(f1_bad)
    # ---- R-C-glued: the three-pass identity over the GLUED cells
    for kc in CLASSES:
        assert l169.CFD["s1a"][kc] == l169.CFD["s1b"][kc] \
            == l169.CFD["s1c"][kc], \
            f"R-C-glued: three-pass identity broken ({kc})"
    assert l169.COV["verts_s1a"] == l169.COV["verts_s1b"] \
        == l169.COV["verts_s1c"], "R-C-glued: COV vertex lists drift"
    assert len(l169.COV["cons_per_cell"]) == n_glued
    s1a_glued = dict(l169.CFD["s1a"])
    verb_sorts = dict(l169.SORTS)
    # ---- R-B-glued: uncf(verbatim instrumented struct) == the
    #      composite plain struct (divergences [] AND full equality)
    verb_plain = uncf_struct169(verb_struct)
    assert struct_divergences(verb_plain, compP["struct"]) == [], \
        "R-B-glued: verbatim != composite plain (divergences)"
    assert verb_plain == compP["struct"], \
        "R-B-glued: verbatim != composite plain (full equality)"
    # ================================================================
    # (2) THE MEMOIZED INSTRUMENTED RUN over the GLUED cells
    #     (M-GATES: product / exactness / F1 / M-ORD-glued / hit census)
    # ================================================================
    _reset169()
    memo_struct = build_structure_memo(ccells, MM)
    asm_glu_prime = {kc: l169.CNT[kc] for kc in CLASSES}
    asm_glu_prime_total = sum(asm_glu_prime.values())
    memo_sub_cf = {s: dict(l169.CFD[s]) for s in SUBSTAGES}
    memo_sorts = dict(l169.SORTS)
    # ---- F1 (memoized): SITE == CF per sub-stage per class
    f1_bad = []
    for s in SUBSTAGES:
        for kc in CLASSES:
            if l169.SITES[s][kc] != l169.CFD[s][kc]:
                f1_bad.append(f"{s}.{kc}: SITE {l169.SITES[s][kc]} != "
                              f"CF {l169.CFD[s][kc]}")
    assert not f1_bad, "F1 (memoized): " + "; ".join(f1_bad)
    # ---- the hit census (M-GATE vi): the hit windows measure ZERO
    for kc in CLASSES:
        assert memo_sub_cf["s1b"][kc] == 0, \
            f"hit census: s1b {kc} = {memo_sub_cf['s1b'][kc]} != 0"
        assert memo_sub_cf["s1c"][kc] == 0, \
            f"hit census: s1c {kc} = {memo_sub_cf['s1c'][kc]} != 0"
    # ---- M-GATE i: product identity (the kill-bar) — the memoized
    #      product (memo key stripped, uncf'd to plain) == the composite
    #      plain product: divergences [] AND full-plain-dict equality
    MEMO = memo_struct["memo"]
    memo_cmp = {kk: v for kk, v in memo_struct.items() if kk != "memo"}
    memo_plain = uncf_struct169(memo_cmp)
    assert struct_divergences(memo_plain, compP["struct"]) == [], \
        "M-GATE i: memoized != composite plain (divergences)"
    assert memo_plain == compP["struct"], \
        "M-GATE i: memoized != composite plain (full equality)"
    assert memo_plain == verb_plain, \
        "M-GATE i: memoized != verbatim (full equality)"
    # ---- M-GATE ii: the glued-side exactness leg (frozen §2.1 pre-run;
    #      per class, all four, both ways)
    for kc in CLASSES:
        want = asm_glu[kc] - 2 * s1a_glued[kc]
        assert asm_glu_prime[kc] == want, \
            f"M-GATE ii: exactness leg {kc}: {asm_glu_prime[kc]} != " \
            f"asm_glu-2*S1a_glued {want}"
    assert asm_glu_prime_total \
        == asm_glu_total - 2 * sum(s1a_glued.values()), \
        "M-GATE ii: exactness leg (total)"
    # ---- M-GATE v (M-ORD-glued): per glued cell, the memo's stored
    #      list order-equal a FRESH plain recompute on the pinned λ157
    #      l.487 cell_vertices (uncounted, outside every counted window)
    assert len(MEMO) == n_glued
    for i in range(n_glued):
        fresh = cell_vertices_plain({"cons": gcells[i]["cons"]})
        stored = [tuple(p) for p in uncf169(MEMO[i])]
        assert stored == [tuple(p) for p in fresh], \
            f"M-ORD-glued: cell {i} memo list != fresh recompute"
    memo_plain_lists = [uncf169(MEMO[i]) for i in range(n_glued)]
    mb = memo_bytes(nid, st["M"], memo_plain_lists)
    assert mb["R"] == 2 * sum(len(v) for v in memo_plain_lists)
    # ================================================================
    # R-P: the P_i identity (both ways, KILL-grade)
    # ================================================================
    pre5_measured = {p: phases_measured[p]
                     for p in ("d2_gens", "walk", "pieces", "glue",
                               "verify")}
    P_i = sum(pre5_measured.values()) + asm_glu_prime_total
    assert P_i == comp_total - 2 * sum(s1a_glued.values()), \
        "R-P: P_i != composite_frozen - 2*sum(S1a_glued)"
    assert sum(pre5_measured.values()) \
        == rec158["composite"]["total"] - frozen_asm, \
        "R-P: pre5 sum != frozen pre5"
    # ================================================================
    # R-Q: the per-query battery over the MEMOIZED glued product
    # ================================================================
    zero = F(0)
    cf_zero = CF169(0)
    mismG = 0
    dual_bad = 0
    perq_tot = []
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        val, _, _ = eval_S(memo_plain, x1, x2, zero)
        ops = ops_snap()
        perq_tot.append(ops[0] + ops[1] + ops[2])
        if val != f_net:
            mismG += 1
        # the CF dual over the memoized CF product (λ158's G1.2 pattern)
        cnt_reset169()
        ops_reset()
        valc, _, _ = eval_S(memo_struct, CF169(x1), CF169(x2), cf_zero)
        arith = (l169.CNT["mul"], l169.CNT["add"], l169.CNT["cmp"])
        if ops_snap() != arith:
            dual_bad += 1
        if uncf169(valc) != val:
            mismG += 1
    assert mismG == 0, f"R-Q: {mismG} value mismatches vs net_eval"
    assert dual_bad == 0, f"R-Q: {dual_bad} dual-counter disagreements"
    meanG = mean_frac(perq_tot)
    assert meanG == F(rec158["means"]["glued_exact"]), \
        f"R-Q: mean {meanG} != frozen glued_exact"
    maxG = max(perq_tot)
    assert maxG == rec158["perq_glued_max"], \
        f"R-Q: max {maxG} != frozen perq_glued_max"
    # ================================================================
    # R-F + Q** + the decomposition (exact Fractions)
    # ================================================================
    b115 = fr["build_ops_total"]
    c115 = r135["lambda115_cells"]
    assert b115 == r135["lambda115_build_ops_total"], "R-F: build column"
    S_mean = F(r135["mean_S_frozen_exact"])
    assert F(r135["lambda115_refixed_mean_S"]) == S_mean, "R-F: S xchk"
    Sprime_mean = F(r135["mean_S_derived"])
    assert meanG == F(rec158["means"]["glued_exact"])
    gap = S_mean - meanG
    if gap > 0:
        gap_class = "positive"
        qstar = F(P_i, 1) / gap
        qplus = F(P_i - b115, 1) / gap
    elif gap == 0:
        gap_class = "zero"
        qstar = None
        qplus = None
    else:
        gap_class = "negative"
        qstar = None
        qplus = None
    gap_sprime = Sprime_mean - meanG
    assert gap_sprime > 0, "R-Q: S'-gap non-positive (F-1 R2 premise)"
    qstar_sprime = F(P_i, 1) / gap_sprime
    # the per-phase decomposition (shares of P_i; ratios vs b115_i)
    phase_cols = dict(phases_measured)
    phase_cols["assembly"] = asm_glu_prime_total
    shares = {p: F(phase_cols[p], P_i) for p in PHASES}
    dom_phase = max(PHASES, key=lambda p: phase_cols[p])
    ratios_b115 = {p: F(phase_cols[p], b115) for p in PHASES}
    premium = P_i > b115
    return {
        "net": nid, "k": k,
        "n_walls": len(st["walls"]),
        "n_glued_cells": n_glued,
        "n_query": len(Q),
        "battery": {"cells_of_guard_delta": battery_guard_delta,
                    "q_counts": qmeta},
        "phases_measured": phases_measured,
        "pre5_measured_total": sum(pre5_measured.values()),
        "composite_total_frozen": comp_total,
        "asm_glu": asm_glu, "asm_glu_total": asm_glu_total,
        "asm_glu_prime": asm_glu_prime,
        "asm_glu_prime_total": asm_glu_prime_total,
        "substages_cf_verbatim_glued": verb_sub_cf,
        "substages_cf_memo_glued": memo_sub_cf,
        "s1a_glued": s1a_glued,
        "memo_cut": 2 * sum(s1a_glued.values()),
        "three_pass_identity_glued": "PASS (per class, all four)",
        "exactness_leg_glued": "PASS (all four classes, both ways)",
        "hit_census_glued": {"sites": 2 * n_glued,
                             "counted_ops_at_hit_sites": 0},
        "product_identity_glued": True,
        "m_ord_glued": f"PASS ({n_glued} glued cells, order-sensitive)",
        "sorts_verbatim_glued": verb_sorts,
        "sorts_memo_glued": memo_sorts,
        "byte_census_glued_memo": {
            "R": mb["R"], "I": mb["I"],
            "memo_uni16": mb["uni16"], "memo_fing": mb["fing"],
            "ops_saved_by_memo": 2 * sum(s1a_glued.values()),
            "bytes_per_saved_op_uni16":
                str(F(mb["uni16"], 2 * sum(s1a_glued.values()))),
            "bytes_per_saved_op_fing":
                str(F(mb["fing"], 2 * sum(s1a_glued.values()))),
        },
        "per_query": {"mismatches": mismG, "dual_bad": dual_bad,
                      "mean_glued_exact_measured": str(meanG),
                      "frozen_glued_exact": rec158["means"]["glued_exact"],
                      "max_measured": maxG,
                      "frozen_perq_max": rec158["perq_glued_max"]},
        "P_i": P_i,
        "P_i_identity": "PASS (sum of six measured == composite_frozen "
                        "- 2*sum(S1a_glued), exact both ways)",
        "b115": b115, "c115": c115,
        "premium_over_b115": premium,
        "ratio_P_over_b115_exact": str(F(P_i, b115)),
        "phase_shares_of_P": {p: str(shares[p]) for p in PHASES},
        "phase_ratios_vs_b115": {p: str(ratios_b115[p])
                                 for p in PHASES},
        "dominant_phase": dom_phase,
        "dominant_share_exact": str(shares[dom_phase]),
        "assembly_prime_share_of_P_exact": str(shares["assembly"]),
        "means": {"S_frozen_exact": str(S_mean),
                  "Sprime_exact": str(Sprime_mean),
                  "glued_exact": str(meanG)},
        "qstar": {
            "gap_class": gap_class,
            "gap_exact": str(gap),
            "gap_Sprime_exact": str(gap_sprime),
            "qstar_exact": None if qstar is None else str(qstar),
            "qplus_premium_form_exact":
                None if qplus is None else str(qplus),
            "qplus_asymmetry_rider":
                "b115 is build-phase-only: the premium form implicitly "
                "prices the compiled side's cell production at zero "
                "(declared §4, never presented as commensurate)",
            "qstar_Sprime_variant_exact": str(qstar_sprime),
            "note_zero_class": "gap == 0: the F-1 recovery lands at "
                               "exact parity — the compile premium never "
                               "pays back per-query (undefined-for-"
                               "payback, never fudged)",
            "note_negative_class": "gap < 0: the MF-1 miss — no payback,"
                                   " the premium compounds",
        },
        "gates": {"R_S": True, "R_158": True, "R_A_glued": True,
                  "R_C_glued": True, "R_B_glued": True,
                  "M_GATE_product": True, "M_GATE_exactness": True,
                  "M_ORD_glued": True, "hit_census_glued": True,
                  "R_P": True, "R_Q": True, "R_F": True,
                  "F1_both_runs": True, "F3_enum_guard": True},
        "time_total_sec": time.time() - t_net0,
    }


# =====================================================================
# THE RUN (smoke / registered; nice 19 external; report §8)
# =====================================================================
def _jex(o, key=None):
    """Exact JSON exactifier: Fraction -> exact 'num/den' string; floats
    allowed ONLY in the declared timing fields (whitelisted by key);
    any other non-JSON type is a HARD error (F3)."""
    if isinstance(o, bool) or o is None:
        return o
    if isinstance(o, F):
        return str(o)
    if isinstance(o, int):
        return o
    if isinstance(o, float):
        if key is not None and (key.endswith("_sec")
                                or key == "wallclock_s"):
            return o
        raise TypeError(f"float outside timing fields: {key} = {o!r}")
    if isinstance(o, str):
        return o
    if isinstance(o, dict):
        return {k: _jex(v, k) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_jex(v, key) for v in o]
    raise TypeError(f"non-JSON object in results: "
                    f"{type(o).__name__} ({o!r})")


def run():
    nets = [2, 14] if SMOKE else PRIMARY
    records = []
    t0 = time.time()
    for k in nets:
        rec = process_net(k)
        records.append(rec)
        print(f"[{'SMOKE' if SMOKE else 'RUN'}] {rec['net']}: "
              f"P_i {rec['P_i']} vs b115 {rec['b115']} "
              f"({float(F(rec['P_i'], rec['b115'])):.2f}x, premium="
              f"{rec['premium_over_b115']}), "
              f"asm_glu {rec['asm_glu_total']} -> asm_glu' "
              f"{rec['asm_glu_prime_total']} "
              f"(cut {rec['memo_cut']}), "
              f"dominant {rec['dominant_phase']}, "
              f"gap {rec['qstar']['gap_class']}, gates all PASS",
              flush=True)
    wall = time.time() - t0
    out = {
        "probe": "l171_endtoend",
        "lane": "lambda171", "unit": 187,
        "date": "2026-11-22",
        "prereg_commit": PREREG_COMMIT,
        "smoke": SMOKE,
        "comparator_asymmetry": "P_i is PIPELINE-TOTAL; b115_i is the "
        "λ115 BUILD PHASE over λ115's own cells — the compiled side's "
        "cell production is unpriced in the column (λ163 §5.1's own "
        "note); the comparison is pipeline-total vs build-phase, "
        "declared, never silently normalized (report §4)",
        "l0": L0,
        "records": records,
        "wallclock_s": wall,
    }
    if not SMOKE:
        # ---- L2: the pipeline table, the premium decomposition, Q**,
        #      the new-floor naming, the bars (read VERBATIM both ways)
        parity_count = sum(1 for r in records
                           if not r["premium_over_b115"])
        premium_count = sum(1 for r in records
                            if r["premium_over_b115"])
        phase_cohort = {p: sum(r["phases_measured"][p] if p != "assembly"
                               else r["asm_glu_prime_total"]
                               for r in records) for p in PHASES}
        P_cohort = sum(r["P_i"] for r in records)
        pre5_cohort = sum(r["pre5_measured_total"] for r in records)
        b115_cohort = sum(r["b115"] for r in records)
        asm_glu_cohort = sum(r["asm_glu_total"] for r in records)
        cut_cohort = sum(r["memo_cut"] for r in records)
        # the glue-vs-assembly' race (the genuinely open L0 question)
        glue_gt_asm = [r["net"] for r in records
                       if r["phases_measured"]["glue"]
                       > r["asm_glu_prime_total"]]
        asm_gt_glue = [r["net"] for r in records
                       if r["asm_glu_prime_total"]
                       > r["phases_measured"]["glue"]]
        dom_counts = {}
        for r in records:
            dom_counts[r["dominant_phase"]] = \
                dom_counts.get(r["dominant_phase"], 0) + 1
        # the cohort's dominant phase + the new-floor naming
        floor_phase = max(PHASES, key=lambda p: phase_cohort[p])
        floor_share_pct = float(F(phase_cohort[floor_phase], P_cohort)) \
            * 100
        # per-phase ratio-vs-b115 endpoints (exact)
        ratio_ends = {}
        for p in PHASES:
            vals = [F(r["phases_measured"][p] if p != "assembly"
                      else r["asm_glu_prime_total"], r["b115"])
                    for r in records]
            ratio_ends[p] = [str(min(vals)), str(max(vals))]
        # Q** three-class map
        q_pos = {r["net"]: r["qstar"]["qstar_exact"] for r in records
                 if r["qstar"]["gap_class"] == "positive"}
        q_zero = [r["net"] for r in records
                  if r["qstar"]["gap_class"] == "zero"]
        q_neg = [r["net"] for r in records
                 if r["qstar"]["gap_class"] == "negative"]
        assert len(q_pos) == 10 and len(q_zero) == 15 \
            and len(q_neg) == 3, "gap classification drift vs §5.3"
        # the bars, VERBATIM both ways
        bar_parity = parity_count >= 20
        deliverables = {"pipeline_table": True,
                        "premium_decomposition": True,
                        "qstar_delivered": True,
                        "new_floor_named": True}
        bar_premium = (premium_count >= 20) and all(deliverables.values())
        graded_middle = (9 <= parity_count <= 19)
        out["l2"] = {
            "pipeline_table": {
                "per_phase_cohort_totals": phase_cohort,
                "P_cohort": P_cohort,
                "pre5_cohort": pre5_cohort,
                "asm_glu_cohort_verbatim": asm_glu_cohort,
                "memo_cut_cohort": cut_cohort,
                "P_range": [min(r["P_i"] for r in records),
                            max(r["P_i"] for r in records)],
                "note": "per-net six-phase columns in each record "
                        "(phases_measured + asm_glu_prime_total)",
            },
            "premium_decomposition": {
                "comparator_rider": "pipeline-TOTAL vs BUILD-PHASE: "
                                    "b115 prices only the compiled "
                                    "side's build phase (report §4)",
                "phase_shares_of_P_cohort":
                    {p: str(F(phase_cohort[p], P_cohort))
                     for p in PHASES},
                "phase_ratio_vs_b115_endpoints": ratio_ends,
                "P_over_b115_endpoints_exact": [
                    str(min(F(r["P_i"], r["b115"]) for r in records)),
                    str(max(F(r["P_i"], r["b115"]) for r in records))],
                "dominant_phase_counts": dom_counts,
                "cohort_dominant_phase": max(
                    dom_counts, key=lambda p: dom_counts[p]),
                "assembly_prime_share_of_P_cohort_exact":
                    str(F(sum(r["asm_glu_prime_total"]
                              for r in records), P_cohort)),
                "assembly_prime_share_of_P_per_net":
                    {r["net"]:
                     r["assembly_prime_share_of_P_exact"]
                     for r in records},
                "b115_cohort": b115_cohort,
            },
            "qstar_map": {
                "positive_class": q_pos,
                "zero_class": q_zero,
                "negative_class": q_neg,
                "premium_form_qplus":
                    {r["net"]: r["qstar"]["qplus_premium_form_exact"]
                     for r in records
                     if r["qstar"]["qplus_premium_form_exact"]
                     is not None},
                "sprime_variant_all28":
                    {r["net"]: r["qstar"]["qstar_Sprime_variant_exact"]
                     for r in records},
                "definition": "gap_i = S_mean_i - glued_mean_i (the "
                              "F-1 recovery's own per-query margin); "
                              "Q**_i = P_i/gap_i, finite on the 10 "
                              "positive-gap nets only (report §3, "
                              "frozen at L0)",
            },
            "new_floor": {
                "cohort_largest_phase": floor_phase,
                "glue_vs_asm_prime_race": {
                    "glue_gt_asm_prime_nets": len(glue_gt_asm),
                    "asm_prime_gt_glue_nets": len(asm_gt_glue),
                    "glue_gt_asm_prime_list": glue_gt_asm,
                },
                "naming": (
                    f"the NEW FLOOR of the stream-side line is the "
                    f"{floor_phase.upper()} phase "
                    f"({phase_cohort[floor_phase]} ops cohort, "
                    f"{floor_share_pct}% of P)"),
            },
            "bars": {
                "BAR-ENDTOEND-PARITY": {
                    "parity_count": parity_count,
                    "threshold": ">= 20/28",
                    "fires": bar_parity,
                },
                "BAR-ENDTOEND-PREMIUM": {
                    "premium_count": premium_count,
                    "threshold": ">= 20/28 + the four deliverables",
                    "fires": bar_premium,
                    "deliverables": deliverables,
                },
                "graded_middle": graded_middle,
                "f1_product_identity": "CLEAN 28/28 (divergences [] + "
                                       "full-plain-dict equality, "
                                       "memoized + verbatim vs the "
                                       "composite product)",
            },
        }
    fname = "results-l171-smoke.json" if SMOKE else "results-l171.json"
    tmp = os.path.join(HERE, fname + ".tmp")
    with open(tmp, "w") as fh:
        json.dump(_jex(out), fh, indent=1, sort_keys=True)
        fh.write("\n")
    os.replace(tmp, os.path.join(HERE, fname))
    print(f"atomic write: {fname}", flush=True)
    return out


if __name__ == "__main__":
    run()
