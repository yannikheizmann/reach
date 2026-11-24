#!/usr/bin/env python3
"""
λ183 (unit 199) — C-1 PIPELINE-COST-KEY probe (the registered run).

The fit families + the fit procedure + the selection rule were DECLARED at the
write-first skeleton (commit 499d0c4, report §2) BEFORE this implementation;
NO family is added, re-drawn, or re-budgeted here (F2 guard).

Mode: pure frozen-JSON joins + exact-Fraction linear algebra. NO machinery
imports at all; probe_pair87.py / l78-fg-p1-verify2.py NEVER imported.
Cost ceiling ≤ 3 CPU-min (nice 19, single core); floats ONLY in timing fields.
"""
import hashlib
import json
import os
import sys
import time
from fractions import Fraction
from itertools import combinations

CPU0 = time.process_time()
WALL0 = time.time()

# ---------------------------------------------------------------- sha pins
PINS = {
    "audits/lambda171-endtoend/results-l171.json":
        "60598af10fab83657ca1c8a0e99e5e87ec3cbd931b87bef68a51c94b22d405fe",
    "audits/lambda150-regime-key/results-l150.json":
        "0b4f92a5bc15f159d6cf1116cfaac015f705b4e23a20ac203c2541aaa08bb1ff",
    "audits/lambda173-trained-glue/results-l173.json":
        "fec36207df87061097168d601bcef358bc34739f5d2a2e38304eeb1acb3baa57",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


for _p, _pin in PINS.items():
    _got = sha256_file(_p)
    assert _got == _pin, f"SHA PIN FAIL {_p}: got {_got} want {_pin}"

with open("audits/lambda171-endtoend/results-l171.json") as f:
    L171 = json.load(f)
with open("audits/lambda150-regime-key/results-l150.json") as f:
    L150 = json.load(f)
with open("audits/lambda173-trained-glue/results-l173.json") as f:
    L173 = json.load(f)

# ---------------------------------------------------- L0: the target columns
RECORDS = L171["records"]
NETS = [r["net"] for r in RECORDS]
assert len(RECORDS) == 28 and len(set(NETS)) == 28

PHASE_FIELDS = [
    ("d2_gens", "phases_measured.d2_gens"),
    ("walk", "phases_measured.walk"),
    ("pieces", "phases_measured.pieces"),
    ("glue", "phases_measured.glue"),
    ("verify", "phases_measured.verify"),
    ("asm_prime", "asm_glu_prime_total"),
]
phase_cols = {name: [] for name, _ in PHASE_FIELDS}
for r in RECORDS:
    pm = r["phases_measured"]
    phase_cols["d2_gens"].append(pm["d2_gens"])
    phase_cols["walk"].append(pm["walk"])
    phase_cols["pieces"].append(pm["pieces"])
    phase_cols["glue"].append(pm["glue"])
    phase_cols["verify"].append(pm["verify"])
    phase_cols["asm_prime"].append(r["asm_glu_prime_total"])

# ---------------------------------------------------- L0: F1 battery (KILL-grade)
PPT = L171["l2"]["pipeline_table"]
COHORT_EXPECT = {
    "d2_gens": 72077, "walk": 62836, "pieces": 5594,
    "glue": 433143, "verify": 211477, "asm_prime": 205978,
}
f1 = {"identity_checks": "28/28", "cohort_resums": {}, "fails": []}
for r in RECORDS:
    pm = r["phases_measured"]
    s5 = pm["d2_gens"] + pm["walk"] + pm["pieces"] + pm["glue"] + pm["verify"]
    if s5 != r["pre5_measured_total"]:
        f1["fails"].append(f"pre5 identity {r['net']}")
    if r["pre5_measured_total"] + r["asm_glu_prime_total"] != r["P_i"]:
        f1["fails"].append(f"P identity {r['net']}")
    if pm["assembly"] != r["asm_glu_total"]:
        f1["fails"].append(f"asm_glu identity {r['net']}")
    if r["asm_glu_prime_total"] + r["memo_cut"] != r["asm_glu_total"]:
        f1["fails"].append(f"memo-cut identity {r['net']}")
for name, _ in PHASE_FIELDS:
    got = sum(phase_cols[name])
    want_cohort = (PPT["per_phase_cohort_totals"]["assembly"]
                   if name == "asm_prime"
                   else PPT["per_phase_cohort_totals"][name])
    if got != want_cohort or got != COHORT_EXPECT[name]:
        f1["fails"].append(f"cohort re-sum {name}: {got} vs {want_cohort}/{COHORT_EXPECT[name]}")
    f1["cohort_resums"][name] = got
pre5_cohort = sum(r["pre5_measured_total"] for r in RECORDS)
asmglu_cohort = sum(r["phases_measured"]["assembly"] for r in RECORDS)
if pre5_cohort != PPT["pre5_cohort"] or pre5_cohort != 785127:
    f1["fails"].append(f"pre5 cohort {pre5_cohort}")
if asmglu_cohort != PPT["asm_glu_cohort_verbatim"] or asmglu_cohort != 489768:
    f1["fails"].append(f"asm_glu cohort {asmglu_cohort}")
if sum(r["P_i"] for r in RECORDS) != PPT["P_cohort"] or PPT["P_cohort"] != 991105:
    f1["fails"].append("P cohort")
if pre5_cohort + f1["cohort_resums"]["asm_prime"] != 991105:
    f1["fails"].append("pre5 + asm' != P cohort")
assert not f1["fails"], f"F1 KILL: {f1['fails']}"

# ---------------------------------------------------- L0: the frozen key columns
KEYS150 = L150["keys"]
assert set(NETS) == set(KEYS150.keys()), "net-name join l171 x l150"
FEATURES = [
    ("n_functional", "n_functional"),
    ("W", "sec_n_walls_l126"),
    ("supp", "supp"),
    ("c_geo", "c_geo"),
    ("n_walls_onbox", "n_walls_onbox_kv"),
    ("n_cells", "sec_n_cells_l115"),
    ("derived_cells", "sec_derived_cells_l135"),
    ("c_geo_walls", "sec_c_geo_walls_l127"),
]
feat_cols = {}
for name, field in FEATURES:
    col = []
    for net in NETS:
        v = KEYS150[net][field]
        assert isinstance(v, int), f"non-integer key {net}.{field}"
        col.append(v)
    feat_cols[name] = col
M = len(FEATURES)  # frozen feature count m = 8
FEAT_NAMES = [name for name, _ in FEATURES]

# duplicate feature columns (a data fact, recorded)
dup_pairs = []
for a, b in combinations(range(M), 2):
    if feat_cols[FEAT_NAMES[a]] == feat_cols[FEAT_NAMES[b]]:
        dup_pairs.append([FEAT_NAMES[a], FEAT_NAMES[b]])

# ---------------------------------------------------- exact LS machinery (Fractions)
def solve_ls(A, y):
    """A: 28 x p integer design; y: integer target.
    Normal equations G c = A^T A c = A^T y (always consistent).
    Exact RREF over Fractions; free vars = 0 (a particular LS optimum).
    Returns (sol, ssr, exact, unique, hits)."""
    n = len(A)
    p = len(A[0])
    G = [[0] * p for _ in range(p)]
    bvec = [0] * p
    for a in range(p):
        for b_ in range(a, p):
            s = 0
            for i in range(n):
                s += A[i][a] * A[i][b_]
            G[a][b_] = s
            G[b_][a] = s
        s = 0
        for i in range(n):
            s += A[i][a] * y[i]
        bvec[a] = s
    # exact RREF over Fractions — the augmented matrix is PROMOTED to Fractions
    # BEFORE any division (int/int true division would leak floats);
    # free vars = 0 (a particular LS optimum).
    Maug = [[Fraction(v) for v in G[a][:]] + [Fraction(bvec[a])] for a in range(p)]
    piv_cols = []
    r = 0
    for c_ in range(p):
        pr = None
        for rr in range(r, p):
            if Maug[rr][c_] != 0:
                pr = rr
                break
        if pr is None:
            continue
        Maug[r], Maug[pr] = Maug[pr], Maug[r]
        pv = Maug[r][c_]
        if pv != 1:
            Maug[r] = [x / pv for x in Maug[r]]
        for rr in range(p):
            if rr != r and Maug[rr][c_] != 0:
                fct = Maug[rr][c_]
                row_r = Maug[r]
                Maug[rr] = [x - fct * xr for x, xr in zip(Maug[rr], row_r)]
        piv_cols.append(c_)
        r += 1
        if r == p:
            break
    for rr in range(r, p):
        assert all(Maug[rr][c_] == 0 for c_ in range(p)) and Maug[rr][p] == 0, \
            "normal equations inconsistent (mathematically impossible)"
    sol = [Fraction(0)] * p
    for i, c_ in enumerate(piv_cols):
        sol[c_] = Maug[i][p]
    unique = len(piv_cols) == p
    ssr = Fraction(0)
    hits = 0
    for i in range(n):
        pred = Fraction(0)
        row = A[i]
        for a in range(p):
            if sol[a] != 0 and row[a] != 0:
                pred += sol[a] * row[a]
        diff = y[i] - pred
        if diff == 0:
            hits += 1
        else:
            ssr += diff * diff
    return sol, ssr, ssr == 0, unique, hits


# ---------------------------------------------------- the DECLARED member menu (§2.1)
def member_menu(feat_names, feat_columns):
    """Yields (family, spec, design_columns) for ALL declared members over the
    given feature list — the §2.1 menu verbatim (no additions)."""
    n = len(next(iter(feat_columns.values())))
    ones = [1] * n
    # F0
    yield "F0", "constant", [ones]
    # F1
    for k in feat_names:
        yield "F1", f"affine:{k}", [ones, feat_columns[k]]
    # F2 (all nonempty subsets)
    for size in range(1, len(feat_names) + 1):
        for S in combinations(feat_names, size):
            cols = [ones] + [feat_columns[k] for k in S]
            yield "F2", "+".join(S), cols
    # F3a
    for k in feat_names:
        sq = [v * v for v in feat_columns[k]]
        yield "F3a", f"quad:{k}", [ones, feat_columns[k], sq]
    # F3b
    for k, l in combinations(feat_names, 2):
        sqk = [v * v for v in feat_columns[k]]
        sql = [v * v for v in feat_columns[l]]
        yield "F3b", f"quad2:{k},{l}", [ones, feat_columns[k], feat_columns[l], sqk, sql]
    # F3c
    for k, l in combinations(feat_names, 2):
        cr = [feat_columns[k][i] * feat_columns[l][i] for i in range(n)]
        yield "F3c", f"cross:{k},{l}", [ones, feat_columns[k], feat_columns[l], cr]


def run_fits(phase_col, feat_columns, feat_names, store_all):
    """Runs ALL declared members against one target column.
    Returns (results_list, summary) — no selection, no shopping."""
    out = []
    closing = []
    for family, spec, cols in member_menu(feat_names, feat_columns):
        A = [[cols[a][i] for a in range(len(cols))] for i in range(len(phase_col))]
        sol, ssr, exact, unique, hits = solve_ls(A, phase_col)
        rec = {"family": family, "spec": spec, "exact": exact,
               "exact_hits": hits, "ssr": str(ssr), "unique": unique}
        if exact:
            rec["coefficients"] = [str(c) for c in sol]
            closing.append(rec)
        if store_all or exact or hits > 0:
            out.append(rec)
    fam_best = {}
    for rec in out:
        key = (rec["exact_hits"], rec["exact"])
        cur = fam_best.get(rec["family"])
        if cur is None or (rec["exact_hits"], rec["exact"]) > (cur["exact_hits"], cur["exact"]):
            fam_best[rec["family"]] = rec
    return out, closing, fam_best


# ---------------------------------------------------- the level-set obstruction test (§2.4)
def level_set_test(phase_col, feat_names, feat_columns):
    groups = {}
    for i in range(len(phase_col)):
        kv = tuple(feat_columns[k][i] for k in feat_names)
        groups.setdefault(kv, []).append(i)
    multi = {kv: idxs for kv, idxs in groups.items() if len(idxs) > 1}
    obstruct = []
    for kv, idxs in multi.items():
        vals = sorted(set(phase_col[i] for i in idxs))
        if len(vals) > 1:
            obstruct.append({
                "key_vector": list(kv),
                "nets": [NETS[i] for i in idxs] if feat_names is FEAT_NAMES else [str(i) for i in idxs],
                "distinct_phase_values": vals,
            })
    return {"n_groups": len(groups), "n_multi_groups": len(multi),
            "obstruction_certified": bool(obstruct), "obstructing_groups": obstruct[:12],
            "n_obstructing_groups": len(obstruct)}


# ================================================================ the fits
def main():
    fits = {}
    per_phase = {}
    for pname, _ in PHASE_FIELDS:
        y = phase_cols[pname]
        all_recs, closing, fam_best = run_fits(y, feat_cols, FEAT_NAMES, store_all=True)
        ls = level_set_test(y, FEAT_NAMES, feat_cols)
        # minimal closing members: inclusion-minimal F2 subsets + all closing F0/F1/F3
        minimal = []
        closing_f2_specs = [set(r["spec"].split("+")) for r in closing if r["family"] == "F2"]
        for r in closing:
            if r["family"] == "F2":
                s = set(r["spec"].split("+"))
                if any(o < s for o in closing_f2_specs):
                    continue
            minimal.append(r)
        fits[pname] = all_recs
        per_phase[pname] = {
            "closed": bool(closing),
            "n_closing_members": len(closing),
            "minimal_closing_members": minimal,
            "family_best": fam_best,
            "level_set": ls,
        }

    # bar read (VERBATIM clauses; read both ways)
    n_closed = sum(1 for p in per_phase if per_phase[p]["closed"])
    resisting = [p for p in per_phase if not per_phase[p]["closed"]]
    bar_read = {
        "BAR_COST_CLOSED": {
            "fires": n_closed == 6,
            "clause": "all six reproduced exactly (Fraction-exact, the λ150 standard) on 28/28",
            "n_closed_phases": n_closed,
        },
        "BAR_COST_OPAQUE": {
            "fires": len(resisting) >= 1,
            "clause": ">= 1 phase resists all declared families (the λ163 five-family discipline)",
            "resisting_phases": resisting,
        },
        "graded_middle": n_closed != 6 and n_closed != 0,
    }

    # ============================================================ F3: the trained-cohort co-report
    # (SENSITIVITY-ONLY, never primary; the same declared families over λ173's OWN
    #  parameter-side columns; the κ_v-class keys are NOT computed on the trained cohort)
    trained_tags = sorted(L173["nets"].keys())
    assert len(trained_tags) == 24
    t_walk = [sum(L173["nets"][t]["walk_site"][k] for k in ("mul", "add", "cmp", "div"))
              for t in trained_tags]
    t_glue = [sum(L173["nets"][t]["glue_site"][k] for k in ("mul", "add", "cmp", "div"))
              for t in trained_tags]
    t_feat = {"W": [L173["nets"][t]["f1_control"]["W"] for t in trained_tags],
              "n_cells": [L173["nets"][t]["f1_control"]["n_cells"] for t in trained_tags]}
    T_FEAT_NAMES = ["W", "n_cells"]
    f3_sens = {}
    for label, ycol in (("walk_site_total", t_walk), ("glue_site_total", t_glue)):
        all_recs, closing, fam_best = run_fits(ycol, t_feat, T_FEAT_NAMES, store_all=True)
        ls = level_set_test(ycol, T_FEAT_NAMES, t_feat)
        f3_sens[label] = {
            "closed": bool(closing),
            "n_closing_members": len(closing),
            "closing_members": closing,
            "family_best": fam_best,
            "level_set": ls,
            "note": "SENSITIVITY-ONLY, never bar-carrying",
        }

    # ============================================================ hygiene + output
    assert "probe_pair87" not in sys.modules and "l78-fg-p1-verify2" not in sys.modules
    assert not any("lambda182" in m for m in sys.modules)

    results = {
        "lane": "λ183 C-1 PIPELINE-COST-KEY",
        "unit": 199,
        "prereg_commit": "499d0c4",
        "declared_menu": "F0(1) + F1(8) + F2(255) + F3a(8) + F3b(28) + F3c(28) = 328 members per phase; frozen feature count m=8",
        "sha_pins_verified": PINS,
        "nets_order": NETS,
        "keys": {name: feat_cols[name] for name in FEAT_NAMES},
        "duplicate_feature_columns": dup_pairs,
        "targets": {name: phase_cols[name] for name, _ in PHASE_FIELDS},
        "l0_f1": f1,
        "fits": fits,
        "per_phase": per_phase,
        "bar_read": bar_read,
        "f3_sensitivity_trained": f3_sens,
        "cpu_seconds": time.process_time() - CPU0,
        "wallclock_s": time.time() - WALL0,
    }

    outpath = sys.argv[1] if len(sys.argv) > 1 else "audits/lambda183-pipeline-cost-key/results-l183.json"
    tmp = outpath + ".tmp"
    with open(tmp, "w") as f:
        json.dump(results, f, indent=1, sort_keys=False)
    os.replace(tmp, outpath)
    print(f"λ183 registered run complete: closed {n_closed}/6; resisting {resisting}; "
          f"cpu {results['cpu_seconds']:.2f}s -> {outpath}")
    return results


if __name__ == "__main__":
    main()
