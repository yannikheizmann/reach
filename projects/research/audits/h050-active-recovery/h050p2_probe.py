#!/usr/bin/env python3
"""H050-P2 instrument — the completeness price.

Implements audits/h050-active-recovery/skeleton-p2.md §1–§7 AS
AMENDED by its §8 (commit 732d505, made BEFORE this file existed):
t_disc books EXACTLY for both arms via incremental pin-event wall
location; soundness (located ⊆ true) asserts at EVERY pin event;
the arm-R 8,192-draw located-count table is retained for
comparability with the exploratory arrival curve.

IMPORTS the frozen P1 instrument (h050p1_probe.py, commit 3f9ec19)
and never edits it: the Learner protocol is inherited verbatim via
subclassing (only observation hooks are added), and the drive
loops below are line-for-line the P1 arms with per-query
observation interleaved — so the R draw stream IS the P1 stream
(leg 5: re-measured t_cert totals must equal the committed
results-h050p1.json values, positions-only-validated in P1).

No truth-peeking by the learner: the inherited Learner code
receives only (query, answer) + the lattice. TRUE_WALLS enters
ONLY the adjudication layer (the ObsLearner's located-set check
and the legs), which the frozen P1 skeleton §5 already permits.
"""
import json
import random
import sys
import time
from fractions import Fraction as F

import h050p1_probe as P1

CKPT_R = 1 << 13  # frozen §8-retained cadence (8,192 draws)


# ---------------- observed learner (P1 Learner + pin-event hooks) ----------------
class ObsLearner(P1.Learner):
    """P1.Learner verbatim (inherited), plus: at every pin event the
    newly pin-flanked candidates are read; a slope change there is a
    located wall (the same extraction as observed_walls(), cross-
    asserted at run end). A located wall outside TRUE_WALLS is a
    soundness break -> loud assert (X-path diagnosis)."""

    def __init__(self, oracle, cands, true_walls):
        super().__init__(oracle, cands)
        self.true_set = set(true_walls)
        self.located = set()

    def _try_pin(self, i):
        was = self.gap_pinned[i]
        super()._try_pin(i)
        if not was and self.gap_pinned[i]:
            self._on_pin(i)

    def _on_pin(self, i):
        # gap i just pinned -> candidates cands[i-1] and cands[i] may
        # have both flanks pinned now; read them off the pinned affines.
        for j in (i - 1, i):
            if 0 <= j < self.C and self.gap_pinned[j] and self.gap_pinned[j + 1]:
                aL, aR = self.gap_affine[j], self.gap_affine[j + 1]
                assert aL[0] * self.cands[j] + aL[1] == \
                    aR[0] * self.cands[j] + aR[1], "continuity break"
                if aL[0] != aR[0]:
                    w = self.cands[j]
                    assert w in self.true_set, \
                        f"FALSE LOCATION at {w} (soundness break, §4 leg 1)"
                    self.located.add(w)


# ---------------- checkpointed arms (P1 drive loops, verbatim + observation) ----------------
def arm_A_ck(oracle, cands, true_walls, cap=P1.CAP_A):
    """P1 arm_A drive loop verbatim, observed per query (§3 cadence)."""
    L = ObsLearner(oracle, cands, true_walls)
    t_disc = None

    def upd():
        nonlocal t_disc
        if t_disc is None and L.true_set <= L.located:
            t_disc = L.n_queries

    for x in (F(-2), F(-1), F(0), F(1), F(2)):
        L.query(x)
        upd()
        if L.done():
            break
    ptr = 0
    while not L.done() and L.n_queries < cap:
        while ptr < L.G and L.gap_pinned[ptr]:
            ptr += 1
        if ptr >= L.G:
            break
        lo, hi = L.gap_lo(ptr), L.gap_hi(ptr)
        L.query((lo + hi) / 2)
        upd()
    return L, t_disc


def arm_R_ck(oracle, cands, true_walls, cap=P1.CAP_R, seed=P1.R_SEED):
    """P1 arm_R drive loop verbatim (same rng call sequence -> the P1
    positions stream), plus the exact per-query t_disc (§8) and the
    retained 8,192-draw located-count table (+ halt eval)."""
    L = ObsLearner(oracle, cands, true_walls)
    rng = random.Random(seed)
    K = P1.R_GRID
    t_disc = None
    ckpts = []
    while not L.done() and L.n_queries < cap:
        k = rng.randint(-2 * K, 2 * K)
        L.query(F(k, K))
        if t_disc is None and L.true_set <= L.located:
            t_disc = L.n_queries
        if L.n_queries % CKPT_R == 0:
            ckpts.append({"n": L.n_queries, "n_located": len(L.located)})
    if L.done() and (not ckpts or ckpts[-1]["n"] != L.n_queries):
        ckpts.append({"n": L.n_queries, "n_located": len(L.located),
                      "halt": True})
    return L, t_disc, ckpts


# ---------------- per-arm report ----------------
def arm_report_p2(L, t_disc, ckpts, t_start):
    rep = {
        "total_queries": L.n_queries,
        "distinct_queries": L.n_distinct,
        "pinned_gaps": L.n_pinned,
        "G": L.G,
        "status": "halted-certified" if L.done() else "CAP-EXHAUSTED",
        "n_located": len(L.located),
        "located_walls": [str(w) for w in sorted(L.located)],
        "t_disc": t_disc,
        "log_digest": L.log_digest(),
        "seconds": round(time.perf_counter() - t_start, 3),
    }
    if ckpts is not None:
        rep["ckpt_table"] = ckpts
    # instrument fidelity: incremental set == frozen P1 extraction
    assert L.located == set(L.observed_walls()), \
        "incremental located-set != observed_walls()"
    if L.done():
        # Δ and ρ bookable only with a certified t_cert (§8)
        rep["delta"] = L.n_queries - t_disc if t_disc is not None else None
        rep["rho"] = str(F(t_disc, L.n_queries)) if t_disc is not None else None
        walls_c, pieces = L.complex_out()
        rep["recovered_walls"] = [str(w) for w in walls_c]
    else:
        # honest cap datum: Δ/ρ NOT bookable; t_disc reported if attained
        rep["delta"] = None
        rep["rho"] = None
    return rep


# ---------------- per-net driver (legs at load, both arms) ----------------
def run_net_p2(name, oracle, D, p1_ref):
    t0 = time.perf_counter()
    cands = P1.candidates(D)
    P1.leg2_class_containment(name, D)
    P1.leg3_truth_in_class(oracle, name)
    true_walls = P1.TRUE_WALLS[name]
    res = {"name": name, "D": D, "n_candidates": len(cands),
           "G": len(cands) + 1}

    LA, tdA = arm_A_ck(oracle, cands, true_walls)
    res["armA"] = arm_report_p2(LA, tdA, None, t0)
    # leg 5: t_cert-or-cap + pinned count == committed P1 (positions stream)
    assert LA.n_queries == p1_ref["armA"]["total_queries"], \
        f"leg 5: arm A t_cert drift on {name}"
    assert LA.n_pinned == p1_ref["armA"]["pinned_gaps"], \
        f"leg 5: arm A pinned drift on {name}"
    res["armA"]["leg5"] = "pass"
    if LA.done():
        P1.leg1_soundness_catch(LA, name, oracle)
        res["armA"]["leg1"] = "pass"
        if name == "pencil2":  # §4 leg 4 pinned control (exact, §8)
            assert tdA == 5 and LA.n_queries == 5, \
                f"leg 4: pencil2 arm A anchor broken ({tdA}, {LA.n_queries})"
            res["armA"]["leg4"] = "pass"
    else:
        res["armA"]["leg1"] = "n/a (cap-exhausted; no certified claim)"

    t1 = time.perf_counter()
    LR, tdR, ckpts = arm_R_ck(oracle, cands, true_walls)
    res["armR"] = arm_report_p2(LR, tdR, ckpts, t1)
    assert LR.n_queries == p1_ref["armR"]["total_queries"], \
        f"leg 5: arm R t_cert drift on {name}"
    assert LR.n_pinned == p1_ref["armR"]["pinned_gaps"], \
        f"leg 5: arm R pinned drift on {name}"
    res["armR"]["leg5"] = "pass"
    if LR.done():
        P1.leg1_soundness_catch(LR, name, oracle)
        res["armR"]["leg1"] = "pass"
        if name == "pencil2":  # §4 leg 4 pinned control (exact, §8)
            assert tdR == 5 and LR.n_queries == 5, \
                f"leg 4: pencil2 arm R anchor broken ({tdR}, {LR.n_queries})"
            res["armR"]["leg4"] = "pass"
    else:
        res["armR"]["leg1"] = "n/a (cap-exhausted; no certified claim)"
    return res


def run_universe_p2(names, p1_by_name):
    out = []
    for name in names:
        oracle, D = next((o, d) for (n, o, d) in P1.UNIVERSE if n == name)
        out.append(run_net_p2(name, oracle, D, p1_by_name[name]))
        r = out[-1]
        print(f"[net] {name}: A t_disc={r['armA']['t_disc']} "
              f"t_cert={r['armA']['total_queries']} "
              f"({r['armA']['status'][:12]}) | "
              f"R t_disc={r['armR']['t_disc']} "
              f"t_cert={r['armR']['total_queries']} "
              f"({r['armR']['status'][:12]})", flush=True)
    return out


def load_p1_by_name():
    with open("results-h050p1.json") as f:
        uni = json.load(f)["universe"]
    return {r["name"]: r for r in uni}


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "fire"
    t0 = time.perf_counter()
    p1_by_name = load_p1_by_name()
    names_all = [n for (n, _, _) in P1.UNIVERSE]

    print(f"[smoke] pencil2 + bump-1/2, both arms, legs 1-5 "
          f"(skeleton-p2 §6 as amended §8); mode={mode}", flush=True)
    smoke = run_universe_p2(["pencil2", "bump-1/2"], p1_by_name)
    for r in smoke:
        for arm in ("armA", "armR"):
            if r[arm]["status"] != "halted-certified":
                raise SystemExit(f"[smoke] {r['name']} {arm} did not halt: "
                                 f"{r[arm]}")
    s = smoke[0]  # pencil2 anchors
    assert s["armA"].get("leg4") == "pass" and \
        s["armR"].get("leg4") == "pass", "[smoke] leg 4 anchors missing"
    print("[smoke] ALL GREEN (legs 1-3 + 5 on both, leg 4 anchors on "
          "pencil2, both arms halted certified, Δ=0)", flush=True)
    if mode == "smoke":
        print("[smoke-only] scratch validation done; no registered "
              "results written", flush=True)
        return

    print("[fire] full frozen universe (6 nets, both arms)", flush=True)
    res1 = run_universe_p2(names_all, p1_by_name)
    # leg 3 / P-DET: deterministic core computed twice, byte-identical
    # modulo timings.
    res2 = run_universe_p2(names_all, p1_by_name)
    if P1.strip_timings(res1) != P1.strip_timings(res2):
        raise SystemExit("[P-DET] double pass differs — determinism broken")
    print("[P-DET] byte-identical (timings excluded) — leg 3 GREEN",
          flush=True)

    payload = {
        "unit": "H050-P2",
        "skeleton": "audits/h050-active-recovery/skeleton-p2.md "
                    "(§1-§7 as amended §8, commit 732d505)",
        "caps": {"armA": P1.CAP_A, "armR": P1.CAP_R},
        "r_seed": P1.R_SEED,
        "r_grid": P1.R_GRID,
        "ckpt_r": CKPT_R,
        "smoke": "green (pencil2 + bump-1/2, legs 1-5, leg 4 anchors)",
        "p_det": "byte-identical double pass, timings excluded",
        "universe": res1,
        "wall_seconds": round(time.perf_counter() - t0, 3),
    }
    with open("results-h050p2.json", "w") as f:
        json.dump(payload, f, indent=1)
    print(f"[done] results-h050p2.json written; wall "
          f"{payload['wall_seconds']}s", flush=True)

    # console completeness-price table (exact data; Δ/ρ only where
    # certified — the D=384 cap rows stay honest)
    print("\n[completeness-price table]", flush=True)
    for r in res1:
        for arm in ("armA", "armR"):
            a = r[arm]
            td = a["t_disc"]
            td_s = str(td) if td is not None else "never"
            if a["status"] == "halted-certified":
                print(f"{r['name']:>12} {arm[-1]} D={r['D']:>3} "
                      f"|S|={r['n_candidates']:>6}  t_disc={td_s:>6} "
                      f"t_cert={a['total_queries']:>6}  "
                      f"Δ={a['delta']:>6}  ρ={a['rho']}", flush=True)
            else:
                print(f"{r['name']:>12} {arm[-1]} D={r['D']:>3} "
                      f"|S|={r['n_candidates']:>6}  t_disc={td_s:>6} "
                      f"t_cert=CAP-EXHAUSTED "
                      f"pinned={a['pinned_gaps']}/{a['G']} "
                      f"(Δ not bookable)", flush=True)


if __name__ == "__main__":
    main()
