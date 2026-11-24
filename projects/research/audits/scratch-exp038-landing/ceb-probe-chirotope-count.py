#!/usr/bin/env python3
"""CE-B PROBE (preregistered 2026-11-21, orchestrator first-hand):
chirotope counting on banked/derived exact wall arrangements.

CE-B(e) as registered by the creative scout: for the frozen nets,
compute the chirotope of each net's wall arrangement from exact
rational wall-line coordinates (signs of 3x3 determinants of
homogeneous line reps); dedupe by isomorphism; obtain N_net(W);
compare against stretchable counts at the same element counts.
FALSIFIER (fires = CE-B dies): N_net(W) equals or trivially tracks
the stretchable count at EVERY observed W — small architectures
already realize every small stretchable type.

SCOPE (honest, decided before running): the scout's "10,000-net
ensemble" pass is minutes-to-tens-of-minutes compute — NOT
sanctioned light work while exp-038b grinds; it is the post-landing
follow-up. This probe runs the seconds-scale half: the 28-net
census (walls derived exactly via reps.build, the exp-038 machinery
VERBATIM) + the banked 419-net exp-027 universe (wall triples in
results.json). The decisive W=8 dominance argument needs only these.

PREDICTIONS (pinned BEFORE measurement):
  P1: [2,2,2,1] wall geometry is architecturally constrained
     (identity-W1 axis-aligned level-1 walls; level-2 creases bent
     at those walls with restricted slope structure), so the census
     cohort realizes only a FEW chirotope classes per W: N_net(W)
     << N_stretchable(W) at every W >= 4. The falsifier will NOT
     fire; CE-B's strictness claim survives its cheapest probe.
  P2: at W=8, N_net(8) <= 28 trivially (28 census nets total, plus
     1 exp-027 net), while stretchable arrangements of 8 lines
     include at least the simple-arrangement classes (literature:
     ~135 non-isomorphic simple arrangements of 8 pseudolines, all
     stretchable since non-realizable rank-3 OMs need >= 9
     elements; exact constant flagged for verification at
     promotion time — the conclusion is robust to any value > 28).
     Equality at every W is therefore IMPOSSIBLE at W=8.

METHOD:
  - Wall rep canonicalization: each line (a,b,c) scaled by a
    positive rational so its first nonzero coordinate is +1
    (deterministic; removes positive-scale freedom; the projective
    +/- is resolved the same way for every net).
  - chirotope chi(ijk) = sign(det[v_i; v_j; v_k]) on canonical
    reps, i<j<k; well-defined given the line set.
  - isomorphism canonical key: min over all permutations pi of the
    chi-tuple, and also over its global negation (mirror); plus,
    for W<3 and for parallel/coincident structure generally, the
    pairwise-det zero-pattern is folded into the key (two
    proportional lines make every triple containing both zero —
    already captured by chi, but W<3 needs the pair data).
  - Stretchable W=4 side: hand-enumerated structural types with
    explicit exact coordinates (general position; one triple; all
    concurrent; 4 parallel; 3+1 parallel; 2+2; 2 parallel + 2
    crossing; triple + parallel-to-member; coincident pair + 2
    general; coincident pair + parallel pair; mixed). Distinct
    canonical keys among these = a rigorous LOWER BOUND on
    N_stretchable(4).
"""
import importlib.util
import itertools
import json
import os
from fractions import Fraction as F

E037 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-037-k3full-library-census")
EXP = "/Users/yannikheizmann/github/research/experiments"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m

r37 = _load("r37", os.path.join(E037, "run_exp037.py"))
fc1 = r37.fc1
reps = fc1.reps

NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30,
        7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29,
        1, 4, 25]

# ---------------- chirotope machinery ----------------

def canon_line(w):
    """(a,b,c) Fractions -> canonical rep: first nonzero coord = +1."""
    for x in w:
        if x != 0:
            return tuple(y / x for y in w)
    return tuple(w)  # (0,0,0) impossible for a wall

def chi_map(walls):
    """chi[(i,j,k)] = sign det, on canonical reps; also pair dets."""
    n = len(walls)
    vs = [canon_line(w) for w in walls]
    chi = {}
    for i, j, k in itertools.combinations(range(n), 3):
        d = (vs[i][0] * (vs[j][1] * vs[k][2] - vs[j][2] * vs[k][1])
             - vs[i][1] * (vs[j][0] * vs[k][2] - vs[j][2] * vs[k][0])
             + vs[i][2] * (vs[j][0] * vs[k][1] - vs[j][1] * vs[k][0]))
        chi[(i, j, k)] = (d > 0) - (d < 0)
    pairs = {}
    for i, j in itertools.combinations(range(n), 2):
        d = vs[i][0] * vs[j][1] - vs[i][1] * vs[j][0]
        coincident = (d == 0 and vs[i] == vs[j])
        pairs[(i, j)] = 0 if coincident else ((d > 0) - (d < 0))
    return chi, pairs

def canon_key(walls):
    """Isomorphism-canonical key: min over permutations and mirror."""
    n = len(walls)
    chi, pairs = chi_map(walls)
    triples = list(itertools.combinations(range(n), 3))
    pairlist = list(itertools.combinations(range(n), 2))
    best = None
    for pi in itertools.permutations(range(n)):
        for flip in (False, True):
            t = tuple(-chi[tuple(sorted(pi[i] for i in tri))]
                      if flip else chi[tuple(sorted(pi[i] for i in tri))]
                      for tri in triples)
            p = tuple(-pairs[tuple(sorted(pi[i] for i in pr))]
                      if flip else pairs[tuple(sorted(pi[i] for i in pr))]
                      for pr in pairlist)
            key = (t, p)
            if best is None or key < best:
                best = key
    return best

# ---------------- collect arrangements ----------------

arrs = []  # (universe, name, W, walls)

# census 28 nets: walls via VERBATIM exp-038 machinery
for k in NETS:
    net, _ = fc1.random_net(k)
    rep = reps.build(net)
    walls = [tuple(F(x) for x in w) for w in rep["region"]["walls"]]
    arrs.append(("census", f"rand{k}", len(walls), walls))
print("census nets done:", len(arrs), flush=True)

# exp-027 universe: banked wall triples
d27 = json.load(open(os.path.join(
    EXP, "exp-027-reduced-wall-dags", "results.json")))
for r in d27:
    walls = [tuple(F(x) for x in w) for w in r["walls"]]
    arrs.append(("e027", r["name"], len(walls), walls))
print("total arrangements:", len(arrs), flush=True)

# ---------------- N_net(W) ----------------

classes = {}  # W -> set of canon keys
members = {}  # (W, key) -> [names]
for uni, name, W, walls in arrs:
    key = canon_key(walls)
    classes.setdefault(W, set()).add(key)
    members.setdefault((W, key), []).append(f"{uni}:{name}")

print("\n===== N_net(W) per universe-cohort (combined) =====")
for W in sorted(classes):
    print(f"W={W}: {len(classes[W])} distinct chirotope classes "
          f"({sum(1 for u,n,w,wl in arrs if w==W)} nets)")
by_uni = {}
for uni, name, W, walls in arrs:
    by_uni.setdefault((uni, W), set()).add(canon_key(walls))
print("\nper-universe breakdown:")
for (uni, W) in sorted(by_uni):
    print(f"  {uni} W={W}: {len(by_uni[(uni,W)])} classes")

# list class members for small W (descriptive)
print("\nclass membership, census cohort:")
for (uni, name, W, walls) in arrs:
    if uni == "census":
        key = canon_key(walls)
        print(f"  rand{name}: W={W}")

# ---------------- stretchable W=4 lower bound ----------------

def L(a, b, c):
    return (F(a), F(b), F(c))

W4_types = {
    "general-position": [L(1, 0, 0), L(0, 1, 0), L(1, 1, -1), L(1, -1, -2)],
    "one-triple": [L(1, 0, 0), L(0, 1, 0), L(1, 1, 0), L(1, 0, -1)],
    "all-concurrent": [L(1, 0, 0), L(0, 1, 0), L(1, 1, 0), L(1, -1, 0)],
    "4-parallel": [L(1, 0, 0), L(1, 0, -1), L(1, 0, -2), L(1, 0, -3)],
    "3parallel+1": [L(1, 0, 0), L(1, 0, -1), L(1, 0, -2), L(0, 1, 0)],
    "2+2-parallel": [L(1, 0, 0), L(1, 0, -1), L(0, 1, 0), L(0, 1, -1)],
    "2parallel+2-crossing": [L(1, 0, 0), L(1, 0, -1), L(0, 1, 0),
                             L(1, 1, -3)],
    "triple+parallel-member": [L(0, 1, 0), L(1, 1, 0), L(1, -1, 0),
                               L(0, 1, -1)],
    "coincident+2-general": [L(1, 0, 0), L(1, 0, 0), L(0, 1, 0),
                             L(1, 1, -1)],
    "coincident+parallel-pair": [L(1, 0, 0), L(1, 0, 0), L(0, 1, 0),
                                 L(0, 1, -1)],
    "triple+coincident-member": [L(1, 0, 0), L(1, 0, 0), L(0, 1, 0),
                                 L(1, 1, 0)],
}
w4_keys = {}
for tname, wl in W4_types.items():
    w4_keys[tname] = canon_key(wl)
distinct_w4 = {}
for tname, key in w4_keys.items():
    distinct_w4.setdefault(key, []).append(tname)
print(f"\n===== W=4 stretchable hand-enumeration =====")
print(f"{len(W4_types)} constructed types -> "
      f"{len(distinct_w4)} distinct chirotope classes (LOWER BOUND "
      f"on N_stretchable(4))")
for key, tns in distinct_w4.items():
    print("   class:", tns)

census_w4_classes = by_uni.get(("census", 4), set())
e027_w4_classes = by_uni.get(("e027", 4), set())
all_w4 = census_w4_classes | e027_w4_classes
print(f"\nnet-realized W=4 classes (both cohorts): {len(all_w4)}")
# which hand types do the nets hit?
hit = {tname for tname, key in w4_keys.items() if key in all_w4}
miss = set(w4_keys) - hit
print(f"hand types HIT by nets: {sorted(hit)}")
print(f"hand types MISSED by nets: {sorted(miss)}")

print("\n===== VERDICT INPUT =====")
wmax = max(classes)
print(f"largest observed W: {wmax}; nets at W={wmax}: "
      f"{[n for u,n,w,_ in arrs if w==wmax]}")
print(f"N_net({wmax}) = {len(classes[wmax])} (both cohorts)")
print(f"N_net(4) = {len(all_w4)} vs hand lower bound "
      f"{len(distinct_w4)} on stretchable(4)")
# the census classes are THEMSELVES stretchable (realized by exact
# rational lines): combined lower bound
comb4 = len(distinct_w4) + len(all_w4) - len(hit)
print(f"combined lower bound on N_stretchable(4) = "
      f"{len(distinct_w4)} hand + {len(all_w4)} net = {comb4} "
      f"(overlap {len(hit)})")

# ---------------- architectural signature (census cohort) ----------------
print("\n===== ARCHITECTURAL SIGNATURE (census cohort) =====")
print(f"{'net':8s} {'W':>2s} {'par':>3s} {'perp':>4s} {'trip':>4s} "
      f"{'coinc':>5s}")
for uni, name, W, walls in arrs:
    if uni != "census":
        continue
    vs = [canon_line(w) for w in walls]
    par = perp = coinc = 0
    for i, j in itertools.combinations(range(len(vs)), 2):
        a, b = vs[i], vs[j]
        d = a[0] * b[1] - a[1] * b[0]
        dot = a[0] * b[0] + a[1] * b[1]
        if a == b:
            coinc += 1
        elif d == 0:
            par += 1
        elif dot == 0:
            perp += 1
    chi, pairs = chi_map(walls)
    trip = sum(1 for v in chi.values() if v == 0)
    print(f"{name:>8s} {W:2d} {par:3d} {perp:4d} {trip:4d} {coinc:5d}")

# =====================================================================
# DATED OUTCOME 2026-11-21 (orchestrator first-hand; full output in
# ceb-probe-output.txt; walls via VERBATIM exp-038 machinery
# (reps.build) for the 28-net census + banked exp-027 wall triples).
#
# FALSIFIER (CE-B(e)) DOES NOT FIRE. Strictness is ALIVE at every
# observed W:
#   - W=4: 6 census classes (+1 e027: X4's 4-parallel) = 7 net types
#     vs combined stretchable LOWER BOUND 17 (11 hand-enumerated
#     structural types, ALL distinct, + 7 net-realized, overlap 1 on
#     4-parallel). Nets cover <= 41% of the KNOWN stretchable types
#     at W=4, and 10/11 hand types are hit by NO net.
#   - W=8: N_net(8) = 1 (X5's 8-parallel) vs >= ~135 simple
#     stretchable classes (literature count for simple 8-pseudoline
#     arrangements, all stretchable since non-realizable rank-3 OMs
#     need >= 9 elements; exact constant FLAGGED for verification at
#     promotion time — the margin makes the conclusion robust).
#
# BONUS DISCOVERY 1 — SIGNATURE LAW (28/28 census nets; observation,
# NOT yet a theorem): (parallel pairs, perpendicular pairs,
# zero-chirotope triples) is a DETERMINISTIC function of W:
#   W=3 -> (0, 1, 1); W=4 -> (1, 2, 1); W=5 -> (2, 4, 2);
#   W=6 -> (2, 4, 2); W=7 -> (4, 6, 4); coincident pairs: 0 always.
# NOTE the "trip" column counts ZERO chirotope entries (concurrent
# OR parallel-containing triples), which is NOT exp-038's
# triple_points count (actual concurrence points).
#
# BONUS DISCOVERY 2 — NON-SIMPLICITY LAW (28/28; candidate theorem):
# EVERY census wall arrangement is a NON-simple type: W=3 nets are
# parallel-free but have a genuine triple concurrence (1 zero-triple
# with no parallel pair); every W>=4 net has a parallel PAIR (25/25)
# — both mechanisms exclude simple position. CONSEQUENCE (if the law
# is proven, or even verified on the 10k ensemble): NO simple
# arrangement type is realizable by ANY [2,2,2,1] architecture —
# strictness is STRUCTURAL, not an ensemble-size artifact, and the
# 135 simple stretchable 8-types are certificate-cheap obstructions
# (the always-non-simple argument would BE the non-realizability
# certificate for every simple type — CE-B's resurrection bar).
# Mechanism conjecture for the parallel-pair law: level-2 crease
# supporting-lines + axis-aligned level-1 walls force axis-parallel
# structure; UNPROVEN, listed for the post-landing window.
#
# ALSO OBSERVED: class COLLISIONS inside the architecture (W=6:
# 6 nets -> 4 classes; W=7: 9 nets -> 8 classes; W=4: 7 nets ->
# 6 classes) — the architecture concentrates on few types while the
# ambient stretchable space is much larger: exactly CE-B's strict-
# subset picture, now with first-hand census evidence.
#
# HONEST CAVEATS: (1) 28 nets cannot saturate a 17+-type space — the
# W=4 comparison alone would be weak; the decisive evidence is the
# non-simplicity law + W=8 dominance, which no ensemble size can
# rescue for the falsifier. (2) The 10,000-net LCG ensemble count
# (the scout's powered version) remains the post-landing follow-up,
# as does a proof attempt for the two laws and the literature-count
# verification. (3) Chirotope-canonicalization is brute-force over
# permutations + mirror (sound at these W; no isomorphism
# undercounting).
#
# EMBRYO SCOREBOARD AFTER THIS PROBE: CE-A downgraded (theory hook
# falsified), CE-C downgraded (cost premise falsified, soundness
# model validated), CE-B ALIVE (strictness survives; two candidate
# structural laws; promotion case now rests on the non-simplicity
# law + first-hand §29 spot-checks post-landing).
# =====================================================================
