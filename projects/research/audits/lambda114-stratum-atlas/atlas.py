#!/usr/bin/env python3
"""λ114 — the degeneracy stratum atlas join (W4-6 / H026).

Preregistered in audits/lambda114-stratum-atlas/report.md (commit
83d40d7, BEFORE any measurement computation — the WRITE-FIRST
mandate). This script implements the frozen join plan:

  * frozen input: audits/lambda105-census-base-rate/census-records.jsonl
    (READ-ONLY; the adjudicated λ105 census).
  * P(N) machinery: audits/lambda99-h017-profile-seed/profile.py —
    IMPORTABLE AND SAFE (module level only defines functions and a
    fresh unconsumed generator). probe_l92.py is NEVER imported.
  * SINGLE-CALL RULE: profile.build_params() consumes the module-global
    LCG — called EXACTLY ONCE here (λ109 orchestrator lesson), the
    result indexed, never re-called.
  * The fine type T(N) and machinery-safety class M(N) are computed by
    THIS LANE'S OWN independent exact-Fraction arithmetic (declared
    conventions, report.md §1.1/§1.2), then cross-checked against
    profile.py's own profile() output on the PINNED V3 sample.
  * All arithmetic exact (fractions.Fraction); floats only for display
    rates.

Modes: --join (main run: V1/V2 checks + join + tables + bar reading),
--crosscheck (V3, run inside --join as well), --verify (V4 headline
recount, also implemented independently in verify_atlas.py).
"""

import json
import sys
import time
from collections import Counter
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
LAM105 = R + "/audits/lambda105-census-base-rate"
LAM99 = R + "/audits/lambda99-h017-profile-seed"
HERE = R + "/audits/lambda114-stratum-atlas"
KEYS = R + "/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"

sys.path.insert(0, LAM99)
import profile as P  # noqa: E402  (safe: no module-level state consumption)

# ------------------------------------------------------------ my arithmetic


def norm_line(a, b, c):
    """R1 normalization: first nonzero of (a,b) forced +1 (λ92 R1)."""
    if a != 0:
        s = a
    elif b != 0:
        s = b
    else:
        return None
    a, b, c = a / s, b / s, c / s
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    return (a, b, c)


def prop_ratio(v0, v1):
    """v1 = lam * v0 ? -> lam, else None (v0 nonzero 3-vector)."""
    if all(x == 0 for x in v0) or all(x == 0 for x in v1):
        return None
    if (v1[1] * v0[2] - v1[2] * v0[1],
        v1[2] * v0[0] - v1[0] * v0[2],
        v1[0] * v0[1] - v1[1] * v0[0]) != (0, 0, 0):
        return None
    for i in range(3):
        if v0[i] != 0:
            return v1[i] / v0[i]
    return None


def masked_form(W1, b1, W2, b2, j, s):
    """Level-2 unit j's masked form at parent state s (exact)."""
    r0 = F(0)
    r1 = F(0)
    bb = F(b2[j])
    for i in range(2):
        if s[i] == 1:
            w = F(W2[j][i])
            r0 += w * F(W1[i][0])
            r1 += w * F(W1[i][1])
            bb += w * F(b1[i])
    return (r0, r1, bb)


STATES = [(0, 0), (0, 1), (1, 0), (1, 1)]  # _product order (profile.py)


def level1_type(W1, b1):
    """L1 code (report.md §1.1a) + detector-convention data."""
    vecs = [(F(W1[i][0]), F(W1[i][1]), F(b1[i])) for i in range(2)]
    kinds = []
    for v in vecs:
        if all(x == 0 for x in v):
            kinds.append("ZERO")
        elif v[0] == 0 and v[1] == 0:
            kinds.append("CONST")
        else:
            kinds.append("LINE")
    kap = prop_ratio(vecs[0], vecs[1])
    if "ZERO" in kinds:
        other = "L" if "LINE" in kinds else ("C" if "CONST" in kinds else "Z")
        code = {"L": "LZ", "C": "CZ", "Z": "ZZ"}[other]
    elif kap is None:
        if kinds == ["LINE", "LINE"]:
            code = "LL"
        else:
            code = "LC"  # one LINE + one CONST (never proportional)
    elif kinds == ["CONST", "CONST"]:
        code = "CC"  # proportional const rows: detector-P2a, κ undefined
    else:
        code = "PA1" if kap == 1 else ("PA+" if kap > 0 else "PA-")
    p2b = "ZERO" in kinds
    p2a_det = (not p2b) and kap is not None  # λ92 detector convention
    return {"code": code, "vecs": vecs, "kappa": kap,
            "p2b": p2b, "p2a_det": p2a_det}


def state_type(W1, b1, W2, b2, outw, s):
    """State code (report.md §1.1b) + class data (lines, A/B, lam)."""
    forms = [masked_form(W1, b1, W2, b2, j, s) for j in range(2)]
    live = [j for j in range(2) if F(outw[j]) != 0]
    linej = [j for j in live if (forms[j][0], forms[j][1]) != (0, 0)]
    out = {"forms": forms, "live": live, "classes": [], "code": None,
           "lam": None}
    if len(live) == 0:
        out["code"] = "E"
        return out
    if len(live) == 1:
        out["code"] = "M" if linej else "N"
        return out
    # 2 live units
    if len(linej) == 0:
        out["code"] = "R"
        return out
    if len(linej) == 1:
        out["code"] = "Q"
        return out
    # both live units have line forms
    u0 = norm_line(*forms[linej[0]])
    u1 = norm_line(*forms[linej[1]])
    if u0 != u1:
        out["code"] = "P"
        return out
    # one 2-member class on the shared line u
    u = u0
    lam = prop_ratio(forms[linej[0]], forms[linej[1]])
    members = []
    for j in linej:
        c = forms[j][0] / u[0] if u[0] != 0 else forms[j][1] / u[1]
        members.append({"unit": j, "c": c, "w": F(outw[j]),
                        "form": forms[j]})
    A = sum(m["w"] * m["c"] for m in members if m["c"] > 0)
    B = sum(m["w"] * m["c"] for m in members if m["c"] < 0)
    out["classes"] = [{"line": u, "members": members, "A": A, "B": B,
                       "lam": lam}]
    if lam == 1:
        out["code"] = "D"
    else:
        out["code"] = ("G" if A == B else "K") + ("-" if lam < 0 else "+")
    return out


def my_rb2_detector(W1, b1, W2, b2, outw):
    """The λ92 Phase-D regime-B detector, INDEPENDENT reimplementation
    (matches detectors_l92 semantics: candidates per state with lam != 1,
    both outw nonzero, both forms nonzero with (r0,r1) != 0)."""
    cands = []
    for s in STATES:
        fs = [masked_form(W1, b1, W2, b2, j, s) for j in range(2)]
        if (any(x != 0 for x in fs[0]) and any(x != 0 for x in fs[1])
                and fs[0][:2] != (0, 0) and fs[1][:2] != (0, 0)):
            lam = prop_ratio(fs[0], fs[1])
            if (lam is not None and lam != 1
                    and F(outw[0]) != 0 and F(outw[1]) != 0):
                # class_sums semantics (λ92): c_0 = 1, c_1 = lam;
                # A = sum w_d c_d over c_d > 0, B over c_d < 0
                A = F(0)
                B = F(0)
                for c, w in ((F(1), F(outw[0])), (lam, F(outw[1]))):
                    if c > 0:
                        A += w * c
                    else:
                        B += w * c
                cands.append({"s": list(s), "lam": str(lam),
                              "AeqB": A == B, "lamv": lam})
    return cands


def my_empty_profile(lv1, stypes):
    """λ99 empty-profile control definition, independent implementation:
    no P2a (detector convention), no P2b, no multi-unit class any state."""
    if lv1["p2b"] or lv1["p2a_det"]:
        return False
    for st in stypes:
        if st["code"] == "D" or st["code"].startswith("G") \
                or st["code"].startswith("K"):
            return False
    return True


def classify(W1, b1, W2, b2, outw):
    """Full per-net classification: L1 code, state codes, T, M,
    annotations, my detector equivalents."""
    lv1 = level1_type(W1, b1)
    stypes = [state_type(W1, b1, W2, b2, outw, s) for s in STATES]
    codes = [st["code"] for st in stypes]
    # machinery-safety class M (ordered partition, report.md §1.2)
    if any(c[0] == "K" for c in codes):
        M = "KINK"
    elif any(c[0] == "G" for c in codes):
        M = "GLUE"
    elif lv1["p2a_det"]:
        M = "P2A"
    elif lv1["p2b"]:
        M = "P2B"
    elif "D" in codes:
        M = "DUP"
    elif my_empty_profile(lv1, stypes):
        M = "CLEAN"
    else:
        M = "???"  # must not happen; guarded in the join
    rb2 = my_rb2_detector(W1, b1, W2, b2, outw)
    T = (lv1["code"], tuple(sorted(codes)))
    return {"M": M, "T": T, "lv1": lv1, "stypes": stypes, "codes": codes,
            "rb2": rb2,
            "n_dead": sum(1 for j in range(2) if F(outw[j]) == 0),
            "n_const_rows": sum(1 for v in lv1["vecs"]
                                if v[0] == 0 and v[1] == 0
                                and not all(x == 0 for x in v))}


# ------------------------------------------------------------- load frozen

def load_records():
    recs = {}
    order = []
    with open(LAM105 + "/census-records.jsonl") as fh:
        for line in fh:
            r = json.loads(line)
            recs[r["net"]] = r
            order.append(r["net"])
    return recs, order


def params_of(rec):
    W1 = [[F(x) for x in row] for row in rec["params"][0]]
    b1 = [F(x) for x in rec["params"][1]]
    W2 = [[F(x) for x in row] for row in rec["params"][2]]
    b2 = [F(x) for x in rec["params"][3]]
    outw = [F(x) for x in rec["params"][4]]
    return W1, b1, W2, b2, outw


# ------------------------------------------------------------ V3 sample

V3_SAMPLE = (list(range(1, 101)) + [113, 175, 2193, 968, 3906, 7843,
                                    44, 167, 189, 64, 88, 134,
                                    243, 833, 852, 950])


def crosscheck_profilepy(recs):
    """V3: my typing vs profile.py's own profile() on the pinned sample."""
    bad = []
    for n in V3_SAMPLE:
        rec = recs[n]
        W1, b1, W2, b2, outw = params_of(rec)
        mine = classify(W1, b1, W2, b2, outw)
        prof = P.profile(W1, b1, W2, b2, outw)
        # level-1 agreement
        pl = prof["lvl1"]
        if mine["lv1"]["p2b"] != pl["p2b"]:
            bad.append((n, "p2b mismatch"))
        mine_p2a = mine["lv1"]["p2a_det"]
        if mine_p2a != (pl["p2a"] is not None):
            bad.append((n, "p2a mismatch"))
        if pl["p2a"] is not None and mine["lv1"]["kappa"] != pl["p2a"]["kappa"]:
            bad.append((n, "kappa mismatch"))
        # per-state agreement
        for si, s in enumerate(STATES):
            ps = prof["states"][s]
            st = mine["stypes"][si]
            code = st["code"]
            plive = ps["live"]
            if len(plive) != len(st["live"]):
                bad.append((n, f"live mismatch s={s}"))
            ncls = len(ps["classes"])
            nmem = sum(len(cl["members"]) for cl in ps["classes"])
            exp = {"E": (0, 0, 0), "M": (1, 1, 0), "N": (0, 0, 1),
                   "Q": (1, 1, 1), "R": (0, 0, 2),
                   "P": (2, 2, 0),
                   "D": (1, 2, 0), "G-": (1, 2, 0), "G+": (1, 2, 0),
                   "K-": (1, 2, 0), "K+": (1, 2, 0)}[code]
            # (n classes, n members total, n consts)
            nconst = len(ps["consts"])
            if (ncls, nmem, nconst) != exp:
                bad.append((n, f"state structure mismatch s={s} "
                               f"code={code} got {(ncls, nmem, nconst)}"))
            if code in ("D", "G-", "G+", "K-", "K+"):
                pcl = ps["classes"][0]
                # D classes may carry either verdict (A/B free); only
                # G/K codes pin the verdict by construction.
                if code[0] in ("G", "K") and pcl["verdict"] != (
                        "GLUE" if code[0] == "G" else "KINK"):
                    bad.append((n, f"verdict mismatch s={s}"))
                mylam = prop_ratio(st["classes"][0]["members"][0]["form"],
                                   st["classes"][0]["members"][1]["form"])
                # profile.py's members carry 'form'
                if code == "D" and mylam != 1:
                    bad.append((n, f"D-class lam!=1 s={s}"))
                if code != "D":
                    pforms = [m["form"] for m in pcl["members"]]
                    plam = prop_ratio(pforms[0], pforms[1])
                    if mylam != plam:
                        bad.append((n, f"lam mismatch s={s}"))
                if (st["classes"][0]["A"] != pcl["A"]
                        or st["classes"][0]["B"] != pcl["B"]):
                    bad.append((n, f"A/B mismatch s={s}"))
        # detector agreement
        det = P.detectors_l92(W1, b1, W2, b2, outw)
        mine_lvl1 = None
        if mine["lv1"]["p2b"]:
            mine_lvl1 = "P2b-zero-row"
        elif mine["lv1"]["p2a_det"]:
            mine_lvl1 = f"P2a kappa={mine['lv1']['kappa']}"
        if det["lvl1"] != mine_lvl1:
            bad.append((n, f"detector lvl1 mismatch {det['lvl1']} vs "
                           f"{mine_lvl1}"))
        if len(det["rb2"]) != len(mine["rb2"]):
            bad.append((n, "rb2 count mismatch"))
        else:
            for a, b_ in zip(det["rb2"], mine["rb2"]):
                if list(a["s"]) != b_["s"] or a["lam"] != b_["lam"] \
                        or a["AeqB"] != b_["AeqB"]:
                    bad.append((n, f"rb2 mismatch {a} vs {b_}"))
    return bad


# ------------------------------------------------------------- main join

def main():
    t0 = time.time()
    out = []

    def log(*a):
        s = " ".join(str(x) for x in a)
        print(s)
        out.append(s)

    recs, order = load_records()
    log(f"[load] {len(recs)} records, ids {min(recs)}..{max(recs)}")

    # ---- V1: total-record integrity ------------------------------------
    assert len(recs) == 10000 and len(order) == 10000
    assert set(recs) == set(range(1, 10001)), "id set not 1..10000"
    # stream: build_params() called EXACTLY ONCE (single-call rule)
    stream = P.build_params()
    keys_frozen = json.load(open(KEYS))
    for _i, _k in enumerate(keys_frozen):
        assert _k["n"] == _i + 1, f"keys-fg-p1b.json not in id order at {_i}"
    key_mism = par_mism = param_mism = 0
    for i, n in enumerate(order):  # order == 1..10000 by construction
        rec = recs[n]
        sp = stream[rec["net"] - 1]  # pinned indexing: net n <-> params[n-1]
        W1, b1, W2, b2, outw = params_of(rec)
        sW1, sb1, sW2, sb2, soutw = sp
        if not (all(str(sW1[i][j]) == str(W1[i][j]) for i in range(2)
                    for j in range(2))
                and all(str(sb1[i]) == str(b1[i]) for i in range(2))
                and all(str(sW2[i][j]) == str(W2[i][j]) for i in range(2)
                        for j in range(2))
                and all(str(sb2[i]) == str(b2[i]) for i in range(2))
                and all(str(soutw[i]) == str(outw[i]) for i in range(2))):
            param_mism += 1
        my_par_key = P.par_key(W1, b1, W2, b2, outw)
        if my_par_key != rec["par_key"]:
            par_mism += 1
        if my_par_key != keys_frozen[n - 1]["par"]:
            key_mism += 1
    log(f"[V1] params-vs-stream mismatches: {param_mism} (expect 0)")
    log(f"[V1] par_key(record params) vs record par_key: {par_mism} "
        f"(expect 0)")
    log(f"[V1] par_key vs frozen keys-fg-p1b.json: {key_mism} (expect 0)")

    # ---- classify all nets + V2 aggregate reproduction -----------------
    cls = {}
    agg = {"rb2_nets": set(), "AeqB_nets": set(), "AneB_nets": set(),
           "face_counts": Counter(), "lvl1_p2a": set(), "lvl1_p2b": set(),
           "flagged": set(), "empty": set(), "dangerous": set(),
           "M": Counter(), "T": Counter(), "L1": Counter()}
    per_net_stratum_agree = 0
    for n in order:
        rec = recs[n]
        W1, b1, W2, b2, outw = params_of(rec)
        c = classify(W1, b1, W2, b2, outw)
        assert c["M"] != "???", f"net {n}: M unclassified"
        cls[n] = c
        agg["M"][c["M"]] += 1
        agg["T"]["|".join((c["T"][0], ",".join(c["T"][1])))] += 1
        agg["L1"][c["lv1"]["code"]] += 1
        if c["rb2"]:
            agg["rb2_nets"].add(n)
            aeq = any(x["AeqB"] for x in c["rb2"])
            anb = any(not x["AeqB"] for x in c["rb2"])
            if aeq:
                agg["AeqB_nets"].add(n)
            if anb:
                agg["AneB_nets"].add(n)
            for x in c["rb2"]:
                sign = "-" if x["lamv"] < 0 else "+"
                agg["face_counts"][sign + ("AeqB" if x["AeqB"]
                                           else "AneB")] += 1
        if c["lv1"]["p2a_det"]:
            agg["lvl1_p2a"].add(n)
        if c["lv1"]["p2b"]:
            agg["lvl1_p2b"].add(n)
        if c["rb2"] or c["lv1"]["p2a_det"] or c["lv1"]["p2b"]:
            agg["flagged"].add(n)
            agg["dangerous"].add(n)
        if c["M"] == "CLEAN":
            agg["empty"].add(n)
        # per-net record stratum agreement
        rs = rec["stratum"]
        my_flag = n in agg["flagged"]
        if rs["flagged"] != my_flag:
            log(f"[V2][MISMATCH] net {n}: record flagged={rs['flagged']} "
                f"mine={my_flag}")
        else:
            my_lvl1 = None
            if c["lv1"]["p2b"]:
                my_lvl1 = "P2b-zero-row"
            elif c["lv1"]["p2a_det"]:
                my_lvl1 = f"P2a kappa={c['lv1']['kappa']}"
            if rs["lvl1_config"] != my_lvl1:
                log(f"[V2][MISMATCH] net {n}: lvl1 {rs['lvl1_config']} vs "
                    f"{my_lvl1}")
            else:
                rr = sorted((x["s"], x["lam"]) for x in c["rb2"])
                rrec = sorted((x["s"], x["lam"])
                              for x in rs["regimeB_candidates"])
                if rr != rrec:
                    log(f"[V2][MISMATCH] net {n}: rb2 {rr} vs {rrec}")
                else:
                    per_net_stratum_agree += 1
    log(f"[V2] per-net stratum agreement (flagged+lvl1+rb2): "
        f"{per_net_stratum_agree}/10000")
    log(f"[V2] rb2 candidate nets: {len(agg['rb2_nets'])} (frozen 828)")
    log(f"[V2] A==B nets: {len(agg['AeqB_nets'])} (frozen 161); "
        f"A!=B nets: {len(agg['AneB_nets'])} (frozen 683)")
    log(f"[V2] class faces: " + ", ".join(
        f"{k}: {v}" for k, v in sorted(agg["face_counts"].items()))
        + " (frozen -AeqB 160, -AneB 561, +AeqB 30, +AneB 254)")
    log(f"[V2] lvl1 P2a nets: {len(agg['lvl1_p2a'])} (frozen 203); "
        f"P2b nets: {len(agg['lvl1_p2b'])} (frozen 172)")
    log(f"[V2] flagged total: {len(agg['flagged'])} (frozen 1179)")
    log(f"[V2] empty profiles: {len(agg['empty'])} (frozen 8491)")
    log(f"[V2] M-class sizes: {dict(agg['M'])}")
    log(f"[V2] L1 code sizes: {dict(agg['L1'])}")
    bf_ids = [n for n in order if recs[n]["status"] == "build_fail"]
    log(f"[V2] build_fail records: {len(bf_ids)} (frozen 140); "
        f"all dangerous: {sum(1 for n in bf_ids if n in agg['dangerous'])}"
        f"/{len(bf_ids)}; all flagged: "
        f"{sum(1 for n in bf_ids if n in agg['flagged'])}/{len(bf_ids)}")

    # ---- V3: profile.py cross-check ------------------------------------
    bad = crosscheck_profilepy(recs)
    log(f"[V3] pinned-sample ({len(V3_SAMPLE)} nets) profile.py "
        f"cross-check mismatches: {len(bad)} (expect 0)")
    for b in bad[:20]:
        log(f"[V3][MISMATCH] {b}")

    # ---- the join -------------------------------------------------------
    # per-net join rows + aggregate tables
    join_rows = []
    T_tab = {}
    M_tab = {}
    for n in order:
        rec = recs[n]
        c = cls[n]
        cen = rec.get("census")
        row = {
            "net": n, "M": c["M"],
            "T": "|".join((c["T"][0], ",".join(c["T"][1]))),
            "L1": c["lv1"]["code"],
            "codes": c["codes"], "n_dead": c["n_dead"],
            "n_const_rows": c["n_const_rows"],
            "status": rec["status"],
        }
        if c["lv1"]["kappa"] is not None:
            row["p2a_kappa"] = str(c["lv1"]["kappa"])
        # clean/census-complete cohort fields
        flagged = n in agg["flagged"]
        if cen is not None:
            # λ105's OWN census-complete definition (base_rate_census.py
            # complete()), reproduced from the record fields:
            comp = (cen["n_anomalous_subseg"] == 0
                    and cen["n_undetermined_walls"] == 0
                    and not cen["origin_violations"]
                    and cen["oracle_check"]["n_checked"] >= 8
                    and cen["oracle_check"]["n_match"]
                    == cen["oracle_check"]["n_checked"]
                    and not cen["census_box_exceeds_certified"])
            row.update({
                "flat_rich": cen["flat_rich"],
                "piece_merge": cen["piece_merge_net"],
                "n_walls": cen["n_walls"], "n_onbox": cen["n_onbox"],
                "n_functional": cen["n_functional"],
                "n_dead_on_box": cen["n_dead_on_box"],
                "n_flats_func": cen["n_flats_func"],
                "n_flats_all": cen["n_flats_all"],
                "complete": comp,
                "ks": sorted(f["k"] for f in cen["flats_func"]),
                "n_cross": sum(1 for f in cen["flats_func"]
                               if f["cross_axis"]),
            })
            # missing-hazard-wall proxy (R1-normalized line membership)
            walls_r1 = set()
            for w in cen["walls"]:
                a, b_, cc = (F(w["line"][0]), F(w["line"][1]),
                             F(w["line"][2]))
                u = norm_line(a, b_, cc)
                if u is not None:
                    walls_r1.add(u)
            hz = []
            for st in c["stypes"]:
                if st["code"].startswith("K"):
                    hz.append({"line": [str(x) for x in st["classes"][0]
                                        ["line"]],
                              "present": st["classes"][0]["line"]
                              in walls_r1})
            row["hazard_lines"] = hz
            row["hazard_absent_n"] = sum(1 for h in hz if not h["present"])
            if c["M"] == "P2A" and c["lv1"]["code"] != "CC":
                u = norm_line(*c["lv1"]["vecs"][0])
                row["lvl1_kink_present"] = u in walls_r1
            elif c["M"] == "P2A":
                row["lvl1_kink_present"] = None  # CC: no line (undefined)
        join_rows.append(row)

        # cohort flags
        built = rec["status"] == "ok"
        primary = (not flagged) and built and cen is not None \
            and row["complete"]
        for key, tab in (("M", M_tab), ("T", T_tab)):
            k = row[key]
            t = tab.setdefault(k, {"n": 0, "n_primary": 0, "build_fail": 0,
                                   "built": 0, "incomplete": 0,
                                   "flat_rich": 0, "piece_merge": 0,
                                   "zero_func_walls": 0, "sum_walls": 0,
                                   "sum_onbox": 0, "sum_func": 0,
                                   "sum_deadbox": 0, "sum_flats": 0,
                                   "ks": Counter(),
                                   "hazard_nets": 0, "hazard_absent": 0,
                                   "lvl1_hz_nets": 0, "lvl1_hz_absent": 0})
            t["n"] += 1
            if not built:
                t["build_fail"] += 1
                continue
            t["built"] += 1
            if not row["complete"]:
                t["incomplete"] += 1
            # machinery-behavior proxies (all built nets, both strata)
            if row.get("hazard_lines"):
                t["hazard_nets"] += 1
                if row["hazard_absent_n"] > 0:
                    t["hazard_absent"] += 1
            if row.get("lvl1_kink_present") is not None:
                t["lvl1_hz_nets"] += 1
                if not row["lvl1_kink_present"]:
                    t["lvl1_hz_absent"] += 1
            if primary:
                t["n_primary"] += 1
                t["flat_rich"] += 1 if cen["flat_rich"] else 0
                t["piece_merge"] += 1 if cen["piece_merge_net"] else 0
                t["sum_walls"] += cen["n_walls"]
                t["sum_onbox"] += cen["n_onbox"]
                t["sum_func"] += cen["n_functional"]
                t["sum_deadbox"] += cen["n_dead_on_box"]
                t["sum_flats"] += cen["n_flats_func"]
                t["ks"].update(f["k"] for f in cen["flats_func"])
                if cen["n_functional"] == 0:
                    t["zero_func_walls"] += 1

    # λ105 headline reproduction (my own recount, V4 part 1)
    lam105 = {}
    prim = [r for r in join_rows if r["status"] == "ok"
            and r.get("complete") and r["M"] in ("DUP", "CLEAN")]
    lam105["primary_n"] = len(prim)
    lam105["primary_flat_rich"] = sum(1 for r in prim if r["flat_rich"])
    fl = [r for r in prim if r["flat_rich"]]
    lam105["flats_func_total"] = sum(r["n_flats_func"] for r in prim)
    lam105["flats_cross"] = sum(r["n_cross"] for r in prim)
    lam105["k_hist"] = dict(Counter(k for r in prim for k in r["ks"]))
    pmm = [r for r in prim if r["piece_merge"]]
    lam105["pm_nets"] = len(pmm)
    lam105["pm_flat_rich"] = sum(1 for r in pmm if r["flat_rich"])
    lam105["pm_counterex"] = [r["net"] for r in pmm if not r["flat_rich"]]
    lam105["raw_built"] = sum(1 for r in join_rows if r["status"] == "ok")
    lam105["raw_flat_rich"] = sum(1 for r in join_rows
                                   if r["status"] == "ok" and r["flat_rich"])
    flg = [r for r in join_rows if r["M"] in
           ("KINK", "GLUE", "P2A", "P2B") and r["status"] == "ok"]
    lam105["flagged_built"] = len(flg)
    lam105["flagged_flat_rich"] = sum(1 for r in flg if r["flat_rich"])
    lam105["flagged_complete"] = sum(1 for r in flg if r["complete"])
    lam105["walls_mean"] = (sum(r["n_walls"] for r in prim) / len(prim))
    lam105["onbox_mean"] = (sum(r["n_onbox"] for r in prim) / len(prim))
    lam105["zero_wall_nets"] = sum(1 for r in prim if r["n_walls"] == 0)
    lam105["no_func_wall_nets"] = sum(1 for r in prim
                                      if r["n_functional"] == 0)
    lam105["flats_per_flatrich"] = (sum(r["n_flats_func"] for r in fl)
                                    / len(fl))
    log("[V4] λ105 headline recount: " + json.dumps(lam105))

    # write join rows
    with open(HERE + "/atlas-join.json", "w") as fh:
        json.dump(join_rows, fh)

    # -------- mechanical bar reading -------------------------------------
    N = 10000
    T_counts = agg["T"]
    n_types = len(T_counts)
    top16 = sum(v for _, v in T_counts.most_common(16))
    cov16 = top16 / N
    log(f"[Q1] realized T-types: {n_types}; top-16 coverage: {top16}/{N} "
        f"= {cov16:.6f}")
    top8M = sum(v for _, v in agg["M"].most_common(8))
    log(f"[Q1] M-classes: {len(agg['M'])}; sizes {dict(agg['M'])}")

    # S3/P-association scan: per-T-type stratum rates vs universe rates
    uni_rates = {
        "build_fail": 140 / N,
        "incomplete": sum(t["incomplete"] for t in T_tab.values())
        / sum(t["built"] for t in T_tab.values()),
        "flat_rich": lam105["primary_flat_rich"] / lam105["primary_n"],
        "piece_merge": lam105["pm_nets"] / lam105["primary_n"],
        "no_func_wall": lam105["no_func_wall_nets"] / lam105["primary_n"],
    }
    log("[Q1] universe stratum rates: " + json.dumps(
        {k: round(v, 6) for k, v in uni_rates.items()}))

    def assoc(t, stratum, rate, denom, uni):
        """declared clean-association test (report.md §4 S3)."""
        if denom >= 100 and (rate >= 5 * uni or abs(rate - uni) >= 0.20):
            return {"stratum": stratum, "n": denom, "rate": rate,
                    "uni": uni}
        return None

    assocs = []
    TABKEY = {"flat_rich": "flat_rich", "piece_merge": "piece_merge",
              "no_func_wall": "zero_func_walls"}
    for tk, t in sorted(T_tab.items()):
        for stratum, uni in uni_rates.items():
            r = None
            if stratum == "build_fail":
                if t["n"] >= 100:
                    r = assoc(t, stratum, t["build_fail"] / t["n"],
                              t["n"], uni)
            elif stratum == "incomplete":
                if t["built"] > 0:
                    r = assoc(t, stratum, t["incomplete"] / t["built"],
                              t["built"], uni)
            else:
                if t["n_primary"] >= 100:
                    r = assoc(t, stratum, t[TABKEY[stratum]] / t["n_primary"],
                              t["n_primary"], uni)
            if r:
                assocs.append({"type": tk, **r})
    log(f"[Q1] clean type↔stratum associations (n>=100, >=5x or "
        f"|Δ|>=0.20): {len(assocs)}")
    for a in assocs:
        log("      " + json.dumps(a))

    # BAR-STRUCTURED
    s1 = n_types <= 64
    s2 = cov16 >= 0.80
    s3 = len(assocs) >= 1
    bar_structured = s1 and s2 and s3
    log(f"[BAR-STRUCTURED] S1 types<=64: {s1} ({n_types}); "
        f"S2 top16>=80%: {s2} ({cov16:.4f}); S3 assoc: {s3} "
        f"({len(assocs)}) -> {'FIRES' if bar_structured else 'does not'}")

    # BAR-DIFFUSE
    d1 = n_types >= 500
    d2 = cov16 < 0.50
    bar_diffuse = d1 or d2
    log(f"[BAR-DIFFUSE] types>=500: {d1} ({n_types}); top16<50%: {d2} "
        f"({cov16:.4f}) -> {'FIRES' if bar_diffuse else 'does not'}")

    # BAR-PREDICT
    # P1: build-fail concentration per M-class
    p1a, p1b = False, False
    for mk, t in M_tab.items():
        if t["n"] >= 50 and t["build_fail"] / t["n"] >= 5 * (140 / N):
            p1a = True
            log(f"[BAR-PREDICT P1] M={mk}: build-fail "
                f"{t['build_fail']}/{t['n']} = "
                f"{t['build_fail']/t['n']:.4f} >= 7.0%")
    bf_in_flagged = sum(M_tab[m]["build_fail"] for m in
                        ("KINK", "GLUE", "P2A", "P2B"))
    p1b = bf_in_flagged / 140 >= 0.90
    log(f"[BAR-PREDICT P1] build-fails in flagged M-classes: "
        f"{bf_in_flagged}/140 >= 90%: {p1b}")
    p1 = p1a and p1b
    # P2: census-incomplete prediction per M-class
    built_total = sum(t["built"] for t in M_tab.values())
    inc_total = sum(t["incomplete"] for t in M_tab.values())
    uni_inc = inc_total / built_total
    p2 = False
    for mk, t in M_tab.items():
        if t["built"] >= 100:
            r = t["incomplete"] / t["built"]
            if r >= 5 * uni_inc or r - uni_inc >= 0.20:
                p2 = True
                log(f"[BAR-PREDICT P2] M={mk}: incomplete "
                    f"{t['incomplete']}/{t['built']} = {r:.4f} vs uni "
                    f"{uni_inc:.4f}")
    log(f"[BAR-PREDICT P2] universe incomplete rate (built): "
        f"{inc_total}/{built_total} = {uni_inc:.4f}; fires: {p2}")
    # P3: flat-rich spread among T-types within PRIMARY (n>=100)
    rates = [(tk, t["n_primary"], t["flat_rich"] / t["n_primary"])
             for tk, t in T_tab.items() if t["n_primary"] >= 100]
    rates.sort(key=lambda x: -x[2])
    p3 = False
    if len(rates) >= 2 and rates[0][2] - rates[-1][2] >= 0.20:
        p3 = True
    log(f"[BAR-PREDICT P3] PRIMARY T-types with n>=100: {len(rates)}; "
        f"max {rates[0] if rates else None}; min {rates[-1] if rates else None}"
        f"; spread>=0.20: {p3}")
    bar_predict = p1 and p2 and p3
    log(f"[BAR-PREDICT] P1: {p1}; P2: {p2}; P3: {p3} -> "
        f"{'FIRES' if bar_predict else 'dies (does not fire)'}")

    # -------- tables ------------------------------------------------------
    def ser_t(t):
        d = dict(t)
        d["ks"] = dict(d["ks"])
        for k in ("n", "n_primary", "build_fail", "built", "incomplete",
                  "flat_rich", "piece_merge", "zero_func_walls",
                  "sum_walls", "sum_onbox", "sum_func", "sum_deadbox",
                  "sum_flats", "hazard_nets", "hazard_absent",
                  "lvl1_hz_nets", "lvl1_hz_absent"):
            d[k] = t[k]
        return d

    tables = {
        "T_types": {k: ser_t(v) for k, v in sorted(
            T_tab.items(), key=lambda kv: -kv[1]["n"])},
        "M_classes": {k: ser_t(v) for k, v in sorted(
            M_tab.items(), key=lambda kv: -kv[1]["n"])},
        "L1_codes": dict(agg["L1"]),
        "counts": {
            "types": n_types, "top16": top16, "cov16": cov16,
            "M_sizes": dict(agg["M"]),
            "bar_structured": bar_structured,
            "bar_structured_conjuncts": {"S1": s1, "S2": s2, "S3": s3},
            "bar_diffuse": bar_diffuse,
            "bar_diffuse_conjuncts": {"D1": d1, "D2": d2},
            "bar_predict": bar_predict,
            "bar_predict_conjuncts": {"P1": p1, "P1a": p1a, "P1b": p1b,
                                      "P2": p2, "P3": p3},
            "associations": assocs,
        },
        "lam105_recount": lam105,
        "universe_rates": uni_rates,
        "flat_rich_decomposition_PRIMARY": [
            {"type": tk, "n": t["n_primary"],
             "flat_rich": t["flat_rich"],
             "rate": t["flat_rich"] / t["n_primary"]}
            for tk, t in sorted(T_tab.items(),
                                key=lambda kv: -kv[1]["n_primary"])
            if t["n_primary"] >= 100],
    }
    with open(HERE + "/atlas-tables.json", "w") as fh:
        json.dump(tables, fh, indent=1)

    # poset: M -> T children
    log("[poset] M -> fine-type children (top rows):")
    children = {}
    for r in join_rows:
        children.setdefault(r["M"], Counter())[r["T"]] += 1
    for m in sorted(children, key=lambda m: -sum(children[m].values())):
        tot = sum(children[m].values())
        top = children[m].most_common(5)
        log(f"      {m} (n={tot}): " + "; ".join(
            f"{k} ×{v}" for k, v in top)
            + (" …" if len(children[m]) > 5 else ""))

    log(f"[done] wall-clock {time.time() - t0:.1f}s")
    with open(HERE + "/run-output.txt", "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("WROTE run-output.txt, atlas-join.json, atlas-tables.json")


if __name__ == "__main__":
    main()
