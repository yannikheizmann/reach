"""λ71 S3 — adversarial examination of the E4 adjudication, wall-only
semantics, calm counts.  Remit items (iii), (iv), (v).

Checks:
 A. (iv)  w=0 wall-only key semantics, 30/30: canon(0) != canon(+-eps)
    AND canon(-eps) == canon(+eps).
 B. (iii) anti-rescue boundary: 0-vs-+eps and 0-vs--eps mechs contain
    ONLY certified-box parts (presence/survP/survQ/big_glob) — my own
    classifier; full part inventory at 0 across all 30 nets.
 C. (iii) mechanism evidence: M(0) vs M(+-eps) (certified-box blow-up),
    30/30; superset law (at-0 surviving sets subset of at-+-eps sets,
    per parent per side) on ALL 30 nets, not just the 7 failing.
 D. (iii) map breadth: which surv parts ever change at 0 (is 'surv of
    ANY parent' broader than the phenomenon?); and no non-zero-interval
    mech ever contains a surv part (corrected map adds attachment ONLY
    at E4-tagged walls = w=0).
 E. (iv) side-wall at-key convention: at every side-type wall,
    canon(w) == one of canon(w-eps), canon(w+eps)?  (exp-034 'equals a
    side' convention check; contrast with wall-only at 0.)
 F. (v)  true calm counts (580/752) recomputed; hidden-wall check:
    every non-calm predicted in-range event lies strictly inside a
    grid jump interval (else a wall hides in a calm interval).
 G. (v)  E2'/E2'' calmness probes: synthetic b10=0 nets (no E4
    predicted at 0): is w=0 still a wall, and which parts change?
"""
import json
from fractions import Fraction as F
import sys
sys.path.insert(0, "/Users/yannikheizmann/github/research/audits/scratch-l71")
from common import fc1, r35, fb, canon_at_w, raw_at_w, net_at_w, EPS

HERE = "/Users/yannikheizmann/github/research/experiments/exp-035-w11-wall-carrier"


def is_cert_part(m):
    if m.endswith(".cells") or m.startswith("small_glob"):
        return False
    if m.startswith("big_glob"):
        return True
    return ("presence" in m) or (".survP" in m) or (".survQ" in m)


def main():
    res = json.load(open(HERE + "/results-e035.json"))
    print("== A/B/C/D: at-w=0 structure, all 30 nets ==")
    wall_only = sides_eq = cert_only = blow = 0
    superset_ok = 0
    part_inventory = {}
    surv_changed = {}
    for netk in range(1, 31):
        net, _ = fc1.random_net(netk)
        k0 = raw_at_w(net, F(0))
        km = fb.canonical(k0)
        kpn = raw_at_w(net, -EPS)
        kpp = raw_at_w(net, EPS)
        kn, kp = fb.canonical(kpn), fb.canonical(kpp)
        if kn == kp:
            sides_eq += 1
        if km != kn and km != kp:
            wall_only += 1
        meps, _ = fb.diff_parts(k0, kpp)
        mmeps, _ = fb.diff_parts(k0, kpn)
        allm = set(meps) | set(mmeps)
        for m in allm:
            part_inventory[m] = part_inventory.get(m, 0) + 1
        if all(is_cert_part(m) for m in allm):
            cert_only += 1
        else:
            print(f"  k={netk}: NON-certified parts at 0: {allm}")
        # blow-up
        if k0["M"] < kpn["M"] and k0["M"] < kpp["M"]:
            blow += 1
        # superset law, every parent, both sides, both eps
        ok = True
        for s in k0["per"]:
            if s not in kpp["per"]:
                ok = False
                continue
            for g in ("survP", "survQ"):
                v0 = set(map(str, k0["per"][s][g]))
                vp = set(map(str, kpp["per"][s][g]))
                vn = set(map(str, kpn["per"][s][g]))
                if not (v0 <= vp and v0 <= vn):
                    ok = False
                    print(f"  k={netk} s={s} {g}: SUPERSET VIOLATION")
        superset_ok += ok
        # which surv parts change at 0
        ch = set()
        for m in meps:
            if ".surv" in m:
                ch.add(m)
        if ch:
            surv_changed[netk] = sorted(ch)
    print(f"  A: canon(-eps)==canon(+eps): {sides_eq}/30; "
          f"wall-only (canon(0) != both): {wall_only}/30")
    print(f"  B: 0-vs-eps mechs certified-box-only: {cert_only}/30")
    print(f"  C: M(0) < M(+-eps) (blow-up): {blow}/30; "
          f"superset law all nets: {superset_ok}/30")
    print(f"  B: part inventory at 0 (part: #nets): "
          f"{sorted(part_inventory.items())}")
    print(f"  D: surv parts changing at 0, per net: {surv_changed}")
    print(f"  C: example M values k=30: M(0)={raw_at_w(fc1.random_net(30)[0], F(0))['M']}, "
          f"M(eps)={raw_at_w(fc1.random_net(30)[0], EPS)['M']}")

    print("\n== D: surv parts in mechs of intervals NOT adjacent to 0 ==")
    bad = []
    for netk in range(1, 31):
        for jr in res["nets"][str(netk)]["jumps"]:
            a, b = F(jr["interval"][0]), F(jr["interval"][1])
            if not (a <= 0 <= b):
                for m in jr["mech"]:
                    if ".surv" in m:
                        bad.append((netk, jr["interval"], m))
    print(f"  surv mech parts outside 0-intervals: {bad}")

    print("\n== E: side-wall at-key convention (exp-034 datum) ==")
    side_eq_side = side_total = 0
    for netk in range(1, 31):
        net, _ = fc1.random_net(netk)
        for jr in res["nets"][str(netk)]["jumps"]:
            for wrec in jr["walls"]:
                if "side" not in wrec:
                    continue
                v = F(wrec[0])
                km = canon_at_w(net, v)
                kn = canon_at_w(net, v - EPS)
                kp = canon_at_w(net, v + EPS)
                side_total += 1
                if km == kn or km == kp:
                    side_eq_side += 1
                else:
                    print(f"  k={netk} v={v}: side wall, at-key equals "
                          f"NEITHER side")
    print(f"  side walls where canon(w) equals a side: "
          f"{side_eq_side}/{side_total}")

    print("\n== F: true calm counts + hidden-wall check ==")
    true_calm = n_ev = 0
    noncalm_outside = []
    for netk in range(1, 31):
        net, _ = fc1.random_net(netk)
        evmap = r35.predicted_events(net)
        jump_iv = [(F(jr["interval"][0]), F(jr["interval"][1]))
                   for jr in res["nets"][str(netk)]["jumps"]]
        for v, tags in evmap.items():
            if abs(v) > 6:
                continue
            n_ev += 1
            km = canon_at_w(net, v)
            kn = canon_at_w(net, v - EPS)
            kp = canon_at_w(net, v + EPS)
            if not ((kn != kp) or (km != kn and km != kp)):
                true_calm += 1
            else:
                if not any(a < v < b for a, b in jump_iv):
                    noncalm_outside.append((netk, str(v)))
    print(f"  true calm: {true_calm}/{n_ev} (registered recomputation: "
          f"580/752)")
    print(f"  non-calm predicted events OUTSIDE jump intervals: "
          f"{noncalm_outside}")

    print("\n== G: E2'/E2'' calmness synthetic probes (b10 := 0) ==")
    for variant, b2zero in (("b10=0", False), ("b10=0,b2=0", True)):
        net, _ = fc1.random_net(1)
        W1, b1 = net.layers[0]
        W2, b2 = net.layers[1]
        nb2 = [F(0), F(0)] if b2zero else list(b2)
        net0 = fc1.rp.Net(net.sizes, [
            ([[F(1), F(0)], [F(0), F(1)]], [F(0), b1[1]]),
            (W2, nb2), net.layers[2]])
        k0 = raw_at_w(net0, F(0))
        kpp, kpn = raw_at_w(net0, EPS), raw_at_w(net0, -EPS)
        mech, _ = fb.diff_parts(k0, kpp)
        print(f"  {variant}: canon(0)==canon(eps)? "
              f"{fb.canonical(k0) == fb.canonical(kpp)}; "
              f"canon(-eps)==canon(eps)? "
              f"{fb.canonical(kpn) == fb.canonical(kpp)}; "
              f"M(0)={k0['M']}, M(eps)={kpp['M']}; mech={mech}")
        print(f"    predicted events at 0 for this probe: "
              f"{sorted(r35.predicted_events(net0).get(F(0), []))}")


if __name__ == "__main__":
    main()
