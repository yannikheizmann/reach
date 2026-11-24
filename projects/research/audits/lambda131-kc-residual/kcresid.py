#!/usr/bin/env python3
# λ131 kcresid.py — the κ_c residual-structure probe (H029 follow-on).
# Pure joins over COMMITTED records; no stream builders, no stateful
# imports, no new builds. Exact Fractions for all R² arithmetic
# (λ127's raw-sum SS algebra); floats only for display.
# Denominator: the 8,821 clean built nets (λ127 census-records-cells.jsonl,
# cross-verified against the λ105 raw clean predicate l.661/664).
# NEVER defines the denominator from atlas-join `status` (the KNOWN TRAP).

import json, sys, time
from fractions import Fraction as F

L105 = "audits/lambda105-census-base-rate/census-records.jsonl"
L127_CELLS = "audits/lambda127-cell-census/census-records-cells.jsonl"
L127_ANALYSIS = "audits/lambda127-cell-census/analysis.json"
L114_ATLAS = "audits/lambda114-stratum-atlas/atlas-join.json"
L126 = "audits/lambda126-canon-eval/results-l126.json"
L127_CALIB = "audits/lambda127-cell-census/calibration.json"
OUT = "audits/lambda131-kc-residual/results-l131.json"

# ---- λ105's OWN census-complete predicate (base_rate_census.py
# ---- l.665-673, copied verbatim in semantics) + clean predicate
# ---- (l.661/664: clean = status ok ∧ ¬stratum.flagged).
def census_complete(rec):
    cc = rec.get("census")
    if cc is None:
        return False
    oc = cc["oracle_check"]
    return (cc["n_anomalous_subseg"] == 0
            and cc["n_undetermined_walls"] == 0
            and not cc["origin_violations"]
            and oc["n_checked"] >= 8
            and oc["n_match"] == oc["n_checked"]
            and not cc["census_box_exceeds_certified"])

def load_l105():
    recs = {}
    with open(L105) as f:
        for line in f:
            r = json.loads(line)
            recs[r["net"]] = r
    return recs

def load_l127_cells():
    recs = {}
    with open(L127_CELLS) as f:
        for line in f:
            r = json.loads(line)
            recs[r["net"]] = r
    return recs

def anchors(l105, cells):
    bf = [n for n, r in l105.items() if r["status"] == "build_fail"]
    ok = [n for n, r in l105.items() if r["status"] == "ok"]
    clean = [n for n in ok if not l105[n]["stratum"]["flagged"]]
    comp = [n for n in clean if census_complete(l105[n])]
    boxexc = [n for n in clean
              if l105[n].get("census", {}).get("census_box_exceeds_certified")]
    obs = {"build_fail": len(bf), "built_ok": len(ok), "clean": len(clean),
           "complete_clean": len(comp), "box_exceeds_clean": len(boxexc)}
    exp = {"build_fail": 140, "built_ok": 9860, "clean": 8821,
           "complete_clean": 7754, "box_exceeds_clean": 1067}
    ok_anchors = obs == exp
    # census-file set equality + per-record status/flagged consistency
    set_eq = set(cells.keys()) == set(clean)
    rec_ok = all(r["status"] == "ok" and r["flagged"] is False
                 for r in cells.values())
    ids_ok = sorted(l105.keys()) == list(range(1, 10001))
    return {"observed": obs, "expected": exp, "match": ok_anchors,
            "census_set_equality": set_eq, "census_records_ok": rec_ok,
            "l105_ids_1_to_10000": ids_ok,
            "PASS": bool(ok_anchors and set_eq and rec_ok and ids_ok)}

# ---- one-way ANOVA R², raw-sum SS algebra, exact Fractions.
# ---- pairs: iterable of (c:int, key:hashable). R² = SS_b/SS_t.
def r2_anova(pairs):
    N = 0; S = 0; S2 = 0
    g_n = {}; g_s = {}
    for c, k in pairs:
        N += 1; S += c; S2 += c * c
        g_n[k] = g_n.get(k, 0) + 1
        g_s[k] = g_s.get(k, 0) + c
    ss_t = F(S2) - F(S * S, N)
    ss_b = sum(F(g_s[k] * g_s[k], g_n[k]) for k in g_n) - F(S * S, N)
    if ss_t == 0:
        return F(0), ss_t, len(g_n)
    return ss_b / ss_t, ss_t, len(g_n)

def canon_certified_M(s):
    return str(F(s))  # "19/2" -> "19/2"; "8" -> "8"

# ---- the frozen feature table (id, name, locator tag, availability,
# ---- key function over the joined per-net row).
FEATURES = [
    ("F01", "n_walls",          "CENSUS", lambda j: j["atlas"]["n_walls"]),
    ("F02", "n_flats_all",      "CENSUS", lambda j: j["atlas"]["n_flats_all"]),
    ("F03", "n_flats_func",     "CENSUS", lambda j: j["atlas"]["n_flats_func"]),
    ("F04", "M_code",           "PARAM",  lambda j: j["atlas"]["M"]),
    ("F05", "certified_M",      "PARAM",  lambda j: j["certM"]),
    ("F06", "n_dead",           "PARAM",  lambda j: j["atlas"]["n_dead"]),
    ("F07", "n_const_rows",     "PARAM",  lambda j: j["atlas"]["n_const_rows"]),
    ("F08", "n_lines",          "CENSUS", lambda j: j["n_lines"]),
    ("F09", "L1",               "PARAM",  lambda j: j["atlas"]["L1"]),
    ("F10", "codes",            "PARAM",  lambda j: tuple(sorted(j["atlas"]["codes"]))),
    ("F11", "n_onbox",          "CENSUS", lambda j: j["atlas"]["n_onbox"]),
    ("F12", "n_functional",     "CENSUS", lambda j: j["atlas"]["n_functional"]),
    ("F13", "n_dead_on_box",    "CENSUS", lambda j: j["atlas"]["n_dead_on_box"]),
    ("F14", "n_off_box",        "CENSUS", lambda j: j["n_off_box"]),    ("F15", "n_cross",          "CENSUS", lambda j: j["atlas"]["n_cross"]),
    ("F16", "flat_rich",        "CENSUS", lambda j: j["atlas"]["flat_rich"]),
    ("F17", "piece_merge",      "CENSUS", lambda j: j["atlas"]["piece_merge"]),
    ("F18", "complete",         "CENSUS", lambda j: j["atlas"]["complete"]),
    ("F19", "hazard_absent_n",  "CENSUS", lambda j: j["atlas"]["hazard_absent_n"]),
    ("F20", "n_hazard",         "CENSUS", lambda j: len(j["atlas"].get("hazard_lines", []))),
    ("F21", "ks",               "CENSUS", lambda j: tuple(j["atlas"].get("ks", []))),
    ("F22", "lvl1_kink_present","PARAM",  lambda j: ("ABSENT" if "lvl1_kink_present" not in j["atlas"] else j["atlas"]["lvl1_kink_present"])),
    ("F23", "p2a_kappa",        "PARAM",  lambda j: ("ABSENT" if "p2a_kappa" not in j["atlas"] else j["atlas"]["p2a_kappa"])),
    ("F24", "n_states",         "COMP",   lambda j: len(j["per_state"])),
]
# (T x L1) and (T x codes) are functions of T — baseline duplicates;
# excluded from the "best alternative" (see `dup` in main).

def build_join(cells, l105, atlas):
    """The 8,821-row joined denominator table, sorted by net id."""
    rows = []
    for net in sorted(cells.keys()):
        cr = cells[net]; at = atlas[net]; c105 = l105[net]
        cen = c105.get("census") or {}
        rows.append({
            "net": net, "c_geo": cr["c_geo"], "n_cells": cr["n_cells"],
            "n_lines": cr["n_lines"], "per_state": cr["per_state"],
            "certM": canon_certified_M(cr["certified_M"]),
            "n_off_box": cen.get("n_off_box"),
            "atlas": at,
        })
    return rows

def feature_table(rows, response="c_geo"):
    """R² of `response` on every declared single feature and every
    class×feature pair (T × F). Exact Fractions; returns canonical-
    serializable dict."""
    def val(j, kf):
        v = kf(j)
        return v
    out = {"response": response, "singles": [], "pairs": []}
    for fid, name, avail, kf in FEATURES:
        r2, ss_t, ng = r2_anova((j[response], kf(j)) for j in rows)
        out["singles"].append({"id": fid, "feature": name,
                               "availability": avail, "n_groups": ng,
                               "R2": str(r2)})
    for fid, name, avail, kf in FEATURES:
        keyf = (lambda j, kf=kf: (j["atlas"]["T"], kf(j)))
        r2, ss_t, ng = r2_anova((j[response], keyf(j)) for j in rows)
        out["pairs"].append({"id": fid, "pair": "T x %s" % name,
                             "availability": avail, "n_groups": ng,
                             "R2": str(r2)})
    return out

def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"))

def main():
    t0 = time.time()
    print("=== λ131 kcresid: pure joins, exact Fractions ===", flush=True)

    # V0 anchors FIRST (substrate before any join is trusted)
    l105 = load_l105()
    cells = load_l127_cells()
    with open(L114_ATLAS) as f:
        atlas = {r["net"]: r for r in json.load(f)}
    A = anchors(l105, cells)
    print("V0 anchors:", json.dumps(A, sort_keys=True), flush=True)
    if not A["PASS"]:
        print("V0 FAIL — run killed before any bar is read.", flush=True)
        sys.exit(1)
    atlas_ok = sorted(atlas.keys()) == list(range(1, 10001))
    print("atlas rows 1..10000:", atlas_ok, flush=True)
    if not atlas_ok:
        sys.exit(1)

    rows = build_join(cells, l105, atlas)

    # V1 kill-bar: reproduce λ127's stored exact R²(T) and R²(M)
    with open(L127_ANALYSIS) as f:
        analysis = json.load(f)
    r2_T, ss_t, nT = r2_anova((j["c_geo"], j["atlas"]["T"]) for j in rows)
    r2_M, _, nM = r2_anova((j["c_geo"], j["atlas"]["M"]) for j in rows)
    stored_T = F(analysis["R2_T"]); stored_M = F(analysis["R2_M"])
    killbar_T = (r2_T == stored_T); killbar_M = (r2_M == stored_M)
    print("V1 kill-bar: R2(T) recomputed %s == stored %s : %s"
          % (r2_T, stored_T, killbar_T), flush=True)
    print("           R2(M) recomputed %s == stored %s : %s"
          % (r2_M, stored_M, killbar_M), flush=True)
    if not (killbar_T and killbar_M):
        print("KILL-BAR FAIL — run killed; recorded honestly.", flush=True)
        sys.exit(1)

    # V2 red/green
    singleton, _, _ = r2_anova((j["c_geo"], j["net"]) for j in rows)
    constant, _, _ = r2_anova((j["c_geo"], 0) for j in rows)
    shifted = [j["atlas"]["T"] for j in rows]
    shifted = shifted[1:] + shifted[:1]
    r2_corrupt, _, _ = r2_anova((j["c_geo"], shifted[i])
                                for i, j in enumerate(rows))
    rg = {"singleton_R2_is_1": singleton == 1,
          "constant_R2_is_0": constant == 0,
          "corrupt_T_R2_differs": r2_corrupt != r2_T}
    print("V2 red/green:", json.dumps(rg, sort_keys=True), flush=True)
    if not all(rg.values()):
        print("RED/GREEN FAIL — RUN-INVALID.", flush=True)
        sys.exit(1)

    # features (full denominator, response c_geo) — run TWICE, byte-match
    ft1 = feature_table(rows, "c_geo")
    ft2 = feature_table(build_join(load_l127_cells(), load_l105(),
                                   {r["net"]: r for r in json.load(open(L114_ATLAS))}),
                        "c_geo")
    det_full = canon(ft1) == canon(ft2)
    print("V3 determinism (full re-run, fresh loads): byte-match:",
          det_full, flush=True)

    # subsample determinism: first 300 denominator nets, twice
    sub = rows[:300]
    st1 = feature_table(sub, "c_geo")
    st2 = feature_table(sorted(sub, key=lambda j: j["net"]), "c_geo")
    det_sub = canon(st1) == canon(st2)
    print("V3 determinism (subsample 300, twice): byte-match:", det_sub,
          flush=True)

    # descriptive companions (NO bar): response n_cells table + the
    # co-measurement shared-variance anchor R²(c_geo | n_cells)
    ft_nc = feature_table(rows, "n_cells")
    r2_anchor, _, ng_anc = r2_anova((j["c_geo"], j["n_cells"]) for j in rows)
    print("descriptive anchor R2(c_geo | n_cells) = %s (%d groups)"
          % (r2_anchor, ng_anc), flush=True)

    # bars (mechanical, frozen): best alternative over singles + pairs,
    # EXCLUDING the baseline F00 and its functional duplicates (T,L1)/(T,codes)
    THRESH_BETTER = F(3, 5)
    BASE = r2_T
    THRESH_NOSTRUCT = BASE + F(1, 20)
    dup = {"L1", "codes"}  # (T x L1) and (T x codes) are functions of T
    alts = []
    for s in ft1["singles"]:
        alts.append((F(s["R2"]), s["feature"], "single"))
    for p in ft1["pairs"]:
        nm = p["pair"].replace("T x ", "")
        if nm in dup:
            continue
        alts.append((F(p["R2"]), p["pair"], "pair"))
    best_r2, best_name, best_kind = max(alts)
    ranked = sorted(alts, key=lambda t: (-t[0], t[1]))
    print("SS_total(c_geo) = %s; ranking top 8:" % ss_t, flush=True)
    for r2, nm, kind in ranked[:8]:
        print("  %-28s %-6s %s ≈ %.6f" % (nm, kind, r2, float(r2)),
              flush=True)
    margin = best_r2 - BASE
    better_fires = best_r2 >= THRESH_BETTER
    nostruct_fires = best_r2 <= THRESH_NOSTRUCT
    branch = ("BAR-BETTER-KEY" if better_fires else
              "BAR-NO-STRUCTURE" if nostruct_fires else "THIRD-BRANCH")
    print("best alternative: %s %s = %s ≈ %.6f (margin vs class %s ≈ %.6f)"
          % (best_kind, best_name, best_r2, float(best_r2), margin,
             float(margin)), flush=True)
    print("BAR-BETTER-KEY fires iff best >= 3/5      : %s" % better_fires,
          flush=True)
    print("BAR-NO-STRUCTURE fires iff best <= R2+1/20: %s  (threshold %s ≈ %.6f)"
          % (nostruct_fires, THRESH_NOSTRUCT, float(THRESH_NOSTRUCT)),
          flush=True)
    print("BRANCH: %s" % branch, flush=True)

    # λ126 side read (NOT bar-eligible): lcg leg joined to λ127
    # calibration by net name; c_geo_walls on λ126 per-net features.
    with open(L126) as f:
        l126 = json.load(f)
    with open(L127_CALIB) as f:
        calib = {r["net"]: r for r in json.load(f)}
    lcg = l126["legs"]["lcg"]
    overlap = [(name, rec) for name, rec in lcg.items() if name in calib]
    side = {"lcg_n": len(lcg), "trained_n": len(l126["legs"]["trained"]),
            "overlap_with_calibration": len(overlap), "table": []}
    if overlap:
        feats126 = [("n_walls", lambda r: r["n_walls"]),
                    ("supp", lambda r: r["supp"]),
                    ("used_lines", lambda r: r["used_lines"]),
                    ("ops_sc1", lambda r: r["ops_sc1"]),
                    ("ops_d", lambda r: r["ops_d"])]
        for fname, kf in feats126:
            pairs = []
            for name, rec in overlap:
                pairs.append((calib[name]["c_geo_walls"], kf(rec)))
            r2s, _, ng = r2_anova(pairs)
            side["table"].append({"feature": fname, "R2": str(r2s),
                                  "n_groups": ng, "n": len(overlap)})
    print("λ126 side read:", json.dumps(side, sort_keys=True), flush=True)

    wallclock = time.time() - t0
    out = {
        "lane": "lambda131-kc-residual", "date": "2026-11-21",
        "denominator_N": len(rows),
        "ss_total_cgeo": str(ss_t),
        "anchors": A, "atlas_rows_1_to_10000": atlas_ok,
        "killbar": {"R2_T_recomputed": str(r2_T),
                    "R2_T_stored": analysis["R2_T"], "match": killbar_T,
                    "R2_M_recomputed": str(r2_M),
                    "R2_M_stored": analysis["R2_M"], "match_M": killbar_M},
        "redgreen": rg,
        "determinism": {"full_rerun_byte_match": det_full,
                        "subsample300_byte_match": det_sub},
        "features_cgeo": ft1,
        "descriptive_ncells_response": ft_nc,
        "descriptive_anchor_r2_cgeo_on_ncells": str(r2_anchor),
        "anchor_n_cells_exclusion_note":
            "n_cells/per_state cell counts are co-measurements of the "
            "response (computation-level definition) — EXCLUDED from the "
            "bar-eligible feature set; reported descriptively only.",
        "bars": {
            "R2_class_T": str(BASE), "R2_class_T_dec": float(BASE),
            "threshold_better_key": str(THRESH_BETTER),
            "threshold_no_structure": str(THRESH_NOSTRUCT),
            "threshold_no_structure_dec": float(THRESH_NOSTRUCT),
            "best_alternative": best_name, "best_kind": best_kind,
            "best_R2": str(best_r2), "best_R2_dec": float(best_r2),
            "margin_vs_class": str(margin), "margin_dec": float(margin),
            "BAR_BETTER_KEY_fires": better_fires,
            "BAR_NO_STRUCTURE_fires": nostruct_fires,
            "branch": branch,
        },
        "ranking": [{"R2": str(r), "name": nm, "kind": kd}
                    for r, nm, kd in ranked],
        "side126": side,
        "wallclock_s": round(wallclock, 3),
    }
    with open(OUT, "w") as f:
        f.write(canon(out) + "\n")
    print("wrote %s in %.2fs" % (OUT, wallclock), flush=True)

if __name__ == "__main__":
    main()
