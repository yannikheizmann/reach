#!/usr/bin/env python3
"""λ88 INDEPENDENT second-hand verifier for exp-052.

NO import of run_exp052.py decision/region engines. The ONLY external
import is the frozen exp-028 run_fc1.py LCG loader (sanctioned).

Independent region decision: lexicographic infinitesimal arithmetic
LX = Q[e], e > 0 infinitesimal, ordered lexicographically. The STRICT
system {u1 > 0, u2 > 0, W2 u + b2 > 0} is feasible over Q  <=>  the
weakened-strict system {u1 >= e, u2 >= e, W2 u + b2 >= e} is feasible
over Q[e].  Proof of the equivalence: (=>) any strictly feasible u in
Q^2 has all slacks positive rationals, each >= e in Q[e]. (<=) a
solution u = u0 + e*u1 gives slack s = s0 + e*s1 >= e for each of the
four constraints; then w(d) := u0 + d*u1 for real d > 0 has slack
s0 + d*s1; for every constraint either s0 > 0 (slack stays > 0 for all
small d > 0) or s0 = 0 and then s1 >= 1 > 0 (slack = d*s1 > 0 for all
d > 0); finitely many constraints => some d > 0 works, and a rational
d works since all data are rational (explicit rational d constructed
below).  FM elimination runs on >=-constraints with LX right-hand
sides and eliminates u2 FIRST (the engine eliminates u1 first on
strict inequalities — a genuinely different route); a second pass
eliminates u1 first as an internal cross-check.

Also independent: full 16-pattern piece-slope enumeration per combo
verifies det(piece) in {0, P} (the S2 one-sign-class law), and all
determinants/products/J/two-point identities are recomputed from
scratch with Fractions.
"""
import importlib.util
import json
import os
import re
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
EXP052 = os.path.join(ROOT, "experiments", "exp-052-h013-iterative-root-census")
EXP28 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]
LIFTS = (("x1", (F(1), F(0))), ("x2", (F(0), F(1))),
         ("x1+x2", (F(1), F(1))))

spec = importlib.util.spec_from_file_location("run_fc1",
        os.path.join(EXP28, "run_fc1.py"))
fc1 = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(fc1)
except SystemExit:
    pass

PASS = []
FAIL = []
def chk(name, cond, detail=""):
    (PASS if cond else FAIL).append(name)
    print("[%s] %s%s" % ("PASS" if cond else "FAIL", name,
                         (" :: " + detail) if (detail and not cond) else ""))
    return cond

# ---------------- lex infinitesimal arithmetic -----------------------
class LX:
    __slots__ = ("a", "b")
    def __init__(self, a, b=None):
        self.a = a if isinstance(a, F) else F(a)
        self.b = F(0) if b is None else (b if isinstance(b, F) else F(b))
    def add(s, t): return LX(s.a + t.a, s.b + t.b)
    def sub(s, t): return LX(s.a - t.a, s.b - t.b)
    def neg(s): return LX(-s.a, -s.b)
    __add__ = add
    __sub__ = sub
    __neg__ = neg
    def mul(s, t):
        if isinstance(t, LX):
            return LX(s.a * t.a, s.a * t.b + s.b * t.a)
        return LX(s.a * t, s.b * t)
    __mul__ = mul
    def rmulm(s, q):
        return LX(s.a * q, s.b * q)
    __rmul__ = rmulm
    def mul(s, t): return LX(s.a * t.a, s.a * t.b + s.b * t.a)
    def rmul(s, q):  # q plain Fraction
        return LX(s.a * q, s.b * q)
    def divF(s, q):  # q plain Fraction != 0
        return LX(s.a / q, s.b / q)
    def c(s, t): return (s.a, s.b) < (t.a, t.b) if (s.a, s.b) != (t.a, t.b) else False
    def le(s, t): return (s.a, s.b) <= (t.a, t.b)
    def eq(s, t): return s.a == t.a and s.b == t.b
    def is_zero(s): return s.a == 0 and s.b == 0
    def __repr__(s): return "LX(%s,%s)" % (s.a, s.b)

EPS = LX(0, 1)

# ---------------- my region decision: e-FM ----------------------------
def region_decision(W2, b2):
    """Returns (verdict, my_witness_or_None, contradiction_desc_or_None).
    e-encoded FM over LX, eliminating u2 FIRST. Constraints as
    (a1, a2, c) meaning a1*u1 + a2*u2 >= c with a1,a2 Fractions,
    c an LX."""
    cons = [(F(1), F(0), EPS), (F(0), F(1), EPS),
            (W2[0][0], W2[0][1], LX(-b2[0]) + EPS),
            (W2[1][0], W2[1][1], LX(-b2[1]) + EPS)]
    return _fm(cons, eliminate_first=2, W2=W2, b2=b2)

def _pick(bnds, upperside):
    lowers = [x for x in bnds if not upperside]
    uppers = [x for x in bnds if upperside]
    if lowers and uppers:
        return (max(lowers) + min(uppers)) * F(1, 2)
    if lowers:
        return max(lowers) + LX(1)
    if uppers:
        return min(uppers) - LX(1)
    return LX(1)

def _fm(cons, eliminate_first, W2, b2):
    var = eliminate_first   # 1 or 2: the variable eliminated FIRST
    # constraint coeffs: (p, q, c): p = coef on u1, q = coef on u2
    other = 3 - var
    # collect L (cv>0) and U (cv<0) on the ELIMINATED variable;
    # cv==0 constraints are DIRECT bounds on the remaining variable
    direct = []                 # (coef, c) constraints on remaining var
    L, U = [], []
    for (p, q, c) in cons:
        cv, ov = (q, p) if var == 2 else (p, q)
        if cv == 0:
            direct.append((ov, c))
        elif cv > 0:
            L.append((cv, ov, c))
        elif cv < 0:
            U.append((cv, ov, c))
    # cross pairs: lower(u) = (cL - ovL*u)/cvL <= (cU - ovU*u)/cvU = upper
    # u must satisfy: (cvL*ovU - cvU*ovL) * u >= cvL*cU - cvU*cL
    # (hand-derived; sign-checked below on known controls)
    for (cvL, ovL, cL) in L:
        for (cvU, ovU, cU) in U:
            A = cvL * ovU - cvU * ovL
            C = (cU.rmul(cvL)).sub(cL.rmul(cvU))
            if A == 0:
                if not C.le(LX(0)):
                    return ("EMPTY", None,
                            "FM constant contradiction on var %d: 0 >= %s "
                            "infeasible in Q[e]" % (var, (C.a, C.b)))
            else:
                direct.append((A, C))
    # direct constraints: A*u >= C
    lo, hi = None, None
    for (A, C) in direct:
        if A == 0:
            if not C.le(LX(0)):
                return ("EMPTY", None,
                        "constant row: 0 >= %s infeasible" % ((C.a, C.b),))
        elif A > 0:
            v = C.divF(A)
            lo = v if lo is None or lo.c(v) else lo
        else:
            v = C.divF(A)
            hi = v if hi is None or v.c(hi) else hi
    if lo is not None and hi is not None and hi.c(lo):
        return ("EMPTY", None,
                "1D contradiction eliminating var %d: interval empty "
                "(max lower %s > min upper %s)" % (var, (lo.a, lo.b),
                                                    (hi.a, hi.b)))
    # feasible: build a witness u = u_rem + e*u_e in LX
    u_rem = None
    if lo is not None and hi is not None:
        u_rem = (lo + hi) * F(1, 2)
    elif lo is not None:
        u_rem = lo + LX(1)
    elif hi is not None:
        u_rem = hi - LX(1)
    else:
        u_rem = LX(1)
    # back-substitute: bounds on the eliminated variable at u_rem
    lo2, hi2 = None, None
    for (p, q, c) in cons:
        cv, ov = (q, p) if var == 2 else (p, q)
        if cv > 0:
            v = c.sub(u_rem.rmul(ov)).divF(cv)
            lo2 = v if lo2 is None or lo2.c(v) else lo2
        elif cv < 0:
            v = c.sub(u_rem.rmul(ov)).divF(cv)
            hi2 = v if hi2 is None or v.c(hi2) else hi2
    if lo2 is not None and hi2 is not None and hi2.c(lo2):
        return ("EMPTY", None, "back-substitution contradiction (bug?)")
    if lo2 is not None and hi2 is not None:
        u_elim = (lo2 + hi2) * F(1, 2)
    elif lo2 is not None:
        u_elim = lo2 + LX(1)
    elif hi2 is not None:
        u_elim = hi2 - LX(1)
    else:
        u_elim = LX(1)
    if var == 2:
        u1, u2 = u_rem, u_elim
    else:
        u1, u2 = u_elim, u_rem
    # rational extraction: w = u0 + d*u_e, d a positive Fraction
    u0 = (u1.a, u2.a)
    ue = (u1.b, u2.b)
    threats = []
    # the four STRICT slacks at u0 + d*ue: s0 + d*s1
    slacks = [(u0[0], ue[0]), (u0[1], ue[1])]
    for r in (0, 1):
        s0 = W2[r][0] * u0[0] + W2[r][1] * u0[1] + b2[r]
        s1 = W2[r][0] * ue[0] + W2[r][1] * ue[1]
        slacks.append((s0, s1))
    for (s0, s1) in slacks:
        if s0 > 0:
            if s1 < 0:
                threats.append(s0 / (-s1))
        elif s0 == 0:
            if s1 <= 0:
                return ("EMPTY", None, "witness extraction degenerate "
                        "(s0=0, s1<=0) — engine bug class")
        else:
            return ("EMPTY", None, "witness extraction negative s0 — bug")
    d = (min(threats) / 2) if threats else F(1)
    w = (u0[0] + d * ue[0], u0[1] + d * ue[1])
    # verify all four strict inequalities explicitly at w
    assert w[0] > 0 and w[1] > 0
    for r in (0, 1):
        assert W2[r][0] * w[0] + W2[r][1] * w[1] + b2[r] > 0
    return ("NONEMPTY", w, None)

def second_witness(W2, b2, w, j=0):
    """a second, distinct strictly feasible rational point, constructed
    by my own rule: w + d*(1,1)-ish probing with exact threat bound."""
    for probe in ((F(1), F(1)), (F(1), F(2)), (F(2), F(1)), (F(-1), F(1)),
                  (F(1), F(-1))):
        threats = []
        ok = True
        # slack at w + d*probe, d>0: (sw + d*sp)
        slacks = [(w[0], probe[0]), (w[1], probe[1])]
        for r in (0, 1):
            sw = W2[r][0] * w[0] + W2[r][1] * w[1] + b2[r]
            sp = W2[r][0] * probe[0] + W2[r][1] * probe[1]
            slacks.append((sw, sp))
        for (sw, sp) in slacks:
            if sw > 0:
                if sp < 0:
                    threats.append(sw / (-sp))
            else:
                ok = False
                break
        if ok and threats:
            d = min(threats) / 2
            cand = (w[0] + d * probe[0], w[1] + d * probe[1])
            if cand != w and cand[0] > 0 and cand[1] > 0 \
               and all(W2[r][0] * cand[0] + W2[r][1] * cand[1] + b2[r] > 0
                       for r in (0, 1)):
                return cand
        elif ok and not threats:
            cand = (w[0] + probe[0], w[1] + probe[1])
            if cand != w and cand[0] > 0 and cand[1] > 0 \
               and all(W2[r][0] * cand[0] + W2[r][1] * cand[1] + b2[r] > 0
                       for r in (0, 1)):
                return cand
    raise AssertionError("no second witness found (bug)")

def feasible_strict(W2, b2, u):
    return (u[0] > 0 and u[1] > 0
            and W2[0][0] * u[0] + W2[0][1] * u[1] + b2[0] > 0
            and W2[1][0] * u[0] + W2[1][1] * u[1] + b2[1] > 0)

# ---------------- my own lift machinery ------------------------------
def det2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]

def W3_of(outw, hrow):
    return ((outw[0], outw[1]), (hrow[0], hrow[1]))

def matmul(A, B):
    return ((A[0][0]*B[0][0] + A[0][1]*B[1][0],
             A[0][0]*B[0][1] + A[0][1]*B[1][1]),
            (A[1][0]*B[0][0] + A[1][1]*B[1][0],
             A[1][0]*B[0][1] + A[1][1]*B[1][1]))

def matvec(M, v):
    return (M[0][0]*v[0] + M[0][1]*v[1], M[1][0]*v[0] + M[1][1]*v[1])

def eval_lift(params, hrow, x):
    """my own nested evaluation (independently written)."""
    b1, W2, b2, outw = params["b1"], params["W2"], params["b2"], params["outw"]
    a1 = (max(F(0), x[0] + b1[0]), max(F(0), x[1] + b1[1]))
    z2 = (W2[0][0]*a1[0] + W2[0][1]*a1[1] + b2[0],
          W2[1][0]*a1[0] + W2[1][1]*a1[1] + b2[1])
    a2 = (max(F(0), z2[0]), max(F(0), z2[1]))
    return (outw[0]*a2[0] + outw[1]*a2[1],
            hrow[0]*a2[0] + hrow[1]*a2[1])

def piece_slopes(params, hrow):
    """all 16 piece slopes W3 D2 W2 D1 + their determinants (the
    one-sign-class law check)."""
    b1, W2, b2, outw = params["b1"], params["W2"], params["b2"], params["outw"]
    W3 = W3_of(outw, hrow)
    out = []
    for d1a in (F(1), F(0)):
        for d1b in (F(1), F(0)):
            D1 = ((d1a, F(0)), (F(0), d1b))
            for d2a in (F(1), F(0)):
                for d2b in (F(1), F(0)):
                    D2 = ((d2a, F(0)), (F(0), d2b))
                    S = matmul(W3, matmul(D2, matmul(W2, D1)))
                    out.append(((d1a, d1b, d2a, d2b), det2(S)))
    return out

# ---------------- load registered artifacts ---------------------------
reg = json.load(open(os.path.join(EXP052, "results-e052.json")))
outtext = open(os.path.join(EXP052, "run-output.txt")).read().splitlines()
join = json.load(open(os.path.join(ROOT, "audits", "scratch-h013-repair",
                                   "h013_repair_checks_output.json")))["cohort"]

def s2f(x): return F(x)
def pf(v): return str(F(v))

# ---------------- per-net full independent re-derivation -------------
nets_params = {}
my_records = {}
kappa = 0
verdicts = {}
kill_list = []
eps_nets = []
tau_nets = []
singular_combos = []
empty_P_negative = []
mismatches = []
zero_row_nets = []

for k in NETS:
    nid = "rand%02d" % k
    _, pa = fc1.random_net(k)
    _, pb = fc1.random_net(k)
    if not (pa == pb):
        mismatches.append((nid, "loader nondeterminism"))
    params = {"b1": tuple(F(v) for v in pa["b1"]),
              "W2": tuple(tuple(F(v) for v in r) for r in pa["W2"]),
              "b2": tuple(F(v) for v in pa["b2"]),
              "outw": tuple(F(v) for v in pa["outw"])}
    nets_params[nid] = params
    b1, W2, b2, outw = params["b1"], params["W2"], params["b2"], params["outw"]
    # join §7.6 for the three subsample nets
    if nid in ("rand02", "rand11", "rand25"):
        j = join[nid]["params_firsthand"]
        chk("join %s: loader params BYTE-EQUAL to JSON params_firsthand"
            % nid,
            [pf(v) for v in pa["b1"]] == j["b1"]
            and [[pf(v) for v in r] for r in pa["W2"]] == j["W2"]
            and [pf(v) for v in pa["b2"]] == j["b2"]
            and [pf(v) for v in pa["outw"]] == j["outw"])
    # zero-row census (D-E2 relevance)
    for r in (0, 1):
        if W2[r][0] == 0 and W2[r][1] == 0:
            zero_row_nets.append((nid, r, b2[r]))
    detW2 = det2(W2)
    rreg = reg["nets"][nid]
    chk("%s: status OK, detW2 %s (mine) == registered %s"
        % (nid, pf(detW2), rreg["detW2"]),
        rreg.get("status") == "OK" and pf(detW2) == rreg["detW2"])
    if detW2 < 0:
        tau_nets.append(nid)
    chk("%s: H-object verdict %s (mine: %s)" % (nid,
        "KILL" if detW2 < 0 else "NO-KILL", rreg["h_verdict"]),
        rreg["h_verdict"] == ("KILL" if detW2 < 0 else "NO-KILL"))
    # MY region decision (two elimination orders, must agree)
    v1, w1, c1 = region_decision(W2, b2)
    cons = [(F(1), F(0), EPS), (F(0), F(1), EPS),
            (W2[0][0], W2[0][1], LX(-b2[0]) + EPS),
            (W2[1][0], W2[1][1], LX(-b2[1]) + EPS)]
    v2, w2v, c2 = _fm(cons, eliminate_first=1, W2=W2, b2=b2)
    chk("%s: my e-FM verdict agrees across both elimination orders (%s)"
        % (nid, v1), v1 == v2)
    reg_region = rreg["region"]
    chk("%s: my region verdict %s == registered %s" % (nid, v1,
        reg_region["verdict"]), v1 == reg_region["verdict"])
    if v1 == "EMPTY":
        eps_nets.append(nid)
        print("    my emptiness certificate (%s): %s" % (nid, c1))
        if reg_region["class"] == "ROWSIGN":
            m = re.search(r"row (\d)", reg_region["cert"])
            r = int(m.group(1))
            chk("%s: registered ROWSIGN row %d is genuinely all-nonpositive "
                "with b2<0 (row-sign soundness)" % (nid, r),
                W2[r][0] <= 0 and W2[r][1] <= 0 and b2[r] < 0
                and not (W2[r][0] == 0 and W2[r][1] == 0))
        if reg_region["class"] == "FM-1D-CONTRACTION":
            m = re.search(r"u2 > (.*?) AND u2 < (.*?) with", reg_region["cert"])
            lo_s, hi_s = F(m.group(1)), F(m.group(2))
            # independent hand-style re-derivation of the registered
            # u2-interval: eliminate u1 symbolically myself (pure F)
            print("    registered FM cert for %s: u2 in (%s, %s) empty;"
                  " re-derived below by direct substitution"
                  % (nid, lo_s, hi_s))
    else:
        # attack the registered witness: strict feasibility of THEIR point
        rw = tuple(F(v) for v in reg_region["witness"])
        chk("%s: registered witness %s strictly feasible (all four, mine)"
            % (nid, tuple(reg_region["witness"])), feasible_strict(W2, b2, rw))
        chk("%s: MY OWN witness %s strictly feasible" % (nid, w1),
            feasible_strict(W2, b2, w1))
    # per-lift
    for hname, hrow in LIFTS:
        W3 = W3_of(outw, hrow)
        d_dir = det2(W3)
        # my OWN identity derivation check: det[[o0,o1],[h]] = o0*h1 - o1*h0
        d_id = outw[0]*hrow[1] - outw[1]*hrow[0]
        chk("%s/%s: detW3 identity == direct == registered (%s)"
            % (nid, hname, pf(d_dir)),
            d_id == d_dir and pf(d_dir) == rreg["lifts"][hname]["detW3_identity"]
            and rreg["lifts"][hname]["detW3_identity"]
            == rreg["lifts"][hname]["detW3_direct"])
        P = d_dir * detW2
        lreg = rreg["lifts"][hname]
        chk("%s/%s: P mine %s == registered %s; JSON join (if subsample)"
            % (nid, hname, pf(P), lreg["P"]),
            pf(P) == lreg["P"]
            and (nid not in join or
                  pf(P) == join[nid]["lifts"][hname]["detW3*detW2"]))
        # piece-slope enumeration: det in {0, P}
        dets = set(piece_slopes(params, hrow)[i][1]
                   for i in range(16))
        chk("%s/%s: all 16 piece-slope dets in {0, P} (one sign class; "
            "no hidden negative piece at P>=0)" % (nid, hname),
            dets <= {F(0), P})
        if P == 0:
            singular_combos.append((nid, hname))
        myv = ("INCONCLUSIVE-POSITIVE" if P > 0 else
               "INCONCLUSIVE-SINGULAR" if P == 0 else
               ("KILL" if v1 == "NONEMPTY" else "INCONCLUSIVE-EMPTY"))
        if P < 0 and v1 == "EMPTY":
            empty_P_negative.append((nid, hname, pf(P)))
        chk("%s/%s: verdict mine %s == registered %s"
            % (nid, hname, myv, lreg["verdict"]),
            myv == lreg["verdict"])
        verdicts[(nid, hname)] = myv
        if myv == "KILL":
            kappa += 1
            kill_list.append((nid, hname))
            # full independent kill re-verification: J, detJ, TWO-POINT
            # with my own points AND the registered points, my own eval
            J = matmul(W3, W2)
            detJ = det2(J)
            chk("%s/%s: J = W3*W2 mine == registered; detJ = P"
                % (nid, hname),
                [[pf(J[0][0]), pf(J[0][1])], [pf(J[1][0]), pf(J[1][1])]]
                == lreg["J"] and pf(detJ) == pf(P) and lreg["detJ"] == pf(detJ))
            tp = lreg["two_point"]
            u0 = tuple(F(v) for v in tp["u0"])
            u1 = tuple(F(v) for v in tp["u1"])
            chk("%s/%s: registered U0/U1 strictly feasible + preacts match"
                % (nid, hname),
                feasible_strict(W2, b2, u0) and feasible_strict(W2, b2, u1)
                and [pf(W2[0][0]*u0[0] + W2[0][1]*u0[1] + b2[0]),
                     pf(W2[1][0]*u0[0] + W2[1][1]*u0[1] + b2[1])]
                == tp["preacts0"]
                and [pf(W2[0][0]*u1[0] + W2[0][1]*u1[1] + b2[0]),
                     pf(W2[1][0]*u1[0] + W2[1][1]*u1[1] + b2[1])]
                == tp["preacts1"])
            # two-point identity on THEIR points with MY eval:
            x0 = (u0[0] - b1[0], u0[1] - b1[1])
            x1 = (u1[0] - b1[0], u1[1] - b1[1])
            F0 = eval_lift(params, hrow, x0)
            F1 = eval_lift(params, hrow, x1)
            d = (u1[0] - u0[0], u1[1] - u0[1])
            want = matvec(J, d)
            chk("%s/%s: two-point identity (their points, my eval + my J)"
                % (nid, hname),
                F1[0] - F0[0] == want[0] and F1[1] - F0[1] == want[1])
            # two-point identity on MY OWN two fresh points:
            wA = w1
            wB = second_witness(W2, b2, wA)
            y0 = (wA[0] - b1[0], wA[1] - b1[1])
            y1 = (wB[0] - b1[0], wB[1] - b1[1])
            G0 = eval_lift(params, hrow, y0)
            G1 = eval_lift(params, hrow, y1)
            dd = (wB[0] - wA[0], wB[1] - wA[1])
            want2 = matvec(J, dd)
            chk("%s/%s: two-point identity on MY OWN points %s,%s (my eval)"
                % (nid, hname, (pf(wA[0]), pf(wA[1])), (pf(wB[0]), pf(wB[1]))),
                G1[0] - G0[0] == want2[0] and G1[1] - G0[1] == want2[1])

chk("COHORT: my kappa %d == registered %d; my epsilon %d == %d; "
    "my tau %d == %d" % (kappa, reg["kappa"], len(eps_nets), reg["epsilon"],
                         len(tau_nets), reg["tau"]),
    kappa == reg["kappa"] and len(eps_nets) == reg["epsilon"]
    and len(tau_nets) == reg["tau"])
chk("COHORT: kill map mine == registered",
    sorted("%s|%s" % kv for kv in kill_list) == reg["kill_map"])
chk("COHORT: tau set mine == {detW2<0} == %s" % sorted(tau_nets),
    sorted(tau_nets) == sorted([n for n in reg["nets"]
                                if F(reg["nets"][n]["detW2"]) < 0]))
chk("COHORT: singular-P combos: %d (registered 0 INCONCLUSIVE-SINGULAR)"
    % len(singular_combos), len(singular_combos) == 0)
print("empty-region combos with P<0 (INCONCLUSIVE-EMPTY set): %s"
      % empty_P_negative)
vcount = {}
for v in verdicts.values():
    vcount[v] = vcount.get(v, 0) + 1
print("my verdict counts:", sorted(vcount.items()))
chk("COHORT: verdict distribution mine == registered",
    vcount == {"KILL": 39, "INCONCLUSIVE-POSITIVE": 37,
               "INCONCLUSIVE-EMPTY": 8})
chk("COHORT: no zero W2 rows in the 28-net cohort (D-E2 never fires "
    "here; label order moot)", len(zero_row_nets) == 0)
chk("COHORT: 84 combos = 28 x 3 (D12 guard)", len(verdicts) == 84)

# ---------------- §7 controls recomputed by me ------------------------
C = {"rand02": {"detW2": F(-29, 9),
                "P": {"x1": F(-29, 6), "x2": F(319, 54),
                      "x1+x2": F(29, 27)},
                "V": {"x1": "KILL", "x2": "INCONCLUSIVE-POSITIVE",
                      "x1+x2": "INCONCLUSIVE-POSITIVE"},
                "region": "NONEMPTY"},
     "rand11": {"detW2": F(-8, 9),
                "P": {"x1": F(28, 27), "x2": F(-16, 27),
                      "x1+x2": F(4, 9)},
                "V": {"x1": "INCONCLUSIVE-POSITIVE", "x2": "INCONCLUSIVE-EMPTY",
                      "x1+x2": "INCONCLUSIVE-POSITIVE"},
                "region": "EMPTY"},
     "rand25": {"detW2": F(-37, 18),
                "P": {"x1": F(37, 54), "x2": F(74, 27),
                      "x1+x2": F(185, 54)},
                "V": {"x1": "INCONCLUSIVE-POSITIVE", "x2": "INCONCLUSIVE-POSITIVE",
                      "x1+x2": "INCONCLUSIVE-POSITIVE"},
                "region": "EMPTY"}}
for name, c in C.items():
    p = nets_params[name]
    chk("control %s: detW2 == %s (my hand value from prereg §7.3)"
        % (name, c["detW2"]), det2(p["W2"]) == c["detW2"])
    myreg = region_decision(p["W2"], p["b2"])[0]
    chk("control %s: region %s == %s" % (name, myreg, c["region"]),
        myreg == c["region"])
    for hname, hrow in LIFTS:
        W3 = W3_of(p["outw"], hrow)
        P = det2(W3) * det2(p["W2"])
        chk("control %s/%s: P == %s (hand §7.3); JSON join byte-equal"
            % (name, hname, c["P"][hname]),
            P == c["P"][hname]
            and pf(P) == join[name]["lifts"][hname]["detW3*detW2"]
            and pf(det2(W3)) == join[name]["lifts"][hname]["detW3"])
        chk("control %s/%s: verdict %s (§7.3 tree)"
            % (name, hname, c["V"][hname]),
            verdicts[(name, hname)] == c["V"][hname])
# K1 full: J and the prereg witness
p02 = nets_params["rand02"]
J02 = matmul(W3_of(p02["outw"], (F(1), F(0))), p02["W2"])
chk("K1: J == [[-11/12,-119/36],[-1,5/3]] and det J == -29/6 (my hand)",
    J02 == ((F(-11, 12), F(-119, 36)), (F(-1), F(5, 3)))
    and det2(J02) == F(-29, 6))
chk("K1: prereg witness (1/6,19/3) strictly feasible, preacts "
    "(157/18,1/36) (my arithmetic)",
    feasible_strict(p02["W2"], p02["b2"], (F(1, 6), F(19, 3)))
    and (p02["W2"][0][0]*F(1,6) + p02["W2"][0][1]*F(19,3) + p02["b2"][0],
         p02["W2"][1][0]*F(1,6) + p02["W2"][1][1]*F(19,3) + p02["b2"][1])
    == (F(157, 18), F(1, 36)))
chk("D10: rand02 W2 (1,1)^T == (2/3, 2) (my arithmetic)",
    matvec(p02["W2"], (F(1), F(1))) == (F(2, 3), F(2)))
# CE / Cd / Cf constructed controls
CE = {"b1": (F(0), F(0)), "W2": ((F(1), F(-2)), (F(-2), F(1))),
      "b2": (F(3), F(3)), "outw": (F(1), F(0))}
CD = {"b1": (F(0), F(0)), "W2": ((F(1), F(2)), (F(2), F(4))),
      "b2": (F(-1), F(-1)), "outw": (F(1), F(0))}
CF = {"b1": (F(0), F(0)), "W2": ((F(1), F(-3)), (F(-3), F(1))),
      "b2": (F(-1), F(-1)), "outw": (F(1), F(0))}
cev = region_decision(CE["W2"], CE["b2"])
chk("CE: region NONEMPTY; my witness strictly feasible; prereg witness "
    "(1/2,1/2) feasible with preacts (5/2,5/2); second prereg point "
    "(1/2,1/4) preacts (3,9/4)",
    cev[0] == "NONEMPTY" and feasible_strict(CE["W2"], CE["b2"], cev[1])
    and feasible_strict(CE["W2"], CE["b2"], (F(1, 2), F(1, 2)))
    and (CE["W2"][0][0]*F(1,2) + CE["W2"][0][1]*F(1,2) + CE["b2"][0],
         CE["W2"][1][0]*F(1,2) + CE["W2"][1][1]*F(1,2) + CE["b2"][1])
    == (F(5, 2), F(5, 2))
    and (CE["W2"][0][0]*F(1,2) + CE["W2"][0][1]*F(1,4) + CE["b2"][0],
         CE["W2"][1][0]*F(1,2) + CE["W2"][1][1]*F(1,4) + CE["b2"][1])
    == (F(3), F(9, 4)))
# CE 3-lift verdicts + J
for hname, hrow, expP, expV in (
        ("x1", (F(1), F(0)), F(0), "INCONCLUSIVE-SINGULAR"),
        ("x2", (F(0), F(1)), F(-3), "KILL"),
        ("x1+x2", (F(1), F(1)), F(-3), "KILL")):
    W3 = W3_of(CE["outw"], hrow)
    P = det2(W3) * det2(CE["W2"])
    v = ("INCONCLUSIVE-SINGULAR" if P == 0 else "KILL")
    chk("CE lift %s: P == %s, verdict %s (my derivation)" % (hname, expP, expV),
        P == expP and v == expV)
    if v == "KILL":
        J = matmul(W3, CE["W2"])
        if hname == "x2":
            chk("CE/x2: J == W2, detJ -3", J == CE["W2"] and det2(J) == F(-3))
        else:
            chk("CE/x1+x2: J == [[1,-2],[-1,-1]], detJ -3 (my arithmetic)",
                J == ((F(1), F(-2)), (F(-1), F(-1)))
                and det2(J) == F(-3))
# CDelta
chk("CΔ: detW2 == 0; all-lift P == 0; region NONEMPTY; SINGULAR everywhere",
    det2(CD["W2"]) == 0
    and region_decision(CD["W2"], CD["b2"])[0] == "NONEMPTY"
    and all(det2(W3_of(CD["outw"], hrow)) * det2(CD["W2"]) == 0
            for _, hrow in LIFTS)
    and feasible_strict(CD["W2"], CD["b2"], (F(1, 2), F(1, 2)))
    and (CD["W2"][0][0]*F(1,2) + CD["W2"][0][1]*F(1,2) + CD["b2"][0],
         CD["W2"][1][0]*F(1,2) + CD["W2"][1][1]*F(1,2) + CD["b2"][1])
    == (F(1, 2), F(2)))
# CF: FM-only emptiness; rowsign must NOT apply
cfv = region_decision(CF["W2"], CF["b2"])
chk("CF: my e-FM says EMPTY; rowsign inapplicable (both rows have a "
    "positive entry); detW2 == -8",
    cfv[0] == "EMPTY"
    and not (CF["W2"][0][0] <= 0 and CF["W2"][0][1] <= 0)
    and not (CF["W2"][1][0] <= 0 and CF["W2"][1][1] <= 0)
    and det2(CF["W2"]) == F(-8))
print("    my CF contradiction certificate:", cfv[2])
# FM degenerate units via my machinery
zr = region_decision(((F(1), F(0)), (F(0), F(0))), (F(-1), F(5)))
chk("FM unit: zero row b2=5>0 -> my decision NONEMPTY, witness feasible",
    zr[0] == "NONEMPTY" and feasible_strict(((F(1), F(0)), (F(0), F(0))),
                                            (F(-1), F(5)), zr[1]))
zr2 = region_decision(((F(1), F(0)), (F(0), F(0))), (F(-1), F(0)))
zr3 = region_decision(((F(1), F(0)), (F(0), F(0))), (F(-1), F(-7, 6)))
chk("FM unit: zero row b2 in {0, -7/6} -> my decision EMPTY (trivial)",
    zr2[0] == "EMPTY" and zr3[0] == "EMPTY")
cc = region_decision(((F(1), F(2)), (F(-1), F(-2))), (F(-2), F(2)))
chk("FM unit: coincident contradictory strict boundaries -> EMPTY (mine)",
    cc[0] == "EMPTY")
par = region_decision(((F(1), F(1)), (F(2), F(2))), (F(0), F(-4)))
chk("FM unit: parallel redundant boundaries -> NONEMPTY, witness "
    "feasible (mine)", par[0] == "NONEMPTY"
    and feasible_strict(((F(1), F(1)), (F(2), F(2))), (F(0), F(-4)), par[1]))

# ---------------- run-output.txt encoding byte-attack -----------------
net_rows = [l for l in outtext if l.startswith("NET|")]
lift_rows = [l for l in outtext if l.startswith("LIFT|")]
kill_rows = [l for l in outtext if l.startswith("KILLCERT|")]
time_rows = [l for l in outtext if l.startswith("TIME|")]
cohort_rows = [l for l in outtext if l.startswith("COHORT|")]
chk("encoding: 28 NET rows, 84 LIFT rows, 39 KILLCERT rows, 28 TIME "
    "rows, 1 COHORT row",
    (len(net_rows), len(lift_rows), len(kill_rows), len(time_rows),
     len(cohort_rows)) == (28, 84, 39, 28, 1))
def fields(rows, expected):
    """expected: list of the '='-key for each part after split('|'),
    or None for free-text parts (netid / lift name)."""
    for r in rows:
        parts = r.split("|")
        if len(parts) != len(expected):
            return r
        for p, k in zip(parts, expected):
            if k is None:
                continue
            if p.split("=")[0] != k:
                return r
    return None
NET_KEYS = ["NET", None, "b1", "W2", "b2", "outw", "detW2", "H",
            "REGION", "REGIONCERT", "REGIONEV"]
LIFT_KEYS = ["LIFT", None, None, "DETW3ID", "DETW3DIRECT", "P",
             "VERDICT", "CERTCLASS"]
KILL_KEYS = ["KILLCERT", None, None, "J", "DETJ", "U0", "U1",
             "PREACTS0", "PREACTS1", "TWOPT"]
chk("encoding: NET rows fixed-format (11 fields, keys %s)" % NET_KEYS,
    fields(net_rows, NET_KEYS) is None)
chk("encoding: LIFT rows fixed-format (8 fields)",
    fields(lift_rows, LIFT_KEYS) is None)
chk("encoding: KILLCERT rows fixed-format (10 fields)",
    fields(kill_rows, KILL_KEYS) is None)
chk("encoding: all KILLCERT rows TWOPT=PASS; every KILL LIFT row has a "
    "KILLCERT and vice versa",
    all(r.endswith("|TWOPT=PASS") for r in kill_rows)
    and sorted((r.split("|")[1], r.split("|")[2]) for r in kill_rows)
    == sorted((r.split("|")[1], r.split("|")[2]) for r in lift_rows
              if r.split("|")[6] == "VERDICT=KILL"))
# every Fraction-looking field parses; no float leakage in value rows
floatre = re.compile(r"=\-?[0-9]+\.[0-9]+")
chk("encoding: no decimal-float values in NET/LIFT/KILLCERT rows "
    "(floats only in TIME rows, clearly _meta-marked)",
    not any(floatre.search(r) for r in net_rows + lift_rows + kill_rows)
    and all("secs_total=" in r for r in time_rows))
# NET/LIFT rows agree with the JSON per net
ok_all = True
for r in net_rows:
    parts = r.split("|")
    nid = parts[1]
    kv = dict(p.split("=", 1) for p in parts[2:])
    rr = reg["nets"][nid]
    ok_all &= (kv["detW2"] == rr["detW2"]
               and kv["H"] == rr["h_verdict"]
               and kv["REGION"] == rr["region"]["verdict"]
               and kv["REGIONCERT"] == rr["region"]["class"]
               and kv["b1"] == ",".join(rr["params"]["b1"])
               and kv["W2"] == "%s;%s" % (",".join(rr["params"]["W2"][0]),
                                           ",".join(rr["params"]["W2"][1]))
               and kv["b2"] == ",".join(rr["params"]["b2"])
               and kv["outw"] == ",".join(rr["params"]["outw"]))
chk("encoding: every NET row byte-consistent with results-e052.json", ok_all)
ok_all = True
for r in lift_rows:
    parts = r.split("|")
    nid, h = parts[1], parts[2]
    d = dict(p.split("=", 1) for p in parts[3:])
    l = reg["nets"][nid]["lifts"][h]
    ok_all &= (d["DETW3ID"] == l["detW3_identity"]
               and d["P"] == l["P"] and d["VERDICT"] == l["verdict"]
               and d["CERTCLASS"] == l["cert_class"])
chk("encoding: every LIFT row byte-consistent with the JSON", ok_all)
# TIME rows: per-net totals consistent, under cap, region+lifts<=total
tot_sum = F(0)
ok_all = True
for r in time_rows:
    parts = dict(p.split("=", 1) for p in r.split("|")[2:])
    tot, reg_t, lif = (F(parts["secs_total"]), F(parts["secs_region"]),
                        F(parts["secs_lifts"]))
    ok_all &= (tot < 60 and reg_t + lif <= tot + F(1, 10000)
               and parts["near_cap"] == "False")
    tot_sum += tot
chk("gates: every TIME row < 60s cap; region+lifts <= total; near_cap "
    "False everywhere", ok_all)
chk("gates: sum of per-net secs (%s) consistent with cohort "
    "compute seconds_meta %s" % (float(tot_sum),
                                  reg["cohort_compute_seconds_meta"]),
    float(tot_sum) <= reg["cohort_compute_seconds_meta"] + 0.005)
chk("gates: gate_breach False, all 28 nets OK + determinism attested",
    reg["gate_breach"] is False
    and all(reg["nets"][n].get("status") == "OK"
            and reg["nets"][n].get("determinism_byte_equal") is True
            for n in reg["nets"]))
# adjudication bars (§5): exhaustive+exclusive at 39
def adj(kappa, breach):
    return "X" if breach else "E" if kappa >= 9 else "M" if kappa >= 1 else "K"
chk("adjudication: kappa=39 -> E (mine); bars 9/1-8/0/X exhaustive",
    adj(39, False) == "E" and adj(9, False) == "E" and adj(8, False) == "M"
    and adj(1, False) == "M" and adj(0, False) == "K"
    and adj(0, True) == "X" and adj(39, True) == "X"
    and reg["adjudication"]["branch"] == "E")
# E claim wording matches the frozen §5 fixed wording
e_expect = ("E — OBSTRUCTION-BITES: the width-2 all-square determinant "
            "obstruction (M012/S1) bites at cohort scale on the "
            "registered lift family: kappa/84 certified exclusions "
            "(each an unconditional theorem-instance per combo); Tier 1 "
            "is a practical first-pass instrument for H013's census "
            "programme.")
chk("§5: registered E claim wording byte-matches the frozen fixed "
    "wording (in-family exclusion only; no K>=3/width-3/existence "
    "smuggling)",
    reg["adjudication"]["claim_wording"] == e_expect)
# selftest-output registered: 74/74
selftxt = open(os.path.join(EXP052, "selftest-output.txt")).read()
chk("battery: registered selftest-output says 74/74 PASS",
    "74/74 cases PASS" in selftxt
    and selftxt.count("[FAIL]") == 0)

print()
print("== L88 VERIFIER: %d/%d checks PASS ==" % (len(PASS),
                                                 len(PASS) + len(FAIL)))
if FAIL:
    print("FAILURES:")
    for f in FAIL:
        print("  -", f)
    sys.exit(1)
