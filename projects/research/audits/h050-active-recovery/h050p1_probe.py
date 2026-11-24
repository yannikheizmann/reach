#!/usr/bin/env python3
"""H050-P1 instrument — the certified recovery exchange rate.

Implements audits/h050-active-recovery/skeleton.md §1–§7 AS AMENDED
by its §8 (commit acb9339, made BEFORE this file existed): the
version-space pinning-fixpoint certificate over the candidate-lattice
gaps, in place of the frozen §3 empty-segment rule (unsound — the §8
counterexample). Bars: W/K/X per skeleton §5, caps A 2^14 / R 2^18,
per-phase attribution frozen per §8(f).

Soundness core (skeleton §8(b)–(c)): a halt is sound iff the queries
determine f uniquely among all class functions (walls in S_net).
On the lattice gaps, every deviation h = f' - f is one affine per
gap, continuous at shared candidates, zero at every query; the
fixpoint below pins every gap iff this system has only h = 0.

No truth-peeking: the Learner receives only (query, answer) pairs
and the candidate lattice; the frozen truths live in the adjudication
section and are compared to the learner's output only AFTER the halt
(skeleton §5 X-bar).
"""
import hashlib
import json
import random
import sys
import time
from bisect import bisect_right
from fractions import Fraction as F
from math import gcd

# Same int->str guard as the H051-P1 repair (2026-11-23): deep exact
# rationals can exceed Python 3.12's default 4300-digit str limit.
sys.set_int_max_str_digits(200000)

BOX_LO = F(-2)
BOX_HI = F(2)
CAP_A = 1 << 14
CAP_R = 1 << 18
R_SEED = 20261123
R_GRID = 1 << 20  # dyadic grid k/2^20 in [-2, 2]


# ---------------- net definitions (verbatim from h048p1_probe.py) ----------------
def net_nu(w, d, nu):
    return [([[F(w), F(0)], [F(0), F(1)]], [F(d), F(0)]),
            ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
             [F(0), F(0), F(0)]),
            ([[F(1), F(-1), F(1)]], [F(0)])]


def net_pencil2():
    return [([[F(1), F(0)], [F(1), F(0)], [F(1), F(0)]],
             [F(-1), F(1), F(0)]),
            ([[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]],
             [F(0), F(0), F(0)]),
            ([[F(1), F(1), F(-2)]], [F(0)])]


def net_pencil2_bump(c, a):
    """pencil2 (6 rows) with the bump's 3 units appended; layer 2
    pass-throughs extended; output weights [1,1,-2, 1,-2,1]."""
    return [([[F(1), F(0)], [F(1), F(0)], [F(1), F(0)],
              [F(1), F(0)], [F(1), F(0)], [F(1), F(0)]],
             [F(-1), F(1), F(0), F(a - c), F(-c), F(-a - c)]),
            ([[F(1), F(0), F(0), F(0), F(0), F(0)],
              [F(0), F(1), F(0), F(0), F(0), F(0)],
              [F(0), F(0), F(1), F(0), F(0), F(0)],
              [F(0), F(0), F(0), F(1), F(0), F(0)],
              [F(0), F(0), F(0), F(0), F(1), F(0)],
              [F(0), F(0), F(0), F(0), F(0), F(1)]],
             [F(0)] * 6),
            ([[F(1), F(1), F(-2), F(1), F(-2), F(1)]], [F(0)])]


def eval_frac(layers, x, y):
    """Slow exact Fraction evaluation (single points)."""
    s = [F(x), F(y)]
    L = len(layers)
    for l, (W, b) in enumerate(layers):
        a = []
        for i, row in enumerate(W):
            acc = F(b[i])
            for j, w in enumerate(row):
                if F(w):
                    acc += F(w) * s[j]
            a.append(acc)
        if l < L - 1:
            s = [v if v > 0 else F(0) for v in a]
        else:
            s = a
    return s[0]


C48 = F(1, 48)
# The frozen universe (skeleton §2): name -> (oracle, D_net).
UNIVERSE = [
    ("pencil2", (lambda x: eval_frac(net_pencil2(), x, F(0))), 1),
    ("bump-1/2", (lambda x: eval_frac(net_pencil2_bump(C48, F(1, 2)), x, F(0))), 48),
    ("bump-1/8", (lambda x: eval_frac(net_pencil2_bump(C48, F(1, 8)), x, F(0))), 48),
    ("bump-1/32", (lambda x: eval_frac(net_pencil2_bump(C48, F(1, 32)), x, F(0))), 96),
    ("bump-1/128", (lambda x: eval_frac(net_pencil2_bump(C48, F(1, 128)), x, F(0))), 384),
    ("nu-1|-7|0", (lambda t: eval_frac(net_nu(F(1), F(-7), F(0)), F(0), t)), 1),
]

# Hard-pinned TRUE wall lists (analytic; skeleton §2). The bump walls
# are c-a, c, c+a with c = 1/48 (net bias offsets give exactly these
# kinks), plus pencil2's {-1, 0, 1}.
TRUE_WALLS = {
    "pencil2": [F(-1), F(0), F(1)],
    "bump-1/2": sorted([F(-1), F(0), F(1), C48 - F(1, 2), C48, C48 + F(1, 2)]),
    "bump-1/8": sorted([F(-1), F(0), F(1), C48 - F(1, 8), C48, C48 + F(1, 8)]),
    "bump-1/32": sorted([F(-1), F(0), F(1), C48 - F(1, 32), C48, C48 + F(1, 32)]),
    "bump-1/128": sorted([F(-1), F(0), F(1), C48 - F(1, 128), C48, C48 + F(1, 128)]),
    "nu-1|-7|0": [F(0)],
}


def truth_pieces(oracle, walls):
    """Per-piece (slope, intercept) from 2 exact interior points each
    (terms machine-derived from the oracle; leg 3 cross-checks at
    independent points)."""
    bounds = [BOX_LO] + list(walls) + [BOX_HI]
    pieces = []
    for a, b in zip(bounds, bounds[1:]):
        x1 = a + (b - a) / 3
        x2 = a + 2 * (b - a) / 3
        v1, v2 = oracle(x1), oracle(x2)
        slope = (v2 - v1) / (x2 - x1)
        icpt = v1 - slope * x1
        pieces.append((slope, icpt))
    return pieces


_CAND_CACHE = {}


def candidates(D):
    """S_net = reduced p/q in (-2, 2), q <= D, sorted. Memoized per D."""
    if D in _CAND_CACHE:
        return _CAND_CACHE[D]
    s = set()
    for q in range(1, D + 1):
        for p in range(-2 * q + 1, 2 * q):
            if gcd(p, q) == 1:
                s.add(F(p, q))
    out = sorted(s)
    _CAND_CACHE[D] = out
    return out


# ---------------- the learner (no truth access of any kind) ----------------
class Learner:
    """Pin-fixpoint learner over the candidate-lattice gaps.

    State per gap i (i = 0..G-1, gap i = (lo or cands[i-1], cands[i]
    or hi)): its distinct interior+end query points; per candidate j:
    whether its f-value is known. A gap is PINNED when it has >= 2
    distinct constraints among {its points, its known-valued boundary
    candidates}; pinning fixes its affine exactly and marks both
    boundary candidates known. Halt = every gap pinned.
    """

    def __init__(self, oracle, cands):
        self.oracle = oracle
        self.cands = cands
        self.C = len(cands)
        self.G = self.C + 1
        self.gap_pts = [[] for _ in range(self.G)]  # (x, fx) per gap
        self.cand_known = [False] * self.C
        self.cand_val = [None] * self.C
        self.gap_affine = [None] * self.G
        self.gap_pinned = [False] * self.G
        self.n_pinned = 0
        self.n_queries = 0
        self.n_distinct = 0
        self.seen = set()
        self.log = []  # (x, kind, gap_or_cand_index); kind in gap/cand/end/dup
        self.worklist = []

    # -- geometry helpers --
    def gap_lo(self, i):
        return BOX_LO if i == 0 else self.cands[i - 1]

    def gap_hi(self, i):
        return BOX_HI if i == self.C else self.cands[i]

    def done(self):
        return self.n_pinned == self.G

    # -- constraint intake --
    def _set_cand(self, j, val):
        if self.cand_known[j]:
            assert self.cand_val[j] == val, \
                f"incoherence at candidate {self.cands[j]}"
            return
        self.cand_known[j] = True
        self.cand_val[j] = val
        self.worklist.append(j)      # gap j (left of the candidate)
        self.worklist.append(j + 1)  # gap j+1 (right of it)

    def _try_pin(self, i):
        if self.gap_pinned[i]:
            return
        cons = []
        if i > 0 and self.cand_known[i - 1]:
            cons.append((self.cands[i - 1], self.cand_val[i - 1]))
        if i < self.C and self.cand_known[i]:
            cons.append((self.cands[i], self.cand_val[i]))
        cons.extend(self.gap_pts[i])
        if len(cons) < 2:
            return
        xs = [x for x, _ in cons]
        if len(set(xs)) < 2:
            return
        (x1, v1), (x2, v2) = cons[0], cons[1]
        assert x1 != x2
        slope = (v2 - v1) / (x2 - x1)
        icpt = v1 - slope * x1
        # Global consistency of the pinned affine with EVERY constraint
        # of this gap (never fires for a true f; a trip = instrument
        # bug or genuine unsoundness -> loud X-path diagnosis).
        for (x, v) in self.gap_pts[i]:
            assert slope * x + icpt == v, f"pinned affine contradicts query {x}"
        if i > 0 and self.cand_known[i - 1]:
            assert slope * self.cands[i - 1] + icpt == self.cand_val[i - 1]
        if i < self.C and self.cand_known[i]:
            assert slope * self.cands[i] + icpt == self.cand_val[i]
        self.gap_affine[i] = (slope, icpt)
        self.gap_pinned[i] = True
        self.n_pinned += 1
        if i > 0:
            self._set_cand(i - 1, icpt + slope * self.cands[i - 1])
        if i < self.C:
            self._set_cand(i, icpt + slope * self.cands[i])

    def _fixpoint(self):
        wl = self.worklist
        while wl:
            i = wl.pop()
            if 0 <= i < self.G:
                self._try_pin(i)

    def query(self, x):
        """One membership query at rational x in [BOX_LO, BOX_HI]."""
        self.n_queries += 1
        if x in self.seen:
            self.log.append((x, "dup", -1))
            return
        self.seen.add(x)
        self.n_distinct += 1
        fx = self.oracle(x)
        if x == BOX_LO:
            self.log.append((x, "end", 0))
            self.gap_pts[0].append((x, fx))
            self.worklist.append(0)
        elif x == BOX_HI:
            self.log.append((x, "end", self.C))
            self.gap_pts[self.C].append((x, fx))
            self.worklist.append(self.C)
        else:
            i = bisect_right(self.cands, x)
            if i > 0 and self.cands[i - 1] == x:
                j = i - 1
                self.log.append((x, "cand", j))
                self._set_cand(j, fx)
            else:
                self.log.append((x, "gap", i))
                self.gap_pts[i].append((x, fx))
                self.worklist.append(i)
        self._fixpoint()

    # -- outputs --
    def observed_walls(self):
        """Walls extractable from pinned-adjacent gap pairs (at halt
        this is the full complex; at cap, the sound partial datum)."""
        walls = []
        for j in range(self.C):
            aL, aR = self.gap_affine[j], self.gap_affine[j + 1]
            if aL is not None and aR is not None:
                assert aL[0] * self.cands[j] + aL[1] == \
                    aR[0] * self.cands[j] + aR[1], "continuity break"
                if aL[0] != aR[0]:
                    walls.append(self.cands[j])
        return walls

    def complex_out(self):
        assert self.done(), "complex_out requires all gaps pinned"
        walls = self.observed_walls()
        pieces = []
        cur = self.gap_affine[0]
        start = BOX_LO
        for i in range(1, self.G):
            if self.gap_affine[i] != cur:
                pieces.append((start, self.gap_hi(i - 1), cur))
                start = self.gap_hi(i - 1)
                cur = self.gap_affine[i]
        pieces.append((start, BOX_HI, cur))
        return walls, pieces

    def log_digest(self):
        h = hashlib.sha256()
        for (x, kind, idx) in self.log:
            h.update(f"{x}|{kind}|{idx};".encode())
        return h.hexdigest()

    def phase_split(self):
        """Frozen attribution (skeleton §8(f)): DETECTION if the query
        touches a wall-adjacent gap or a wall candidate; else
        EXCLUSION; LOCATION = TERMS = 0 by construction."""
        wall_set = set(self.observed_walls())
        det = exc = 0
        for (x, kind, idx) in self.log:
            is_det = False
            if kind == "gap":
                i = idx
                if (i > 0 and self.cands[i - 1] in wall_set) or \
                   (i < self.C and self.cands[i] in wall_set):
                    is_det = True
            elif kind == "cand":
                is_det = self.cands[idx] in wall_set
            elif kind == "dup":
                # A duplicate spent-query inherits the phase its x
                # would have had as a fresh query.
                if x == BOX_LO or x == BOX_HI:
                    is_det = False
                else:
                    i = bisect_right(self.cands, x)
                    if i > 0 and self.cands[i - 1] == x:
                        is_det = self.cands[i - 1] in wall_set
                    else:
                        is_det = (i > 0 and self.cands[i - 1] in wall_set) or \
                                 (i < self.C and self.cands[i] in wall_set)
            # 'end' queries: EXCLUSION per §8(f)
            if is_det:
                det += 1
            else:
                exc += 1
        return {"detection": det, "exclusion": exc,
                "location": 0, "terms": 0}


# ---------------- arms ----------------
def arm_A(oracle, cands, cap=CAP_A):
    """Adaptive/active arm (skeleton §8(d)): the frozen initial 5 at
    {-2, -1, 0, 1, 2}, then the deterministic scan — query the midpoint
    of the leftmost unpinned gap until halt or cap. A Farey-gap
    midpoint is never itself a candidate and is strictly interior."""
    L = Learner(oracle, cands)
    for x in (F(-2), F(-1), F(0), F(1), F(2)):
        L.query(x)
        if L.done():
            break
    ptr = 0
    while not L.done() and L.n_queries < cap:
        while ptr < L.G and L.gap_pinned[ptr]:
            ptr += 1
        if ptr >= L.G:
            break  # nothing unpinned below ptr (cannot happen if not done)
        lo, hi = L.gap_lo(ptr), L.gap_hi(ptr)
        L.query((lo + hi) / 2)
    return L


def arm_R(oracle, cands, cap=CAP_R, seed=R_SEED):
    """Random arm: seeded i.i.d. uniform over the dyadic grid k/2^20
    in [-2, 2]; the same fixpoint evaluated incrementally; halt at the
    first all-pinned moment (skeleton §8(d))."""
    L = Learner(oracle, cands)
    rng = random.Random(seed)
    K = R_GRID
    while not L.done() and L.n_queries < cap:
        k = rng.randint(-2 * K, 2 * K)
        L.query(F(k, K))
    return L


# ---------------- legs + drivers ----------------
def leg2_class_containment(name, D):
    for w in TRUE_WALLS[name]:
        assert w.denominator % 1 == 0
        q = w.denominator
        assert D % q == 0, f"leg 2: denominator {q} of {w} does not divide D={D}"
    return True


def leg3_truth_in_class(oracle, name):
    walls = TRUE_WALLS[name]
    pieces = truth_pieces(oracle, walls)
    # every wall is a genuine kink of f
    for i in range(len(pieces) - 1):
        assert pieces[i][0] != pieces[i + 1][0], f"kink check at wall {walls[i]}"
    bounds = [BOX_LO] + list(walls) + [BOX_HI]
    for pi, (a, b) in enumerate(zip(bounds, bounds[1:])):
        slope, icpt = pieces[pi]
        # independent interior points (not the fit points)
        for t in (F(1, 5), F(2, 5), F(3, 5), F(4, 5)):
            x = a + t * (b - a)
            assert oracle(x) == slope * x + icpt, f"leg 3 interior mismatch at {x}"
        # box ends
        if a == BOX_LO:
            assert oracle(BOX_LO) == slope * BOX_LO + icpt
        if b == BOX_HI:
            assert oracle(BOX_HI) == slope * BOX_HI + icpt
    # breakpoint-adjacent samples (within neighboring pieces)
    eps = F(1, 1 << 25)
    for w in walls:
        xl, xr = w - eps, w + eps
        li = max(i for i, bb in enumerate(bounds) if bb <= xl)
        slope, icpt = pieces[li]
        assert oracle(xl) == slope * xl + icpt, f"leg 3 adjacent-left at {w}"
        ri = max(i for i, bb in enumerate(bounds) if bb <= xr)
        slope, icpt = pieces[ri]
        assert oracle(xr) == slope * xr + icpt, f"leg 3 adjacent-right at {w}"
    return pieces


def leg1_soundness_catch(L, name, oracle):
    """Any halted output differing from the frozen truth = X-H50."""
    walls, pieces_out = L.complex_out()
    tw = TRUE_WALLS[name]
    assert walls == tw, f"leg 1: walls {walls} != truth {tw}"
    tp = truth_pieces(oracle, tw)
    assert len(pieces_out) == len(tp), "leg 1: piece count mismatch"
    bounds = [BOX_LO] + list(tw) + [BOX_HI]
    for (lo, hi, aff), (bb1, bb2), (slope, icpt) in \
            zip(pieces_out, zip(bounds, bounds[1:]), tp):
        assert (lo, hi) == (bb1, bb2), "leg 1: piece boundary mismatch"
        assert aff == (slope, icpt), \
            f"leg 1: term mismatch on ({lo},{hi}): {aff} vs {(slope, icpt)}"
    return True


def run_net(name, oracle, D):
    t0 = time.perf_counter()
    cands = candidates(D)
    G = len(cands) + 1
    leg2_class_containment(name, D)
    truth = leg3_truth_in_class(oracle, name)
    res = {"name": name, "D": D, "n_candidates": len(cands), "G": G}

    LA = arm_A(oracle, cands)
    res["armA"] = arm_report(LA, cands, t0)
    if LA.done():
        leg1_soundness_catch(LA, name, oracle)
        res["armA"]["leg1"] = "pass"
        if name == "pencil2":  # leg 5 pinned control
            w, _ = LA.complex_out()
            assert w == TRUE_WALLS["pencil2"] and LA.n_queries <= 100, "leg 5"
            res["armA"]["leg5"] = "pass"
    else:
        res["armA"]["leg1"] = "n/a (cap-exhausted; no certified claim)"

    t1 = time.perf_counter()
    LR = arm_R(oracle, cands)
    res["armR"] = arm_report(LR, cands, t1)
    if LR.done():
        leg1_soundness_catch(LR, name, oracle)
        res["armR"]["leg1"] = "pass"
    else:
        res["armR"]["leg1"] = "n/a (cap-exhausted; no certified claim)"
    return res


def arm_report(L, cands, t_start):
    rep = {
        "total_queries": L.n_queries,
        "distinct_queries": L.n_distinct,
        "phases": L.phase_split(),
        "pinned_gaps": L.n_pinned,
        "G": L.G,
        "status": "halted-certified" if L.done() else "CAP-EXHAUSTED",
        "log_digest": L.log_digest(),
        "seconds": round(time.perf_counter() - t_start, 3),
    }
    walls = L.observed_walls()
    rep["walls_observed"] = [str(w) for w in walls]
    if L.done():
        walls_c, pieces = L.complex_out()
        rep["recovered_walls"] = [str(w) for w in walls_c]
        rep["recovered_pieces"] = [
            [str(lo), str(hi), str(s), str(i)] for (lo, hi, (s, i)) in pieces]
    else:
        # partial: pinned-set coverage data (sound: pinned gaps only)
        best = cur = 0
        for p in L.gap_pinned:
            cur = cur + 1 if p else 0
            best = max(best, cur)
        rep["largest_pinned_gap_run"] = best
    return rep


def run_universe(names):
    out = []
    for name in names:
        oracle, D = next((o, d) for (n, o, d) in UNIVERSE if n == name)
        out.append(run_net(name, oracle, D))
        print(f"[net] {name}: A={out[-1]['armA']['total_queries']}q "
              f"({out[-1]['armA']['status']}), "
              f"R={out[-1]['armR']['total_queries']}q "
              f"({out[-1]['armR']['status']})", flush=True)
    return out


def strip_timings(obj):
    """Deep-remove timing fields for the P-DET byte-comparison."""
    if isinstance(obj, dict):
        return {k: strip_timings(v) for k, v in obj.items() if k != "seconds"}
    if isinstance(obj, list):
        return [strip_timings(v) for v in obj]
    return obj


def main():
    t0 = time.perf_counter()
    print("[smoke] pencil2 + bump-1/2, full protocol + legs 1-3 (skeleton §6)",
          flush=True)
    smoke = run_universe(["pencil2", "bump-1/2"])
    for r in smoke:
        for arm in ("armA", "armR"):
            if r[arm]["status"] != "halted-certified":
                raise SystemExit(f"[smoke] {r['name']} {arm} did not halt: "
                                 f"{r[arm]}")
    print("[smoke] ALL GREEN (legs 1-3, leg 5 on pencil2, both arms halted "
          "certified)", flush=True)

    print("[fire] full frozen universe (6 nets, both arms)", flush=True)
    res1 = run_universe([n for (n, _, _) in UNIVERSE])
    # leg 4 / P-DET: deterministic core computed twice, byte-identical
    # modulo timings.
    res2 = run_universe([n for (n, _, _) in UNIVERSE])
    if strip_timings(res1) != strip_timings(res2):
        raise SystemExit("[P-DET] double pass differs — determinism broken")
    print("[P-DET] byte-identical (timings excluded) — leg 4 GREEN",
          flush=True)

    payload = {
        "unit": "H050-P1",
        "skeleton": "audits/h050-active-recovery/skeleton.md (as amended §8, acb9339)",
        "caps": {"armA": CAP_A, "armR": CAP_R},
        "r_seed": R_SEED,
        "r_grid": R_GRID,
        "smoke": "green (pencil2 + bump-1/2, legs 1-3 + leg 5)",
        "p_det": "byte-identical double pass, timings excluded",
        "universe": res1,
        "wall_seconds": round(time.perf_counter() - t0, 3),
    }
    with open("results-h050p1.json", "w") as f:
        json.dump(payload, f, indent=1)
    print(f"[done] results-h050p1.json written; wall "
          f"{payload['wall_seconds']}s", flush=True)
    # console exchange-rate table
    print("\n[exchange-rate table] (A-total vs R-total vs |S|+2 rank bound)",
          flush=True)
    for r in res1:
        bound = r["n_candidates"] + 2
        print(f"{r['name']:>12}  D={r['D']:>3}  |S|={r['n_candidates']:>6}  "
              f"A={r['armA']['total_queries']:>6} "
              f"({r['armA']['status'][:12]})  "
              f"R={r['armR']['total_queries']:>6} "
              f"({r['armR']['status'][:12]})  bound={bound}", flush=True)


if __name__ == "__main__":
    main()
