#!/usr/bin/env python3
"""
λ190 (unit 206) — W14-A PIECES-CLOSED probe (the registered run).

The enriched column list, the family menu, the frozen bound (|S| ≤ 8,
≤ 9 rational coefficients), the two fit-targets (T28/T23), the quotient
operationalization (Q-A/Q-B), and the selection rule were DECLARED at the
write-first skeleton (commit c5df51c, report §2–§3) BEFORE this
implementation; NO column, family, subset size, or budget is added,
re-drawn, or re-budgeted here (F3 guard).

Provenance (the λ183 byte-copy idiom, adaptations marked in-source):
- solve_ls / member_menu / run_fits / level_set_test adapted from
  audits/lambda183-pipeline-cost-key/l183_pipeline_cost_key.py (the
  adjudicated λ183 machinery; read-only substrate).
- DECLARED ADAPTATIONS (each the skeleton's frozen spec, never a re-draw):
  (A1) the feature set is the 15 enriched columns (skeleton §2);
  (A2) F2 enumerates subsets of sizes 1..8 ONLY (the frozen |S| ≤ 8 bound;
       at m=8 (the control) this is identical to λ183's all-subsets menu);
  (A3) the rational column M is consumed EXACTLY as d·M with d = the lcm of
       its per-net denominators — a nonzero column rescaling that preserves
       colspace(A), exactness, hits, and SSR exactly (the delivered closing
       members carry the scaling map; smoke test 3 verifies the equivalence
       on synthetic data); all other columns are asserted integer;
  (A4) the machinery-equivalence control (skeleton §4): the original-8-key
       λ183 menu re-run on pieces, byte-checked against results-l183.json;
  (A5) the T23 quotient fit + Q-A/Q-B (skeleton §3.1).

Mode: pure frozen-JSON joins + exact-Fraction linear algebra. NO machinery
imports at all; probe_pair87.py / l78-fg-p1-verify2.py NEVER imported.
Cost ceiling ≤ 3 CPU-min (nice 19, single core); floats ONLY in timing
fields (the mid-run projection gate — a display/timing field only).
"""
import hashlib
import json
import os
import sys
import time
from fractions import Fraction
from itertools import combinations
from math import gcd

CPU0 = time.process_time()
WALL0 = time.time()

# ---------------------------------------------------------------- sha pins
PINS = {
    "audits/lambda171-endtoend/results-l171.json":
        "60598af10fab83657ca1c8a0e99e5e87ec3cbd931b87bef68a51c94b22d405fe",
    "audits/lambda150-regime-key/results-l150.json":
        "0b4f92a5bc15f159d6cf1116cfaac015f705b4e23a20ac203c2541aaa08bb1ff",
    "audits/lambda135-s-form/results-l135.json":
        "24f6b6fbf1bc69e8bca2c7677b593bf9170839b36221dfcb94bbdd09454ab1f4",
    "audits/lambda183-pipeline-cost-key/results-l183.json":
        "dd11e55fdae9a48233429bd41be63ea7dedd473c4240f0ab6ea5afbd1ba67b21",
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
with open("audits/lambda135-s-form/results-l135.json") as f:
    L135 = json.load(f)
with open("audits/lambda183-pipeline-cost-key/results-l183.json") as f:
    L183 = json.load(f)

# ---------------------------------------------------- L0: the target column
RECORDS = L171["records"]
NETS = [r["net"] for r in RECORDS]
assert len(RECORDS) == 28 and len(set(NETS)) == 28

pieces = [r["phases_measured"]["pieces"] for r in RECORDS]

# ---------------------------------------------------- L0: F1 battery (KILL-grade)
PPT = L171["l2"]["pipeline_table"]
f1 = {"identity_checks": "28/28", "cohort_resum": None, "fails": []}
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
coh = sum(pieces)
if coh != PPT["per_phase_cohort_totals"]["pieces"] or coh != 5594:
    f1["fails"].append(f"pieces cohort re-sum {coh}")
# the λ183 reconciliation control (F1, the λ183 idiom): byte-match the pieces
# column against λ183's recorded targets.pieces.
if pieces != L183["targets"]["pieces"]:
    f1["fails"].append("pieces column vs results-l183.json targets.pieces")
f1["cohort_resum"] = coh
assert not f1["fails"], f"F1 KILL: {f1['fails']}"

# ---------------------------------------------------- L0: the frozen key columns
KEYS150 = L150["keys"]
assert set(NETS) == set(KEYS150.keys()), "net-name join l171 x l150"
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

# ---------------------------------------------------- L0: the enriched columns
# skeleton §2: 15 columns = the 8 original keys + e9..e15. M is the ONE
# rational column; consumed exactly as d·M (adaptation A3, smoke test 3).
assert set(NETS) == set(L135["results"].keys()) or all(n in L135["results"] for n in NETS)
M_frac = [Fraction(L135["results"][n]["M"]) for n in NETS]  # exact parse (F1)
_denoms = {m.denominator for m in M_frac}
d_scale = 1
for _d in _denoms:
    # integer lcm (exact; never a float)
    d_scale = d_scale * _d // gcd(d_scale, _d)

def build_columns():
    cols = {}
    for name, field in ORIG8:
        col = [KEYS150[n][field] for n in NETS]
        assert all(isinstance(v, int) for v in col), f"non-integer key {name}"
        cols[name] = col
    cols["M"] = [m.numerator * (d_scale // m.denominator) for m in M_frac]
    assert all(isinstance(v, int) for v in cols["M"]), "scaled M not integer"
    cols["n_flats"] = [L135["results"][n]["n_flats"] for n in NETS]
    cols["delta"] = [L135["results"][n]["delta"] for n in NETS]
    cols["derived_slabs"] = [L135["results"][n]["derived_slabs"] for n in NETS]
    cols["derived_sum_seps"] = [L135["results"][n]["derived_sum_seps"] for n in NETS]
    cols["derived_lines"] = [L135["results"][n]["derived_lines"] for n in NETS]
    ngc = {r["net"]: r["n_glued_cells"] for r in RECORDS}
    cols["n_glued_cells"] = [ngc[n] for n in NETS]
    for name in ["n_flats", "delta", "derived_slabs", "derived_sum_seps",
                 "derived_lines", "n_glued_cells"]:
        assert all(isinstance(v, int) for v in cols[name]), f"non-integer {name}"
    return cols

ENRICHED_NAMES = [n for n, _ in ORIG8] + [
    "M", "n_flats", "delta", "derived_slabs", "derived_sum_seps",
    "derived_lines", "n_glued_cells"]
assert len(ENRICHED_NAMES) == 15

# ---------------------------------------------------- F2: duplicate-column screen
def duplicate_screen(names, cols):
    dups = []
    for a, b in combinations(range(len(names)), 2):
        if cols[names[a]] == cols[names[b]]:
            dups.append([names[a], names[b]])
    return dups

# ---------------------------------------------------- exact LS machinery (Fractions)
def solve_ls(A, y):
    """A: n x p INTEGER design (the M column pre-scaled, adaptation A3);
    y: integer target. Normal equations G c = A^T A c = A^T y (always
    consistent). Exact RREF over Fractions; free vars = 0 (a particular LS
    optimum). Returns (sol, ssr, exact, unique, hits).
    THE λ183 FLOAT-LEAK LESSON, checked in-source: the augmented matrix is
    PROMOTED to Fractions BEFORE any division (int/int true division would
    silently demote the solve to float arithmetic)."""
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


# ------------------------------------------- the DECLARED member menus (§3)
def member_menu(feat_names, feat_columns, f2_max_size):
    """Yields (family, spec, design_columns). F2 subsets capped at
    f2_max_size — the frozen |S| ≤ 8 bound for the enriched menu (A2);
    for the 8-column control menu the cap is 8 = m, identical to λ183."""
    n = len(next(iter(feat_columns.values())))
    ones = [1] * n
    yield "F0", "constant", [ones]
    for k in feat_names:
        yield "F1", f"affine:{k}", [ones, feat_columns[k]]
    for size in range(1, f2_max_size + 1):
        for S in combinations(feat_names, size):
            cols = [ones] + [feat_columns[k] for k in S]
            yield "F2", "+".join(S), cols
    for k in feat_names:
        sq = [v * v for v in feat_columns[k]]
        yield "F3a", f"quad:{k}", [ones, feat_columns[k], sq]
    for k, l in combinations(feat_names, 2):
        sqk = [v * v for v in feat_columns[k]]
        sql = [v * v for v in feat_columns[l]]
        yield "F3b", f"quad2:{k},{l}", [ones, feat_columns[k], feat_columns[l], sqk, sql]
    for k, l in combinations(feat_names, 2):
        cr = [feat_columns[k][i] * feat_columns[l][i] for i in range(n)]
        yield "F3c", f"cross:{k},{l}", [ones, feat_columns[k], feat_columns[l], cr]


def menu_census(feat_names, f2_max_size):
    n_f2 = sum(len(list(combinations(feat_names, s))) for s in range(1, f2_max_size + 1))
    return {"F0": 1, "F1": len(feat_names), "F2": n_f2,
            "F3a": len(feat_names),
            "F3b": len(list(combinations(feat_names, 2))),
            "F3c": len(list(combinations(feat_names, 2)))}


def run_fits(y, feat_columns, feat_names, f2_max_size, gate=None):
    """Runs ALL declared members against one target column.
    No selection, no shopping. Ties recoverable from the full record."""
    out = []
    closing = []
    fam_best = {}
    fam_best_ties = {}
    count = 0
    for family, spec, cols in member_menu(feat_names, feat_columns, f2_max_size):
        A = [[cols[a][i] for a in range(len(cols))] for i in range(len(y))]
        sol, ssr, exact, unique, hits = solve_ls(A, y)
        rec = {"family": family, "spec": spec, "exact": exact,
               "exact_hits": hits, "unique": unique}
        if exact or hits > 0:
            rec["ssr"] = str(ssr)
        if exact:
            rec["coefficients"] = [str(c) for c in sol]
            closing.append(rec)
        out.append(rec)
        key = (rec["exact_hits"], rec["exact"])
        cur = fam_best.get(family)
        if cur is None or key > (cur["exact_hits"], cur["exact"]):
            fam_best[family] = {"spec": spec, "exact_hits": hits, "exact": exact}
            fam_best_ties[family] = {"best": (hits, exact), "n_at_best": 1,
                                      "specs_at_best_first20": [spec]}
        elif key == (cur["exact_hits"], cur["exact"]):
            t = fam_best_ties[family]
            t["n_at_best"] += 1
            if len(t["specs_at_best_first20"]) < 20:
                t["specs_at_best_first20"].append(spec)
        if gate is not None:
            count += 1
            if count == 500:
                gate(count, time.process_time() - CPU0)
    return out, closing, fam_best, fam_best_ties


# ---------------------------------------------------- the level-set obstruction test
def level_set_test(y, feat_names, feat_columns):
    groups = {}
    for i in range(len(y)):
        kv = tuple(feat_columns[k][i] for k in feat_names)
        groups.setdefault(kv, []).append(i)
    multi = {kv: idxs for kv, idxs in groups.items() if len(idxs) > 1}
    obstruct = []
    for kv, idxs in multi.items():
        vals = sorted(set(y[i] for i in idxs))
        if len(vals) > 1:
            obstruct.append({
                "key_vector": list(kv),
                "nets": [NETS[i] for i in idxs],
                "distinct_phase_values": vals,
            })
    return {"n_groups": len(groups), "n_multi_groups": len(multi),
            "obstruction_certified": bool(obstruct),
            "obstructing_groups": obstruct[:12],
            "n_obstructing_groups": len(obstruct)}


# ================================================================ main
def main():
    cols15 = build_columns()
    orig8_cols = {name: cols15[name] for name, _ in ORIG8}
    ORIG8_NAMES = [n for n, _ in ORIG8]

    # F2 duplicate screen (15 enriched + the original-8 control screen)
    dup_enriched = duplicate_screen(ENRICHED_NAMES, cols15)
    dup_orig8 = duplicate_screen(ORIG8_NAMES, orig8_cols)

    # ------------------------------------------------ A4: machinery-equivalence control
    ctrl_fits, ctrl_closing, ctrl_best, ctrl_ties = run_fits(
        pieces, orig8_cols, ORIG8_NAMES, 8)
    ctrl_census = menu_census(ORIG8_NAMES, 8)
    assert sum(ctrl_census.values()) == 328, f"control menu census {ctrl_census}"
    ctrl_ls = level_set_test(pieces, ORIG8_NAMES, orig8_cols)
    l183_pp = L183["per_phase"]["pieces"]
    ctrl_checks = []
    if ctrl_census != {"F0": 1, "F1": 8, "F2": 255, "F3a": 8, "F3b": 28, "F3c": 28}:
        ctrl_checks.append(f"census {ctrl_census}")
    if len(ctrl_closing) != l183_pp["n_closing_members"]:
        ctrl_checks.append(f"n_closing {len(ctrl_closing)} vs {l183_pp['n_closing_members']}")
    for fam, rec in l183_pp["family_best"].items():
        if ctrl_best[fam]["exact_hits"] != rec["exact_hits"]:
            ctrl_checks.append(f"family_best {fam}: {ctrl_best[fam]} vs {rec}")
        elif ctrl_best[fam]["spec"] != rec["spec"]:
            ctrl_checks.append(f"family_best spec {fam}: {ctrl_best[fam]['spec']} vs {rec['spec']}")
    for k in ["n_groups", "n_multi_groups", "n_obstructing_groups", "obstruction_certified"]:
        if ctrl_ls[k] != l183_pp["level_set"][k]:
            ctrl_checks.append(f"level_set {k}: {ctrl_ls[k]} vs {l183_pp['level_set'][k]}")
    assert not ctrl_checks, f"MACHINERY-EQUIVALENCE CONTROL FAIL: {ctrl_checks}"

    # ------------------------------------------------ the menu census (frozen)
    census = menu_census(ENRICHED_NAMES, 8)
    assert census == {"F0": 1, "F1": 15, "F2": 22818, "F3a": 15,
                      "F3b": 105, "F3c": 105}, f"menu census {census}"
    assert sum(census.values()) == 23059

    # ------------------------------------------------ T28: the primary fit
    gate_info = {}

    def gate(count, elapsed):
        per = elapsed / count
        proj = per * (2 * 23059)
        gate_info["members_timed"] = count
        gate_info["seconds_per_member"] = per
        gate_info["projected_total_cpu_s"] = proj
        assert proj <= 150.0, \
            f"MID-RUN GATE HALT: projection {proj:.1f}s exceeds 150s (skeleton §6)"

    t28_fits, t28_closing, t28_best, t28_ties = run_fits(
        pieces, cols15, ENRICHED_NAMES, 8, gate=gate)

    # ------------------------------------------------ Q-A: well-definedness
    # (i) pieces constant on the 23 ORIGINAL-8-key classes
    cls = {}
    for i in range(28):
        kv = tuple(orig8_cols[k][i] for k in ORIG8_NAMES)
        cls.setdefault(kv, []).append(i)
    class_map = [{"class_vector": list(kv), "nets": [NETS[i] for i in idxs],
                  "pieces_values": sorted(set(pieces[i] for i in idxs)),
                  "representative": NETS[idxs[0]]}
                 for kv, idxs in cls.items()]
    q_a_i = all(len(c["pieces_values"]) == 1 for c in class_map)
    # (ii) the ENRICHED-15 obstruction test
    ls15 = level_set_test(pieces, ENRICHED_NAMES, cols15)
    q_a_ii = not ls15["obstruction_certified"]
    q_a = q_a_i and q_a_ii

    # ------------------------------------------------ T23: the quotient fit (Q-B)
    # representative rule frozen at the skeleton: FIRST net of the class in
    # λ171 record order (class_map built in record order; idxs[0]).
    rep_idx = []
    seen = set()
    for i in range(28):
        kv = tuple(orig8_cols[k][i] for k in ORIG8_NAMES)
        if kv not in seen:
            seen.add(kv)
            rep_idx.append(i)
    assert len(rep_idx) == ctrl_ls["n_groups"] == 23
    q_pieces = [pieces[i] for i in rep_idx]
    q_cols15 = {k: [cols15[k][i] for i in rep_idx] for k in ENRICHED_NAMES}
    t23_fits, t23_closing, t23_best, t23_ties = run_fits(
        q_pieces, q_cols15, ENRICHED_NAMES, 8)
    q_b_exact = bool(t23_closing)
    # literal graded-middle instance: Q-B exact but T28 not
    qB_exact_T28_not = q_b_exact and not t28_closing

    # ------------------------------------------------ the bar read (VERBATIM clauses)
    closed28 = bool(t28_closing)
    minimal = []
    if closed28:
        closing_f2_specs = [set(r["spec"].split("+")) for r in t28_closing if r["family"] == "F2"]
        for r in t28_closing:
            if r["family"] == "F2":
                s = set(r["spec"].split("+"))
                if any(o < s for o in closing_f2_specs):
                    continue
            minimal.append(r)
    bar_read = {
        "BAR_PIECES_CLOSED": {
            "fires": closed28,
            "clause": "an L0-DECLARED enriched family (feature count <= frozen "
                      "bound; the λ163 five-family discipline; enrichment columns "
                      "named at L0 from frozen parameter-side/generation-side "
                      "records ONLY) reproduces pieces Fraction-exact on 28/28",
            "n_closing_members_t28": len(t28_closing),
        },
        "BAR_PIECES_OPAQUE": {
            "fires": not closed28,
            "clause": "no declared enriched family closes pieces on 28/28",
            "enriched_obstruction_certified": ls15["obstruction_certified"],
        },
        "graded_middle": {
            "fires": (not closed28) and q_a,
            "register_verbatim": "exact on the 23-vector quotient but not 28/28 = "
                                 "pieces is a function of key-vector classes but "
                                 "not of the columns — registrable as the measured "
                                 "table",
            "q_a_class_constancy_original": q_a_i,
            "q_a_no_enriched_obstruction": q_a_ii,
            "literal_instance_qb_exact_t28_not": qB_exact_T28_not,
        },
    }

    # ------------------------------------------------ hygiene + output
    assert "probe_pair87" not in sys.modules and "l78-fg-p1-verify2" not in sys.modules
    assert not any("lambda191" in m for m in sys.modules), "λ191 hygiene"

    results = {
        "lane": "λ190 W14-A PIECES-CLOSED",
        "unit": 206,
        "prereg_commit": "c5df51c",
        "declared_menu": "F0(1)+F1(15)+F2(22818; |S|<=8)+F3a(15)+F3b(105)+"
                         "F3c(105) = 23059 members per fit-target; fit-targets "
                         "T28+T23 = 46118 fits; frozen per-member bound |S|<=8 "
                         "(<= 9 rational coefficients, the λ183 m=8 bound)",
        "scaling_map": {"M": f"M_scaled = {d_scale} * M_exact "
                              "(colspace-preserving; adaptation A3)"},
        "sha_pins_verified": PINS,
        "nets_order": NETS,
        "enriched_keys": {name: cols15[name] for name in ENRICHED_NAMES},
        "M_exact_strings": [str(m) for m in M_frac],
        "duplicate_columns_enriched": dup_enriched,
        "duplicate_columns_orig8_control": dup_orig8,
        "targets": {"pieces": pieces},
        "l0_f1": f1,
        "machinery_equivalence_control": {
            "census": ctrl_census, "n_closing": len(ctrl_closing),
            "family_best": ctrl_best, "level_set": ctrl_ls,
            "verdict": "PASS (byte-checked vs results-l183.json per_phase.pieces)",
        },
        "midrun_gate": gate_info,
        "t28": {
            "members": t28_fits,
            "closing_members": t28_closing,
            "minimal_closing_members": minimal,
            "family_best": t28_best,
            "family_best_ties": t28_ties,
        },
        "t23_quotient": {
            "representatives": [NETS[i] for i in rep_idx],
            "q_pieces": q_pieces,
            "pieces_class_constancy": q_a_i,
            "class_map": class_map,
            "members": t23_fits,
            "closing_members": t23_closing,
            "family_best": t23_best,
            "family_best_ties": t23_ties,
            "equivalence_lemma_note": "for class-constant columns Q-B-exact "
                                      "<=> T28-exact; the enriched set is NOT all "
                                      "class-constant (M varies within twin "
                                      "groups), so Q-B and T28 genuinely diverge "
                                      "as fits (skeleton §3.1)",
        },
        "qa_qb": {
            "q_a_i_class_constancy": q_a_i,
            "q_a_ii_no_enriched_obstruction": q_a_ii,
            "q_a_holds": q_a,
            "q_b_exact_23": q_b_exact,
            "literal_graded_middle_instance": qB_exact_T28_not,
        },
        "level_set_enriched15": ls15,
        "bar_read": bar_read,
        "cpu_seconds": time.process_time() - CPU0,
        "wallclock_s": time.time() - WALL0,
    }

    outpath = sys.argv[1] if len(sys.argv) > 1 else \
        "audits/lambda190-pieces-closed/results-l190.json"
    tmp = outpath + ".tmp"
    with open(tmp, "w") as f:
        json.dump(results, f, indent=1, sort_keys=False)
    os.replace(tmp, outpath)
    print(f"λ190 registered run complete: closed28={closed28}; "
          f"n_closing_t28={len(t28_closing)}; q_a={q_a}; q_b_exact={q_b_exact}; "
          f"graded_middle={bar_read['graded_middle']['fires']}; "
          f"cpu {results['cpu_seconds']:.2f}s -> {outpath}")
    return results


if __name__ == "__main__":
    main()
