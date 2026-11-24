#!/usr/bin/env python3
"""Exp-018 shared machinery (README §2 registered models).

Builds, per net, on the certified big box (tropics, E17-fixed):

  REGION  the function-level canonical form: pieces (glued live
          cells by equal f-term), wall lines (canonicalized, deduped),
          dense pattern routing table; registered op/byte models.
  CELLS   the computation-level form: per-parent distinct nonzero
          live forms + live cells with terms; registered op/byte
          models.

Exact Fractions; no randomness; CPU-only. dim2d calls are counted
throughout (conversion accounting, §2.4) via a module patch.
"""

# ==========================================================================
# DATED LAYER 2026-11-22 — R1+R3 REPAIR (λ97 repair executor; spec:
# experiments/exp-018-exact-rep-efficiency/REPAIR-PREREG-R1R3.md, FROZEN,
# + the staged-prompt dated addendum for the (0,0,0) wall-tuple guard).
# One-line semantics change: the adjacency enumeration now equals
# tropics' registered gluing criterion (§2 — pieces == f_B
# unconditionally), walls are scale-invariantly deduped at insertion
# (line_norm key; STORED tuples keep the sign-only convention), and the
# routing-exactness invariant (§2.4) replaces the pattern loop's
# first-hit break (WallCompletenessError).
#
# §2.5 deviation notes (frozen): (1) branch (b) prefilter is
# dim2d(pcons_a + pcons_b) in {1, 2}, not == 1 (zero-row P2b pairs have
# identical closures, dim 2); (2) line_norm is the dedup/comparison KEY
# only — stored wall tuples are NOT rescaled (byte-identity); (3) the
# (b2) identical-closure family: unions at dim 2; its dim-1 contacts'
# geometric walls are delegated to branch (a)'s class rule (identical
# masked-form lists => the same-parent twin pair fires the identical
# line); (4) R3 is the no-pattern-region-overlaps-two-terms invariant,
# NOT a grid check; (5) the class rule is scoped to |D| >= 2 given the
# kept one-bit fast path.
#
# IMPLEMENTATION ORDER NOTE (erratum-recorded, first-hand): §2.2's
# literal replacement of the hamming-1 enumeration is landed as
# keep-today's-hamming-1-verbatim (pass 1) + prefiltered enumeration of
# the |I| >= 2 state pairs (pass 2). The examined pair SET is exactly
# §2.2's; the ORDER keeps the union-find root evolution byte-identical
# on currently-correct nets (§4.4's byte-level no-regression pins
# comp_id, which depends on the root representatives): pass-2
# unions/walls are provably no-ops on clean nets (refinement + equal
# count => identical partition => every pass-2 edge joins
# already-connected cells; every pass-2 new-source wall's line is
# geometrically present => blocked by the dedup key).
#
# Accepted residuals (§7 + the (0,0,0) dated addendum):
#  (a) pre-existing same-line-different-scale wall TUPLES inside the old
#      sources stay (correctness-neutral, cost-only);
#  (b) the region form's construction-dependence (func_key
#      non-canonicity, λ78 C2) — untouched, a separate question;
#  (c) adj_checks / dim2d_calls / dedup_scans diagnostics shift (NOT
#      part of the region JSON);
#  (d) degenerate (a,b) == (0,0) wall tuples (e.g. udeep net-0's literal
#      (0,0,0), an always-true no-op constraint inserted by the kept
#      zero-row hamming-1 path) are EXCLUDED from the line_norm key
#      space (line_norm returns None; they never dedup against a
#      genuine kink line) and LEFT IN PLACE in stored tuples per the
#      byte-identity guarantee — routing-benign, cost-only.
#
# Battery: experiments/exp-018-exact-rep-efficiency/battery_r1r3.py
# (+ battery-r1r3-output-*.txt, battery-r1r3-cohort-results.json).
# Landing audit: audits/lambda97-r1r3-repair-executor.md.
# The pre-repair machinery remains retrievable from the git record
# (this layer's parent commit), including _hamming1_pairs (removed).
# ==========================================================================

import os
import importlib.util
from collections import defaultdict
from fractions import Fraction
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
EXP17 = os.path.normpath(os.path.join(HERE, "..",
                                      "exp-017-tropical-sizes-probe"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


tropics = _load("tropics", os.path.join(EXP17, "tropics.py"))
rp = tropics.rp
e2b = tropics.e2b
e4 = tropics.e4
F = Fraction

# ---- dim2d call counter (patch; fresh process per run) --------------

DIM2D_CALLS = [0]
_dim2d_real = e4.dim2d


def _dim2d_counted(cons):
    DIM2D_CALLS[0] += 1
    return _dim2d_real(cons)


e4.dim2d = _dim2d_counted


# ---- registered cost models (§2) -------------------------------------

def net_params(net):
    n1, n2 = net.sizes[1], net.sizes[2]
    d = net.sizes[0]
    return n1 * d + n1 + n2 * n1 + n2 + n2 + 1


def ops_net(net):
    n1, n2 = net.sizes[1], net.sizes[2]
    d = net.sizes[0]
    return n1 * (2 * d + 1) + n2 * (2 * n1 + 1) + 2 * n2  # = 5n1 + 7n2 here


def bytes_net(net):
    return 16 * net_params(net) + 16


def ops_region(walls):
    return 5 * len(walls) + 5


def bytes_region(pieces, walls):
    return 16 * 3 * (len(pieces) + len(walls)) + 2 ** len(walls) + 8


def ops_cells(net, k_max):
    return 5 * net.sizes[1] + 5 * k_max + 6


def bytes_cells(net, per_parent):
    """per_parent: {s: (k_s, C_s)} over full-dim parents."""
    n1 = net.sizes[1]
    sum_k = sum(v[0] for v in per_parent.values())
    sum_c = sum(v[1] for v in per_parent.values())
    tables = sum(2 ** v[0] for v in per_parent.values())
    return 16 * 3 * (n1 + sum_k + sum_c) + 2 ** n1 + tables + 8


# ---- helpers ----------------------------------------------------------

def canonical_line(a1, a2, c):
    """(a1,a2,c) and (-a1,-a2,-c) are the same geometric line:
    canonicalize to first-nonzero-positive leading coefficient."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


# ---- R1+R3 repair (dated layer 2026-11-22; REPAIR-PREREG-R1R3) ---------

DEDUP_SCANS = [0]


def line_norm(a1, a2, c):
    """§2.3 scale-invariant line key: g = first nonzero of (a1, a2);
    returns (a1/g, a2/g, c/g) — every positive rescaling of one
    geometric line maps to the SAME triple (leading coefficient +1).
    DATED ADDENDUM (2026-11-21 late, binding): degenerate (a1, a2) ==
    (0, 0) tuples are EXCLUDED from the key space — line_norm returns
    None for them (they can never coincide with a genuine kink line;
    stored degenerate wall tuples are correctness-neutral no-ops)."""
    if a1 == 0 and a2 == 0:
        return None
    g = a1 if a1 != 0 else a2
    return (a1 / g, a2 / g, c / g)


class WallCompletenessError(AssertionError):
    """§2.4 R3: a dim-2 pattern region overlaps cells of pieces with
    DIFFERENT terms — a wall is missing from the set, so the dense
    table cannot route exactly. Subclasses AssertionError so existing
    census `except Exception` handlers record it as an explicit named
    skip stratum. Payload: the pattern bits, W, the conflicting terms
    with their piece ids, and witness cells (parent state, combo,
    cons). NEVER silent, NEVER a fallback to first-hit."""


class WallExtractionError(AssertionError):
    """§2.2 (b1) defensive: the differing genuine level-1 rows of a
    dim-1 parent pair are NOT proportional-with-matching-bias —
    mathematically impossible (forced by dim2d == 1); guards
    implementation drift."""


def _insert_new_source_wall(walls, cand):
    """§2.3 storage-vs-key: NEW-source wall insertions (the §2.1 class
    rule; the §2.2 |I'| >= 2 (b1) sub-family) insert iff NO existing
    wall has the same line_norm key. Degenerate (a, b) == (0, 0) stored
    tuples are skipped in the scan (excluded from the key space — dated
    addendum); the inserted tuple keeps the sign-only canonical_line
    convention of its pinned representative. Old-source duplicates are
    deliberately untouched (byte-identity; accepted residual (a))."""
    DEDUP_SCANS[0] += 1
    key = line_norm(cand[0], cand[1], cand[2])
    if key is None:
        return False
    for w in walls:
        if w[0] == 0 and w[1] == 0:
            continue
        if line_norm(w[0], w[1], w[2]) == key:
            return False
    walls.add(cand)
    return True


def distinct_live_forms(forms, live):
    """subset_cells' distinct list, rebuilt identically (zero forms
    excluded; first-occurrence order)."""
    out = []
    seen = {}
    for j in live:
        (r, bb) = forms[j]
        if r == (0, 0) and bb == 0:
            continue
        if (r, bb) not in seen:
            seen[(r, bb)] = len(out)
            out.append((r, bb))
    return out


class _UF:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[ra] = rb


# ---- core ------------------------------------------------------------

def build(net):
    """The full per-net analysis. Returns a dict; raises nothing on
    model mismatch (the caller asserts against registered tables)."""
    DIM2D_CALLS[0] = 0
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}

    cells = []            # flat live-cell list
    per_parent = {}       # s -> {"k": .., "C": .., "distinct": [...]}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue      # parent not full-dim on the big box
        cL, _ = tropics.subset_cells(forms, live, wF, cons1)
        dist = distinct_live_forms(forms, live)
        per_parent[s] = {"k": len(dist), "C": len(cL), "distinct": dist}
        for c in cL:
            cells.append({"s": s, "cons": c["cons"], "term": c["term"],
                          "combo": c["combo"], "idx": len(cells)})
    n_cells = len(cells)

    # ---- adjacency: same-parent one-form-bit + cross-parent one-u-bit
    by_parent = defaultdict(list)
    for c in cells:
        by_parent[c["s"]].append(c)
    uf = _UF(n_cells)
    walls = set()
    adj_checks = 0
    # (a) same parent, one differing combo bit
    for s, cs in by_parent.items():
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                diff = [d for d in range(len(ca["combo"]))
                        if ca["combo"][d] != cb["combo"][d]]
                if len(diff) != 1:
                    continue
                adj_checks += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        (r, bb) = per_parent[s]["distinct"][diff[0]]
                        walls.add(canonical_line(r[0], r[1], bb))
    # (b) cross parent, one differing u-bit — pass 1, KEPT VERBATIM
    #     (R1 dated layer: the hamming-1 members of §2.2's enumeration,
    #     today's exact call sequence — the union-find root evolution
    #     on currently-correct nets is today's, byte-identity §4.4;
    #     _hamming1_pairs is inlined here and removed as a helper)
    states = sorted(by_parent.keys())
    for x in range(len(states)):
        for y in range(x + 1, len(states)):
            sa, sb = states[x], states[y]
            if sum(1 for t in range(n1) if sa[t] != sb[t]) != 1:
                continue
            ibit = [i for i in range(n1) if sa[i] != sb[i]][0]
            uline = canonical_line(F(W1[ibit][0]), F(W1[ibit][1]),
                                   F(b1[ibit]))
            for ca in by_parent[sa]:
                for cb in by_parent[sb]:
                    adj_checks += 1
                    if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                        if ca["term"] == cb["term"]:
                            uf.union(ca["idx"], cb["idx"])
                        else:
                            walls.add(uline)
    # ---- R1 §2.1 class rule (pass 2a): same-parent pairs differing in
    # |D| >= 2 combo bits inside one proportionality class of the
    # parent's distinct masked forms — the regime-B coincidence face.
    # Proven no-op on currently-correct nets (§3 corollary), so pass-2
    # ordering preserves byte-identity; closes the 140-skip stratum.
    for s, cs in by_parent.items():
        if len(cs) < 2:
            continue
        dist = per_parent[s]["distinct"]
        cls_of = {}
        classes = []
        for d, (r, bb) in enumerate(dist):
            if r == (0, 0):
                continue      # constant-nonzero forms form no class
            placed = False
            for ci, C in enumerate(classes):
                (rd, bbd) = dist[C[0]]
                if rd[0] != 0:
                    mu = r[0] / rd[0]
                    if r[1] == mu * rd[1] and bb == mu * bbd:
                        C.append(d)
                        cls_of[d] = ci
                        placed = True
                        break
                else:
                    mu = r[1] / rd[1]
                    if r[0] == 0 and bb == mu * bbd:
                        C.append(d)
                        cls_of[d] = ci
                        placed = True
                        break
            if not placed:
                classes.append([d])
                cls_of[d] = len(classes) - 1
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                D = [d for d in range(len(ca["combo"]))
                     if ca["combo"][d] != cb["combo"][d]]
                if len(D) < 2:
                    continue
                ci = cls_of.get(D[0])
                if ci is None or any(cls_of.get(d) != ci for d in D):
                    continue
                adj_checks += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        d0 = min(classes[ci])   # pinned representative
                        (r0, bb0) = dist[d0]
                        _insert_new_source_wall(
                            walls,
                            canonical_line(r0[0], r0[1], bb0))
    # ---- R1 §2.2 branch (b), pass 2b: the |I| >= 2 state pairs of the
    # prefiltered all-state-pairs enumeration (dim2d(pcons_a + pcons_b)
    # in {1, 2}); the |I| = 1 members ran verbatim in pass 1 above.
    pcons = {s: e2b.unit_cons_from_state(sigma1, s) + big
             for s in states}
    for x in range(len(states)):
        for y in range(x + 1, len(states)):
            sa, sb = states[x], states[y]
            I = [t for t in range(n1) if sa[t] != sb[t]]
            if len(I) < 2:
                continue
            pd = e4.dim2d(pcons[sa] + pcons[sb])
            if pd not in (1, 2):
                continue
            Ip = [t for t in I
                   if not (F(W1[t][0]) == 0 and F(W1[t][1]) == 0
                           and F(b1[t]) == 0)]
            if pd == 2:
                # (b2) identical-closure family: happens iff ALL
                # differing bits are zero rows (defensive check); unions
                # at dim 2 only; dim-1 contacts delegated to branch (a)
                # (identical masked-form lists — the same-parent twin
                # pair fires the identical geometric line; §2.5 dev 3).
                if Ip:
                    raise WallExtractionError(
                        f"dim-2 parent pair {sa}/{sb} has a genuine "
                        f"differing row {Ip} (implementation drift)")
                for ca in by_parent[sa]:
                    for cb in by_parent[sb]:
                        adj_checks += 1
                        if e4.dim2d(ca["cons"] + cb["cons"]) == 2:
                            if ca["term"] == cb["term"]:
                                uf.union(ca["idx"], cb["idx"])
                            else:
                                raise WallCompletenessError(
                                    f"dim-2 overlap with different terms "
                                    f"across identical-closure parents "
                                    f"{sa}/{sb} (mathematically impossible)")
                continue
            # (b1): dim-1 parent boundary; I' nonempty and ALL its
            # triples proportional-with-matching-bias (forced by dim 1;
            # defensive WallExtractionError otherwise).
            if not Ip:
                raise WallExtractionError(
                    f"dim-1 parent pair {sa}/{sb} with all-zero-row "
                    f"difference {I} (an all-zero-row difference is a "
                    f"(b2) pair — implementation drift)")
            i0 = min(Ip)
            t0 = (F(W1[i0][0]), F(W1[i0][1]), F(b1[i0]))
            for t in Ip:
                ti = (F(W1[t][0]), F(W1[t][1]), F(b1[t]))
                if line_norm(*ti) != line_norm(*t0):
                    raise WallExtractionError(
                        f"non-proportional differing rows {Ip} at "
                        f"dim-1 parent pair {sa}/{sb}: {t0} vs {ti}")
            uline = canonical_line(*t0)
            for ca in by_parent[sa]:
                for cb in by_parent[sb]:
                    adj_checks += 1
                    if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                        if ca["term"] == cb["term"]:
                            uf.union(ca["idx"], cb["idx"])
                        elif len(Ip) == 1:
                            # |I'| = 1 sub-family: EXACTLY today's uline,
                            # old-source, no geometric check (the mixed
                            # zero-row+genuine pairs shadow today's
                            # hamming-1 pair; set semantics => no-op)
                            walls.add(uline)
                        else:
                            # |I'| >= 2 (P2a-type): NEW-source, geometric
                            # dedup via the line_norm key
                            _insert_new_source_wall(walls, uline)
    walls = sorted(walls)

    # ---- pieces
    comp_of = [uf.find(i) for i in range(n_cells)]
    comps = sorted(set(comp_of))
    comp_id = {c: i for i, c in enumerate(comps)}
    terms = []
    for ci, croot in enumerate(comps):
        member = [c for c in cells if comp_id[comp_of[c["idx"]]] == ci]
        ts = {c["term"] for c in member}
        assert len(ts) == 1, f"piece {ci} has {len(ts)} terms"
        terms.append(member[0]["term"])
    W = len(walls)

    # ---- dense pattern table (tie convention: >= 0 => 1)
    wall_cons = []
    for (a1, a2, c) in walls:
        # bit 0: a.x + c <= 0  <=>  a.x <= -c   (index == bit value)
        # bit 1: a.x + c >= 0  <=>  (-a).x <= c
        cons0 = ((a1, a2), F(-1) * c)
        cons1 = ((F(-1) * a1, F(-1) * a2), c)
        wall_cons.append((cons0, cons1))
    table = {}
    piece_patterns = defaultdict(set)
    for pi in range(2 ** W):
        bits = tuple(1 if (pi >> (W - 1 - d)) & 1 else 0 for d in range(W))
        cons_pi = [wall_cons[d][bits[d]] for d in range(W)]
        # R3 (§2.4, dated layer): collect EVERY hitting cell — the
        # no-pattern-region-overlaps-two-terms invariant replaces the
        # first-hit break (the old second-hit assert was dead code).
        # Assignment stays first-hit (byte-identical table on
        # currently-correct nets).
        first = None
        for c in cells:
            if e4.dim2d(c["cons"] + cons_pi) == 2:
                pid = comp_id[comp_of[c["idx"]]]
                if first is None:
                    first = (pid, c)
                elif terms[pid] != terms[first[0]]:
                    raise WallCompletenessError(
                        f"W={W} pattern={bits}: pieces {first[0]} (term "
                        f"{terms[first[0]]}) and {pid} (term {terms[pid]}) "
                        f"overlap one dim-2 pattern region — wall set "
                        f"incomplete; witnesses: parent {first[1]['s']} "
                        f"combo {first[1]['combo']} cons {first[1]['cons']} "
                        f"vs parent {c['s']} combo {c['combo']} cons "
                        f"{c['cons']}")
        if first is not None:
            key = int(sum(b << (W - 1 - d) for d, b in enumerate(bits)))
            table[key] = first[0]
            piece_patterns[first[0]].add(key)

    region = {
        "pieces": len(comps), "terms": terms, "walls": walls,
        "table": table, "piece_patterns": {k: sorted(v) for k, v
                                           in piece_patterns.items()},
        "ops": ops_region(walls), "bytes": bytes_region(terms, walls),
    }

    # ---- CELLS rep
    k_max = max((v["k"] for v in per_parent.values()), default=0)
    cells_rep = {
        "per_parent": {s: (v["k"], v["C"]) for s, v in per_parent.items()},
        "k_max": k_max, "sum_k": sum(v["k"] for v in per_parent.values()),
        "sum_c": sum(v["C"] for v in per_parent.values()),
        "ops": ops_cells(net, k_max),
        "bytes": bytes_cells(net, {s: (v["k"], v["C"])
                                  for s, v in per_parent.items()}),
    }

    # ---- cross-check vs machinery f_B on the same box
    tb = tropics.tropical_box(net, big, with_paths=False)
    assert tb["f_B"] == len(comps), \
        f"f_B {tb['f_B']} != pieces {len(comps)}"

    return {
        "M": M, "region": region, "cells_rep": cells_rep,
        "ops_net": ops_net(net), "bytes_net": bytes_net(net),
        "params": net_params(net), "n_cells": n_cells,
        "adj_checks": adj_checks, "dim2d_calls": DIM2D_CALLS[0],
        "big": big,
    }


def route_eval(net, rep, x):
    """Evaluate f(x) via the REGION rep (tie: >= 0 => bit 1).
    Returns None if the pattern is unassigned (routing failure)."""
    walls = rep["region"]["walls"]
    W = len(walls)
    pi = 0
    for d, (a1, a2, c) in enumerate(walls):
        v = a1 * x[0] + a2 * x[1] + c
        pi = (pi << 1) | (1 if v >= 0 else 0)
    if pi not in rep["region"]["table"]:
        return None
    ((t0, t1), tb) = rep["region"]["terms"][rep["region"]["table"][pi]]
    return t0 * x[0] + t1 * x[1] + tb


def net_eval(net, x):
    return rp.forward(net, x)[0][0]


def grid_check(net, rep, lo, hi, step):
    """Exact equality of routed REGION evaluation vs the net on the
    rational grid. Returns list of failures (empty = pass)."""
    fails = []
    n = int((hi - lo) / step)
    for i in range(n + 1):
        for j in range(n + 1):
            x = (lo + i * step, lo + j * step)
            got = route_eval(net, rep, x)
            want = net_eval(net, x)
            if got is None or got != want:
                fails.append((x, got, want))
    return fails
