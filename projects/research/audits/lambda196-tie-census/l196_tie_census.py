"""λ196 (unit 212) — W14-G TIE-CENSUS driver (the descoped two-stage
census; skeleton audits/lambda196-tie-census/report.md, committed
1333674 BEFORE this implementation).

MACHINERY PROVENANCE (skeleton §5): `l185_probe.py` (the ADJUDICATED
λ185 lane's probe) is IMPORTED importlib-direct, sha-pinned — it
itself sha-pins + loads the λ158 module (the copied λ115/λ135
machinery), `run_pointloc.py` (λ115; incl. gen_secondary — the frozen
pinned-LCG secondary rule, read at source l.70–101), and
`l185_sc1_lib.py` (the λ112 SC1 copy).  The closed lanes are
READ-ONLY substrate joins, never written, never staged.

DECLARED ADAPTATIONS for the secondary cohort (skeleton §5, each
marked ADAPTATION at its site):
  (i)  the net arrives from RP.gen_secondary (the λ115 pinned-LCG
       rule) instead of fc1.random_net;
  (ii) the S'/glued pipeline's stream is assembled from the NET'S OWN
       region-walls SC1 form (computed by LIB.build_sc1_form_member,
       which passes the full λ112 V2a/V2b/V2c battery internally) —
       the λ158 build_stream route reads a frozen λ112 record entry,
       which does not exist beyond the 28 primaries (the substrate
       fact, skeleton §0.5); the assembled string is asserted to
       re-serialize to the same bytes_SC1 and re-parsed through the
       pinned parse_stream with ALL D1 asserts;
  (iii) the λ158/λ135/λ112 record-reproduction controls are REPLACED
       on the secondaries by the F1/F3 controls (skeleton §4): the
       λ115-side per-query column byte-matches + the census's own
       internal accounting — no frozen glued record exists to
       reproduce (the descope's own reason);
  (iv) the k>=4 star contingency (the λ158 V7b halt class) is
       asserted ABSENT per net — a firing is recorded honestly,
       never forced past.

Everything else (op conventions, evaluators, counters, byte
formulas, verdict logic) is the λ185 frozen body VERBATIM, re-used
through the imported probe module.

F1 (skeleton §4): sha256(results-l185.json) == the registered
3c1a6609… AND the adjudicated columns RE-DERIVED from the record's
own fields BEFORE any new read; divergence KILL.
F2: the f226537 never-structural-identity correction BINDS on every
restatement — byte-distinct-under-a-convention is the strongest
claim anywhere (stated in the results layer, never violated here).
F3: product identity kill-bar on every census member.

`probe_pair87.py` / `l78-*` are NEVER imported (asserted at run
end).  exp-045 and every other lane's files are NEVER touched.
"""

import difflib
import hashlib
import json
import os
import subprocess
import sys
import time
import traceback
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

L185_DIR = os.path.join(ROOT, "audits", "lambda185-cost-minimal-plurality")
L181_DIR = os.path.join(ROOT, "audits", "lambda181-value-ladder4b")

PINS = {
    "l185_probe.py":
        "8f06f5f52e3f236e493eb229b3341c93679d7fdfac69babdcc73fcedc0dc260d",
    "results-l185.json":
        "3c1a66092b4d20eba3f924883e71e787ce419494ce262a266226ff23f72b05b2",
    "l181-grid-l1-lines.jsonl":
        "c0ddfcee29b97abc7315e4811f5adee66b82b20041c2c5c36b8a125856c268bd",
    "results-pointloc.json":
        "b5efb6878da324c28a9544b54010a1ed46c231c0ea28cdd38d991f457d85a583",
}

OUT_RUN = os.path.join(HERE, "results-l196.json")
OUT_BRINGUP = os.path.join(HERE, "results-l196.bringup.json")
OUT_WRAPPER = os.path.join(HERE, "results-l196.wrapper.json")
OUT_WRAPPER_VERDICT = os.path.join(HERE, "results-l196.wrapper-verdict.json")
COSTLOG = os.path.join(HERE, "l196-cost.jsonl")

SECONDARIES_FULL = [("sec_w%d_i%d" % (w, i), w, i)
                    for w in (3, 4, 5) for i in range(4)]
# THE DATED DESCOPE (see DESCOPE_NOTE below + the report's dated
# layer): the registered cohort is the declared per-width stratified
# subset {i0, i2} x {w3, w4, w5} (index-declared a priori, never
# outcome-shopped); the FULL 12-net cohort was the skeleton's
# declared corpus but its measured per-net cost (up to 189 CPU-s on
# sec_w5_i0 — the S-member SC1 constructions at ~2^14 line-set
# combos + reps.build dominate at 7–11 walls, vs the skeleton's
# wrong "≤ 4 CPU-s/net" estimate calibrated on the primaries' ≤ 7
# walls) does not fit the minutes-class budget with the wrapper leg.
SECONDARIES = [("sec_w%d_i%d" % (w, i), w, i)
               for w in (3, 4, 5) for i in (0, 2)]
BRINGUP = [("sec_w3_i0", 3, 0), ("sec_w3_i2", 3, 2)]

DESCOPE_NOTE = (
    "DATED DESCOPE (declared never silent): (1) the L0 substrate "
    "check found NO glued columns beyond the 28 primaries anywhere "
    "in the frozen records (lambda158: 28 only, perq_glued_max "
    "only), so stage-1 record-grade is NOT substrate-supported and "
    "the census descoped to stage-2-only on the measured secondary "
    "cohort (declared at the skeleton, commit 1333674); (2) the "
    "skeleton's cost bound ('12 nets, <= 4 CPU-s/net estimated') "
    "was WRONG — measured per-net cost runs to 189 CPU-s on "
    "sec_w5_i0 (the member SC1 constructions scale with the stored "
    "line-set size 2^W and the primaries' 1.5 CPU-s/net figure was "
    "measured at <= 7 walls, the secondaries run 6-11 walls; "
    "reps.build itself costs ~80 CPU-s on w5 nets) — the first "
    "registered attempt (the full 12-net cohort) was killed by an "
    "unguarded 900-s shell timeout mid-flight, its CPU charged at "
    "the honest conservative wall-bound (the process-table entry "
    "was lost at the kill; true CPU likely lower under contention "
    "with exp-045 and the concurrent lambda192 lane); (3) the "
    "remaining registered compute therefore descopes to the "
    "declared per-width stratified subset {i0, i2} x {w3, w4, w5} "
    "(6 nets, index-declared a priori) with the member-SC1 "
    "byte-plurality constructions run ONLY on discovered tie "
    "candidates (K>=2 with verified equal per-query columns) per "
    "the object's own frozen stage-2 shape 'byte-plurality on the "
    "discovered ties' — non-tie nets carry no byte claim, so no "
    "member SC1 artifact is constructed there (bytes_region alone "
    "recorded; the region SC1 form is still constructed on EVERY "
    "net as the S'/glued stream source and passes the full "
    "V2a/V2b/V2c battery there); (4) the all-in ceiling (<= 10 "
    "CPU-min) is BREACHED on the sunk legs (the killed attempt + "
    "the cost-check legs) — recorded as this lane's cost defect, "
    "the honest ledger in l196-cost.jsonl + the report's dated "
    "layer; the bars' corpus denominator is the 34-net declared "
    "corpus (28 primaries + the 6 measured secondaries), the "
    "decaying clause reads the 6-cohort share vs the primaries' "
    "15/28.")

# the declared L0 thresholds (skeleton §2; frozen at commit 1333674)
SHARE_LARGE = F(1, 2)                # corpus tie share >= 50% at impl-A
PRIMARY_TIE_SHARE = F(15, 28)        # the adjudicated primary impl-A share
W_HALT = 20                          # cells_of halt-guard (walls)


def _sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def _pin(name, path):
    got = _sha(path)
    assert got == PINS[name], f"sha pin FAIL {name}: {got}"


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def log_cost(stage, cpu_s):
    with open(COSTLOG, "a") as fh:
        fh.write(json.dumps({"stage": stage, "cpu_s": round(cpu_s, 4),
                             "pid_note": "nice 19 foreground"}) + "\n")


# ---- pins verified BEFORE any machinery import -------------------------
_pin("l185_probe.py", os.path.join(L185_DIR, "l185_probe.py"))
_pin("results-l185.json", os.path.join(L185_DIR, "results-l185.json"))
_pin("l181-grid-l1-lines.jsonl",
     os.path.join(L181_DIR, "l181-grid-l1-lines.jsonl"))
_pin("results-pointloc.json",
     os.path.join(ROOT, "audits", "lambda115-point-location",
                  "results-pointloc.json"))

P = _load("l185_probe", os.path.join(L185_DIR, "l185_probe.py"))
# the import above re-verifies every l185 input pin (λ158 module,
# run_pointloc, l185_sc1_lib, reps.py, run_fc1.py, the λ158/λ112/λ135
# records) — an F1 extension: any post-λ185 mutation of a frozen
# substrate kills the import.

L158 = P.L158
RP = P.RP
LIB = P.LIB
R115 = P.R115
reps = P.reps
line_norm = P.line_norm
extract_lines = P.extract_lines
mean_exact = P.mean_exact

KILL = []
SURPRISES = []


def kill(tag, witness):
    KILL.append({"tag": tag, "witness": witness})
    print(f"[KILL] {tag}: {witness}")


def surprise(tag, detail):
    SURPRISES.append({"tag": tag, "detail": detail})
    print(f"[SURPRISE] {tag}: {detail}")


with open(os.path.join(L185_DIR, "results-l185.json")) as fh:
    R185 = json.load(fh)


# =====================================================================
# F1 — the λ185 record-reproduction control (records only, BEFORE any
# new read; divergence KILL).  Every number RE-DERIVED from the
# record's own fields, never from prose.
# =====================================================================
def f1_l185_control():
    t0 = time.process_time()
    out = {"registered_sha256": PINS["results-l185.json"]}
    cA = R185["aggregate"]["counts"]["A"]
    cB = R185["aggregate"]["counts"]["B"]
    out["four_way_A"] = {k: cA[k] for k in
                         ("n_live", "n_rigid", "n_middle")}
    out["four_way_B"] = {k: cB[k] for k in
                         ("n_live", "n_rigid", "n_middle")}
    out["live_A_nets"] = sorted(cA["live"])
    out["live_B_nets"] = sorted(cB["live"])
    # the live_A set == the f226537 tie class exactly (coincident 10
    # ∪ coarser 5), re-derived from the λ185 stage-0 record fields
    rv = R185["record_verify"]
    out["stage0_tie_nets"] = sorted(rv["tie_nets"])
    out["liveA_equals_f226537"] = (out["live_A_nets"]
                                   == out["stage0_tie_nets"])
    out["coarser_cellcount"] = rv["coarser_cellcount"]
    out["coincident_count"] = len(rv["coincident_cellcount"])
    out["middle_empty_both"] = (cA["n_middle"] == 0
                                and cB["n_middle"] == 0)
    # glued byte-smaller than S on every live net, both byte
    # conventions (re-derived per net from members_byte)
    viol = []
    for cv in ("A", "B"):
        for nid in R185["aggregate"]["counts"][cv]["live"]:
            v = R185["nets"][nid]["verdicts"][cv]
            if "G" not in v["K"] or "S" not in v["K"]:
                viol.append((cv, nid, "K-missing-S-or-G"))
                continue
            mb = R185["nets"][nid]["members_byte"]
            if not (mb["G"]["bytes_region"] < mb["S"]["bytes_region"]
                    and mb["G"]["bytes_SC1"] < mb["S"]["bytes_SC1"]):
                viol.append((cv, nid, "glued-not-byte-smaller"))
    out["glued_byte_smaller_violations"] = viol
    out["glued_byte_smaller_clean"] = not viol
    # the corpus join's primary-side atoms, compact
    rows = {}
    for nid, rec in R185["nets"].items():
        rows[nid] = {
            "verdict_A": rec["verdicts"]["A"]["verdict"],
            "verdict_B": rec["verdicts"]["B"]["verdict"],
            "K_A": rec["verdicts"]["A"]["K"],
            "K_B": rec["verdicts"]["B"]["K"],
        }
    out["primary_rows"] = rows
    ok = (out["liveA_equals_f226537"]
          and out["middle_empty_both"]
          and out["glued_byte_smaller_clean"]
          and out["four_way_A"]["n_live"] == 15
          and out["four_way_B"]["n_live"] == 16
          and out["coincident_count"] == 10
          and len(out["coarser_cellcount"]) == 5)
    out["f1_clean"] = ok
    if not ok:
        kill("F1-l185-record",
             f"the λ185 adjudicated columns do not re-derive: "
             f"liveA==f226537:{out['liveA_equals_f226537']} "
             f"middle_empty:{out['middle_empty_both']} "
             f"4wayA:{out['four_way_A']} 4wayB:{out['four_way_B']} "
             f"viol:{viol}")
    # the λ185 stage-0 records-only controls re-run (the f226537
    # re-verification through the pinned probe's own function)
    out["l185_stage0_rerun"] = P.stage_record_verify()
    if not out["l185_stage0_rerun"]["portfolio_correction_reverified"]:
        kill("F1-l185-stage0", "the pinned stage_record_verify failed")
    log_cost("f1_l185_control", time.process_time() - t0)
    return out


# =====================================================================
# the primary-side identity tables (records only — line_norm keys over
# the union of the three members' stored line sets, the L0 pin 2(d)
# convention)
# =====================================================================
def primary_ident_tables():
    t0 = time.process_time()
    tables = {}
    for nid, rec in R185["nets"].items():
        keys = set()
        for m in ("S", "Sp", "G"):
            for ls in rec["members_byte"][m]["lines"]:
                a, b, c = (F(v) for v in ls.split(","))
                k = line_norm(a, b, c)
                if k is not None:
                    keys.add(k)
        tables[nid] = keys
    log_cost("primary_ident_tables", time.process_time() - t0)
    return tables


# ---- the λ181 combined recurrence table (read-only join) ---------------
def l181_keys():
    t0 = time.process_time()
    ks = set()
    with open(os.path.join(L181_DIR, "l181-grid-l1-lines.jsonl")) as fh:
        for line in fh:
            d = json.loads(line)
            a, b, c = (F(v) for v in d["line"])
            k = line_norm(a, b, c)
            if k is not None:
                ks.add(k)
    log_cost("l181_keys", time.process_time() - t0)
    return ks


# =====================================================================
# process_secondary — the λ185 process_net body with the DECLARED
# ADAPTATIONS (i)–(iv); everything else VERBATIM through P.*
# =====================================================================
def process_secondary(nid, w, i):
    t0 = time.process_time()
    T = {"build": 0, "controls": 0, "sc1_members": 0,
         "columns": 0, "dual": 0}
    rec = {"net": nid, "w": w, "i": i}

    # ADAPTATION (i): the net from the λ115 pinned-LCG rule
    net = RP.gen_secondary(w, i)
    rep = reps.build(net)
    M = rep["M"]
    fr = R115[nid]
    walls = [tuple(F(v) for v in w_) for w_ in rep["region"]["walls"]]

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

    # ADAPTATION (ii): the stream assembled from the NET'S OWN region
    # SC1 form (no frozen λ112 record entry exists beyond the 28).
    # build_sc1_form_member passes the full λ112 V2a/V2b/V2c battery
    # (dim count, exact solve, fresh-point sweep, both serializers)
    # — the artifact-level product identity for the NET.
    reg_sc1 = LIB.build_sc1_form_member(net, nid, M, walls)
    # ADAPTATION (iv): the k>=4 star contingency asserted absent
    if reg_sc1["kge4_any"]:
        kill("V7-kge4", f"{nid}: k>=4 star structure (λ158 V7b halt "
                       f"class) — recorded, never forced")
    aff = [F(s) for s in reg_sc1["coeffs"]["affine"]]
    gam = [F(s) for s in reg_sc1["coeffs"]["hinges"]]
    bet = [F(s) for s in reg_sc1["coeffs"]["flats"]]
    entries = []
    gi = 0
    for fm in reg_sc1["flats"]:
        pt = (F(fm["pt"][0]), F(fm["pt"][1]))
        ks = fm["lines"]
        sub_lines = [walls[t] for t in ks]
        gl, flags, _ = LIB.sc1_gens_for_flat(sub_lines, pt)
        for g in gl:
            idx = [ks[t] for t in g["sub"]]
            entries.append((idx[0], idx[1], idx[2], bet[gi]))
            gi += 1
    if gi != len(bet):
        kill("stream-entries", f"{nid}: {gi} entries != {len(bet)} betas")
    b1, s1 = LIB.ser1_bytes_SC1(nid, M, walls, aff, gam, entries)
    if b1 != reg_sc1["bytes_SC1"]:
        kill("stream-bytes", f"{nid}: re-serialized {b1} != "
                             f"{reg_sc1['bytes_SC1']}")
    st = L158.parse_stream(s1)
    if (st["walls"] != walls or st["aff"] != aff or st["hinges"] != gam
            or st["entries"] != entries or str(st["M"]) != str(M)):
        kill("stream", f"{nid}: stream anchors disagree after round-trip")
    # S' + glued: the λ158 registered pipeline VERBATIM from st
    struct135, gens135, fstr135, n_combos = L158.derive_structure(st)
    cells135 = struct135["cells"]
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
    # ADAPTATION (iii): no frozen λ158 record exists to reproduce; the
    # census's OWN internal accounting is the control (the semantics
    # read at source l.445–477: attempts = done + blocked + the GLUE-FP
    # fixpoint-gate re-checks, so the honest invariants are those the
    # ADJUDICATED λ158 record itself satisfies on 28/28 — verified
    # first-hand this date BEFORE the fix: attempts >= done+blocked,
    # len(merge_records) == done+blocked, n_equalterm_pairs ==
    # len(equalterm_pairs); the FIRST bring-up draft asserted the
    # WRONG identity done+blocked == attempts and false-KILLed on
    # sec_w3_i2 — recorded never silent, the results layer §10.0)
    c = census
    if not (c["n_merge_attempts"]
            >= c["n_merges_done"] + c["n_merges_blocked"]
            and len(c["merge_records"])
            == c["n_merges_done"] + c["n_merges_blocked"]
            and c["n_equalterm_pairs"] == len(c["equalterm_pairs"])
            and len(gluedP) == c["n_glued_cells"]):
        kill("census-internal", f"{nid}: census invariants violated: "
                                f"attempts={c['n_merge_attempts']} "
                                f"done={c['n_merges_done']} "
                                f"blocked={c['n_merges_blocked']} "
                                f"records={len(c['merge_records'])} "
                                f"n_glued={len(gluedP)} "
                                f"vs {c['n_glued_cells']}")
    rec["glue_census"] = census
    rec["n_glued_cells"] = len(gluedP)
    rec["n_derived_cells"] = len(cells135)
    T["build"] = time.process_time() - ta

    # ---- net-level positive control (region bytes formula) ------------
    ta = time.process_time()
    br1 = 16 * 3 * (rep["region"]["pieces"] + len(walls)) \
        + 2 ** len(walls) + 8
    if br1 != fr["bytes_region"]:
        kill("ctrl-region-bytes", f"{nid}: {br1} != frozen "
                                  f"{fr['bytes_region']}")
    # the region-walls SC1 reconstruction (already computed above as
    # the stream source) == internal serializer agreement asserted
    # inside build_sc1_form_member; bytes recorded:
    rec["controls"] = {
        "region_bytes_formula_ok": br1 == fr["bytes_region"],
        "region_bytes_region": br1,
        "region_bytes_SC1": reg_sc1["bytes_SC1"],
        "region_sc1_flats": reg_sc1["n_flats"],
        "region_sc1_delta": reg_sc1["delta"],
        "region_sc1_dim_S": reg_sc1["dim_S"],
    }
    if LIB.reps.net_eval(net, Q[0]) != reps.net_eval(net, Q[0]):
        kill("neteval-xcheck", f"{nid}: lib/RP net_eval disagree")
    T["controls"] = time.process_time() - ta

    # ---- member line sets + byte artifacts ----------------------------
    ta = time.process_time()
    LS_S, bkS = extract_lines(structA["cells"], M)
    LS_Sp, _ = extract_lines(cells135, M)
    LS_G, _ = extract_lines(gluedP, M)
    rw_keys = {line_norm(*w_) for w_ in walls}
    rec["line_set_checks"] = {
        "Sp_equals_region_walls": {line_norm(*w_) for w_ in LS_Sp}
        == rw_keys,
        "G_subset_of_Sp": {line_norm(*w_) for w_ in LS_G}
        <= {line_norm(*w_) for w_ in LS_Sp},
        "region_wall_on_box_edge": bool(rw_keys & bkS),
    }
    if not rec["line_set_checks"]["Sp_equals_region_walls"]:
        surprise("LS-Sp", f"{nid}: S' line set != region walls")
    if not rec["line_set_checks"]["G_subset_of_Sp"]:
        kill("LS-G", f"{nid}: glued line set not a subset of S's")
    if rec["line_set_checks"]["region_wall_on_box_edge"]:
        surprise("box-edge-wall", f"{nid}: a region wall key == a box "
                                  f"edge key")
    pieces = {"S": len(structA["cells"]), "Sp": len(cells135),
              "G": len(gluedP)}
    if pieces["S"] != fr["n_cells"]:
        kill("pieces", f"{nid}: S cell count {pieces['S']} != frozen "
                       f"{fr['n_cells']}")
    # THE DATED DESCOPE STAGE-2 SHAPE: bytes_region + the stored line
    # sets on EVERY net (cheap, integer formula); the member SC1
    # constructions run ONLY on discovered tie candidates (below) —
    # the object's frozen stage-2: "byte-plurality on the discovered
    # ties".  Non-tie nets carry no byte claim.
    members_byte = {}
    for mname, LS in (("S", LS_S), ("Sp", LS_Sp), ("G", LS_G)):
        W = len(LS)
        if W > W_HALT:
            kill("W-halt-guard", f"{nid}/{mname}: W={W} > {W_HALT}")
        members_byte[mname] = {
            "pieces": pieces[mname], "W": W,
            "lines": [",".join(str(v) for v in w_) for w_ in LS],
            "bytes_region": (16 * 3 * (pieces[mname] + W)
                             + 2 ** W + 8),
            "sc1_ok": False, "sc1_constructed": False,
        }
    rec["members_byte"] = members_byte
    # the identity table (L0 pin 2(d)): line_norm keys over the UNION
    ident = set()
    for LS in (LS_S, LS_Sp, LS_G):
        for w_ in LS:
            k = line_norm(*w_)
            if k is not None:
                ident.add(k)
    rec["ident_keys"] = sorted("|".join(str(v) for v in k)
                               for k in ident)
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
            for mn, v in (("S", vals[cv]["S"]),
                          ("Sp", vals[cv]["Sp"]),
                          ("G", vals[cv]["G"])):
                if v[-1] != f_net:
                    mism[cv][mn] += 1
                    first_bad.setdefault(f"{cv}/{mn}",
                                         (str(x1), str(x2),
                                          str(v[-1]), str(f_net)))
        for bn, v in (("L", lv), ("D", dv), ("R", rv)):
            if v != f_net:
                mism["bench"][bn] += 1
                first_bad.setdefault(f"bench/{bn}",
                                     (str(x1), str(x2), str(v),
                                      str(f_net)))
    for cv in ("A", "B"):
        for mn in ("S", "Sp", "G"):
            if mism[cv][mn]:
                kill("F1a-eval",
                     f"{nid}: {mism[cv][mn]} value mismatches at "
                     f"{cv}/{mn}; first "
                     f"{first_bad.get(cv + '/' + mn)}")
    for bn in ("L", "D", "R"):
        if mism["bench"][bn]:
            kill("F1a-bench", f"{nid}: {mism['bench'][bn]} mismatches "
                               f"{bn}; first "
                               f"{first_bad.get('bench/' + bn)}")
    rec["mismatches"] = {"members": mism, "first_bad": first_bad}
    # ADAPTATION (iii): the λ115-side record-reproduction controls
    # (record grade, list equality) — the machine-record decision
    # fields that EXIST beyond the 28; divergence KILL
    repro = {
        "S_col_equals_l115": cols["A"]["S"] == fr["perq_ops"]["S"],
        "B_col_equals_l115": cols["B"]["S"] == fr["perq_ops"]["B"],
        "D_col_equals_l115": cols["bench"]["D"] == fr["perq_ops"]["D"],
        "L_col_equals_l115": cols["bench"]["L"] == fr["perq_ops"]["L"],
        "R_col_equals_l115": cols["bench"]["R"] == fr["perq_ops"]["R"],
    }
    for kk, vv in repro.items():
        if not vv:
            kill("F1c-column", f"{nid}: reproduction control {kk} FAILED")
    rec["reproduction_controls"] = repro
    T["columns"] = time.process_time() - ta

    # ---- CF dual pass on the NEW decision paths (S', glued impl-B) ---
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

    # ---- K membership + means (exact Fractions) — VERBATIM λ185 ------
    means = {"A": {}, "B": {}}
    for cv in ("A", "B"):
        for mn in ("S", "Sp", "G"):
            means[cv][mn] = str(mean_exact(cols[cv][mn]))
    means["bench"] = {bn: str(mean_exact(cols["bench"][bn]))
                      for bn in ("D", "L", "R")}
    rec["means_exact"] = means

    def compute_verdicts(mbyte):
        verdicts = {}
        for cv in ("A", "B"):
            cand_means = {mn: F(means[cv][mn])
                          for mn in ("S", "Sp", "G")}
            bench_means = {bn: F(means["bench"][bn])
                           for bn in ("D", "L", "R")}
            all_means = dict(cand_means)
            all_means.update(bench_means)
            minv = min(all_means.values())
            KC = sorted(mn for mn, mv in cand_means.items()
                        if mv == minv)
            bench_never_min = {bn: (bv > minv)
                               for bn, bv in bench_means.items()}
            if not all(bench_never_min.values()):
                surprise("bench-min",
                         f"{nid}/{cv}: a benchmark attains the min "
                         f"{minv}: {bench_means}")
            v = {"K": KC, "min_exact": str(minv),
                 "bench_means": means["bench"],
                 "bench_never_min": bench_never_min}
            if len(KC) >= 2:
                pairs_eq = {}
                for ii in range(len(KC)):
                    for jj in range(ii + 1, len(KC)):
                        a, b = KC[ii], KC[jj]
                        pairs_eq[f"{a}|{b}"] = (
                            cols[cv][a] == cols[cv][b])
                v["pairs_columns_equal"] = pairs_eq
                v["columns_all_equal"] = all(pairs_eq.values())
            else:
                v["pairs_columns_equal"] = {}
                v["columns_all_equal"] = None
            matrix = {}
            for (a, b) in (("S", "Sp"), ("S", "G"), ("Sp", "G")):
                ma, mb = mbyte[a], mbyte[b]
                reg_eq = ma["bytes_region"] == mb["bytes_region"]
                sc1_eq = (ma["bytes_SC1"] == mb["bytes_SC1"]
                          if (ma.get("sc1_ok") and mb.get("sc1_ok"))
                          else None)
                s_eq = (ma.get("sc1_string") == mb.get("sc1_string")
                        if (ma.get("sc1_ok") and mb.get("sc1_ok"))
                        else None)
                matrix[f"{a}|{b}"] = {"region_eq": reg_eq,
                                      "sc1_eq": sc1_eq,
                                      "string_eq": s_eq}
            v["byte_matrix"] = matrix
            if len(KC) >= 2:
                kmat = {kk: vv for kk, vv in matrix.items()
                        if kk.split("|")[0] in KC
                        and kk.split("|")[1] in KC}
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
                    mbyte[mn].get("sc1_ok") for mn in KC)
                if not v["columns_all_equal"]:
                    v["verdict"] = "middle"
                elif v["k_anyconvention_distinct_pair"]:
                    v["verdict"] = "live"
                else:
                    v["verdict"] = "rigid"
            else:
                v["verdict"] = "rigid"
            verdicts[cv] = v
        return verdicts

    verdicts = compute_verdicts(members_byte)
    # THE TIE-CANDIDATE GATE (the object's stage-2: byte-plurality ON
    # THE DISCOVERED TIES): if any convention hosts a column-equal
    # plurality, construct the member SC1 artifacts (the expensive
    # leg, charged) and recompute the verdicts at full byte grade.
    tie_candidate = any(
        len(verdicts[cv]["K"]) >= 2
        and verdicts[cv]["columns_all_equal"] for cv in ("A", "B"))
    if tie_candidate:
        ta = time.process_time()
        for mname, LS in (("S", LS_S), ("Sp", LS_Sp), ("G", LS_G)):
            try:
                sc1 = LIB.build_sc1_form_member(net, nid, M, LS)
                members_byte[mname].update(
                    {"sc1_ok": True, "sc1_constructed": True,
                     "bytes_SC1": sc1["bytes_SC1"],
                     "sc1_string": sc1["sc1_string"],
                     "sc1_dim_S": sc1["dim_S"],
                     "sc1_n_cells_dimS": sc1["n_cells_dimS"],
                     "sc1_delta": sc1["delta"],
                     "sc1_n_flats": sc1["n_flats"],
                     "sc1_line_gcd_delta": sc1["line_gcd_delta"],
                     "sc1_coeffs": sc1["coeffs"]})
            except AssertionError as e:
                members_byte[mname].update({"sc1_ok": False,
                                            "sc1_error": str(e)})
                kill("F1b-sc1",
                     f"{nid}/{mname}: SC1 solve failed: {e}")
        T["sc1_members"] = round(
            T.get("sc1_members", 0) + time.process_time() - ta, 4)
        verdicts = compute_verdicts(members_byte)
    rec["tie_candidate"] = tie_candidate
    rec["verdicts"] = verdicts
    T["total"] = time.process_time() - t0
    rec["times_sec"] = {kk: round(vv, 4) for kk, vv in T.items()}
    rec["n_query"] = len(Q)
    rec["q_counts"] = qmeta
    rec["columns"] = cols
    return rec


# =====================================================================
# the corpus-wide aggregate: four-cell tables, tie-class size
# distribution, carrier cross-tab, the frozen bar reads
# =====================================================================
def corpus_aggregate(sec_recs, prim_tables, f1ctl, l181_ks):
    t0 = time.process_time()
    corpus = {}
    for nid, row in f1ctl["primary_rows"].items():
        corpus[nid] = {"cohort": "primary", "verdict_A": row["verdict_A"],
                       "verdict_B": row["verdict_B"],
                       "K_A": row["K_A"], "K_B": row["K_B"],
                       "ident_keys": sorted(
                           "|".join(str(v) for v in k)
                           for k in prim_tables[nid])}
    for nid, rec in sec_recs.items():
        corpus[nid] = {"cohort": "secondary",
                       "verdict_A": rec["verdicts"]["A"]["verdict"],
                       "verdict_B": rec["verdicts"]["B"]["verdict"],
                       "K_A": rec["verdicts"]["A"]["K"],
                       "K_B": rec["verdicts"]["B"]["K"],
                       "ident_keys": rec["ident_keys"]}
    # shared identities across the declared corpus (28 primaries + the
    # 6 measured secondaries = 34 nets in the registered run mode)
    key_nets = {}
    for nid, row in corpus.items():
        for s in row["ident_keys"]:
            key_nets.setdefault(s, []).append(nid)
    shared_keys = {s for s, ns in key_nets.items() if len(ns) >= 2}
    for nid, row in corpus.items():
        n_id = len(row["ident_keys"])
        row["n_ident"] = n_id
        row["n_shared"] = sum(1 for s in row["ident_keys"]
                              if s in shared_keys)
        row["shared_frac_exact"] = (str(F(row["n_shared"], n_id))
                                    if n_id else "0")
    # four-cell tables (secondary cohort + corpus-wide)
    four = {}
    for scope, ids in (("secondary", [n for n in corpus
                                       if corpus[n]["cohort"]
                                       == "secondary"]),
                       ("corpus", list(corpus))):
        tbl = {}
        for cv in ("A", "B"):
            live = sorted(n for n in ids
                          if corpus[n][f"verdict_{cv}"] == "live")
            rigid = sorted(n for n in ids
                           if corpus[n][f"verdict_{cv}"] == "rigid")
            middle = sorted(n for n in ids
                            if corpus[n][f"verdict_{cv}"] == "middle")
            tbl[cv] = {
                "n_live": len(live), "n_rigid": len(rigid),
                "n_middle": len(middle), "live": live,
                "rigid": rigid, "middle": middle,
                "live_region_only": sorted(
                    n for n in live
                    if ((n in sec_recs
                         and sec_recs[n]["verdicts"][cv]
                         .get("k_region_distinct_pair"))
                        or (n in R185["nets"]
                            and R185["nets"][n]["verdicts"][cv]
                            .get("k_region_distinct_pair")))),
                "live_sc1_only": sorted(
                    n for n in live
                    if ((n in sec_recs
                         and sec_recs[n]["verdicts"][cv]
                         .get("k_sc1_distinct_pair"))
                        or (n in R185["nets"]
                            and R185["nets"][n]["verdicts"][cv]
                            .get("k_sc1_distinct_pair")))),
            }
        four[scope] = tbl
    # the tie-class size distribution (|K| histogram, both conv)
    size_dist = {}
    for cv in ("A", "B"):
        hist = {}
        for nid, row in corpus.items():
            hist.setdefault(str(len(row[f"K_{cv}"])), []).append(nid)
        size_dist[cv] = {k: sorted(v) for k, v in sorted(hist.items())}
    # the {S, glued} plurality + empty-middle persistence
    persist = {}
    for cv in ("A", "B"):
        non_sg = sorted(nid for nid, row in corpus.items()
                        if row[f"K_{cv}"] and
                        set(row[f"K_{cv}"]) - {"S", "G"})
        persist[cv] = {
            "plurality_always_SG": not non_sg,
            "non_SG_K_nets": non_sg,
            "middle_empty": four["corpus"][cv]["n_middle"] == 0,
            "Sprime_ever_in_K": any(
                "Sp" in row[f"K_{cv}"] for row in corpus.values()),
        }
    # the carrier cross-tab (impl-A, the primary convention)
    tie_nets = sorted(four["corpus"]["A"]["live"])
    nontie_nets = [n for n in corpus if n not in tie_nets]
    def shfrac(nid):
        row = corpus[nid]
        return (F(row["n_shared"], row["n_ident"])
                if row["n_ident"] else F(0))
    mean_tie = (sum((shfrac(n) for n in tie_nets), F(0))
                / len(tie_nets)) if tie_nets else None
    mean_nontie = (sum((shfrac(n) for n in nontie_nets), F(0))
                   / len(nontie_nets)) if nontie_nets else None
    axis_counts = {}
    for nid in tie_nets:
        for s in corpus[nid]["ident_keys"]:
            axis_counts.setdefault(s, []).append(nid)
    carrier_axes = {s: sorted(ns) for s, ns in axis_counts.items()
                    if 2 * len(ns) >= len(tie_nets)}
    # λ181 overlap (never load-bearing, context only)
    l181_overlap = []
    for nid, row in corpus.items():
        for s in row["ident_keys"]:
            parts = [F(v) for v in s.split("|")]
            if all(p.denominator == 1 for p in parts):
                k = line_norm(*parts)
                if k in l181_ks:
                    l181_overlap.append((nid, s))
                    break
    # THE BAR READS (frozen §2 protocol; impl-A primary)
    n_corpus = len(corpus)
    share_A = F(len(tie_nets), n_corpus)
    sec_live_A = four["secondary"]["A"]["n_live"]
    sec_share_A = F(sec_live_A, len(SECONDARIES))
    large = share_A >= SHARE_LARGE
    confined = (share_A < SHARE_LARGE
                and sec_share_A < PRIMARY_TIE_SHARE)
    conc_i = (mean_tie is not None and mean_nontie is not None
              and mean_tie > mean_nontie)
    conc_ii = len(carrier_axes) >= 1
    carrier_conc = conc_i and conc_ii
    bars = {
        "declared_corpus_n": n_corpus,
        "tie_share_A_exact": str(share_A),
        "tie_share_A_pct": round(float(share_A) * 100, 3),
        "large_clause": large,
        "confined_decaying_clause": confined,
        "sec_tie_share_A_exact": str(sec_share_A),
        "primary_tie_share_reference": str(PRIMARY_TIE_SHARE),
        "carrier_conjunct_i": conc_i,
        "carrier_conjunct_ii": conc_ii,
        "carrier_concentration": carrier_conc,
        "BAR_TIES_STRUCTURED": bool(large and carrier_conc),
        "BAR_TIES_RARE": bool(confined and not carrier_conc),
        "graded_middle": not (large and carrier_conc)
                         and not (confined and not carrier_conc),
    }
    # impl-B co-report (convention-data, never adjudicated)
    tie_nets_B = four["corpus"]["B"]["live"]
    share_B = F(len(tie_nets_B), n_corpus)
    bars["impl_B_coreport"] = {
        "tie_share_B_exact": str(share_B),
        "tie_share_B_pct": round(float(share_B) * 100, 3),
        "verdict_convention_data": sorted(
            n for n in corpus
            if corpus[n]["verdict_A"] != corpus[n]["verdict_B"]),
    }
    out = {
        "corpus_rows": {n: corpus[n] for n in sorted(corpus)},
        "four_cell": four,
        "size_distribution": size_dist,
        "persistence": persist,
        "carrier": {
            "tie_nets_A": tie_nets,
            "n_tie_A": len(tie_nets),
            "mean_shared_frac_tie": (str(mean_tie)
                                     if mean_tie is not None else None),
            "mean_shared_frac_nontie": (str(mean_nontie)
                                         if mean_nontie is not None
                                         else None),
            "carrier_axes_half_tie": carrier_axes,
            "shared_key_count": len(shared_keys),
            "l181_overlap_nets": sorted({n for n, _ in l181_overlap}),
            "l181_overlap_count": len(l181_overlap),
        },
        "bars": bars,
    }
    log_cost("corpus_aggregate", time.process_time() - t0)
    return out


# =====================================================================
# main stages
# =====================================================================
def run_census(mode, out_path, net_list):
    t_all0 = time.process_time()
    w0 = time.time()
    stamp = subprocess.run(["date"], capture_output=True,
                            text=True).stdout.strip()
    f1ctl = f1_l185_control()
    print(f"[F1] λ185 record control clean={f1ctl['f1_clean']} "
          f"liveA={len(f1ctl['live_A_nets'])} "
          f"middle_empty={f1ctl['middle_empty_both']}")
    prim_tables = primary_ident_tables()
    l181_ks = l181_keys()
    sec_recs = {}
    for (nid, w, i) in net_list:
        print(f"[net] {nid} ...", flush=True)
        try:
            sec_recs[nid] = process_secondary(nid, w, i)
            v = sec_recs[nid]["verdicts"]
            print(f"[net] {nid}: A={v['A']['verdict']} "
                  f"K_A={v['A']['K']} B={v['B']['verdict']} "
                  f"K_B={v['B']['K']}")
        except Exception:
            tb = traceback.format_exc()
            kill("exception", f"{nid}: {tb}")
            sec_recs[nid] = {"net": nid, "w": w, "i": i,
                             "net_error": tb}
    agg = corpus_aggregate(sec_recs, prim_tables, f1ctl, l181_ks)
    cpu = time.process_time() - t_all0
    wall = time.time() - w0
    out = {
        "lane": "lambda196", "unit": 212, "mode": mode,
        "descope": DESCOPE_NOTE,
        "nets_run": [nid for nid, _, _ in net_list],
        "f1_l185_control": {k: v for k, v in f1ctl.items()
                            if k not in ("primary_rows",)},
        "secondary_nets": sec_recs,
        "corpus": agg,
        "f1_kill_witnesses": KILL,
        "surprises": SURPRISES,
        "f1_clean": not KILL,
        "cost": {"cpu_s": round(cpu, 3), "wall_s": round(wall, 3)},
        "stamp_clock_read": stamp,
    }
    bad = [m for m in sys.modules
           if "probe_pair87" in m or "l78" in m.lower()]
    assert not bad, f"forbidden modules imported: {bad}"
    with open(out_path, "w") as fh:
        json.dump(out, fh, sort_keys=True, indent=1)
    b = agg["bars"]
    print(f"[done] mode={mode} cpu={cpu:.2f}s wall={wall:.2f}s "
          f"-> {out_path}")
    print(f"[done] f1_clean={not KILL} kills={len(KILL)} "
          f"surprises={len(SURPRISES)}")
    print(f"[bars] share_A={b['tie_share_A_exact']} "
          f"({b['tie_share_A_pct']}%) large={b['large_clause']} "
          f"confined={b['confined_decaying_clause']} "
          f"carrier={b['carrier_concentration']} "
          f"STRUCTURED={b['BAR_TIES_STRUCTURED']} "
          f"RARE={b['BAR_TIES_RARE']} "
          f"middle={b['graded_middle']}")
    log_cost(f"run:{mode}", cpu)
    return out


TIMING_KEYS_TOP = ("cost", "stamp_clock_read", "mode")


def normalize(rec):
    r = json.loads(json.dumps(rec))
    for kw in TIMING_KEYS_TOP:
        r.pop(kw, None)
    for nid in r.get("secondary_nets", {}):
        r["secondary_nets"][nid].pop("times_sec", None)
    return r


def run_wrapper():
    reg_path = OUT_RUN
    sha_before = _sha(reg_path)
    with open(reg_path, "rb") as fh:
        raw_before = fh.read()
    print(f"[wrapper] registered record sha256 = {sha_before}")
    out = run_census("wrapper", OUT_WRAPPER, SECONDARIES)
    sha_re = _sha(reg_path)
    with open(reg_path, "rb") as fh:
        raw_after = fh.read()
    restore_ok = (sha_re == sha_before and raw_after == raw_before)
    with open(reg_path) as fh:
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
        "lane": "lambda196", "unit": 212, "mode": "wrapper-verdict",
        "registered_path": reg_path,
        "registered_sha256_before": sha_before,
        "registered_sha256_after": sha_re,
        "restore_byte_exact": restore_ok,
        "rerun_path": OUT_WRAPPER,
        "normalization_rule": ("stripped top-level keys "
                               + str(TIMING_KEYS_TOP)
                               + " + per-secondary-net 'times_sec'; "
                                 "nothing else"),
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
        run_census("bringup", OUT_BRINGUP, BRINGUP)
    elif mode == "run":
        run_census("run", OUT_RUN, SECONDARIES)
    elif mode == "wrapper":
        run_wrapper()
    else:
        raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    main()
