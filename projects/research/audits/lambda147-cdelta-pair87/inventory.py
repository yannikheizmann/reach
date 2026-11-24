#!/usr/bin/env python3
"""λ147-C (unit 163, second successor) — C-3 C-Δ probe, STEP 6: the C-Δ
candidate inventory (skeleton §4.4, frozen; every class built and smoke-
tested one at a time, committed incrementally).

Part 1 (this commit): the five simple classes
  Δ-T (transplant)          [1/anchor]
  Δ-T+i←k (transplant + unit match)  [≤4/anchor]
  Δ-T+KILL-i                [≤4/anchor]
  Δ-SWAP (pure slot swap; expected GAUGE)  [1]
  Δ-KT-j (kill + single-slot transplant)   [≤2/anchor]
Part 2 (next commit): Δ-SOLVE (the solved consolidation; the §4.4
  decision procedure via solvecore).
Part 3: D-KILL / D-MATCH (decoupled composition coverage, the λ123
  positions verbatim; per-reader admission semantics re-implemented
  first-hand; d_case recording).

Conventions (§4.4): candidates from state p with anchor set T; all
f-preserving checks at the state's tier box; a reader absent from the
edit set keeps its parameters (the M-family identity convention);
genuine changes only, skipped+counted otherwise.  All arithmetic EXACT.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import machinery as MW                                    # noqa: E402
import cdelta as CD                                        # noqa: E402
import solvecore as SC                                     # noqa: E402

mod = CD.mod


def _slots_from(p, anchor):
    """Both slots ← anchor's ((W2, b2, outw) ← anchor's values); L1 and
    everything else frozen (Δ-T base)."""
    q = mod.pc(p)
    q[2] = [[F(x) for x in r] for r in anchor[2]]
    q[3] = [F(x) for x in anchor[3]]
    q[4] = [F(x) for x in anchor[4]]
    return q


def cand_delta_t(p, anchor):
    """Δ-T (transplant): both slots ← anchor's slots, L1 frozen.
    [1/anchor]"""
    return [("Δ-T", "transplant", _slots_from(p, anchor))]


def cand_delta_t_unitmatch(p, anchor):
    """Δ-T+i←k: both slots ← anchor's AND (W1[i], b1[i]) ← anchor's
    unit-k (row, bias), for every (i,k) with anchor's unit-k row ≠ (0,0),
    genuine changes only (skipped+counted if the assignment equals p's
    own).  [≤4/anchor]"""
    out, skipped = [], 0
    for i in range(2):
        for k in range(2):
            arow = (anchor[0][k][0], anchor[0][k][1])
            if arow == (0, 0):
                continue
            if (list(p[0][i]) == list(anchor[0][k])
                    and p[1][i] == anchor[1][k]):
                skipped += 1        # non-genuine: equals p's own
                continue
            q = _slots_from(p, anchor)
            q[0][i] = [F(x) for x in anchor[0][k]]
            q[1][i] = F(anchor[1][k])
            out.append((f"Δ-T+{i}←{k}", f"unit{i}<-anchor unit{k} "
                        f"+ transplant", q))
    return out, skipped


def cand_delta_t_kill(p, anchor, Mt):
    """Δ-T+KILL-i: both slots ← anchor's AND (W1[i], b1[i]) →
    ((1,0), −(Mt+1)) or ((0,1), −(Mt+1)).  [≤4/anchor]"""
    out = []
    for i in range(2):
        for row in ((1, 0), (0, 1)):
            q = _slots_from(p, anchor)
            q[0][i] = [F(row[0]), F(row[1])]
            q[1][i] = F(-(F(Mt) + 1))
            out.append((f"Δ-T+KILL-{i}-{row[0]}{row[1]}",
                        f"unit{i}->({row[0]},{row[1]}) bias −(Mt+1) "
                        f"+ transplant", q))
    return out


def cand_delta_swap(p):
    """Δ-SWAP: the pure slot swap (slots 0 ↔ 1; expected GAUGE).  [1]"""
    q = mod.pc(p)
    q[2] = [q[2][1], q[2][0]]
    q[3] = [q[3][1], q[3][0]]
    q[4] = [q[4][1], q[4][0]]
    return [("Δ-SWAP", "pure slot swap", q)]


def cand_delta_kt(p, anchor, Mt):
    """Δ-KT-j (kill + single-slot transplant): slot j → globally-dead
    ((−1,−1), −(Mt+1), outw[j] := 0) AND slot 1−j ← anchor's slot 1−j.
    [≤2/anchor]"""
    out = []
    for j in range(2):
        q = mod.pc(p)
        q[2][j] = [F(-1), F(-1)]
        q[3][j] = F(-(F(Mt) + 1))
        q[4][j] = F(0)
        q[2][1 - j] = [F(x) for x in anchor[2][1 - j]]
        q[3][1 - j] = F(anchor[3][1 - j])
        q[4][1 - j] = F(anchor[4][1 - j])
        out.append((f"Δ-KT-{j}", f"slot{j}->dead + slot{1-j}<-anchor",
                    q))
    return out


# ----------------------------------------------------------------------
# Part 2 (Δ-SOLVE — the solved consolidation; §4.4 position set frozen):
# position set = {L1 unchanged (NULL)} ∪ {unit i ← anchor's unit-k
# (row+bias), all (i,k), anchor's unit-k row ≠ (0,0), genuine} ∪
# {unit i → the two KILL positions} ∪ {unit-i bias ← anchor's b1[i]
# (row frozen; the R-flavor position)}; per position, per consolidated
# slot j ∈ {0,1}, per declared content scale ω ∈ {1, 2}: solve the
# reader-j row (c,d,β) EXACTLY so that ω·σ(c·h₀′ + d·h₁′ + β) ≡ f_p on
# B (h′ = the post-position L1 hinges), with slot 1−j := the declared
# dead-completion.  [≤11 positions × 2 × 2 /anchor]
# ----------------------------------------------------------------------

_SOLVE_CACHE = {}


def solve_positions(p, anchor, Mt):
    """The declared Δ-SOLVE position set (deduped by position serial;
    non-genuine/duplicate positions skipped and counted, recorded).
    Every entry is (name, desc, W1p, b1p)."""
    pos = []
    skipped = 0
    # NULL (L1 unchanged)
    pos.append(("NULL", "L1 unchanged",
                [[F(x) for x in r] for r in p[0]],
                [F(x) for x in p[1]]))
    # unit i ← anchor's unit-k (genuine, anchor row ≠ (0,0))
    for i in range(2):
        for k in range(2):
            if (anchor[0][k][0], anchor[0][k][1]) == (0, 0):
                continue
            if (list(p[0][i]) == list(anchor[0][k])
                    and p[1][i] == anchor[1][k]):
                skipped += 1
                continue
            W1p = [[F(x) for x in r] for r in p[0]]
            b1p = [F(x) for x in p[1]]
            W1p[i] = [F(x) for x in anchor[0][k]]
            b1p[i] = F(anchor[1][k])
            pos.append((f"unit{i}<-anchor{k}",
                        f"unit{i} <- anchor unit{k} (row+bias)",
                        W1p, b1p))
    # unit i → the two KILL positions
    for i in range(2):
        for row in ((1, 0), (0, 1)):
            W1p = [[F(x) for x in r] for r in p[0]]
            b1p = [F(x) for x in p[1]]
            W1p[i] = [F(row[0]), F(row[1])]
            b1p[i] = F(-(F(Mt) + 1))
            pos.append((f"unit{i}->KILL({row[0]},{row[1]})",
                        f"unit{i} -> KILL ({row[0]},{row[1]}) "
                        f"bias −(Mt+1)", W1p, b1p))
    # unit-i bias ← anchor's b1[i] (row frozen; the R-flavor position)
    for i in range(2):
        if p[1][i] == anchor[1][i]:
            skipped += 1                    # non-genuine: equals p's own
            continue
        W1p = [[F(x) for x in r] for r in p[0]]
        b1p = [F(x) for x in p[1]]
        b1p[i] = F(anchor[1][i])
        pos.append((f"bias{i}<-anchor",
                    f"unit{i} bias <- anchor's b1[{i}] (R-flavor)",
                    W1p, b1p))
    # dedup by position serial (positions are a SET; NULL-duplicates
    # from no-op edits collapse here, counted)
    seen = {}
    out = []
    for (name, desc, W1p, b1p) in pos:
        key = mod.ser((W1p, b1p))
        if key in seen:
            skipped += 1
            continue
        seen[key] = True
        out.append((name, desc, W1p, b1p))
    return out, skipped


def cand_delta_solve(p, anchor, Mt):
    """Δ-SOLVE candidates from state p with one anchor: per position ×
    slot j × ω ∈ {1,2}, run the §4.4 decision procedure (solvecore,
    cached by (p, position, j, ω, Mt)).  Returns (witness_candidates,
    dead_records, n_generated, positions, skipped) — a witness candidate
    is (name, desc, q, tag)."""
    positions, skipped = solve_positions(p, anchor, Mt)
    wit, dead, gen = [], [], 0
    for name, desc, W1p, b1p in positions:
        for j in range(2):
            for omega in (1, 2):
                gen += 1
                key = (mod.ser(p), mod.ser((W1p, b1p)), j, omega, str(Mt))
                if key in _SOLVE_CACHE:
                    r = _SOLVE_CACHE[key]
                else:
                    r = SC.solve_position(p, W1p, b1p, j, omega, Mt)
                    _SOLVE_CACHE[key] = r
                tag = {"position": name, "slot_j": j, "omega": omega,
                       "status": r["status"]}
                if r["status"] == "WITNESS":
                    wit.append((f"Δ-SOLVE[{name},j{j},ω{omega}]",
                                f"SOLVE at {desc}, slot {j}, ω={omega} "
                                f"(c,d,β)=({r['witness']['c']},"
                                f"{r['witness']['d']},{r['witness']['b']})",
                                r["q"], tag))
                else:
                    dead.append({**tag, "n_cells": r.get("n_cells"),
                                 "certificate": r.get("certificate")})
    return wit, dead, gen, positions, skipped


# ----------------------------------------------------------------------
# Part 3 (D-KILL / D-MATCH — decoupled composition coverage, the λ123
# positions verbatim): D-KILL (a′,b′) ∈ {((1,0),−(Mt+1)), ((0,1),−(Mt+1))}
# per unit i with row ≠ (0,0); D-MATCH (W1[i], b1[i]) ← anchor's unit-k
# (row ≠ (0,0), genuine).  ADMISSION = per-outw-live-reader box-scoped
# g_j equality decided at the in-box arrangement vertices of
# reader_lines(p,j) ∪ reader_lines(q,j) — the λ123 C-D* ADM clause
# semantics RE-IMPLEMENTED FIRST-HAND here (the reader machinery itself
# is the loaded λ136 file's own reader_lines/g_eval, byte-identical in
# the committed machinery per the amendment; the ADM CLAUSE is this
# lane's own code, NOT imported).  Every per-reader-REJECTED instance
# with f box-equal is recorded d_case (the λ128 (D)-detector convention,
# never silenced).
# ----------------------------------------------------------------------

def cand_d_kill(p, Mt):
    """D-KILL positions per unit i with row ≠ (0,0).  [≤4]"""
    out = []
    for i in range(2):
        if (p[0][i][0], p[0][i][1]) == (0, 0):
            continue
        for row in ((1, 0), (0, 1)):
            q = mod.pc(p)
            q[0][i] = [F(row[0]), F(row[1])]
            q[1][i] = F(-(F(Mt) + 1))
            out.append((f"D-KILL-unit{i}-({row[0]},{row[1]})",
                        f"unit{i} -> ({row[0]},{row[1]}) bias −(Mt+1)",
                        q))
    return out


def cand_d_match(p, anchor):
    """D-MATCH: (W1[i], b1[i]) ← anchor's unit-k (row ≠ (0,0), genuine).
    [≤4]"""
    out, skipped = [], 0
    for i in range(2):
        for k in range(2):
            if (anchor[0][k][0], anchor[0][k][1]) == (0, 0):
                continue
            if (list(p[0][i]) == list(anchor[0][k])
                    and p[1][i] == anchor[1][k]):
                skipped += 1
                continue
            q = mod.pc(p)
            q[0][i] = [F(x) for x in anchor[0][k]]
            q[1][i] = F(anchor[1][k])
            out.append((f"D-MATCH-unit{i}<-anchor{k}",
                        f"unit{i} <- anchor unit{k} (row+bias)", q))
    return out, skipped


def d_admit(p, q, Mt):
    """The λ123 C-D* ADM clause, re-implemented first-hand: EVERY
    outw-live reader's g_j is preserved box-scoped, decided exactly at
    the in-box arrangement vertices of reader_lines(p,j) ∪
    reader_lines(q,j).  Returns (admitted, per_reader, d_case,
    f_box_equal) — d_case := per-reader-REJECTED with f box-equal
    (recorded, never silenced)."""
    per = {}
    ok = True
    for j in range(2):
        if p[4][j] == 0:
            per[str(j)] = {"live": False}
            continue
        lines = mod.reader_lines(p, j) + mod.reader_lines(q, j)
        pts = mod.arrangement_vertices(lines, F(Mt))
        eq = True
        wit = None
        for x in pts:
            gp, gq = mod.g_eval(p, j, x), mod.g_eval(q, j, x)
            if gp != gq:
                eq = False
                wit = {"pt": [str(x[0]), str(x[1])],
                       "g_p": str(gp), "g_q": str(gq)}
                break
        per[str(j)] = {"live": True, "g_j_equal_on_box": bool(eq),
                       "n_vertices": len(pts), "witness": wit}
        ok = ok and eq
    d_case, f_equal = False, None
    if not ok:
        f_equal = bool(mod.e3_equal_box(p, q, F(Mt))[0])
        d_case = f_equal
    return bool(ok), per, bool(d_case), f_equal


# ----------------------------------------------------------------------
# STEP 6 part-3 smoke: D-KILL / D-MATCH on rep raw @tier 2, anchor vs
# raw.  CONTROL: D-KILL unit1 -> (0,1), b' = −3 is the λ128 record's own
# admitted tier-2 candidate (re-verified in λ136 aux) — this class must
# ADMIT it.
# ----------------------------------------------------------------------

if __name__ == "__main__":
    p = mod.p_rep
    anchor = mod.p_vs
    Mt = F(2)
    sm = {}
    dk = cand_d_kill(p, Mt)
    dmt, dmt_skip = cand_d_match(p, anchor)
    for cls, cands in (("D-KILL", dk), ("D-MATCH", dmt)):
        per = []
        for name, desc, q in cands:
            ok, readers, dcase, feq = d_admit(p, q, Mt)
            rec = {"name": name, "per_reader_admitted": ok,
                   "readers": readers, "d_case": dcase,
                   "f_box_equal": feq}
            # the joint C-Δ language on the same rewrite (this lane's
            # object: per-reader-rejected-but-f-equal instances are
            # precisely joint-language candidates; recorded, and admitted
            # moves feed the bridge's level states uniformly)
            jnt = CD.cdelta_admit(p, q, "2", M=Mt)
            rec["joint_admitted"] = jnt["admitted"]
            rec["joint_tags"] = jnt.get("tags")
            per.append(rec)
            print(f"[inv] {name}: per-reader "
                  f"{'ADMIT' if ok else 'REJECT'}"
                  f"{' d_case!' if dcase else ''} | joint "
                  f"{'ADMIT' if jnt['admitted'] else 'REJECT'} "
                  f"tags={jnt.get('tags')}", flush=True)
        sm[cls] = {"candidates": per,
                   "n_generated": len(per),
                   "n_per_reader_admitted": sum(
                       1 for r in per if r["per_reader_admitted"]),
                   "n_d_case": sum(1 for r in per if r["d_case"])}
    sm["dmatch_skipped_non_genuine"] = dmt_skip
    sm["control_lambda128_DKILL_unit1_(0,1)"] = next(
        (r for r in sm["D-KILL"]["candidates"]
         if r["name"] == "D-KILL-unit1-(0,1)"), None)
    RES = MW.RES
    RES["step6_part3_smoke"] = sm
    MW.dump()
    ctrl = sm["control_lambda128_DKILL_unit1_(0,1)"]
    print(f"[inv] part-3 smoke: D-KILL "
          f"{sm['D-KILL']['n_generated']} generated / "
          f"{sm['D-KILL']['n_per_reader_admitted']} per-reader-admitted / "
          f"{sm['D-KILL']['n_d_case']} d_case; D-MATCH "
          f"{sm['D-MATCH']['n_generated']} / "
          f"{sm['D-MATCH']['n_per_reader_admitted']} / "
          f"{sm['D-MATCH']['n_d_case']} (skipped {dmt_skip}); "
          f"λ128 control unit1→(0,1),−3 per-reader ADMIT: "
          f"{ctrl['per_reader_admitted']}", flush=True)
