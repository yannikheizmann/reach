#!/usr/bin/env python3
"""M007 §6 (necessity/"where live"): certificate LIVENESS probe, run-1.

The necessity direction of the wall law: walls ⊆ Λ is PROVED
(Theorem 1); the open question is WHERE a Λ-certificate actually
hosts a wall ("liveness"). Candidate criterion (first cut,
registered here BEFORE the run):

  A certificate at θ₀ is LIVE iff it corresponds to a region
  quantity that is non-constant across θ₀:
  - conc (mask M, triple): the concurrency point p lies in the
    CLOSURE of M's region at θ₀ (all of M's constraints
    satisfied non-strictly at p) AND M's region dim is
    non-constant at θ₀ (dims at θ₀±ε vs θ₀ differ);
  - pair / zero (mask M): M's region dim is non-constant at θ₀;
  - term (merge group g): g's FD-membership/equality structure
    is non-constant at θ₀.

  Region dim: parent mask ("P", s) -> machinery dims1[s]; path
  mask ("T", s, t) -> machinery paths[(s,t)] (absent = None).
  ε default 1/4, chosen so (θ₀−ε, θ₀+ε) crosses no other event
  on the line; L-C's isolated points ±1/4 use ε = 1/8 (their
  1/4-neighborhood touches the wall at 0).

REGISTERED PREDICTIONS (before run-1):
  Liv-1 (HARD): every one of the 22 run-3 walls hosts ≥ 1 live
    certificate. (Failure would be a major finding: an
    enumeration or criterion gap in Theorem 1's machinery.)
  Liv-2 (HARD): none of the 3 shadows / 12 isolated shadowed
    Λ-points hosts ANY live certificate (their classes are
    constant, so all liveness quantities are constant; the
    check verifies the liveness computation end-to-end).
  Soft (data, no gate): per-wall live-type sets, expected —
    L-P walls {−4,−2,0,2,4} and L-B walls {−4,4,6}: conc;
    blooms (L-C 0, L-D 0, L-E 0, L-F 0, L-G 0, L-I 0):
    zero+pair; dupes in (+,+) (L-E 1, L-F 1, L-I 1/2): pair
    (+term); coincidences ν₂=ν₁−1 / p01≡0 (L-E 2, L-F −1,
    L-G −2, L-I −1, L-I −1/2): term. NOTE: L-E wall 1 is the
    intersection of the bloom ν₂=0 and the coincidence
    ν₂=ν₁−1 (1−1=0): expected zero+pair+term. L-E wall 1's
    shadow-neighborhood note: the off-diagonal dupe at x=1/2
    is a SHADOW (dead-unit family: the (+,+) dupe law is for
    live parents), expected NO live certs there.

Exact Fractions; CPU-only. Output preserved verbatim.
"""
import importlib.util
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "v3", os.path.join(HERE, "m007_certificate_scanner_v3.py"))
S = importlib.util.module_from_spec(spec)
sys.modules["v3"] = S
spec.loader.exec_module(S)  # also loads exp-022 probe machinery (no main)

L = S.L
BOXD = dict(S.BOX and [(fid, (f, sg)) for (fid, f, sg) in S.BOX])


def val(form, p):
    return form[0] * p[0] + form[1] * p[1] + form[2]


def mask_entries(net, mask):
    """(fid -> (form, sigma)) for the mask's full constraint list."""
    n1, n2 = net.sizes[1], net.sizes[2]
    rows0, b0 = net.layers[0]
    rows1, b1 = net.layers[1]
    u = [(rows0[i][0], rows0[i][1], b0[i]) for i in range(n1)]
    s = mask[1]
    out = {}
    for i in range(n1):
        out["u%d" % i] = (u[i], F(1) if s[i] else F(-1))
    for (fid, f, sg) in S.BOX:
        out[fid] = (f, sg)
    if mask[0] == "T":
        t = mask[2]
        for j in range(n2):
            f = (F(0), F(0), b1[j])
            for i in range(n1):
                if s[i]:
                    f = S.addf(f, S.scale(rows1[j][i], u[i]))
            out["z%d" % j] = (f, F(1) if t[j] else F(-1))
    return out


def mask_dim(st, mask):
    if mask[0] == "P":
        return st["dims1"][mask[1]]
    return st["paths"].get((mask[1], mask[2]), None)


def in_closure(entries, p):
    return all(sg * val(f, p) >= 0 for (f, sg) in entries.values())


def conc_point(forms):
    for i in range(3):
        for j in range(i + 1, 3):
            g, h = forms[i], forms[j]
            det = g[0] * h[1] - g[1] * h[0]
            if det != 0:
                x = (g[1] * h[2] - g[2] * h[1]) / det
                y = (g[2] * h[0] - g[0] * h[2]) / det
                return (x, y)
    return None


def g_state(st, g):
    """g-restricted FD/equality structure (comparable across θ)."""
    classes = {}
    absent = []
    for p in sorted(g):
        if p in st["fd"]:
            classes.setdefault(st["terms"][p], []).append(p)
        else:
            absent.append(p)
    return (tuple(sorted(tuple(sorted(v)) for v in classes.values())),
            tuple(absent))


def probe_event(name, builder, theta, eps, cache):
    def st_at(q):
        k = (name, q)
        if k not in cache:
            cache[k] = L.structure(builder(q))
        return cache[k]

    net = builder(theta)
    certs, _, ok = S.certificates(net)
    if not ok:
        print("   !! SELF-CHECK MISMATCH at", name, theta)
    st_m, st_0, st_p = (st_at(theta - eps), st_at(theta),
                        st_at(theta + eps))

    live = {"zero": [], "pair": [], "conc": [], "term": []}
    n_conc_in_cl = 0
    n_conc_dimchg = 0
    for c in certs:
        kind = c[0]
        if kind in ("zero", "pair"):
            mask = c[1]
            if (mask_dim(st_m, mask) != mask_dim(st_0, mask)
                    or mask_dim(st_p, mask) != mask_dim(st_0, mask)):
                live[kind].append(c)
        elif kind == "conc":
            mask, ids = c[1], c[2]
            entries = mask_entries(net, mask)
            forms = [entries[i][0] for i in ids]
            p = conc_point(forms)
            incl = p is not None and in_closure(entries, p)
            dimchg = (mask_dim(st_m, mask) != mask_dim(st_0, mask)
                      or mask_dim(st_p, mask) != mask_dim(st_0, mask))
            if incl:
                n_conc_in_cl += 1
            if dimchg:
                n_conc_dimchg += 1
            if incl and dimchg:
                live[kind].append(c)
        else:  # term
            g = c[1]
            if (g_state(st_m, g) != g_state(st_0, g)
                    or g_state(st_p, g) != g_state(st_0, g)):
                live[kind].append(c)
    return live, len(certs), n_conc_in_cl, n_conc_dimchg


def main():
    lines = [
        ("L-P", lambda c: S.net_conc(c), {
            "wall": [F(-4), F(-2), F(0), F(2), F(4)],
            "shadow": [], "isolated": []}, {}),
        ("L-B", lambda d: S.net_gen_units((1, 1), (1, -1), d, 0, F(3, 2)), {
            "wall": [F(-4), F(4), F(6)],
            "shadow": [F(-6)], "isolated": [F(0)]}, {}),
        ("L-C", lambda v: S.net_gen_units((1, 1), (1, -1), -1, 0, v), {
            "wall": [F(0)], "shadow": [],
            "isolated": [F(-1, 4), F(1, 4)]},
         {F(-1, 4): F(1, 8), F(1, 4): F(1, 8)}),
        ("L-D", lambda v: S.net_nodupe(v, v, -3), {
            "wall": [F(0)], "shadow": [],
            "isolated": [F(-1, 2), F(1, 2)]}, {}),
        ("L-E", lambda x: S.net_nodupe(x, 1 - x, -3), {
            "wall": [F(0), F(1), F(2)], "shadow": [F(1, 2)],
            "isolated": [F(-3, 2), F(-1, 2), F(3, 2), F(5, 2)]}, {}),
        ("L-F", lambda v: S.net_nodupe(1, v, 0), {
            "wall": [F(-1), F(0), F(1)], "shadow": [],
            "isolated": []}, {}),
        ("L-G", lambda v: S.net_nodupe(-1, v, 0), {
            "wall": [F(-2), F(0)], "shadow": [F(-1)],
            "isolated": [F(1)]}, {}),
        ("L-I", lambda v: S.net_nodupe(F(1, 2), v, 0), {
            "wall": [F(-1), F(-1, 2), F(0), F(1, 2)], "shadow": [],
            "isolated": [F(1)]}, {}),
    ]

    cache = {}
    fails = []
    total = {"wall": 0, "shadow": 0, "isolated": 0}
    for (name, builder, events, eps_ov) in lines:
        print(f"\n== {name}")
        for kind in ("wall", "shadow", "isolated"):
            for th in events[kind]:
                eps = eps_ov.get(th, F(1, 4))
                live, ncert, ncl, ndim = probe_event(
                    name, builder, th, eps, cache)
                total[kind] += 1
                types = sorted(t for t in live if live[t])
                if kind == "wall":
                    good = bool(types)
                else:
                    good = not types
                print(f"   {kind} {th}: certs={ncert}, live types="
                      f"{types} (conc-in-closure={ncl}, "
                      f"conc-at-dim-changing-mask={ndim}) -> "
                      f"{'PASS' if good else 'FAIL'}")
                for t in ("zero", "pair", "conc", "term"):
                    if live[t]:
                        print(f"      live {t} e.g. "
                              f"{sorted(live[t], key=str)[0]}")
                if not good:
                    fails.append(f"{name} {kind} {th}: live={types}")

    print(f"\n== events probed: {total}")
    print(f"RESULT: {'ALL PASS' if not fails else 'FAIL: ' + str(fails)}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
