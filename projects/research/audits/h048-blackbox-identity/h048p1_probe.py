"""H048 probe: black-box identity query cost (H048-P1).

Frozen universe (H044's pinned box [-2,2]^2) + labeled manufactured
slivers.  All evaluation EXACT via per-layer integer scaling (the
H047-P1 instrument pattern); disagreements by cross-multiplied
integers; no floating point anywhere.

Sections:
(A) f-equal identity blindness: nu-family pairs (provably equal by
    the hand identity f = ReLU(y); machine-checked at every grid
    point) - ZERO disagreements anywhere = infinite black-box cost
    with certified structural difference (exp-013 class map).
(B) f-different large-mu pairs: pencil vs pencil2, pencil vs nu-net.
(C) graded slivers: pencil2 vs pencil2+bump_{c,a},
    bump = ReLU(x-(c-a)) - 2ReLU(x-c) + ReLU(x-(c+a)),
    support = (c-a, c+a), analytic mu(D) = a/2 on the box.
    c = 1/48 (off-lattice center), a in {1/2, 1/8, 1/32, 1/128}.
    - aliasing: mu_hat_G vs analytic mu across G in {100, 400, 800}
    - certificate gap: the a=1/128 sliver invisible at G=100
    - simulated i.i.d. query cost vs 1/mu_hat (pipeline validation)
    - discount: artifact-public = 1 deterministic evaluation at
      the band center; oracle-only = 1/mu_hat expected queries.
"""
import math
import random
import sys
import time
from fractions import Fraction as F

T0 = time.time()


class ScaledNet:
    """Per-layer integer scaling: s_0 = D0*x (integers); weights D*W;
    biases D0*D^(l+1)*b.  Output value = s_L / (D0 * D^L)."""

    def __init__(self, layers, D0):
        self.D0 = D0
        dens = set()
        for W, b in layers:
            for row in W:
                for w in row:
                    dens.add(F(w).denominator)
            for bb in b:
                dens.add(F(bb).denominator)
        D = 1
        for q in dens:
            D = D * q // math.gcd(D, q)
        self.D = D
        self.L = len(layers)
        self.T = D0 * D ** self.L  # total output scale
        self.Ws, self.bs = [], []
        for l, (W, b) in enumerate(layers):
            Snext = D0 * D ** (l + 1)
            self.Ws.append([[int(D * F(w)) for w in row] for row in W])
            self.bs.append([int(Snext * F(bb)) for bb in b])

    def eval_int(self, xint):
        s = list(xint)
        for l in range(self.L):
            a = []
            for i, row in enumerate(self.Ws[l]):
                acc = self.bs[l][i]
                for j, w in enumerate(row):
                    if w:
                        acc += w * s[j]
                a.append(acc)
            if l < self.L - 1:
                s = [v if v > 0 else 0 for v in a]
            else:
                s = a
        return s


# ---------------- net definitions (verbatim families) ----------------
def net_nu(w, d, nu):
    return [([[F(w), F(0)], [F(0), F(1)]], [F(d), F(0)]),
            ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
             [F(0), F(0), F(0)]),
            ([[F(1), F(-1), F(1)]], [F(0)])]


def net_pencil():
    return [([[F(1), F(-1)], [F(1), F(-1)]], [F(0), F(0)]),
            ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
            ([[F(1), F(0)]], [F(0)])]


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


def disagrees(netA, netB, xint):
    sa = netA.eval_int(xint)[0]
    sb = netB.eval_int(xint)[0]
    return sa * netB.T != sb * netA.T


def mu_hat(netA, netB, G, cache={}):
    """Disagreement fraction on the full (G+1)^2 lattice."""
    key = None
    tot = (G + 1) ** 2
    cnt = 0
    xr = range(-2 * G, 2 * G + 1, 4)
    for xi in xr:
        for yj in xr:
            if disagrees(netA, netB, [xi, yj]):
                cnt += 1
    return cnt, tot


def nu_identity_check(net, G):
    """f_nu(x) == ReLU(y) at every grid point (integer form)."""
    D3 = net.D ** 3
    bad = 0
    xr = range(-2 * G, 2 * G + 1, 4)
    for xi in xr:
        for yj in xr:
            s = net.eval_int([xi, yj])[0]
            ry = yj if yj > 0 else 0
            if s != D3 * ry:
                bad += 1
    return bad, (G + 1) ** 2


def sim_queries(netA, netB, G, trials, cap, rng):
    """i.i.d. uniform lattice points until disagreement; mean count."""
    xs = []
    tot = 0
    hits = 0
    for _ in range(trials):
        n = 0
        found = False
        for _ in range(cap):
            xi = rng.randrange(-2 * G, 2 * G + 1, 4) if False else \
                4 * rng.randint(0, G) - 2 * G
            yj = 4 * rng.randint(0, G) - 2 * G
            n += 1
            if disagrees(netA, netB, [xi, yj]):
                found = True
                break
        if found:
            tot += n
            hits += 1
        else:
            tot += cap
    return tot / trials, hits, cap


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


def main(smoke=False):
    rng = random.Random(20261123)
    if smoke:
        G_Eq, widths, Gs, trials = 50, [F(1, 2)], [50], 20
    else:
        G_Eq, widths, Gs, trials = 400, [F(1, 2), F(1, 8), F(1, 32), F(1, 128)], \
                                   [100, 400, 800], 300
    print(f"[P] mode={'smoke' if smoke else 'full'} G_eq={G_Eq} "
          f"widths={[str(w) for w in widths]} Gs={Gs} trials={trials}", flush=True)

    # ---------- (A) f-equal identity blindness ----------
    nu_specs = [(1, -7, 0), (1, -7, -2), (1, -7, 2), (2, -7, 1),
                (1, -1, F(1, 2)), (1, 0, F(3, 2)), (1, -5, 1),
                (2, -7, F(-1, 2))]
    nu_nets = {}
    for spec in nu_specs:
        tag = f"nu-{spec[0]}|{spec[1]}|{spec[2]}"
        nu_nets[tag] = ScaledNet(net_nu(*spec), G_Eq)
    print(f"[A] identity check (f=ReLU(y)) at G={G_Eq}:", flush=True)
    for tag, net in nu_nets.items():
        bad, tot = nu_identity_check(net, G_Eq)
        print(f"[A]   {tag}: mismatches={bad}/{tot}", flush=True)
        if bad:
            print("[A] X-PROTOCOL: identity violated - investigate", flush=True)
            return 1
    pairs_eq = [("nu-1|-7|0", "nu-1|-7|-2"), ("nu-1|-7|0", "nu-1|-7|2"),
                ("nu-1|-7|-2", "nu-2|-7|1"), ("nu-1|-1|1/2", "nu-1|0|3/2"),
                ("nu-1|-7|0", "nu-1|-5|1"), ("nu-2|-7|-1/2", "nu-1|-7|0")]
    for a, b in pairs_eq:
        cnt, tot = mu_hat(nu_nets[a], nu_nets[b], G_Eq)
        print(f"[A]   pair {a} vs {b}: disagreements={cnt}/{tot}", flush=True)
        if cnt:
            print("[A] X-PROTOCOL: f-equal pair distinguishes - investigate", flush=True)
            return 1

    # ---------- (B) f-different large-mu pairs ----------
    pencil = ScaledNet(net_pencil(), 400)
    pencil2 = ScaledNet(net_pencil2(), 400)
    nuref = ScaledNet(net_nu(1, -7, 0), 400)
    for name, A, B in [("pencil-vs-pencil2", pencil, pencil2),
                       ("pencil-vs-nu", pencil, nuref)]:
        cnt, tot = mu_hat(A, B, 400)
        print(f"[B]   {name}: mu_hat_400={cnt}/{tot}={cnt/tot:.4f}", flush=True)

    # ---------- (C) graded slivers ----------
    c = F(1, 48)
    print(f"[C] sliver center c={c} (off-lattice); analytic mu(D)=a/2", flush=True)
    results = {}
    for a in widths:
        row = {}
        for G in Gs:
            p2 = ScaledNet(net_pencil2(), G)
            pb = ScaledNet(net_pencil2_bump(c, a), G)
            cnt, tot = mu_hat(p2, pb, G)
            row[G] = (cnt, tot, cnt / tot)
            print(f"[C]   a={a} G={G}: mu_hat={cnt}/{tot}={cnt/tot:.6f} "
                  f"(analytic {float(a/2):.6f})", flush=True)
        # simulation at the finest G
        Gf = Gs[-1]
        p2 = ScaledNet(net_pencil2(), Gf)
        pb = ScaledNet(net_pencil2_bump(c, a), Gf)
        cap = max(5000, int(20 / max(row[Gf][2], 1e-9)))
        mean_q, hits, capu = sim_queries(p2, pb, Gf, trials, cap, rng)
        mu_f = row[Gf][2]
        pred = 1.0 / mu_f if mu_f > 0 else float('inf')
        print(f"[C]   a={a} sim: E[#q]={mean_q:.1f} (hits {hits}/{trials}, "
              f"cap {capu}) 1/mu_hat={pred:.1f} "
              f"ratio={mean_q/pred if mu_f > 0 else float('nan'):.3f}", flush=True)
        row['sim'] = (mean_q, hits, pred)
        results[str(a)] = row
        # discount: deterministic point at the band center (artifact-public)
        xc, yc = float(c), 0.0
        # exact Fraction check
        f1 = eval_frac(net_pencil2(), c, F(0))
        f2 = eval_frac(net_pencil2_bump(c, a), c, F(0))
        print(f"[C]   a={a} discount: artifact-public eval at band center: "
              f"f2={f1} vs f_bump={f2} differ={f1 != f2} (1 deterministic eval; "
              f"oracle-only expected cost {pred:.1f})", flush=True)
    print(f"[TIME] total {time.time()-T0:.1f}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(smoke=(len(sys.argv) > 1 and sys.argv[1] == "smoke")))
