#!/usr/bin/env python3
"""λ94 STAGE 2 — the λ92 rider discharge re-verification (duty 5).

1. Re-run the orchestrator's detector-screen-45.py (subprocess) and
   compare with the recorded adjudication (44/45 clean; fold-a0-s1
   flagged, two A!=B regime-B classes, lambda = 1/70 and -272/223).
2. MY OWN independent detection re-derivation (fresh code, same math
   from the λ92 derivation): masked forms, proportional-distinct live
   level-2 pairs per parent (A==B / A!=B), level-1 coincidences
   (P2a proportional-with-bias, P2b zero rows) — over all 45 nets;
   flag-for-flag comparison with the orchestrator's screen.
3. fold-a0-s1 FIRST-HAND: R.build + verify the two flagged classes
   (lambda values, A!=B), verify BOTH class lines are
   coincident-rescued (canonical_line in the built wall set), and
   run the step-1/2 grid on the certified box (M from
   tropics.certified_box) + the exp-024-box grid — 0 fails required.
4. Coverage probe (my counterexample search, machine-closed):
   (a) a synthetic GENUINE-CORRUPT config (regime-B A!=B class line
       unrescued) -> detector MUST flag, build MUST be silently
       misrouted (grid fails);
   (b) the dead-member variant (one class unit outw=0) -> detector
       does NOT flag, and the build MUST be clean (the live member's
       own hamming-1 adjacency fires the line) — closing the one
       candidate coverage gap (reps.py's live filter, verified
       first-hand at l.155).
   v2 config note (dated): both synthetic configs carry a constant
   live level-2 unit (row (0,0), b2=1) so the ALL-DEAD parent
   (s=0..0) is represented in the cell census. The v1 configs
   (b2=0) had zero forms at that parent -> no cells -> the grid
   would have failed there REGARDLESS of the class-line
   mechanism, confounding the probe. With b2=1, config (a)'s
   grid failures isolate exactly the un-walled side of the
   missing class line; config (b) is clean end-to-end.

Compute: nice 19, single process; the fold-a0-s1 certified-box grid
is the only nontrivial cost (~1-2 min); everything else seconds.
"""
import importlib.util
import io
import contextlib
import json
import os
import subprocess
import sys
import time
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E024 = os.path.join(ROOT, "experiments", "exp-024-trained-net-scale-probe")
SCREEN = os.path.join(ROOT, "audits", "scratch-exp042-landing",
                      "detector-screen-45.py")

fails = []


def check(cond, msg):
    print(("  [PASS] " if cond else "  [FAIL] ") + msg)
    if not cond:
        fails.append(msg)


_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    spec = importlib.util.spec_from_file_location(
        "cen", os.path.join(E024, "census.py"))
    cen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cen)
R = cen.R
rp = R.rp
tropics = R.tropics


# ---- MY OWN detection re-derivation ------------------------------------

def my_prop_ratio(t1, t2):
    lams = set()
    for a, b in zip(t1, t2):
        if a == 0:
            if b != 0:
                return None
            continue
        if b == 0:
            return None
        lams.add(b / a)
    return lams.pop() if len(lams) == 1 else None


def my_net_params(net):
    (W1, b1), (W2, b2), ([outw], _) = net.layers
    return ([[F(x) for x in r] for r in W1], [F(x) for x in b1],
            [[F(x) for x in r] for r in W2], [F(x) for x in b2],
            [F(x) for x in outw])


def my_detect(net):
    """Fresh re-derivation of the λ92 coincidence detectors."""
    W1, b1, W2, b2, outw = my_net_params(net)
    n1, n2 = len(W1), len(W2)
    rb2, lvl1 = [], []
    for s in product((0, 1), repeat=n1):
        forms = []
        for j in range(n2):
            r0 = r1 = bb = F(0)
            for i in range(n1):
                if s[i] == 1:
                    w = W2[j][i]
                    r0 += w * W1[i][0]
                    r1 += w * W1[i][1]
                    bb += w * b1[i]
            forms.append((r0, r1, bb + b2[j]))
        for j, k in combinations(range(n2), 2):
            fj, fk = forms[j], forms[k]
            if (fj[0], fj[1]) == (0, 0) or (fk[0], fk[1]) == (0, 0):
                continue
            if outw[j] == 0 or outw[k] == 0:
                continue
            lam = my_prop_ratio(fj, fk)
            if lam is not None and lam != 1:
                cs = [(outw[j], F(1)), (outw[k], lam)]
                A = sum(w * c for (w, c) in cs if c > 0)
                B = sum(w * c for (w, c) in cs if c < 0)
                rb2.append({"s": s, "pair": (j, k), "lam": str(lam),
                            "AeqB": A == B})
    rows = [(W1[i][0], W1[i][1], b1[i]) for i in range(n1)]
    for i, k in combinations(range(n1), 2):
        ri, rk = rows[i], rows[k]
        if all(x == 0 for x in ri) or all(x == 0 for x in rk):
            lvl1.append({"pair": (i, k), "type": "P2b-zero-row"})
            continue
        if (ri[0], ri[1]) == (0, 0) or (rk[0], rk[1]) == (0, 0):
            continue
        kap = my_prop_ratio(ri, rk)
        if kap is not None:
            lvl1.append({"pair": (i, k), "type": f"P2a kappa={kap}"})
    return {"rb2": rb2, "lvl1": lvl1}


def build_cohort():
    for ti, task in enumerate(cen.TASKS):
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        for ai, sizes in enumerate(cen.ARCHS):
            for si in range(3):
                seed = 1000 + 100 * ti + 10 * ai + si
                Ws, bs = cen.train_mlp(sizes, X, y, seed)
                net = cen.rationalized_net(sizes, Ws, bs)
                yield f"{task}-a{ai}-s{si}", net
    for ai, sizes in enumerate(cen.ARCHS):
        for si in range(3):
            yield f"rnd-a{ai}-s{si}", cen.random_net(sizes,
                                                     7000 + 10 * ai + si)


def main():
    # ---- 1. re-run the orchestrator's screen --------------------------
    print("== 1. orchestrator's detector screen re-run ==")
    out = subprocess.run([sys.executable, SCREEN], capture_output=True,
                          text=True)
    print(out.stdout.strip())
    check(out.returncode == 0, "detector screen exits 0")
    flagged_lines = [l for l in out.stdout.splitlines()
                     if l.startswith("FLAGGED")]
    check(len(flagged_lines) == 1 and
          flagged_lines[0].startswith("FLAGGED fold-a0-s1:"),
          f"screen flags exactly fold-a0-s1 (got {len(flagged_lines)}: "
          f"{[l.split()[1] for l in flagged_lines]})")
    check("44 clean" in out.stdout or "flagged at-risk: 1" in
          out.stdout.replace("\n", " "),
          "44/45 clean recorded")
    check("lam=1/70 A!=B" in flagged_lines[0] and
          "lam=-272/223 A!=B" in flagged_lines[0],
          "recorded lambdas + A!=B reproduced by the screen")

    # ---- 2. my independent detection over all 45 nets -----------------
    print("== 2. MY OWN detection re-derivation (45 nets) ==")
    t0 = time.time()
    mine_flagged = {}
    n_total = 0
    for tag, net in build_cohort():
        n_total += 1
        rec = my_detect(net)
        if rec["rb2"] or rec["lvl1"]:
            mine_flagged[tag] = rec
    check(n_total == 45, f"cohort size 45 (got {n_total})")
    check(sorted(mine_flagged) == ["fold-a0-s1"],
          f"my independent detection flags exactly fold-a0-s1 "
          f"(got {sorted(mine_flagged)})")
    if "fold-a0-s1" in mine_flagged:
        rec = mine_flagged["fold-a0-s1"]
        lams = sorted(c["lam"] for c in rec["rb2"])
        check(rec["rb2"] and all(not c["AeqB"] for c in rec["rb2"]),
              "fold-a0-s1: all flagged classes A!=B (genuine kinks)")
        check(lams == ["-272/223", "1/70"],
              f"fold-a0-s1: lambdas {lams} == recorded [1/70, -272/223]")
        check(not rec["lvl1"],
              "fold-a0-s1: no level-1 coincidence")
    print(f"  (my detection pass: {time.time() - t0:.1f}s)")

    # ---- 3. fold-a0-s1 first-hand --------------------------------------
    print("== 3. fold-a0-s1 build + rescue + grids (first-hand) ==")
    X, y = cen.make_task("fold", 300, cen.TASK_SEED["fold"])
    Ws, bs = cen.train_mlp(cen.ARCHS[0], X, y, 1201)
    net = cen.rationalized_net(cen.ARCHS[0], Ws, bs)
    t0 = time.time()
    rep = R.build(net)          # the f_B assert would fire on A==B
    cen.fix_output_bias(net, rep)
    print(f"  build ok in {time.time() - t0:.1f}s "
          f"(W={len(rep['region']['walls'])}, "
          f"P={rep['region']['pieces']})")
    walls = rep["region"]["walls"]
    # the two flagged classes' lines must be coincident-rescued: the
    # class's GEOMETRIC line is in the built wall set. Walls are
    # sign-canonicalized (canonical_line) but NOT scale-normalized,
    # so membership is proportionality of the full (a1,a2,c) triple
    # (my_prop_ratio) — the same semantics as the landing's
    # line_norm key match; exact-tuple equality recorded alongside.
    rescued = 0
    for c in mine_flagged["fold-a0-s1"]["rb2"]:
        s = c["s"]
        W1, b1, W2, b2, outw = my_net_params(net)
        j, k = c["pair"]
        r0 = r1 = bb = F(0)
        for i in range(len(W1)):
            if s[i] == 1:
                r0 += W2[j][i] * W1[i][0]
                r1 += W2[j][i] * W1[i][1]
                bb += W2[j][i] * b1[i]
        bb += b2[j]
        ln = R.canonical_line(r0, r1, bb)
        exact = ln in set(walls)
        match = next((w for w in walls
                      if my_prop_ratio(ln, w) is not None), None)
        inwalls = exact or match is not None
        how = ("tuple-exact" if exact else
               (f"geometric (wall {tuple(str(v) for v in match)}, "
                f"lam={my_prop_ratio(ln, match)})" if match
                else "ABSENT"))
        check(inwalls,
              f"class line {tuple(str(v) for v in ln)} rescued: {how}")
        rescued += 1 if inwalls else 0
    check(rescued == len(mine_flagged["fold-a0-s1"]["rb2"]),
          f"all flagged class lines rescued ({rescued}/"
          f"{len(mine_flagged['fold-a0-s1']['rb2'])})")
    big, M = tropics.certified_box(net)
    print(f"  certified box M = {float(M)} (recorded: 219.852)")
    check(abs(float(M) - 219.852) < 5e-4,
          f"certified box M {float(M)} == recorded 219.852")
    t0 = time.time()
    gfails = R.grid_check(net, rep, -M, M, F(1, 2))
    print(f"  step-1/2 grid on [-M,M]^2: {len(gfails)} fails "
          f"({time.time() - t0:.1f}s)")
    check(len(gfails) == 0,
          f"certified-box step-1/2 grid clean ({len(gfails)} fails)")
    gfails2 = R.grid_check(net, rep, F(-2), F(2), F(4, 63))
    check(len(gfails2) == 0,
          f"exp-024-box grid clean ({len(gfails2)} fails)")

    # ---- 4. coverage probe: synthetic configs --------------------------
    print("== 4. synthetic coverage probe ==")
    F0 = F(0)

    def line_in(ln, walllist):
        """Geometric line membership: some wall's full triple
        proportional to ln (walls are sign- but not scale-canonical)."""
        return any(my_prop_ratio(ln, w) is not None for w in walllist)

    # (a) genuine corrupt: class {x-y, 2(x-y)} at parent (1,1), both
    #     members live, lam=2, outw equal-sign -> A!=B, UNRESCUED (no
    #     other adjacency generates x=y). The constant live unit2
    #     (row (0,0), b2=1) carries the all-dead parent so the build
    #     is complete everywhere else and the grid failures isolate
    #     exactly the un-walled side of the missing class line. The
    #     same proportional pair also forms classes at parents (1,0)
    #     (line x=0) and (0,1) (line y=0) — those ARE rescued by
    #     cross-parent adjacency, mirroring the rescued/unrescued
    #     mixture of the real flagged net.
    netA = rp.Net([2, 2, 3, 1], [
        ([[F(1), F0], [F0, F(1)]], [F0, F0]),
        ([[F(1), F(-1)], [F(2), F(-2)], [F0, F0]],
         [F0, F0, F(1)]),
        ([[F(1), F(1), F(1)]], [F0]),
    ])
    recA = my_detect(netA)
    flaggedA = bool(recA["rb2"] or recA["lvl1"])
    check(flaggedA,
          "corrupt config (a): detector FLAGS (regime-B A!=B classes)")
    classesA = sorted({(c["s"], c["pair"], c["lam"]) for c in recA["rb2"]})
    check(len(classesA) == 3 and
          all(not c["AeqB"] for c in recA["rb2"]),
          f"corrupt config (a): exactly 3 A!=B classes, one per "
          f"non-degenerate parent ({classesA})")
    repA = R.build(netA)
    cen.fix_output_bias(netA, repA)
    wallsA = repA["region"]["walls"]
    check(not line_in((F(1), F(-1), F0), wallsA),
          f"corrupt config (a): class line x-y=0 MISSING from wall "
          f"set (walls: {wallsA})")
    check(line_in((F(1), F0, F0), wallsA) and
          line_in((F0, F(1), F0), wallsA),
          "corrupt config (a): the RESCUED classes' lines x=0, y=0 "
          "ARE walled (cross-parent adjacency)")
    gfA = R.grid_check(netA, repA, F(-2), F(2), F(4, 63))
    check(len(gfA) > 0,
          f"corrupt config (a): grid FAILS as predicted "
          f"({len(gfA)} fails; first: {gfA[0] if gfA else None})")
    # subset_cells enumerates sign-combos in ascending bit order, so
    # the pattern-table's first-hit for the un-walled quadrant
    # (+,+) is the (---,+) cell -> the whole quadrant routes to the
    # CONSTANT piece; the failures are therefore the x>y side (where
    # the true function is 3(x-y)+1). Either side failing is a valid
    # demonstration; recording WHICH side sharpens the attribution.
    check(all(p[0][0] >= 0 and p[0][1] >= 0 and p[0][0] > p[0][1]
              and p[1] == 1
              and p[2] == 3 * (p[0][0] - p[0][1]) + 1 for p in gfA),
          "corrupt config (a): every failing point is on the x>y "
          "side of the missing class line, routed to the far side's "
          "constant piece (got=1, want=3(x-y)+1) — failure "
          "attributed to the class line alone")
    # (b) dead-member variant: the SAME class pair but member0 dead
    #     (outw0=0). The detector does NOT flag (the outw skip);
    #     the build MUST be clean: the LIVE member (2(x-y)) has its
    #     own hamming-1 sign-combo adjacency at parent (1,1), which
    #     fires the class line x=y — the λ92 coverage-gap closure
    #     (reps.py's live filter, verified first-hand at l.155).
    netB = rp.Net([2, 2, 3, 1], [
        ([[F(1), F0], [F0, F(1)]], [F0, F0]),
        ([[F(1), F(-1)], [F(2), F(-2)], [F0, F0]],
         [F0, F0, F(1)]),
        ([[F0, F(1), F(1)]], [F0]),
    ])
    recB = my_detect(netB)
    check(not (recB["rb2"] or recB["lvl1"]),
          "dead-member config (b): detector does NOT flag (outw skip)")
    repB = R.build(netB)
    cen.fix_output_bias(netB, repB)
    wallsB = repB["region"]["walls"]
    check(line_in((F(1), F(-1), F0), wallsB),
          "dead-member config (b): the live member's own hamming-1 "
          "adjacency fires x-y=0 (rescued by the live filter)")
    gfB = R.grid_check(netB, repB, F(-2), F(2), F(4, 63))
    check(len(gfB) == 0,
          f"dead-member config (b): build clean ({len(gfB)} fails)")

    print()
    print(f"STAGE2: {len(fails)} FAILURES")
    with open(os.path.join(HERE, "l94-stage2-results.json"), "w") as f:
        json.dump({"fails": fails,
                   "screen_stdout": out.stdout,
                   "mine_flagged": {k: v for k, v in
                                   mine_flagged.items()}},
                  f, indent=1, default=str)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
