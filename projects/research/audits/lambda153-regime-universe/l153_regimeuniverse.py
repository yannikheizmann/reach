#!/usr/bin/env python3
"""λ153 (unit 169) — C-2 REGIME-UNIVERSE: the nf/W confound resolution +
the universe-scale zero-compile regime map over the 8,821-net clean
denominator.

PREREGISTRATION: report.md in this directory (frozen at commit b22595b,
BEFORE any implementation or registered run; bars + falsifiers + the
C-RANK convention + the descope + the fallback frozen there).

MACHINERY PROVENANCE (dated 2026-11-22, this lane; the λ150 13a6f9b
importlib-direct + sha-pin idiom throughout; probe_pair87.py /
l78-fg-p1-verify2.py NEVER imported — no import path reaches either;
asserted at run end):
  - kv_probe.py (λ134, the frozen κ_v + f_eval + load_clean)
  - sc1_machinery.py (λ126, the frozen λ112 SC1 builder copy)
  - engine1.py / engine2.py (λ126, the dual op counters — E1 structural,
    E2 the independent counting-Fraction evaluator; engine1 is
    registered under its own module name so engine2.redgreen_sc1's
    lazy `import engine1` resolves to THIS pinned module)
  - cellcensus.py (λ127, the frozen c_geo Engine-1 — G2 spot validation)
  - l150_regimekey.py (λ150, the oracle level-set plurality key test +
    argmin/tie-break — consumed VERBATIM)
  - run_fc1.py (exp-028; loaded transitively by sc1_machinery at its
    module level, the frozen λ112/λ126 idiom; pin asserted)

The corpus K-C form: census-box [−4,4]^2 (M=4), walls = the census
record's on-box term-change lines, f = kv_probe.f_eval over the census
record's params. build_sc1_form ADAPTED per skeleton §2 (A-153a..d):
fnet from params; C-RANK boundary-flat resolution (skeleton §1.6);
V2a on declared subsamples only; V2b/V2c MANDATORY everywhere.

EXACTNESS (F3): exact Fractions everywhere in value/decision paths;
floats ONLY in timing records (the census/λ134 convention).

STAGES (each re-derives results-l153.json deterministically):
  pilot   — the 100-net stratified pilot (cost projection + the F2
            decision + per-net F1a/F1b/F1c/G1 on the pilot)
  full    — the per-net pass over the denominator (full 8,821, or the
            F2 stratified 2,000-net subsample if the pilot fired F2)
  audit20 — the G3 battery (λ134's frozen audit selection rule)
  map     — L2/L3: the regime map + key test + confound table +
            crossover table + the three-way bar read
  det     — the 10-net determinism byte-match
  all     — pilot → full → audit20 → map (the registered run)
"""

import hashlib
import importlib.util
import json
import os
import random
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
L126 = os.path.join(ROOT, "audits", "lambda126-canon-eval")
L127 = os.path.join(ROOT, "audits", "lambda127-cell-census")
L134 = os.path.join(ROOT, "audits", "lambda134-wallkey-kv")
L105 = os.path.join(ROOT, "audits", "lambda105-census-base-rate")
L149 = os.path.join(ROOT, "audits", "lambda149-tri-notion")
L150 = os.path.join(ROOT, "audits", "lambda150-regime-key")
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

CENSUS = os.path.join(L105, "census-records.jsonl")
CELLS = os.path.join(L127, "census-records-cells.jsonl")
L149L1 = os.path.join(L149, "l149-l1-join.jsonl")

# ---------------- sha256 pins (asserted at load; skeleton §2) -----------
PINS = {
    os.path.join(L134, "kv_probe.py"):
        "7f0024026478a7f50be159439f39bdab2c01b887df66eeedab17f0827221a320",
    os.path.join(L126, "sc1_machinery.py"):
        "e33a2140e6eceb904e7e9d16200ac30218a6ca76b517572374c14d37b07f7ead",
    os.path.join(L126, "engine1.py"):
        "77b4ada5471c5c18f9ac00fd57fcbde7d997920d7b8b74d0f3d08840d05f702a",
    os.path.join(L126, "engine2.py"):
        "36ccb83629d00f85a238e67edbfde4e8783a65eec300ff6cd29218a4444cb7aa",
    os.path.join(L127, "cellcensus.py"):
        "18f7c247da783ab36d2b6585f7333d8b724bd5a114314e5e84c8ea20a5973e91",
    os.path.join(L150, "l150_regimekey.py"):
        "4af18a4e10681303673a0d94b0e861462e152f5c4b1bf64319045bab10e701d0",
    os.path.join(E028, "run_fc1.py"):
        "a1e7fffbc4d15c6336070dca001c7d9f9bb11b7c2661938ee23bcd204c8152be",
}


def sha_check(path):
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if PINS[path] != h:
        raise SystemExit("SHA256 PIN MISMATCH for %s: %s" % (path, h))
    return h


def _load(name, path):
    sha_check(path)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


kv = _load("kv_probe_l153", os.path.join(L134, "kv_probe.py"))
sm = _load("sc1_machinery_l153", os.path.join(L126, "sc1_machinery.py"))
e1mod = _load("engine1", os.path.join(L126, "engine1.py"))
e2mod = _load("engine2_l153", os.path.join(L126, "engine2.py"))
cc = _load("cc_l127_l153", os.path.join(L127, "cellcensus.py"))
l150 = _load("l150_regimekey_l153", os.path.join(L150, "l150_regimekey.py"))
sha_check(os.path.join(E028, "run_fc1.py"))     # transitively loaded

D_OPS = 24                                     # 7w+10, w = sizes[2] = 2
REGIMES = ["form-eval", "D", "R"]               # in-scope (descope §1.1)
FALLBACK_N = 2000
PILOT_N = 100
F2_TRIGGER_S = 13.5 * 60                        # 90% of the 15 CPU-min ceiling
SEED = 20261122                                # declared (skeleton §7)
AUDIT_RANKS = list(range(1, 8381, 441))[:20]    # λ134's frozen audit rule


# ------------------------- the substrates -------------------------------

def load_clean():
    recs = kv.load_clean()
    assert len(recs) == 8821, len(recs)
    return recs


def load_nf_join():
    """λ149's frozen nf column, net-keyed (three-way join input)."""
    nf = {}
    with open(L149L1) as f:
        for line in f:
            r = json.loads(line)
            nf[r["net"]] = (r["n_functional_kv"], r["n_functional_census"])
    assert len(nf) == 8821, len(nf)
    return nf


def load_cgeo():
    """λ127's frozen c_geo column, par_key-keyed."""
    cg = {}
    with open(CELLS) as f:
        for line in f:
            r = json.loads(line)
            cg[r["par_key"]] = r["c_geo"]
    assert len(cg) == 8821, len(cg)
    return cg


def stratified_sample(recs, n_total, seed):
    """The declared stratified selection (skeleton §7): strata = the 9
    wall-count levels on census n_onbox; proportional allocation with
    largest-remainder rounding, min 1 per stratum; seeded shuffle
    within stratum; net-id order in the output."""
    by_w = {}
    for r in recs:
        by_w.setdefault(r["census"]["n_onbox"], []).append(r)
    strata = sorted(by_w)
    raw = {w: n_total * len(by_w[w]) / len(recs) for w in strata}
    alloc = {w: max(1, int(raw[w])) for w in strata}
    # largest remainder to hit exactly n_total
    order = sorted(strata, key=lambda w: (raw[w] - alloc[w]), reverse=True)
    i = 0
    while sum(alloc.values()) > n_total:
        w = [x for x in strata if alloc[x] > 1][0]
        alloc[w] -= 1
    while sum(alloc.values()) < n_total:
        alloc[order[i % len(order)]] += 1
        i += 1
    rng = random.Random(seed)
    out = []
    for w in strata:
        pool = sorted(by_w[w], key=lambda r: r["net"])
        rng.shuffle(pool)
        out.extend(pool[:alloc[w]])
    out.sort(key=lambda r: r["net"])
    return out, {str(w): alloc[w] for w in strata}


# ------------------- the corpus K-C form builder ------------------------
# build_sc1_form ADAPTED per skeleton §2 (A-153a..d), each marked at site.

def build_form_corpus(rec):
    import itertools
    P = kv.parse_params(rec["params"])
    M = F(4)                                    # A-153b: the census box
    walls = []
    for w in rec["census"]["walls"]:
        if w["on_box"]:
            walls.append(tuple(F(x) for x in w["line"]))
    n = len(walls)

    # V7b geometric-duplicate contingency (verbatim λ112)
    for i, j in itertools.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        cr = a1 * b2 - a2 * b1
        if cr == 0:
            same = (a1 * c2 == a2 * c1) and (b1 * c2 == b2 * c1)
            assert not same, \
                f"net {rec['net']}: geometric-duplicate walls (V7b, F1-class)"

    # flats: in-box concurrences of >= 3 wall lines (verbatim λ112,
    # boundary-inclusive)
    cand = {}
    for i, j in itertools.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = ((-c1) * b2 - b1 * (-c2)) / det
        y = (a1 * (-c2) - (-c1) * a2) / det
        if abs(x) <= M and abs(y) <= M:
            cand.setdefault((x, y), set()).update([i, j])
    flats = []
    for (pt, ks0) in cand.items():
        full = {i for i in range(n)
                if walls[i][0] * pt[0] + walls[i][1] * pt[1]
                + walls[i][2] == 0}
        if len(full) >= 3:
            flats.append((pt, sorted(full)))
    flats.sort(key=lambda t: (t[0][0], t[0][1], t[1]))

    flat_data, gens, flat_meta = [], [], []
    for (pt, ks) in flats:
        sub_lines = [walls[i] for i in ks]
        det_ok = sm.verify_rule_determinism(sub_lines, pt)
        assert det_ok, f"net {rec['net']}: rule not deterministic at {pt}"
        gl, flags, _ = sm.sc1_gens_for_flat(sub_lines, pt)
        flat_data.append((pt, ks, gl))
        gens.extend(gl)
        flat_meta.append({"pt": [str(pt[0]), str(pt[1])],
                          "lines": ks, "flags": flags})
    delta = len(gens)
    dimb = 3 + n + delta

    # V2b (verbatim; fnet ADAPTED A-153a: kv.f_eval over census params)
    pts = sm.cell_constraint_pts(walls, sm.box_cons(M))
    basis = sm.hinge_fns(walls) + [g["fn"] for g in gens]
    fnet = (lambda x, y, P=P: kv.f_eval(P, (x, y)))
    cons, rk, coeffs, neq = sm.solve_exact(basis, fnet, pts)

    # A-153c: the C-RANK declared resolution (skeleton §1.6)
    zeroed = []
    while (not cons) or any(c is None for c in coeffs):
        unresolved = [i for i, c in enumerate(coeffs) if c is None]
        pick = None
        for i in unresolved:                    # generators first (3+n..)
            if i >= 3 + n:
                pick = i
                break
        if pick is None:                        # then hinges (3..3+n-1)
            for i in unresolved:
                if 3 <= i < 3 + n:
                    pick = i
                    break
        if pick is None or not cons:
            raise AssertionError(
                f"net {rec['net']}: V2b inconsistent (cons={cons}, "
                f"unresolved={unresolved}) — F1-class STOP")
        zeroed.append(pick)
        rows = []
        for q in pts:
            rows.append([bf(*q) for bf in basis] + [fnet(*q)])
        for z in zeroed:
            row = [F(0)] * (dimb + 1)
            row[z] = F(1)
            rows.append(row)
        cons, rk, coeffs, neq = solve_pinned(rows, dimb)
    assert all(c is not None for c in coeffs), \
        f"net {rec['net']}: coefficients unresolved after C-RANK"

    # V2c fresh-point sweep (verbatim; MANDATORY)
    mism = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            rhs = sum(c * bf(px, py) for c, bf in zip(coeffs, basis))
            if fnet(px, py) != rhs:
                mism += 1
    assert mism == 0, f"net {rec['net']}: {mism} V2c mismatches (KILL)"

    # serialization (verbatim λ126 A3 route)
    ser_gens = []
    gi = 0
    for (pt, ks, gl) in flat_data:
        for g in gl:
            sg = sm.serialize_gen(g, ks, walls, coeffs[3 + n + gi])
            sg["flat_pt"] = [str(pt[0]), str(pt[1])]
            ser_gens.append(sg)
            gi += 1

    form = {"M": M, "walls": walls, "affine": tuple(coeffs[0:3]),
            "hinges": list(coeffs[3:3 + n]), "gens": ser_gens}
    meta = {"n_walls": n, "n_flats": len(flats), "delta": delta,
            "n_solve_pts": neq, "rank_zeroed_cols": zeroed,
            "flats_meta": flat_meta,
            "kge4_any": any(fm["flags"]["kge4"] for fm in flat_meta),
            "rescaled_any": any(fm["flags"]["rescaled"] for fm in flat_meta),
            "strict_any_false": any(not fm["flags"]["strict"]
                                    for fm in flat_meta)}
    return form, meta


def solve_pinned(rows, ncols):
    """solve_exact's reduction + pinning, over pre-built rows (used by
    the C-RANK re-solve with zero-constraint rows appended). Verbatim
    logic from λ126 sc1_machinery.solve_exact."""
    mat = [r[:] for r in rows]
    nr = len(mat)
    rk, col = 0, 0
    while rk < nr and col < ncols:
        piv = None
        for r in range(rk, nr):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for r in range(nr):
            if r != rk and mat[r][col] != 0:
                fctr = mat[r][col] / pv
                for cc in range(col, ncols + 1):
                    mat[r][cc] -= fctr * mat[rk][cc]
        rk += 1
        col += 1
    inconsistent = any(all(v == 0 for v in row[:ncols])
                       and row[ncols] != 0 for row in mat)
    coeffs = [None] * ncols
    for row in mat:
        nz = [i for i, v in enumerate(row[:ncols]) if v != 0]
        if len(nz) == 1 and coeffs[nz[0]] is None:
            coeffs[nz[0]] = row[ncols] / row[nz[0]]
    return (not inconsistent), rk, coeffs, len(rows)


# --------------------- per-net measurement ------------------------------

def grid81():
    M = F(4)
    return [(M * F(i - 4, 4), M * F(j - 4, 4))
            for i in range(9) for j in range(9)]


def measure_net(rec, nf_join, cgeo, with_kv=False, v2a=False):
    """One net: build + dual counters + joins. Returns the per-net
    record (all decision values exact; ints/Fractions)."""
    t0 = time.perf_counter()
    form, meta = build_form_corpus(rec)
    t_build = time.perf_counter() - t0
    P = kv.parse_params(rec["params"])

    # F1a: E1 vs E2 on the 81-point V2c grid + value check vs f_eval
    e1 = e1mod.count_ops_sc1(form)
    n_f2 = 0
    n_val = 0
    Q = grid81()
    t0 = time.perf_counter()
    for (x1, x2) in Q:
        e2mod.RF.reset()
        val = e2mod.e2_eval_sc1(form, x1, x2)
        c = e2mod.RF.snap()
        if (c["mul"] != e1["mul"] or c["add"] != e1["add"]
                or c["cmp"] != e1["cmp"] or c["div"] != 0):
            n_f2 += 1
        if val != kv.f_eval(P, (x1, x2)):
            n_val += 1
    t_e2 = time.perf_counter() - t0
    sens = e1mod.sensitivity_column(form, e1)   # C1 sensitivity (reported)

    # F1c joins (exact; any mismatch is F1-class)
    W = meta["n_walls"]
    nf_census = rec["census"]["n_functional"]
    nf_kv149, nf_c149 = nf_join[rec["net"]]
    assert nf_census == nf_kv149 == nf_c149, \
        f"net {rec['net']}: nf join mismatch {nf_census}/{nf_kv149}/{nf_c149}"
    assert W == rec["census"]["n_onbox"], \
        f"net {rec['net']}: form W {W} != census n_onbox"
    kv_nf = None
    if with_kv:
        t0 = time.perf_counter()
        kv_nf = kv.kv_census(P)["n_functional"]
        t_kv = time.perf_counter() - t0
        assert kv_nf == nf_census, \
            f"net {rec['net']}: kv nf {kv_nf} != census {nf_census}"
    else:
        t_kv = 0.0

    # G4 sanity (corrected form; the skeleton's slip recorded in the
    # results layer): per flat, gen count == (1 if k==3 else k-2)
    for fm in meta["flats_meta"]:
        k = fm["flags"]["k"]
        assert k >= 3
    n_gens_expected = sum(1 if fm["flags"]["k"] == 3
                          else fm["flags"]["k"] - 2
                          for fm in meta["flats_meta"])
    assert meta["delta"] == n_gens_expected, \
        f"net {rec['net']}: delta {meta['delta']} != expected {n_gens_expected}"
    supp_h = e1["supp_hinges"]
    assert supp_h <= W and e1["total"] >= 4

    # the zero-compile regime map (per net; Q-independent, §1.2)
    r_ops = 5 * W + 4
    totals = {"form-eval": F(e1["total"]), "D": F(D_OPS), "R": F(r_ops)}
    winners, rep = l150.argmin_regimes(totals)

    # keys
    cg = cgeo[rec["par_key"]]
    supp = supp_h + meta["n_flats"]
    keys = {"n_functional": nf_census, "n_walls": W,
            "supp": supp, "c_geo": cg,
            "sec_n_walls_census": rec["census"]["n_walls"],
            "n_flats": meta["n_flats"], "live_gens": e1["live_gens"],
            "used_lines": e1["used_lines"]}

    return {
        "net": rec["net"], "par_key": rec["par_key"],
        "W": W, "nf": nf_census,
        "ops_sc1": e1["total"],
        "ops_sc1_mul": e1["mul"], "ops_sc1_add": e1["add"],
        "ops_sc1_cmp": e1["cmp"],
        "ops_sc1_sens": sens,
        "supp_hinges": supp_h, "n_flats": meta["n_flats"],
        "supp": supp, "delta": meta["delta"],
        "kge4_any": meta["kge4_any"], "rescaled_any": meta["rescaled_any"],
        "rank_zeroed_cols": meta["rank_zeroed_cols"],
        "n_solve_pts": meta["n_solve_pts"],
        "R_ops": r_ops,
        "winners": sorted(winners, key=l150.REGIME_ORDER.index),
        "rep": rep,
        "tie": len(winners) > 1,
        "certified_M": rec["census"]["certified_M"],
        "census_box_exceeds": rec["census"]["census_box_exceeds_certified"],
        "keys": keys,
        "f1a_e2_disagree": n_f2, "f1a_val_mismatch": n_val,
        "kv_nf_spot": kv_nf,
        "t_build_s": t_build, "t_e2grid_s": t_e2, "t_kv_s": t_kv,
        "_form": form, "_meta": meta,          # stripped before serialize
    }, P, form


def strip_timing(r):
    out = {k: v for k, v in r.items()
           if k not in ("t_build_s", "t_e2grid_s", "t_kv_s")}
    return out


# --------------------------- stages -------------------------------------

def run_pass(recs, nf_join, cgeo, with_kv=False, label=""):
    per = []
    cpu0 = time.process_time()
    for rec in recs:
        r, P, form = measure_net(rec, nf_join, cgeo, with_kv=with_kv)
        per.append(r)
    cpu = time.process_time() - cpu0
    n_f2 = sum(r["f1a_e2_disagree"] for r in per)
    n_val = sum(r["f1a_val_mismatch"] for r in per)
    n_rank = sum(1 for r in per if r["rank_zeroed_cols"])
    n_kge4 = sum(1 for r in per if r["kge4_any"])
    n_resc = sum(1 for r in per if r["rescaled_any"])
    if n_f2 or n_val:
        raise SystemExit(f"F1 KILL: dual-counter/value disagreement "
                         f"({n_f2} f2, {n_val} val) — STOP, reported")
    return {"label": label, "n": len(per), "cpu_seconds": cpu,
            "sum_t_build_s": sum(r["t_build_s"] for r in per),
            "n_rank_deficient": n_rank,
            "n_kge4_nets": n_kge4, "n_rescaled_nets": n_resc,
            "per_net": per}


def stage_pilot(recs, nf_join, cgeo):
    sample, alloc = stratified_sample(recs, PILOT_N, SEED)
    res = run_pass(sample, nf_join, cgeo, with_kv=True, label="pilot100")
    proj = res["cpu_seconds"] * len(recs) / PILOT_N
    f2 = proj > F2_TRIGGER_S
    out = {"mode": "pilot", "n": PILOT_N, "alloc": alloc,
           "cpu_seconds": res["cpu_seconds"],
           "projected_full_cpu_seconds": proj,
           "f2_fires": bool(f2),
           "f2_trigger_cpu_seconds": F2_TRIGGER_S,
           "n_rank_deficient": res["n_rank_deficient"],
           "n_kge4_nets": res["n_kge4_nets"],
           "n_rescaled_nets": res["n_rescaled_nets"],
           "nets": [strip_timing(r) for r in res["per_net"]]}
    return out, f2, res


def stage_full(recs, nf_join, cgeo, pilot_summary):
    if pilot_summary["f2_fires"]:
        sample, alloc = stratified_sample(recs, FALLBACK_N, SEED)
        res = run_pass(sample, nf_join, cgeo, with_kv=False,
                       label="fallback2000")
        res["subsample_alloc"] = alloc
        res["is_subsample"] = True
    else:
        res = run_pass(recs, nf_join, cgeo, with_kv=False, label="full8821")
        res["is_subsample"] = False
    return res


def stage_audit20(recs, nf_join, cgeo):
    """G3 (skeleton §6): the λ134 frozen audit selection + the full
    f1_audit_net + extended E2 battery + V2a + c_geo recompute +
    red/green on a declared 3-net zero-hinge subsample."""
    # λ134's frozen rule: 1-based RANKS in the clean list (net ids are
    # NOT ranks — census ids run to 10,000 with gaps; an earlier draft
    # of this line wrongly asserted sel[-1]["net"] < 8821 — runner bug,
    # fixed + recorded in the dated log; the selection rule unchanged).
    sel = [recs[k - 1] for k in AUDIT_RANKS]
    assert len(sel) == 20
    out = []
    for rec in sel:
        P = kv.parse_params(rec["params"])
        lines = set()
        for w in rec["census"]["walls"]:
            if w["on_box"]:
                lines.add(kv.line_key(w["line"]))
        # (i) λ134's own frozen audit
        a = kv.f1_audit_net(P, lines)
        # (ii) extended E2 battery
        r, P2, form = measure_net(rec, nf_join, cgeo, with_kv=True)
        ext_Q = list(grid81())
        for p in sm.cell_constraint_pts(form["walls"], sm.box_cons(F(4))):
            ext_Q.append((p[0], p[1]))
        for cx in (F(-4), F(4)):
            for cy in (F(-4), F(4)):
                ext_Q.append((cx, cy))
        ext_Q = list(dict.fromkeys(ext_Q))
        n_f2x = 0
        n_valx = 0
        e1 = e1mod.count_ops_sc1(form)
        for (x1, x2) in ext_Q:
            e2mod.RF.reset()
            val = e2mod.e2_eval_sc1(form, x1, x2)
            c = e2mod.RF.snap()
            if (c["mul"] != e1["mul"] or c["add"] != e1["add"]
                    or c["cmp"] != e1["cmp"] or c["div"] != 0):
                n_f2x += 1
            if val != kv.f_eval(P, (x1, x2)):
                n_valx += 1
        # (iii) V2a — the λ126 formula on clean nets; under C-RANK the
        # classical K-C count overcounts by exactly the box-redundant
        # zeroed directions (verified: net 997 measured 7 = 10 − 3),
        # so the corpus expected value is dimb − #zeroed.
        meta = r["_meta"]
        n = meta["n_walls"]
        assert n <= 10
        dimb = 3 + n + meta["delta"]
        dim_exp = dimb - len(r["rank_zeroed_cols"])
        dim_meas, ncell, nedge = sm.dim_S(form["walls"], sm.box_cons(F(4)))
        v2a_ok = (dim_meas == dim_exp)
        v2a_note = ("K-C minus %d zeroed" % len(r["rank_zeroed_cols"])
                    if r["rank_zeroed_cols"] else "K-C classical")
        # (iv) G2: c_geo recompute via λ127's frozen Engine-1
        # (λ150's c_geo_of_lines call shape: canon_lines is UNPACKED —
        # it returns (lines, skipped))
        raw_lines = [tuple(F(x) for x in w["line"])
                     for w in rec["census"]["walls"] if w["on_box"]]
        lines_canon, _skip = cc.canon_lines(raw_lines)
        cg_re = cc.count_incremental(lines_canon, cc.box_cons(F(4)))
        cg_frozen = cgeo[rec["par_key"]]
        out.append({
            "net": rec["net"], "audit_rank": None,
            "f1_points": a["n_points"], "f1_agree": a["n_agree"],
            "f1_skipped": a["n_skipped"],
            "f1_sets_match": a["functional_sets_match"],
            "kv_nf": r["kv_nf_spot"], "census_nf": r["nf"],
            "ext_q_points": len(ext_Q),
            "ext_e2_disagree": n_f2x, "ext_val_mismatch": n_valx,
            "v2a_dim_measured": dim_meas, "v2a_dim_expected": dim_exp,
            "v2a_ok": v2a_ok, "v2a_note": v2a_note,
            "cgeo_recomputed": cg_re, "cgeo_frozen": cg_frozen,
            "cgeo_match": cg_re == cg_frozen,
            "rank_zeroed_cols": r["rank_zeroed_cols"],
        })
    for (i, k) in enumerate(AUDIT_RANKS):
        out[i]["audit_rank"] = k
    # (v) red/green on the first three audit nets with >= 1 zero hinge
    rg = []
    done = 0
    for rec in sel:
        if done >= 3:
            break
        r, P, form = measure_net(rec, nf_join, cgeo)
        if any(h == 0 for h in form["hinges"]) and form["hinges"]:
            e1o = e1mod.count_ops_sc1(form)
            Q = list(dict.fromkeys(grid81()))
            res = e2mod.redgreen_sc1(form, P, Q,
                                     lambda P_, q: kv.f_eval(P_, q), e1o)
            res["net"] = rec["net"]
            rg.append(res)
            done += 1
    ok = (all(o["f1_agree"] == o["f1_points"] for o in out)
          and all(o["f1_sets_match"] for o in out)
          and all(o["ext_e2_disagree"] == 0 for o in out)
          and all(o["ext_val_mismatch"] == 0 for o in out)
          and all(o["v2a_ok"] for o in out)
          and all(o["cgeo_match"] for o in out)
          and len(rg) == 3
          and all(x["status"] == "OK" for x in rg))
    return {"mode": "audit20", "nets": out, "redgreen": rg,
            "all_pass": ok, "n": 20}


def stage_map(per, is_subsample):
    """L2 + L3: the map, the key test, the confound table, the crossover
    table, and the three-way bar read (all exact)."""
    cells = []
    for r in per:
        cells.append({
            "id": "net%d" % r["net"], "net": r["net"], "slice": 0,
            "totals": {k: F(v) for k, v in
                       (("form-eval", F(r["ops_sc1"])),
                        ("D", F(D_OPS)), ("R", F(r["R_ops"])))},
            "winners": set(r["winners"]), "rep": r["rep"],
        })
    keys = {r["net"]: r["keys"] for r in per}
    keydefs = ["n_functional", "n_walls", "supp", "c_geo",
               ("n_functional", "n_walls"), ("n_functional", "supp"),
               ("n_functional", "c_geo"), ("n_walls", "supp"),
               ("n_walls", "c_geo"), ("supp", "c_geo")]
    test = l150.key_structure_test(cells, keys, keydefs,
                                   lambda c: c["slice"])

    n = len(per)
    ties = sum(1 for r in per if r["tie"])
    win_counts = {}
    for r in per:
        win_counts[r["rep"]] = win_counts.get(r["rep"], 0) + 1
    # the confound strata (nf <= W always)
    dec = [r for r in per if r["W"] > r["nf"]]
    cpl = [r for r in per if r["W"] == r["nf"]]

    def stratum_test(stratum, tag):
        if not stratum:
            return {"stratum": tag, "n": 0}
        cells_s = [c for c in cells if c["net"] in
                   {r["net"] for r in stratum}]
        keys_s = {r["net"]: keys[r["net"]] for r in stratum}
        t = l150.key_structure_test(cells_s, keys_s, keydefs,
                                    lambda c: c["slice"])
        return {"stratum": tag, "n": len(stratum),
                "fractions": {k: {"lenient": v["fraction_lenient"],
                                  "strict": v["fraction_strict"],
                                  "matched": v["matched_lenient"],
                                  "cells": v["cells"]}
                               for k, v in t.items()},
                "realized_rules": {k: v["realized_rule"]
                                   for k, v in t.items()},
                "impure_level_sets": {k: v["impure_level_sets"]
                                      for k, v in t.items()},
                "mismatches": {k: v["mismatches"]
                               for k, v in t.items()}}

    confound = {"decoupled_W_gt_nf": stratum_test(dec, "W>nf"),
                "coupled_W_eq_nf": stratum_test(cpl, "W=nf"),
                "decoupled_n": len(dec), "coupled_n": len(cpl)}
    for s in (confound["decoupled_W_gt_nf"], confound["coupled_W_eq_nf"]):
        if "fractions" in s:
            for k in list(s["impure_level_sets"]):
                if len(s["impure_level_sets"][k]) > 40:
                    s["impure_level_sets"][k] = \
                        s["impure_level_sets"][k][:40] + ["..."]

    # L3 crossover table (descriptive)
    bysupp = {}
    for r in per:
        s = str(r["supp"])
        d = bysupp.setdefault(s, {"n": 0, "win": 0, "lose": 0,
                                  "tie": 0, "ops_sc1_sum": 0,
                                  "ops_sc1_min": None, "ops_sc1_max": None})
        d["n"] += 1
        d["ops_sc1_sum"] += r["ops_sc1"]
        d["ops_sc1_min"] = (r["ops_sc1"] if d["ops_sc1_min"] is None
                            else min(d["ops_sc1_min"], r["ops_sc1"]))
        d["ops_sc1_max"] = (r["ops_sc1"] if d["ops_sc1_max"] is None
                            else max(d["ops_sc1_max"], r["ops_sc1"]))
        o, dd = r["ops_sc1"], D_OPS
        if o < dd:
            d["win"] += 1
        elif o > dd:
            d["lose"] += 1
        else:
            d["tie"] += 1
    crossover = {"by_supp": {k: {kk: (str(vv) if kk != "n" else vv)
                                  for kk, vv in sorted(d.items())}
                             for k, d in sorted(bysupp.items(),
                                                key=lambda kv: int(kv[0]))},
                 "law_4_plus_7supp": {}, "is_subsample": is_subsample}

    # the three-way bar read (VERBATIM bars, skeleton §0)
    def frac(kd, where):
        t = test if where == "full" else where
        if isinstance(t, dict) and "fractions" in t:
            ft = t["fractions"]
        else:
            ft = None
        return None

    def get_frac(keyname, table):
        if table is None:
            return None
        return table[keyname]["fraction_lenient"]

    full_l = {k: test[k]["fraction_lenient"] for k in test}
    dec_l = {k: confound["decoupled_W_gt_nf"]["fractions"][k]["lenient"]
             for k in test} if confound["decoupled_W_gt_nf"].get("n") else {}

    def ge95(fr):
        return F(fr) >= F(95, 100)

    bar_conf = None
    if dec_l:
        nf95 = ge95(dec_l["n_functional"])
        w95 = ge95(dec_l["n_walls"])
        bar_conf = {"nf_ge95": bool(nf95), "w_ge95": bool(w95),
                    "fires": bool((nf95 or w95) and not (nf95 and w95)
                                  and (nf95 != w95))}
    bar_univ_keys = [k for k in full_l if ge95(full_l[k])]
    bar_univ = {"fires": bool(bar_univ_keys), "which": bar_univ_keys}
    bar_scatter = {"fires": not bool(bar_univ_keys)}
    bars = {"BAR-KEY-CONFOUND-RESOLVED": bar_conf,
            "BAR-KEY-UNIVERSAL": bar_univ,
            "BAR-KEY-SCATTER-AT-SCALE": bar_scatter}

    return {
        "mode": "map", "n_cells": n, "tie_cells": ties,
        "winner_census": win_counts,
        "key_table": test, "confound": confound,
        "crossover": crossover, "bars": bars,
        "keydefs": [list(kd) if isinstance(kd, tuple) else kd
                    for kd in keydefs],
    }


def stage_det(recs, nf_join, cgeo):
    """Determinism: a declared 10-net subsample (first 5 clean nets in
    net-id order + the 5 highest-wall-count clean nets), fresh pass,
    byte-match on all non-timing fields."""
    picks = list(recs[:5])
    by_w = sorted(recs, key=lambda r: (-r["census"]["n_onbox"], r["net"]))
    picks += by_w[:5]
    a = []
    for rec in picks:
        r, P, form = measure_net(rec, nf_join, cgeo)
        a.append(strip_timing(r))
    return {"mode": "det", "n": len(a),
            "nets": [{k: v for k, v in r.items() if k not in ("_form", "_meta")}
                     for r in a],
            "picked": [r["net"] for r in a]}


def clean_record(r):
    out = strip_timing(r)
    out.pop("_form")
    out.pop("_meta")
    return out


def main():
    t_cpu0 = time.process_time()
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    recs = load_clean()
    nf_join = load_nf_join()
    cgeo = load_cgeo()
    if mode == "pilot":
        s, f2, _ = stage_pilot(recs, nf_join, cgeo)
        json.dump(s, open(os.path.join(HERE, "pilot-l153.json"), "w"),
                  indent=1, default=str)
        print(json.dumps({k: v for k, v in s.items()
                          if k != "nets"}, indent=1, default=str))
    elif mode == "full":
        pilot = json.load(open(os.path.join(HERE, "pilot-l153.json")))
        res = stage_full(recs, nf_join, cgeo, pilot)
        per = res.pop("per_net")
        payload = {k: v for k, v in res.items()}
        payload["per_net"] = [clean_record(r) for r in per]
        json.dump(payload, open(os.path.join(HERE, "pass-l153.json"), "w"),
                  indent=1, default=str)
        print(json.dumps({k: v for k, v in payload.items()
                          if k != "per_net"}, indent=1, default=str))
    elif mode == "audit20":
        s = stage_audit20(recs, nf_join, cgeo)
        json.dump(s, open(os.path.join(HERE, "audit20-l153.json"), "w"),
                  indent=1, default=str)
        print("all_pass:", s["all_pass"], "| redgreen:",
              [x["status"] for x in s["redgreen"]])
    elif mode == "map":
        payload = json.load(open(os.path.join(HERE, "pass-l153.json")))
        m = stage_map(payload["per_net"], payload["is_subsample"])
        json.dump(m, open(os.path.join(HERE, "map-l153.json"), "w"),
                  indent=1, default=str)
        print(json.dumps({"bars": m["bars"],
                          "winner_census": m["winner_census"],
                          "confound_sizes": [m["confound"]["decoupled_n"],
                                             m["confound"]["coupled_n"]]},
                         indent=1, default=str))
    elif mode == "det":
        s = stage_det(recs, nf_join, cgeo)
        json.dump(s, open(os.path.join(HERE, "det-l153.json"), "w"),
                  indent=1, default=str)
        print("determinism nets:", s["picked"])
    elif mode == "all":
        s, f2, _ = stage_pilot(recs, nf_join, cgeo)
        json.dump(s, open(os.path.join(HERE, "pilot-l153.json"), "w"),
                  indent=1, default=str)
        print("PILOT: cpu", s["cpu_seconds"], "projected",
              s["projected_full_cpu_seconds"], "F2 fires:", s["f2_fires"])
        res = stage_full(recs, nf_join, cgeo, s)
        per = res.pop("per_net")
        payload = dict(res)
        payload["per_net"] = [clean_record(r) for r in per]
        json.dump(payload, open(os.path.join(HERE, "pass-l153.json"), "w"),
                  indent=1, default=str)
        print("PASS:", payload["label"], payload["n"], "nets, cpu",
              payload["cpu_seconds"], "rank-deficient",
              payload["n_rank_deficient"])
        a = stage_audit20(recs, nf_join, cgeo)
        json.dump(a, open(os.path.join(HERE, "audit20-l153.json"), "w"),
                  indent=1, default=str)
        print("AUDIT20 all_pass:", a["all_pass"])
        m = stage_map(payload["per_net"], payload["is_subsample"])
        json.dump(m, open(os.path.join(HERE, "map-l153.json"), "w"),
                  indent=1, default=str)
        print("MAP bars:", json.dumps(m["bars"], default=str))
        d = stage_det(recs, nf_join, cgeo)
        json.dump(d, open(os.path.join(HERE, "det-l153.json"), "w"),
                  indent=1, default=str)
        print("DET done:", d["picked"])
        # import hygiene assert
        bad = [m for m in sys.modules
               if m and ("probe_pair87" in m or "l78" in m
                         or "verify2" in m)]
        assert not bad, bad
        print("IMPORT HYGIENE: clean (no probe_pair87/l78 module loaded)")
        print("TOTAL process_time:", time.process_time() - t_cpu0)
    else:
        raise SystemExit("unknown mode: %s" % mode)


if __name__ == "__main__":
    main()
