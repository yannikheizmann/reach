#!/usr/bin/env python3
"""Exp-011: move-chain extraction -> box-completeness for shallow
nets on B. For every net (Part D grid, 3280 width-2 nets + hand
instances) emit the explicit sound-move chain to its exp-010
canonical form (and minimized form), verify every step (exact key
invariance -- no sampling anywhere), verify the endpoints bit-exact
against exp-010, census the moves against pre-registered counts,
and mechanically replay box-completeness certificates
chain(a) + reversed chain(b) for same-key pairs.
Exact rational arithmetic throughout."""

import importlib.util
import json
import os
import random
import time
from collections import Counter
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP10 = os.path.normpath(os.path.join(HERE, "..", "exp-010-shallow-canonical-form"))

spec10 = importlib.util.spec_from_file_location("run_exp010", os.path.join(EXP10, "run_exp010.py"))
e10 = importlib.util.module_from_spec(spec10)
spec10.loader.exec_module(e10)

rp = e10.rp


# ------------------------------------------------------------- repr --
def snap(rows, C):
    return (tuple(tuple(r) for r in rows), C)


def rows_of_net(net):
    units, C = e10.net_units(net)
    rows = [[u[0][0], u[0][1], u[0][2], u[1]] for u in units]
    return rows, C


def classify(a1, a2, beta):
    lo, hi = e10.box_minmax(a1, a2, beta)
    if lo < 0 < hi:
        return "crossing"
    if hi <= 0:
        return "dead"
    return "affine"  # lo >= 0


def chain_key(rows, C):
    """e10.net_key mirrored onto the chain repr (rows = [a1,a2,beta,w])."""
    groups = {}
    for a1, a2, beta, w in rows:
        if w == 0:
            continue
        lo, hi = e10.box_minmax(a1, a2, beta)
        if not (lo < 0 < hi):
            continue
        (ap, bp), lam = e10.primitive_t(a1, a2, beta)
        groups[(ap, bp)] = groups.get((ap, bp), F(0)) + F(w) * abs(lam)
    functional = sorted((t, J) for t, J in groups.items() if J != 0)

    def resid(p):
        val = F(C)
        for a1, a2, beta, w in rows:
            val += w * e10.sigma(a1 * p[0] + a2 * p[1] + beta)
        for (ap, bp), J in functional:
            val -= J * e10.sigma(ap[0] * p[0] + ap[1] * p[1] + bp)
        return val

    r00 = resid((F(0), F(0)))
    r10 = resid((F(1), F(0)))
    r01 = resid((F(0), F(1)))
    return (tuple(functional), r10 - r00, r01 - r00, r00)


# --------------------------------------------------------- extractor --
def extract_chain(net, mode="canonical"):
    """Explicit sound-move chain from net to its canonical form
    (mode='canonical') or minimized form (mode='minimized').
    Moves: KM, D1, RAk, G1, DUPE, OR, PERM (all sound on B).
    Returns (moves, states, endpoint, ok_flags) where states[0] is
    the net and states[-1] the endpoint; endpoint in exp-010's
    ((a1,a2),beta,w) unit format."""
    rows, C = rows_of_net(net)
    Cbox = [C]
    roles = [classify(r[0], r[1], r[2]) for r in rows]
    moves = []
    states = [snap(rows, Cbox[0])]
    chan = [F(0), F(0), F(0)]
    flags = {"canonical_reached": None, "extended": False}

    def emit(name, **params):
        rec = {"move": name}
        rec.update(params)
        moves.append(rec)
        states.append(snap(rows, Cbox[0]))

    def realize():
        """Re-realize the channel total chan as carrier-or-empty + C.
        The realizing row is tagged role 'carrier'."""
        if chan[0] == 0 and chan[1] == 0:
            if "carrier" in roles:
                j = roles.index("carrier")
                del rows[j]
                del roles[j]
            Cbox[0] = chan[2]
        else:
            pos = 2 * (abs(chan[0]) + abs(chan[1])) + 1
            car = [chan[0], chan[1], pos, F(1)]
            if "carrier" in roles:
                rows[roles.index("carrier")] = car
            else:
                rows.append(car)
                roles.append("carrier")
            Cbox[0] = chan[2] - pos

    # Phase 0: KM -- delete zero-weight rows
    for j in range(len(rows) - 1, -1, -1):
        if rows[j][3] == 0:
            del rows[j]
            del roles[j]
            emit("KM", row=j)

    # Phase 2: D1 -- delete box-dead rows
    for j in range(len(rows) - 1, -1, -1):
        if roles[j] == "dead":
            del rows[j]
            del roles[j]
            emit("D1", row=j)

    # Phase 3: RAk-initial -- affine-live rows + C realize the
    # channel total (g0, c0); re-realize canonically (or re-tag).
    aff = [j for j in range(len(rows)) if roles[j] == "affine"]
    g1 = sum((rows[j][3] * rows[j][0] for j in aff), F(0))
    g2 = sum((rows[j][3] * rows[j][1] for j in aff), F(0))
    cc = sum((rows[j][3] * rows[j][2] for j in aff), F(0)) + Cbox[0]
    chan = [g1, g2, cc]
    if g1 == 0 and g2 == 0:
        target_rows, target_C = [], cc
    else:
        pos = 2 * (abs(g1) + abs(g2)) + 1
        target_rows, target_C = [[g1, g2, pos, F(1)]], cc - pos
    cur_rows = [[rows[j][0], rows[j][1], rows[j][2], rows[j][3]] for j in aff]
    if target_rows == cur_rows and target_C == Cbox[0]:
        # no-op: the affine rows already ARE the canonical channel
        # realization; re-tag them so later realizations replace
        # (not duplicate) them.
        for j in aff:
            roles[j] = "carrier"
    else:
        for j in sorted(aff, reverse=True):
            del rows[j]
            del roles[j]
        rows.extend(target_rows)
        roles.extend(["carrier"] * len(target_rows))
        Cbox[0] = target_C
        emit("RAk", chan=list(chan), C=Cbox[0])

    # Phase 4: G1-rescale -- normalize crossing forms to +-t
    for j in range(len(rows)):
        if roles[j] != "crossing":
            continue
        a1, a2, beta, w = rows[j]
        (ap, bp), lam = e10.primitive_t(a1, a2, beta)
        if abs(lam) == 1:
            continue  # already primitive-oriented: no-op
        if lam > 0:
            rows[j] = [ap[0], ap[1], bp, w * lam]
        else:
            rows[j] = [-ap[0], -ap[1], -bp, w * (-lam)]
        emit("G1", row=j, mu=str(F(1) / abs(lam)))

    def dupe_sweep():
        # DUPE: merge identical crossing forms (weights (wi+wj, 0));
        # KM: delete zero-weight rows created by merges.
        by_form = {}
        for j in range(len(rows)):
            if roles[j] != "crossing":
                continue
            k = (rows[j][0], rows[j][1], rows[j][2])
            if k in by_form:
                i = by_form[k]
                rows[i][3] = rows[i][3] + rows[j][3]
                rows[j][3] = F(0)
                emit("DUPE", rows=(i, j))
            else:
                by_form[k] = j
        for j in range(len(rows) - 1, -1, -1):
            if rows[j][3] == 0:
                del rows[j]
                del roles[j]
                emit("KM", row=j)

    # Phase 5
    dupe_sweep()

    # Phase 6: OR -- flip every remaining -t crossing row to +t,
    # channel += w * (old form), immediate re-realization.
    # Collect first, then locate by form (realize() may delete the
    # carrier row and shift indices mid-loop).
    todo = []
    for r, role in zip(rows, roles):
        if role != "crossing":
            continue
        (ap, bp), lam = e10.primitive_t(r[0], r[1], r[2])
        if lam < 0:
            todo.append((r[0], r[1], r[2], r[3]))
    for (a1, a2, beta, w) in todo:
        j = next(i for i in range(len(rows))
                 if roles[i] == "crossing"
                 and (rows[i][0], rows[i][1], rows[i][2]) == (a1, a2, beta))
        chan[0] += w * a1
        chan[1] += w * a2
        chan[2] += w * beta
        rows[j] = [-a1, -a2, -beta, w]
        realize()
        emit("OR", old_form=(a1, a2, beta), chan=list(chan), C=Cbox[0])

    # Phase 7
    dupe_sweep()

    # Phase 8: PERM -- sort to the canonical order
    order = sorted(range(len(rows)),
                   key=lambda j: ((rows[j][0], rows[j][1]), rows[j][2], rows[j][3]))
    if order != list(range(len(rows))):
        rows[:] = [rows[j] for j in order]
        roles[:] = [roles[j] for j in order]
        emit("PERM", order=order)

    endpoint = (tuple(((r[0], r[1]), r[2], r[3]) for r in rows), Cbox[0])
    key_ref = e10.net_key(net)
    cf = e10.canonical_form(key_ref)
    flags["canonical_reached"] = (endpoint == cf)

    # minimized extension: OR-flip the deterministic subset S of
    # exp-010's minimized_form (derived by primitive-key matching),
    # channel += J*t per flip; final PERM to the minimized order.
    if mode == "minimized":
        mf = e10.minimized_form(key_ref)
        if not flags["canonical_reached"]:
            return moves, states, endpoint, flags  # flagged upstream
        if mf != cf:
            def prim_key(u):
                (ap, bp), lam = e10.primitive_t(u[0][0], u[0][1], u[1])
                return (ap, bp, u[2])
            mf_by_pk = {prim_key(u): u for u in mf[0]}
            for u in cf[0]:
                mu = mf_by_pk.get(prim_key(u))
                if mu is None:
                    continue  # the carrier: vanishes via the flips
                (ap2, bp2), lam2 = e10.primitive_t(mu[0][0], mu[0][1], mu[1])
                if lam2 >= 0:
                    continue  # not flipped in mf
                fj = next(i for i in range(len(rows))
                          if roles[i] == "crossing"
                          and (rows[i][0], rows[i][1], rows[i][2]) == (u[0][0], u[0][1], u[1]))
                w = rows[fj][3]
                chan[0] += w * rows[fj][0]
                chan[1] += w * rows[fj][1]
                chan[2] += w * rows[fj][2]
                rows[fj] = [-rows[fj][0], -rows[fj][1], -rows[fj][2], w]
                realize()
                emit("OR", ext=True, old_form=(u[0][0], u[0][1], u[1]),
                     chan=list(chan), C=Cbox[0])
            order = sorted(range(len(rows)),
                           key=lambda j: ((rows[j][0], rows[j][1]), rows[j][2], rows[j][3]))
            if order != list(range(len(rows))):
                rows[:] = [rows[j] for j in order]
                roles[:] = [roles[j] for j in order]
                emit("PERM", order=order)
            endpoint = (tuple(((r[0], r[1]), r[2], r[3]) for r in rows), Cbox[0])
            flags["extended"] = True
        flags["minimized_reached"] = (endpoint == mf)

    return moves, states, endpoint, flags


# --------------------------------------------------------------- main --
def shallow(unit_list, C):
    A = [[u[0][0], u[0][1]] for u in unit_list]
    b = [u[1] for u in unit_list]
    Wv = [u[2] for u in unit_list]
    return rp.Net([2, len(unit_list), 1], [(A, b), ([Wv], [C])])


def main():
    t0 = time.time()
    rng = random.Random(321)
    nets, _sigs = e10.grid_nets()

    # S-0: chain_key mirrors e10.net_key
    s0_bad = []
    for idx, net in enumerate(nets):
        rows, C = rows_of_net(net)
        if chain_key(rows, C) != e10.net_key(net):
            s0_bad.append(idx)
    s0_pass = not s0_bad
    results = {"S0_key_mirror": {"pass": s0_pass, "n": len(nets),
                                 "bad": s0_bad[:5]}}

    if s0_pass:
        # P-A / P-B (canonical) and P-A / P-B' (minimized) over grid
        keys = [e10.net_key(n) for n in nets]
        pa_bad, pb_bad, pbm_bad = [], [], []
        census = Counter()
        ext_census = Counter()
        lengths = []
        width_gain = Counter()
        example_chains = {}
        for idx, net in enumerate(nets):
            key = keys[idx]
            moves, states, endpoint, flags = extract_chain(net, "canonical")
            for si, st in enumerate(states):
                if chain_key(*st) != key:
                    pa_bad.append((idx, "canonical", si))
                    break
            if not flags["canonical_reached"]:
                pb_bad.append(idx)
            for m in moves:
                census[m["move"]] += 1
            lengths.append(len(moves))
            width_gain[max(len(s[0]) for s in states) - len(states[0][0])] += 1
            if idx < 10:
                example_chains[idx] = [m["move"] for m in moves]

            moves2, states2, endpoint2, flags2 = extract_chain(net, "minimized")
            for si, st in enumerate(states2):
                if chain_key(*st) != key:
                    pa_bad.append((idx, "minimized", si))
                    break
            if not flags2.get("minimized_reached", False):
                pbm_bad.append(idx)
            for m in moves2[len(moves):]:
                ext_census[m["move"]] += 1

        results["PA_step_soundness"] = {
            "steps_checked": "all states, both modes",
            "n_bad": len(pa_bad), "bad": [tuple(map(str, b)) for b in pa_bad[:10]]}
        results["PB_endpoint_canonical"] = {
            "pass": not pb_bad, "n": len(nets), "bad": pb_bad[:10]}
        results["PBm_endpoint_minimized"] = {
            "pass": not pbm_bad, "n": len(nets), "bad": pbm_bad[:10]}

        # P-D: census vs pre-registered counts
        census_pred = {"D1": 656, "OR": 2560, "DUPE": 192, "KM": 64,
                       "RAk": 328, "G1": 0}
        census_cmp = {k: {"predicted": census_pred[k], "actual": census.get(k, 0),
                          "match": census.get(k, 0) == census_pred[k]}
                      for k in census_pred}
        census_cmp["PERM"] = {"predicted": "report", "actual": census.get("PERM", 0)}
        results["PD_census"] = {
            "canonical_mode": census_cmp,
            "total_moves": sum(census.values()),
            "length_max": max(lengths), "length_mean": sum(lengths) / len(lengths),
            "length_dist": dict(Counter(lengths)),
            "width_gain_dist": {str(k): v for k, v in sorted(width_gain.items())},
            "minimized_extension_census": dict(ext_census),
            "example_grid_chains": example_chains,
        }

        # P-E: box-completeness certificates -- replay chain(a) +
        # reversed chain(b) for same-key pairs (capped 30/class).
        by_key = {}
        for idx, k in enumerate(keys):
            by_key.setdefault(k, []).append(idx)
        pair_total, pair_bad, classes_covered = 0, [], 0
        for k, members in by_key.items():
            if len(members) < 2:
                continue
            classes_covered += 1
            if len(members) <= 12:
                pairs = [(members[a], members[b])
                         for a in range(len(members)) for b in range(a + 1, len(members))]
            else:
                pairs, seen = [], set()
                while len(pairs) < 30:
                    a, b = rng.sample(members, 2)
                    pk2 = (min(a, b), max(a, b))
                    if pk2 not in seen:
                        seen.add(pk2)
                        pairs.append(pk2)
            for a, b in pairs:
                _, sa, _, fa = extract_chain(nets[a], "canonical")
                _, sb, _, fb = extract_chain(nets[b], "canonical")
                if not (fa["canonical_reached"] and fb["canonical_reached"]):
                    pair_bad.append((a, b, "endpoint"))
                    continue
                comp = list(sa) + list(reversed(sb))[1:]
                ok = all(chain_key(*st) == keys[a] for st in comp)
                ok = ok and comp[0] == sa[0] and comp[-1] == sb[0]
                pair_total += 1
                if not ok:
                    pair_bad.append((a, b, "replay"))
        results["PE_completeness_certificates"] = {
            "classes_with_ge2_members": classes_covered,
            "pairs_replayed_end_to_end": pair_total,
            "n_bad": len(pair_bad), "bad": [tuple(map(str, x)) for x in pair_bad[:10]]}

    # ---------------- hand instances (P-C) ----------------
    theta1 = shallow([((1, 0), F(0), F(1)), ((-1, 0), F(0), F(-1)), ((0, 1), F(0), F(1))], F(0))
    theta2 = shallow([((0, -1), F(0), F(1)), ((1, 1), F(0), F(1)), ((-1, -1), F(0), F(-1))], F(0))
    x1_inbox = shallow([((1, 0), F(0), F(1)), ((-1, 0), F(0), F(-1))], F(0))
    x1_left = shallow([((1, 0), F(3), F(1))], F(-3))
    x1_right = shallow([((-1, 0), F(3), F(-1))], F(3))
    two_kink = shallow([((1, 0), F(0), F(1)), ((0, 1), F(0), F(1))], F(0))
    zero_dead = shallow([((1, 0), F(-3), F(1)), ((0, -1), F(-3), F(1))], F(0))
    scaled_pair = shallow([((2, 0), F(0), F(1)), ((-2, 0), F(0), F(-1))], F(0))
    constant_unit = shallow([((0, 0), F(5), F(3))], F(7))
    kpaa = shallow([((1, 0), F(0), F(1)), ((-1, 0), F(3), F(1))], F(0))
    flip_absorb = shallow([((1, 0), F(0), F(1)), ((0, -1), F(0), F(1))], F(0))

    hand_expect = {
        "theta1": ["OR", "DUPE", "KM", "KM"],
        "theta2": ["OR", "OR", "DUPE", "KM", "KM"],
        "x1_inbox": ["OR", "DUPE", "KM", "KM"],
        "x1_left": [],
        "x1_right": ["RAk"],
        "two_kink": ["PERM"],
        "zero_dead": ["D1", "D1"],
        "scaled_pair": ["G1", "G1", "OR", "DUPE", "KM", "KM"],
        "constant_unit": ["RAk"],
    }
    hand_expect_min = {
        "kpaa": ["PERM", "OR"],
        "flip_absorb": ["OR", "PERM", "OR"],
    }
    hand_nets = {"theta1": theta1, "theta2": theta2, "x1_inbox": x1_inbox,
                 "x1_left": x1_left, "x1_right": x1_right, "two_kink": two_kink,
                 "zero_dead": zero_dead, "scaled_pair": scaled_pair,
                 "constant_unit": constant_unit, "kpaa": kpaa,
                 "flip_absorb": flip_absorb}

    hand_res = {}
    all_hand_ok = True
    for name, net in hand_nets.items():
        key = e10.net_key(net)
        moves, states, endpoint, flags = extract_chain(net, "canonical")
        names = [m["move"] for m in moves]
        ok_steps = all(chain_key(*st) == key for st in states)
        ok_end = flags["canonical_reached"]
        expect = hand_expect.get(name)
        exp_ok = (expect is None) or (names == expect)
        rec = {"moves": names,
               "expected": expect,
               "steps_sound": ok_steps, "endpoint_ok": ok_end,
               "expected_moves_ok": exp_ok,
               "endpoint": str(endpoint)}
        if name in hand_expect_min or name in hand_expect:
            moves2, states2, endpoint2, flags2 = extract_chain(net, "minimized")
            names2 = [m["move"] for m in moves2]
            ok_steps2 = all(chain_key(*st) == key for st in states2)
            ok_end2 = flags2.get("minimized_reached", False)
            exp2 = hand_expect_min.get(name)
            exp_ok2 = (exp2 is None) or (names2 == exp2)
            rec["moves_min"] = names2
            rec["expected_min"] = exp2
            rec["steps_sound_min"] = ok_steps2
            rec["endpoint_ok_min"] = ok_end2
            rec["expected_moves_ok_min"] = exp_ok2
            if not (ok_steps2 and ok_end2 and exp_ok2):
                all_hand_ok = False
            if exp2 is not None:
                rec["chain_min_detail"] = [
                    {"move": m["move"], **{k: str(v) for k, v in m.items() if k != "move"}}
                    for m in moves2]
                rec["states_min"] = [str(s) for s in states2]
        if not (ok_steps and ok_end and exp_ok):
            all_hand_ok = False
        rec["chain_detail"] = [
            {"move": m["move"], **{k: str(v) for k, v in m.items() if k != "move"}}
            for m in moves]
        rec["states"] = [str(s) for s in states]
        hand_res[name] = rec
    results["PC_hand_instances"] = {"all_ok": all_hand_ok, "instances": hand_res}

    # theta1 -> theta2 composite (the exp-006 rigidity pair, connected)
    m1, s1, e1, f1 = extract_chain(theta1, "canonical")
    m2, s2, e2, f2 = extract_chain(theta2, "canonical")
    comp = list(s1) + list(reversed(s2))[1:]
    comp_ok = all(chain_key(*st) == chain_key(*s1[0]) for st in comp)
    comp_end = comp[-1] == s2[0]
    results["E_pair_composite"] = {
        "n_moves": (len(s1) - 1) + (len(s2) - 1),
        "theta1_chain": [m["move"] for m in m1],
        "theta2_chain": [m["move"] for m in m2],
        "all_states_equiv_B": comp_ok,
        "endpoint_bitexact_theta2": comp_end,
        "states": [str(s) for s in comp],
    }

    results["PF_cost"] = {"wall_seconds": round(time.time() - t0, 1),
                          "arithmetic": "fractions.Fraction (exact), no sampling"}

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f2:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "results": results}, f2, indent=1, default=str)
    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
