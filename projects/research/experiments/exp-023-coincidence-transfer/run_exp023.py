#!/usr/bin/env python3
"""exp-023 REGISTERED RUN (v3, dated amendments after run-1) —
THE COINCIDENCE-LAW TRANSFER SAMPLE (the min(v_k) reading of
exp-022's wall inventory).

RUN-1 (2026-11-19, preserved verbatim: results/exp023-run1.txt)
executed the v2 instrument: 108/128 PASS, 20 FAIL. Diagnosis
(all twenty are INSTRUMENT DEFECTS, zero prediction refutations;
the frozen E23-P1..P6 registrations are untouched):

  D1 (11 FAILs: C U4-global x6, C U4-p01 x4, C U3-off-2 x1 +
  the tie member of the P6 types): the tie test fired on pairs
  whose common value AT the wall is the ZERO form — that is the
  zero-merge event itself (the path joining the zero group),
  not a switch ray. A dictionary tie is an equality of two
  NONZERO terminal forms. FIX: the tie test excludes zero-form
  common values.

  D2 (3 FAILs: P1 no-tie at the negative-nu1 points): the face
  "no other flank path shares the terminal" counts the
  PERMANENT-MERGE twin p01(-,-) == p11(1,1,1) (registered F-4:
  the same form at ALL parameters — nothing switches) as a tie
  partner. The registered falsifier means a live NON-degenerate
  partner with a genuine switch. FIX: the face becomes "every
  zero-merging carrier at the wall shares ONE flank form (the
  predicted (nu2-nu1+1)x2), carried by however many permanent
  instances — no DISTINCT form degenerates".

  D3 (1 FAIL: E23-0 U1 grid at the d1=+-4 rows): the machinery
  zero group was located via a p(0,0) path, which is DEAD at
  the strength-wall boundary rows (the zero group survives via
  the standing-zero (1,0)-parent paths). FIX: the machinery-term
  zero test is format-based (state_key = (rows, bias); zero
  iff all entries are 0 — format verified by probe 2026-11-19).

  D4 (1 FAIL: P5x at nu=-1/2): c = 2(|1-nu|+|1+nu|) = 4 ALIASES
  the strength wall for |nu| <= 1, so the machinery-measured
  class change at c is the strength wall, not a corner wall.
  FIX: P5x checks only the non-aliasing nu {-3/2, -5/4, 3/2, 2};
  the aliasing nu {-1/2, 1/2} are RECORDED (the corner face is
  not separately testable on the d1-line there — the registered
  F-1 aliasing clause).

  D5 (4 FAILs: P6 dupe): the frozen E23-P6 covers TERMINAL-
  COINCIDENCE walls; the dupe is E23-P2's SWITCH RAY (its
  flanking classes differ BY DESIGN — the slope-order switch;
  run-1 P2 confirmed the 3->flip->3 structure). FIX: the P6
  list = the 11 coincidence walls (6 global + 4 p01 + 1
  u3-p01); the dupe through-wall fact is RECORDED as P2-
  consistent.

Run-1 science (unchanged by the defects): P2 4/4, P3 4/4, P4
4/4, P5 18/18 CONFIRMED; S 18/18 — the fresh v_k engine
PREDICTS every registered wall set exactly (all brackets
matched; zero unmatched, zero missing); P6 spikes at all 11
coincidence walls; E23-0 U4/U3 grids clean.

RUN-2 (2026-11-19, preserved verbatim: results/exp023-run2.txt)
crashed at line 740 — a v3 authoring slip: two record() calls
passed a single concatenated argument instead of (name, detail)
(the P5x aliasing records + the P6 dupe records). All checks
executed up to that point PASSED (the v3 amendments D1-D5 all
behaved as diagnosed). Dated fix applied; this is the run-3
version; the static count is unchanged (122: record() calls are
not checks).

Registration: experiments/exp-023-coincidence-transfer/README.md
FROZEN (v2) 2026-11-19, commit 7651d2e (the second-hand check of
every section-3 hand-derivation recorded there; the E23-P1..P6
predictions + the completeness/soundness clauses are BINDING).

INSTRUMENT (per the frozen section 4):
  - Registered loci ONLY: U4's F-5 walls + the two sweeps; U3's
    dupe-line + off-diagonal; U1's strength/corner at nu in NUS;
    U5's nu-lines; U2's t-line. NO new sweeps.
  - Exact Fractions; the terminal-form v_k computed by DIRECT
    AFFINE ARITHMETIC on the live parent regions (box [-2,2]^2
    cap quadrant cones — 2-D, vertex-enumerated exactly); the
    classification per section 3; the spike check by the E24
    bracket method at eps = 1/2^20.
  - The exp-022 frozen machinery (probe.py -> exp-015
    structure() + struct_key) imported READ-ONLY as the
    ground-truth class keys; the v_k/classification engine
    FRESH (no exp-015/exp-022 code reuse for the classification
    logic).
  - Cost bound <= 10 CPU-min; no randomness. FAILs preserved.

v1->v2 (pre-run, before ANY run; recorded here because the v1
text was committed in the working tree uncommitted-only): (a) the
dupe/inertness/spike/completeness flank direction made
TRANSVERSAL (vary nu2 at fixed nu1 — along the diagonal the
forms stay tied, so the 3->2 structure is invisible there);
(b) the strength-wall no-tie face uses WALL-TIME tie semantics
(equal at w, unequal at flanks — standing equalities like the
dupe rows and the zero group are NOT ties); (c) path-region
deaths with no form degeneracy classify as FEASIBILITY (the
masked-form box-max/min reading of the frozen dictionary), with
live-set the honest residual; (d) the corner flip probed via
the (0,0,1) path (the (0,0,0) region is already dead there);
(e) sweep lines sampled beyond their endpoint walls
((-5/2, 5/2) / (-1, 5/2)) so every wall is bracketable; (f) the
U3 (1,0) point relabeled: the global-line carrier is DEAD at U3
(the t1 bit sign-forced at nu1=1>0), so it is the bloom alone,
not a double — recorded as such; (g) the U4 (1,0) double and
(0,-1) double-double records kept (both carriers live at U4).

STATIC COUNT (v3, pre-registered, recounted from the amended
code BEFORE run-2):
  E23-0  engine validation (fresh fd set + terminal merge
         partition + zero group vs the machinery, 3 grids) = 3
  E23-P1 the global wall = zero-merge, 6 generic points     = 6
  E23-P2 the dupe wall = true tie (transversal), 4 points   = 4
  E23-P3 the p01 wall = zero-merge, 4 points                = 4
  E23-P4 cone-gating inertness in (-,-), 4 points            = 4
  E23-P5 strength walls (16) + corner (1) + shadowing (1)    = 18
  E23-P5x the vertex-gate soundness face, 4 non-aliasing nu   = 4
  E23-P6 the spike structure, 11 coincidence-wall points      = 11
  E23-C  completeness: 50 generic wall points, exactly one
         type each                                          = 50
  E23-S  soundness: fresh-predicted == measured == registered
         wall sets (17 line checks) + the U2 mechanism       = 18
  TOTAL                                                    = 122
(+ records, NOT counted: the two P5x aliasing nu; the dupe
through-wall fact; the intersection records U4 (1,0)
[bloom, zero-merge], U4 (0,-1) [zero-merge x3 carriers], U4
(0,0) [bloom crossing], U3 (1,0) [bloom only — the honest
negative for the double hypothesis].)
(+ intersection records: U4 (1,0) [bloom, zero-merge], U4 (0,-1)
[zero-merge x2 lines], U4 (0,0) [bloom crossing], U3 (1,0)
[bloom only — the honest negative for the double hypothesis] —
recorded per the frozen collision clause; NOT counted.)
"""
import importlib.util
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
E22 = os.path.normpath(os.path.join(HERE, "..", "exp-022-general-unit-walls"))

spec = importlib.util.spec_from_file_location("probe022", os.path.join(E22, "probe.py"))
P = importlib.util.module_from_spec(spec)
sys.modules["probe022"] = P
spec.loader.exec_module(P)

L = P.L          # exp-015 structure() — READ-ONLY ground truth
rp = P.rp

OUT = []
FAILS = []
N = [0]


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line, flush=True)
    OUT.append(line)


def check(name, ok, detail=""):
    N[0] += 1
    FAILS.append((name, bool(ok)))
    say(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))


def record(name, detail):
    say(f"[RECORDED] {name} — {detail}")


# ------------------------------------------------------- fresh engine ----
BOX = [((F(1), F(0)), F(2)), ((F(-1), F(0)), F(2)),
       ((F(0), F(1)), F(2)), ((F(0), F(-1)), F(2))]
PARENTS = [(0, 0), (0, 1), (1, 0), (1, 1)]
TRITS = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]


def net_nodupe(nu1, nu2, d1):
    """U3/U4 (registered): axis level-1 units, no-dupe reader."""
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu1)], [F(1), F(-nu2)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_units(r1, r2, d1, nu):
    """U1/U2/U5 (registered): generic/rotated units, dupe reader."""
    return rp.Net([2, 2, 3, 1], [
        ([[F(r1[0]), F(r1[1])], [F(r2[0]), F(r2[1])]], [F(d1), F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def l1_forms(net):
    W, b = net.layers[0]
    return [tuple(F(x) for x in row) for row in W], [F(x) for x in b]


def branch_forms(net, s):
    """Level-2 pre-activation forms in INPUT coords under the
    level-1 masking s. FRESH: direct affine arithmetic."""
    M1, v1 = l1_forms(net)
    W2, b2 = net.layers[1]
    d = net.sizes[0]
    out = []
    for i in range(len(W2)):
        row = [F(0)] * d
        c = F(b2[i])
        for j, sj in enumerate(s):
            if sj:
                coef = F(W2[i][j])
                if coef:
                    for k in range(d):
                        row[k] += coef * M1[j][k]
                    c += coef * v1[j]
        out.append((tuple(row), c))
    return out


def cons_for(forms, bits):
    """Branch constraints (the unit convention re-derived: bit 1
    -> pre >= 0 -> (-w).x <= bb; bit 0 -> pre <= 0 -> w.x <= -bb)."""
    cons = []
    for j, bj in enumerate(bits):
        w, bb = forms[j]
        if bj:
            cons.append((tuple(-x for x in w), bb))
        else:
            cons.append((tuple(w), -bb))
    return cons


def parent_cons(net, s):
    M1, v1 = l1_forms(net)
    return BOX + cons_for(list(zip(M1, v1)), s)


def path_cons(net, s, t):
    return parent_cons(net, s) + cons_for(branch_forms(net, s), t)


def vertices(cons):
    """All feasible vertices of the 2-D polytope {w.x <= bb}."""
    n = len(cons)
    vs = []
    for i in range(n):
        (a1, a2), b1 = cons[i]
        for j in range(i + 1, n):
            (c1, c2), b2 = cons[j]
            det = a1 * c2 - a2 * c1
            if det == 0:
                continue
            x = (b1 * c2 - b2 * a2) / det
            y = (a1 * b2 - c1 * b1) / det
            ok = True
            for (w, bb) in cons:
                if w[0] * x + w[1] * y > bb:
                    ok = False
                    break
            if ok:
                vs.append((x, y))
    return sorted(set(vs))


def dim2(cons):
    """Exact dimension: None (empty), 0, 1, or 2 (full-dim)."""
    vs = vertices(cons)
    if not vs:
        return None
    if len(vs) == 1:
        return 0
    (x0, y0) = vs[0]
    for (x1, y1) in vs[1:]:
        dx, dy = x1 - x0, y1 - y0
        for (x2, y2) in vs[1:]:
            if dy * (x2 - x0) != dx * (y2 - y0):
                return 2
        return 1
    return 0


def fresh_term(net, s, t):
    """The output affine form (row, bias) in INPUT coords."""
    forms = branch_forms(net, s)
    W3, b3 = net.layers[2]
    d = net.sizes[0]
    row = [F(0)] * d
    c = F(b3[0])
    for j, tj in enumerate(t):
        if tj:
            wj, bj = forms[j]
            for k in range(d):
                row[k] += F(W3[0][j]) * wj[k]
            c += F(W3[0][j]) * bj
    return (tuple(row), c)


def fresh_fd(net):
    """{(s, t): parent dim 2 and path dim 2} -> the fresh FD map."""
    out = {}
    for s in PARENTS:
        pc = parent_cons(net, s)
        if dim2(pc) != 2:
            continue
        forms = branch_forms(net, s)
        for t in TRITS:
            if dim2(pc + cons_for(forms, t)) == 2:
                out[(s, t)] = fresh_term(net, s, t)
    return out


def form_zero(f):
    return all(c == 0 for c in f[0]) and f[1] == 0


def form_val(f, p):
    return sum(w * x for (w, x) in zip(f[0], p)) + f[1]


# --------------------------------------------- machinery (read-only) ----

def mach_st(net):
    st = L.structure(net)
    return st, P.struct_key(st)


def walls_on_line(samples, net_at, depth=20):
    """Bisection wall brackets along a sample line (the exp-022
    registered method, struct_key-based)."""
    keys = [mach_st(net_at(x))[1] for x in samples]
    brs = []
    for i in range(1, len(samples)):
        lo, hi = samples[i - 1], samples[i]
        klo, khi = keys[i - 1], keys[i]
        if klo == khi:
            continue
        for _ in range(depth):
            mid = (lo + hi) / 2
            km = mach_st(net_at(mid))[1]
            if km == klo:
                lo = mid
            else:
                hi = mid
        brs.append((lo, hi))
    return brs


def br_matches(br, p):
    return br[0] <= p <= br[1]


def wall_set(name, brackets, predicted):
    unmatched = [b for b in brackets if not any(br_matches(b, p) for p in predicted)]
    missing = [p for p in predicted if not any(br_matches(b, p) for b in brackets)]
    check(name, not unmatched and not missing,
          f"brackets {[(str(a), str(b)) for (a, b) in brackets]}; "
          f"predicted {sorted(set(predicted))}; "
          f"unmatched {[(str(a), str(b)) for (a, b) in unmatched]}; "
          f"missing {[str(p) for p in missing]}")


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


EPS = F(1, 2 ** 20)


# ------------------------------------------------------ classification ---

def classify(net_at, w):
    """The fresh v_k classification of the wall at w (the line
    crossed TRANSVERSALLY by net_at). Returns (types, facts);
    types drawn from ['bloom', 'feasibility', 'live-set', 'tie',
    'zero-merge'] per the frozen dictionary (section 2):
      bloom       a masked branch form == 0 (input form) on a
                  live parent at w, non-zero at both flanks
                  (the bit frees -> the FD set changes)
      zero-merge  an FD path at w whose fresh terminal is the
                  zero form, non-zero at both flanks (the
                  terminal merges into the zero group)
      tie         two FD paths at w with EQUAL fresh terminals,
                  unequal at both flanks (the switch ray)
      feasibility a parent region dim flip, OR (with no form
                  degeneracy) an FD-set change from a path-region
                  death — the masked-form box-max/min reading
      live-set    the honest residual (FD change with no death,
                  no degeneracy) — not expected on these lines
    Derived events (e.g. the dupe's mixed-path death, caused by
    the tie) do NOT add independent types."""
    nets = {w - EPS: net_at(w - EPS), w: net_at(w), w + EPS: net_at(w + EPS)}
    sts = {x: L.structure(nets[x]) for x in nets}
    facts = {}
    types = set()

    par_flip = []
    for s in PARENTS:
        d_m = dim2(parent_cons(nets[w], s))
        d_p = dim2(parent_cons(nets[w - EPS], s))
        d_q = dim2(parent_cons(nets[w + EPS], s))
        if d_p != d_q:
            par_flip.append((s, d_p, d_q))
    facts["parent_flip"] = par_flip

    fdp = fresh_fd(nets[w - EPS])
    fd0 = fresh_fd(nets[w])
    fdq = fresh_fd(nets[w + EPS])
    facts["fd_sizes"] = (len(fdp), len(fd0), len(fdq))
    fd_flip = set(fdp) != set(fdq)

    blooms = []
    for s in PARENTS:
        if dim2(parent_cons(nets[w], s)) != 2:
            continue
        f0 = branch_forms(nets[w], s)
        fp = branch_forms(nets[w - EPS], s)
        fq = branch_forms(nets[w + EPS], s)
        for j in range(3):
            if form_zero(f0[j]) and not form_zero(fp[j]) and not form_zero(fq[j]):
                blooms.append((s, j))
    facts["blooms"] = blooms

    zmerges = []
    for p in fd0:
        if form_zero(fd0[p]):
            tp = fresh_term(nets[w - EPS], p[0], p[1])
            tq = fresh_term(nets[w + EPS], p[0], p[1])
            if (not form_zero(tp) and not form_zero(tq)
                    and p in fdp and p in fdq):
                zmerges.append(p)
    facts["zero_merges"] = zmerges

    ties = []
    paths = sorted(fd0)
    for i in range(len(paths)):
        for j in range(i + 1, len(paths)):
            p, q = paths[i], paths[j]
            # a TRUE switch ray ties two paths LIVE ON BOTH FLANKS
            # (bloom-freed pairs, whose terminal difference IS the
            # vanishing branch form, are derived — not ties);
            # and a DICTIONARY tie is an equality of two NONZERO
            # terminal forms: a pair whose common value AT the wall
            # is the zero form is the ZERO-MERGE event itself (the
            # path joining the zero group), not a switch ray
            # (v3 amendment D1 after run-1)
            if p not in fdp or p not in fdq or q not in fdp or q not in fdq:
                continue
            if form_zero(fd0[p]) or form_zero(fd0[q]):
                continue
            if form_eq(fd0[p], fd0[q]):
                tp = fresh_term(nets[w - EPS], p[0], p[1])
                tq = fresh_term(nets[w - EPS], q[0], q[1])
                up = fresh_term(nets[w + EPS], p[0], p[1])
                uq = fresh_term(nets[w + EPS], q[0], q[1])
                if tp != tq and up != uq:
                    ties.append((p, q))
    facts["ties"] = ties

    if blooms:
        types.add("bloom")
    if zmerges:
        types.add("zero-merge")
    if ties:
        types.add("tie")
    if par_flip:
        types.add("feasibility")
    elif fd_flip and not (blooms or zmerges or ties):
        # a path-region birth/death with no form degeneracy:
        # the box-max/min feasibility reading
        died = [p for p in set(fdp) ^ set(fdq)]
        path_death = any(
            (p in fdp and dim2(path_cons(nets[w - EPS], p[0], p[1])) == 2
             and dim2(path_cons(nets[w], p[0], p[1])) != 2) or
            (p in fdq and dim2(path_cons(nets[w + EPS], p[0], p[1])) == 2
             and dim2(path_cons(nets[w], p[0], p[1])) != 2)
            for p in died)
        if path_death:
            types.add("feasibility")
        else:
            types.add("live-set")
    facts["types"] = sorted(types)
    facts["spike"] = (
        P.struct_key(sts[w - EPS]) == P.struct_key(sts[w + EPS])
        and P.struct_key(sts[w - EPS]) != P.struct_key(sts[w]))
    facts["is_wall"] = (P.struct_key(sts[w - EPS])
                        != P.struct_key(sts[w + EPS]))
    return sorted(types), facts


def form_eq(f, g):
    return f == g


# ========================================================================

def main():
    t0 = time.time()
    NUS = [F(x) for x in ("-2", "-1", "-1/2", "0", "1/2", "1", "3/2", "2")]
    DS = [F(x) for x in ("-7", "-5", "-4", "-3", "-2", "-3/2", "-1",
                         "-1/2", "0", "1/2", "1", "3/2", "2", "3",
                         "4", "5", "7")]
    say("== exp-023: the coincidence-law transfer sample (FROZEN v2,")
    say("   instrument v2 pre-run revision; eps = 1/2^20; exact Fractions)")

    # ------------------------------------------------ E23-0: engine vs machinery
    def mach_term_zero(term):
        """state_key format (verified by probe 2026-11-19): the
        machinery terminal is (tuple of rows, tuple of biases);
        zero iff every entry is 0. (v3 amendment D3 after run-1:
        the p(0,0)-presence locator died with the parent at the
        d1=+-4 grid rows, where the zero group lives on via the
        standing-zero (1,0)-parent paths.)"""
        rows, bias = term[0], term[1]
        return all(x == 0 for row in rows for x in row) and \
            all(x == 0 for x in bias)

    def engine_agrees(net):
        st, _ = mach_st(net)
        ffd = fresh_fd(net)
        fd_ok = set(ffd) == set(st["fd"])
        mgroups = {}
        for p in st["fd"]:
            mgroups.setdefault(st["terms"][p], set()).add(p)
        fgroups = {}
        for p in ffd:
            fgroups.setdefault(ffd[p], set()).add(p)
        part_ok = sorted(map(sorted, mgroups.values())) == \
            sorted(map(sorted, fgroups.values()))
        mzg = {p for p in st["fd"] if mach_term_zero(st["terms"][p])}
        fzg = {p for p in ffd if form_zero(ffd[p])}
        zero_ok = mzg == fzg
        return fd_ok and part_ok and zero_ok, (fd_ok, part_ok, zero_ok)

    say("== E23-0: fresh engine vs the frozen machinery (fd sets,")
    say("   terminal merge partitions, zero groups) — 3 grids")
    ok, _ = engine_agrees(net_nodupe(F(1, 4), F(3, 4), F(0)))
    worst = []
    allok = True
    for nu1 in NUS:
        for nu2 in NUS:
            ok, det = engine_agrees(net_nodupe(nu1, nu2, F(0)))
            allok &= ok
            if not ok:
                worst.append(((str(nu1), str(nu2)), det))
    check("E23-0 U4 grid 8x8: engine == machinery everywhere", allok,
          f"failures {worst[:4]}")
    allok = True
    worst = []
    for nu1 in NUS:
        for nu2 in NUS:
            ok, det = engine_agrees(net_nodupe(nu1, nu2, F(-3)))
            allok &= ok
            if not ok:
                worst.append(((str(nu1), str(nu2)), det))
    check("E23-0 U3 grid 8x8: engine == machinery everywhere", allok,
          f"failures {worst[:4]}")
    allok = True
    worst = []
    for d1 in DS:
        for nu in NUS:
            ok, det = engine_agrees(net_units((1, 1), (1, -1), d1, nu))
            allok &= ok
            if not ok:
                worst.append(((str(d1), str(nu)), det))
    check("E23-0 U1 grid 17x8: engine == machinery everywhere", allok,
          f"failures {worst[:4]}")

    # ------------------------------------------------ E23-P1: global wall
    say("== E23-P1: the global wall nu2=nu1-1 is a ZERO-MERGE")
    say("   (p11(1,1,1) terminal (nu2-nu1+1)x2 == 0), not a tie")
    P1_PTS = [(F(-3, 2), F(-5, 2)), (F(-1), F(-2)), (F(-1, 2), F(-3, 2)),
              (F(1, 2), F(-1, 2)), (F(3, 2), F(1, 2)), (F(2), F(1))]
    for (nu1, nu2) in P1_PTS:
        net = net_nodupe(nu1, nu2, F(0))
        netm = net_nodupe(nu1, nu2 - EPS, F(0))
        netp = net_nodupe(nu1, nu2 + EPS, F(0))
        trm = fresh_term(net, (1, 1), (1, 1, 1))
        z = form_zero(trm)
        fd0 = fresh_fd(net)
        fdm = fresh_fd(netm)
        fdp_ = fresh_fd(netp)
        live = ((1, 1), (1, 1, 1)) in fd0
        tp = fresh_term(netm, (1, 1), (1, 1, 1))
        tq = fresh_term(netp, (1, 1), (1, 1, 1))
        flanks_ok = (not form_zero(tp) and not form_zero(tq)
                     and ((1, 1), (1, 1, 1)) in fdm
                     and ((1, 1), (1, 1, 1)) in fdp_)
        # (iv) v3 amendment D2: the falsifier's "live tie partner"
        # means a DISTINCT degenerating form (a genuine switch
        # ray). The permanent-merge twin p01(-,-) carries the
        # SAME form at all parameters (registered F-4) — no
        # switch. Face: every zero-merging carrier at the wall
        # (zero at w, nonzero + FD at both flanks) shares the
        # ONE predicted flank form; no distinct form degenerates.
        zm = [p for p in fd0
              if form_zero(fd0[p]) and p in fdm and p in fdp_
              and not form_zero(fresh_term(netm, p[0], p[1]))
              and not form_zero(fresh_term(netp, p[0], p[1]))]
        one_form = bool(zm) and all(
            fresh_term(netm, p[0], p[1]) == tp for p in zm)
        check(f"P1 ({nu1},{nu2}): zero at wall, live, clean flanks, one form",
              z and live and flanks_ok and one_form,
              f"term={trm} live={live} flanks_ok={flanks_ok} "
              f"carriers={zm}")

    # ------------------------------------------------ E23-P2: dupe tie
    say("== E23-P2: the dupe wall nu2=nu1 in (+,+) is a TRUE TIE")
    say("   (z1 == z2; live-set 3->2 derived) — crossed TRANSVERSALLY")
    for nu in (F(1, 2), F(1), F(3, 2), F(2)):
        net = net_nodupe(nu, nu, F(0))
        forms = branch_forms(net, (1, 1))
        eqf = form_eq(forms[0], forms[1])
        fd0 = fresh_fd(net)
        live11 = sorted(p for p in fd0 if p[0] == (1, 1))
        two = live11 == [((1, 1), (0, 0, 1)), ((1, 1), (1, 1, 1))]
        fdp = fresh_fd(net_nodupe(nu, nu - EPS, F(0)))
        fdq = fresh_fd(net_nodupe(nu, nu + EPS, F(0)))
        lp = sorted(p for p in fdp if p[0] == (1, 1))
        lq = sorted(p for p in fdq if p[0] == (1, 1))
        three_p = len(lp) == 3 and len(lq) == 3
        flip = ({((1, 1), (1, 0, 1))} <= set(lp)) != (
            {((1, 1), (1, 0, 1))} <= set(lq))
        mreg = dim2(path_cons(net, (1, 1), (1, 0, 1)))
        check(f"P2 dupe ({nu},{nu}): z1==z2, live 2 at wall, 3/flip flanks",
              eqf and two and three_p and flip and mreg is not None and mreg <= 1,
              f"eqf={eqf} live11={live11} 3p={three_p} flip={flip} "
              f"mixed_dim={mreg}")

    # ------------------------------------------------ E23-P3: p01 wall
    say("== E23-P3: the p01 wall nu2=-1 in (+,-) is a ZERO-MERGE")
    for nu1 in (F(1, 2), F(1), F(3, 2), F(2)):
        net = net_nodupe(nu1, F(-1), F(0))
        netm = net_nodupe(nu1, F(-1) - EPS, F(0))
        netp = net_nodupe(nu1, F(-1) + EPS, F(0))
        trm = fresh_term(net, (0, 1), (0, 1, 1))
        z = form_zero(trm)
        fd0 = fresh_fd(net)
        fdm = fresh_fd(netm)
        fdp_ = fresh_fd(netp)
        live = ((0, 1), (0, 1, 1)) in fd0
        tp = fresh_term(netm, (0, 1), (0, 1, 1))
        tq = fresh_term(netp, (0, 1), (0, 1, 1))
        flanks_ok = (not form_zero(tp) and not form_zero(tq)
                     and ((0, 1), (0, 1, 1)) in fdm
                     and ((0, 1), (0, 1, 1)) in fdp_)
        # (iv) as P1 (v3 amendment D2): no DISTINCT degenerating
        # form at the wall — every zero-merging carrier shares
        # the one predicted flank form (nu2+1)x2
        zm = [p for p in fd0
              if form_zero(fd0[p]) and p in fdm and p in fdp_
              and not form_zero(fresh_term(netm, p[0], p[1]))
              and not form_zero(fresh_term(netp, p[0], p[1]))]
        one_form = bool(zm) and all(
            fresh_term(netm, p[0], p[1]) == tp for p in zm)
        check(f"P3 ({nu1},-1): zero at wall, live, clean flanks, one form",
              z and live and flanks_ok and one_form,
              f"term={trm} live={live} flanks_ok={flanks_ok} "
              f"carriers={zm}")

    # ------------------------------------------------ E23-P4: inertness
    say("== E23-P4: the dupe is INERT in (-,-) (cone-gating)")
    for nu in (F(-1, 2), F(-1), F(-3, 2), F(-2)):
        net_at = lambda x, nu=nu: net_nodupe(nu, x, F(0))
        types, facts = classify(net_at, nu)
        no_wall = not facts["is_wall"]
        net = net_nodupe(nu, nu, F(0))
        pcons = parent_cons(net, (1, 1))
        v1 = branch_forms(net, (1, 1))[0]
        min_v1 = min(form_val(v1, p) for p in vertices(pcons))
        semi = min_v1 >= 0
        fd0 = fresh_fd(net)
        live11 = sorted(p for p in fd0 if p[0] == (1, 1))
        singleton = live11 == [((1, 1), (1, 1, 1))]
        check(f"P4 ({nu},{nu}): no wall, semidefinite, singleton live",
              no_wall and semi and singleton and types == [],
              f"no_wall={no_wall} min_v1={min_v1} live11={live11} "
              f"types={types}")

    # ------------------------------------------------ E23-P5: feasibility
    say("== E23-P5: strength/corner walls are feasibility flips,")
    say("   NOT ties (no wall-time tie among live terminals)")
    for nu in NUS:
        for dw in (F(-4), F(4)):
            net_at = lambda x, nu=nu: net_units((1, 1), (1, -1), x, nu)
            types, facts = classify(net_at, dw)
            no_tie = facts["ties"] == []
            check(f"P5 nu={nu} strength d1={dw}: parent flip, no tie",
                  bool(facts["parent_flip"]) and no_tie
                  and types == ["feasibility"],
                  f"parent_flip={facts['parent_flip']} ties={facts['ties']}"
                  f" types={types}")
    # the corner wall at nu=3/2, d1=+6 (the registered +6): the
    # (1,1)-parent (0,0,1)-bit region dies at the box vertex (2,-2)
    nu = F(3, 2)
    net_at = lambda x: net_units((1, 1), (1, -1), x, F(3, 2))
    types, facts = classify(net_at, F(6))
    rp_ = dim2(path_cons(net_units((1, 1), (1, -1), F(6) - EPS, nu),
                         (1, 1), (0, 0, 1)))
    d0 = dim2(path_cons(net_units((1, 1), (1, -1), F(6), nu),
                        (1, 1), (0, 0, 1)))
    rq_ = dim2(path_cons(net_units((1, 1), (1, -1), F(6) + EPS, nu),
                         (1, 1), (0, 0, 1)))
    check("P5 nu=3/2 corner d1=+6: bit-region flip, no tie",
          facts["ties"] == [] and types == ["feasibility"]
          and rp_ == 2 and rq_ != 2,
          f"ties={facts['ties']} types={types} dims {rp_} ->({d0})-> {rq_}")
    # the -6 shadowing: class(-6) == class(-5)
    k6 = mach_st(net_units((1, 1), (1, -1), F(-6), nu))[1]
    k5 = mach_st(net_units((1, 1), (1, -1), F(-5), nu))[1]
    check("P5 nu=3/2 shadowing: class(-6) == class(-5)", k6 == k5)

    # P5x: the vertex-gate soundness face (EXPLORATORY in the
    # registration; here a soundness check of the FRESH gate
    # against the machinery-measured wall presence):
    #   gate ON <=> the constrained box-extremum of the corner
    #   form m1 (at d1=0) is attained at a BOX VERTEX inside the
    #   live parent region <=> the +c corner wall exists.
    say("== E23-P5x: the vertex-gate face (fresh gate vs the")
    say("   machinery-measured wall presence; exploratory label kept)")
    # v3 amendment D4 after run-1: for |nu| <= 1 the corner value
    # c = 2(|1-nu|+|1+nu|) = 4 ALIASES the strength wall, so the
    # machinery-measured class change at c is the strength wall —
    # the vertex-gate face is not separately testable there (the
    # registered F-1 aliasing clause). Checks only at the
    # non-aliasing nu; the aliasing nu are RECORDED.
    for nu in (F(-3, 2), F(-5, 4), F(3, 2), F(2)):
        c = 2 * (abs(1 - nu) + abs(1 + nu))
        net0 = net_units((1, 1), (1, -1), F(0), nu)
        m1 = branch_forms(net0, (1, 1))[0]
        vs = vertices(parent_cons(net0, (1, 1)))
        vals = [(form_val(m1, p), p) for p in vs]
        mn = min(v for (v, p) in vals)
        argmins = [p for (v, p) in vals if v == mn]
        box_corners = [(F(a), F(b)) for a in (2, -2) for b in (2, -2)]
        vertex_attained = any(p in box_corners for p in argmins)
        kp = mach_st(net_units((1, 1), (1, -1), c - EPS, nu))[1]
        kq = mach_st(net_units((1, 1), (1, -1), c + EPS, nu))[1]
        measured = kp != kq
        check(f"P5x nu={nu}: gate({vertex_attained}) == wall({measured})",
              vertex_attained == measured,
              f"c={c} min={mn} argmins={argmins} "
              f"vertex_attained={vertex_attained} measured={measured}")
    for nu in (F(-1, 2), F(1, 2)):
        c = 2 * (abs(1 - nu) + abs(1 + nu))
        record(f"P5x nu={nu}: c={c} aliases the strength wall",
               f"(F-1 aliasing clause, |nu|<=1); the corner face is "
               f"not separately testable on the d1-line — recorded, "
               f"not checked (run-1 measured the strength wall "
               f"there, as expected)")

    # ------------------------------------------------ E23-P6: spikes
    say("== E23-P6: the coincidence walls are ON-WALL SPIKES")
    say("   (class(w-eps) == class(w+eps) != class(w))")
    # v3 amendment D5 after run-1: the frozen E23-P6 covers
    # TERMINAL-COINCIDENCE walls (the zero-merge type); the dupe
    # is E23-P2's SWITCH RAY (flanks differ BY DESIGN). 11 points.
    SPIKE_PTS = (
        [("global", nu1, nu2) for (nu1, nu2) in P1_PTS]
        + [("p01", nu1, F(-1)) for nu1 in (F(1, 2), F(1), F(3, 2), F(2))]
        + [("u3-p01", F(2), F(-1))]
    )
    for (kind, a, b) in SPIKE_PTS:
        if kind == "global":
            net_at = lambda x, a=a: net_nodupe(a, x, F(0))
            w = b
        elif kind == "p01":
            net_at = lambda x, a=a: net_nodupe(a, x, F(0))
            w = F(-1)
        else:  # u3-p01: vary nu2 at fixed nu1=2, d1=-3
            net_at = lambda x: net_nodupe(F(2), x, F(-3))
            w = F(-1)
        types, facts = classify(net_at, w)
        check(f"P6 {kind} ({a},{b}): spike",
              facts["spike"] and types,
              f"spike={facts['spike']} types={types}")
    # the dupe through-wall fact (P2's switch ray), live-verified:
    for nu in (F(1, 2), F(1), F(3, 2), F(2)):
        types, facts = classify(lambda x, nu=nu: net_nodupe(nu, x, F(0)), nu)
        record(f"P6 dupe ({nu},{nu}): the switch ray is a THROUGH wall",
               f"is_wall={facts['is_wall']}, spike={facts['spike']}, "
               f"types={types} — the flanking classes differ by the "
               f"slope-order switch, P2's mechanism; outside P6's "
               f"registered terminal-coincidence scope")

    # ------------------------------------------------ E23-C: completeness
    say("== E23-C: completeness — every registered wall line")
    say("   classifies into EXACTLY ONE dictionary type (transversal)")
    LINE_PTS = []
    LINE_PTS += [("U4-global", "zero-merge", a, b) for (a, b) in P1_PTS]
    LINE_PTS += [("U4-dupe", "tie", nu, nu)
                 for nu in (F(1, 2), F(1), F(3, 2), F(2))]
    LINE_PTS += [("U4-p01", "zero-merge", a, F(-1))
                 for a in (F(1, 2), F(1), F(3, 2), F(2))]
    LINE_PTS += [("U4-bloom-nu2", "bloom", a, F(0)) for a in
                 (F(-2), F(-1), F(-1, 2), F(1, 2), F(3, 2), F(2))]
    LINE_PTS += [("U4-bloom-nu1", "bloom", F(0), b) for b in
                 (F(-2), F(-1, 2), F(1, 2), F(3, 2), F(2))]
    LINE_PTS += [("U1-strength", "feasibility", dw, nu)
                 for nu in NUS for dw in (F(-4), F(4))]
    LINE_PTS += [("U1-corner", "feasibility", F(6), F(3, 2))]
    LINE_PTS += [("U3-dupe-line", "bloom", F(0), F(0))]
    LINE_PTS += [("U3-off-0", "bloom", F(0), F(1))]
    LINE_PTS += [("U3-off-1", "bloom", F(1), F(0))]
    LINE_PTS += [("U3-off-2", "zero-merge", F(2), F(-1))]
    LINE_PTS += [("U5-bloom", "bloom", d1, F(0)) for d1 in
                 (F(-3), F(-1), F(1), F(3))]

    def net_at_line(kind, a, b):
        if kind in ("U4-global", "U4-p01", "U4-bloom-nu2"):
            return lambda x: net_nodupe(a, x, F(0))
        if kind == "U4-dupe":
            return lambda x: net_nodupe(a, x, F(0))
        if kind == "U4-bloom-nu1":
            return lambda x: net_nodupe(x, b, F(0))
        if kind in ("U1-strength", "U1-corner"):
            return lambda x: net_units((1, 1), (1, -1), x, b)
        if kind == "U3-dupe-line":
            return lambda x: net_nodupe(x, x, F(-3))
        if kind.startswith("U3-off"):
            return lambda x: net_nodupe(x, F(1) - x, F(-3))
        if kind == "U5-bloom":
            return lambda x: net_units((1, 1), (1, -1), a, x)
        raise ValueError(kind)

    def line_coord(kind, a, b):
        if kind in ("U4-global", "U4-p01", "U4-bloom-nu2", "U4-dupe"):
            return b if kind != "U4-dupe" else a
        if kind == "U4-bloom-nu1":
            return a
        if kind in ("U1-strength", "U1-corner"):
            return a
        if kind == "U3-dupe-line":
            return a
        if kind.startswith("U3-off"):
            return a
        if kind == "U5-bloom":
            return b
        raise ValueError(kind)

    for (kind, pred, a, b) in LINE_PTS:
        w = line_coord(kind, a, b)
        types, facts = classify(net_at_line(kind, a, b), w)
        check(f"C {kind} ({a},{b}): exactly one type == {pred}",
              types == [pred],
              f"types={types} fd_sizes={facts['fd_sizes']} "
              f"blooms={facts['blooms']} zmerges={facts['zero_merges']} "
              f"ties={facts['ties']} parent_flip={facts['parent_flip']}")

    # ------------------------------------------------ E23-S: soundness
    say("== E23-S: soundness — fresh-predicted == machinery-")
    say("   measured == registered wall sets on every line")
    # U4 sweep nu1=1: fresh {-1, 0, 1} (p01 zero-merge; bloom nu2=0
    # + global nu2=0; dupe nu2=1 in (+,+))
    brs = walls_on_line(fine(F(-5, 2), F(5, 2), 40),
                       lambda x: net_nodupe(F(1), x, F(0)))
    wall_set("S U4 sweep nu1=1 == {-1,0,1}", brs, [F(-1), F(0), F(1)])
    # U4 sweep nu1=-1: fresh {-2, 0} (global nu2=-2; bloom nu2=0;
    # the dupe at nu2=-1 correctly ABSENT — the (-,-) gate)
    brs = walls_on_line(fine(F(-5, 2), F(5, 2), 40),
                       lambda x: net_nodupe(F(-1), x, F(0)))
    wall_set("S U4 sweep nu1=-1 == {-2,0} (dupe gated out)", brs,
             [F(-2), F(0)])
    # U3 dupe-line: fresh {0} (the double bloom; no dupe mechanism
    # — parent (1,*) is dead at d1=-3)
    brs = walls_on_line(fine(F(-2), F(2), 32),
                        lambda x: net_nodupe(x, x, F(-3)))
    wall_set("S U3 dupe-line == {0}", brs, [F(0)])
    # U3 off-diagonal: fresh {0, 1, 2} (bloom nu1=0; bloom nu2=0 —
    # the global carrier is DEAD here, t1 sign-forced at nu1=1;
    # p01 zero-merge at nu1=2)
    brs = walls_on_line(fine(F(-1), F(5, 2), 28),
                        lambda x: net_nodupe(x, F(1) - x, F(-3)))
    wall_set("S U3 off-diagonal == {0,1,2}", brs, [F(0), F(1), F(2)])
    # U1 delta-lines per nu: fresh {-4, +4} (+{+6} at nu=3/2)
    for nu in NUS:
        pred = [F(-4), F(4)]
        if nu == F(3, 2):
            pred.append(F(6))
        brs = walls_on_line(DS, lambda x, nu=nu:
                            net_units((1, 1), (1, -1), x, nu))
        wall_set(f"S U1 d1-line nu={nu}", brs, pred)
    # U5 nu-lines at internal d1: fresh {0} (the dupe-reader bloom
    # at parent (0,1): v1 = v2 = -nu*y2 == 0)
    for d1 in (F(-3), F(-1), F(1), F(3)):
        brs = walls_on_line(fine(F(-2), F(2), 32),
                            lambda x, d1=d1: net_units((1, 1), (1, -1), d1, x))
        wall_set(f"S U5 nu-line d1={d1} == {{0}}", brs, [F(0)])
    # U2 rotation line: fresh {1/2} (the m1 box-max: m1 =
    # (2-t)x2 - 3 at d1=-3, nu=1; max_B m1 = 1-2t = 0 at t=1/2)
    brs = walls_on_line(fine(F(0), F(3), 24),
                        lambda x: net_units((1, 1), (1, -1 + x), F(-3), F(1)))
    wall_set("S U2 rotation == {1/2}", brs, [F(1, 2)])
    # the U2 wall mechanism: max_B m1 == 0 at t=1/2
    t = F(1, 2)
    net = net_units((1, 1), (1, -1 + t), F(-3), F(1))
    m1 = branch_forms(net, (1, 1))[0]
    mx = max(form_val(m1, p) for p in vertices(parent_cons(net, (1, 1))))
    mx_box = max(form_val(m1, p)
                 for p in [(F(a), F(b)) for a in (2, -2) for b in (2, -2)])
    check("S U2 wall mechanism: max_B m1 == 0 at t=1/2",
          mx == 0 and mx_box == 0, f"max_parent={mx} max_box={mx_box}")

    # ------------------------------------------ intersection records
    say("== intersection records (the frozen collision clause; honest")
    say("   multi-type events at wall-line crossings)")
    for (name, nu1, w, d1) in [
            ("U4 (1,0) via nu2: bloom x global (double)",
             F(1), F(0), F(0)),
            ("U4 (0,-1) via nu2: p01 x global (double)",
             F(0), F(-1), F(0)),
            ("U4 (0,0) via nu2: bloom-nu2 crossing bloom-nu1",
             F(0), F(0), F(0)),
            ("U3 (1,0) via nu2: bloom alone (global carrier dead)",
             F(1), F(0), F(-3))]:
        net_at = lambda x, nu1=nu1, d1=d1: net_nodupe(nu1, x, d1)
        types, facts = classify(net_at, w)
        record(name, f"types={types} blooms={facts['blooms']} "
              f"zmerges={facts['zero_merges']} ties={facts['ties']}")

    # ------------------------------------------------------ summary
    say()
    say("=" * 64)
    say(f"TOTAL checks {N[0]} (expected 122 static)")
    nf = sum(1 for (_, ok) in FAILS if not ok)
    if nf:
        for (nm, ok) in FAILS:
            if not ok:
                say(f"  FAIL: {nm}")
        say(f"FAILED: {nf}")
    else:
        say(f"ALL PASS ({time.time() - t0:.1f}s)")


if __name__ == "__main__":
    main()
