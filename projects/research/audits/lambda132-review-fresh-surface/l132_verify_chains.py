#!/usr/bin/env python3
"""λ132 — own-code exact verification of the λ128 chain claims (R1, R2),
the (KV) stratum premise (R4), and the A-130 pair-48 hand spot-check (S1.3).

NO lane code imported. Stream builders replicated inline per the pinned
convention: LCG x <- (1664525x + 1013904223) mod 2^32, v() = (next % 5) - 2,
nets built sequentially (W1 2x2, b1, W2 2x2, b2, outw = 14 draws/net);
frozen-sub seed 20261120, fresh seed 20261122. Streams built ONCE into a
list, indexed (SINGLE-CALL rule for my own compute).

All arithmetic exact (Fraction). Grid: [−2,2]^2 step 1/8 → 33x33 = 1089
points, matching the adjudicated grid spec.
"""
import json
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
OUT = []

def log(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s)

# ---- pinned stream (replicated inline) ----

def build_stream(seed, n_max):
    x = seed
    nets = [None] * (n_max + 1)
    for n in range(1, n_max + 1):
        vals = []
        for _ in range(14):
            x = (1664525 * x + 1013904223) % (2 ** 32)
            vals.append(F(x % 5 - 2))
        it = iter(vals)
        W1 = [[next(it), next(it)], [next(it), next(it)]]
        b1 = [next(it), next(it)]
        W2 = [[next(it), next(it)], [next(it), next(it)]]
        b2 = [next(it), next(it)]
        outw = [next(it), next(it)]
        nets[n] = (W1, b1, W2, b2, outw)
    return nets

SEEDS = {"frozen-sub": 20261120, "fresh": 20261122}

def sigma(z):
    return z if z > 0 else F(0)

def f_eval(p, x0, x1):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[i][0] * x0 + W1[i][1] * x1 + b1[i]) for i in range(2)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]

GRID = [(F(k, 8), F(l, 8)) for k in range(-16, 17) for l in range(-16, 17)]
assert len(GRID) == 1089

def parse_params(s):
    return json.loads(s) if isinstance(s, str) else s

def to_F(m):
    """(W1, b1, W2, b2, outw) nested lists of strings -> nested Fractions"""
    W1, b1, W2, b2, outw = m
    return ([[F(e) for e in row] for row in W1],
            [F(e) for e in b1],
            [[F(e) for e in row] for row in W2],
            [F(e) for e in b2],
            [F(e) for e in outw])

def grid_mismatches(p, q, grid=GRID):
    return sum(1 for (x0, x1) in grid if f_eval(p, x0, x1) != f_eval(q, x0, x1))

# ---- load the λ128 chain records (READ-ONLY; used as DATA, not as engine) ----

R = json.load(open(f"{ROOT}/audits/lambda128-maskline/results.json"))
PAIRS = {p["i"]: p for p in R["pairs"]}

MAXN = {"frozen-sub": 0, "fresh": 0}
for i in (88, 79, 48):
    p = PAIRS[i]
    for src, n in (tuple(p["rep"]), tuple(p["vs"])):
        MAXN[src] = max(MAXN[src], n)
MAXN["frozen-sub"] = max(MAXN["frozen-sub"], 233, 1345)
log("max stream indices needed:", MAXN)

STREAMS = {src: build_stream(SEEDS[src], MAXN[src]) for src in MAXN}
log("streams built ONCE per seed (SINGLE-CALL rule), indexed below")

# ================= R1: pair 88 chain_mbridge_2 (13 steps) =================

p88 = PAIRS[88]
rep88 = STREAMS["frozen-sub"][p88["rep"][1]]
vs88 = STREAMS["frozen-sub"][p88["vs"][1]]
chain88 = p88["chain_mbridge_2"]
log(f"\n=== R1: pair {p88['i']} rep={p88['rep']} vs={p88['vs']} chain steps={len(chain88)} ===")

# coherence: step k's after == step k+1's before
coh = all(parse_params(chain88[k]["a"]) == parse_params(chain88[k + 1]["b"])
          for k in range(len(chain88) - 1))
log("chain coherence (a[k] == b[k+1] parsed-parameter equality):", coh)

# per-step f-preservation on the 1089-point grid
bad_steps = []
for k, st in enumerate(chain88):
    b = to_F(parse_params(st["b"]))
    a = to_F(parse_params(st["a"]))
    m = grid_mismatches(b, a)
    if m:
        bad_steps.append((k, st["t"], m))
log("per-step f-mismatches on [−2,2]² @1/8 (1089 pts):",
    "NONE (0 across all %d steps × 1089)" % len(chain88) if not bad_steps else bad_steps)

# anchors: f(step1.b) == f(rep net); f(step13.a) == f(vs net)
m_rep = grid_mismatches(to_F(parse_params(chain88[0]["b"])), rep88)
m_vs = grid_mismatches(to_F(parse_params(chain88[-1]["a"])), vs88)
log("anchor f(step1.b) vs frozen-sub#%d: %d mismatches / 1089" % (p88["rep"][1], m_rep))
log("anchor f(step13.a) vs frozen-sub#%d: %d mismatches / 1089" % (p88["vs"][1], m_vs))

# the M-step: verify it is inv:M, unit 0 -> (-1,0), b'=-1, theta_1 = (2,0,-1)
last = chain88[-1]
log("last step type:", last["t"], "| desc:", last["desc"])
log("last step unit/ap/bp:", last.get("unit"), last.get("ap"), last.get("bp"),
    "| theta:", last.get("theta"))

# ================= R2: pair 79 chain_mbridge_C (7 steps) =================

p79 = PAIRS[79]
rep79 = STREAMS["frozen-sub"][p79["rep"][1]]
vs79 = STREAMS["fresh"][p79["vs"][1]]
chain79 = p79["chain_mbridge_C"]
log(f"\n=== R2: pair {p79['i']} rep={p79['rep']} vs={p79['vs']} chain steps={len(chain79)} ===")

coh79 = all(parse_params(chain79[k]["a"]) == parse_params(chain79[k + 1]["b"])
            for k in range(len(chain79) - 1))
log("chain coherence:", coh79)
bad79 = []
for k, st in enumerate(chain79):
    b = to_F(parse_params(st["b"]))
    a = to_F(parse_params(st["a"]))
    m = grid_mismatches(b, a)
    if m:
        bad79.append((k, st["t"], m))
log("per-step f-mismatches on [−2,2]² @1/8 (1089 pts):",
    "NONE (0 across all %d steps × 1089)" % len(chain79) if not bad79 else bad79)
m_rep79 = grid_mismatches(to_F(parse_params(chain79[0]["b"])), rep79)
m_vs79 = grid_mismatches(to_F(parse_params(chain79[-1]["a"])), vs79)
log("anchor f(step1.b) vs frozen-sub#%d: %d mismatches / 1089" % (p79["rep"][1], m_rep79))
log("anchor f(step7.a) vs fresh#%d (MY OWN fresh-stream replication): %d mismatches / 1089"
    % (p79["vs"][1], m_vs79))
last79 = chain79[-1]
log("last step type:", last79["t"], "| desc:", last79["desc"])
log("last step unit/ap/bp:", last79.get("unit"), last79.get("ap"), last79.get("bp"),
    "| theta:", last79.get("theta"))

# ================= R4: net 233 stratum premise =================

p233 = STREAMS["frozen-sub"][233]
W1, b1, W2, b2, outw = p233
log(f"\n=== R4: frozen-sub#233 structure ===")
log("W1 =", W1, " b1 =", b1)
log("W2 =", W2, " b2 =", b2, " outw =", outw)
share = (W1[0] == W1[1] == [F(-1), F(-1)]) and (b1[0] == b1[1] == F(-1))
log("two units share row (−1,−1)/bias (−1):", share)
# reader rows for the u_0 formula check: u_0 = 2σ(z)+σ(w)+1 needs W2[0]=(1,2) reading
# (unit0->w after move, unit1->z), b2[0] = 1
log("reader 0 row (W2[0], b2[0]):", W2[0], b2[0], "→ matches u_0 = 2σ(z)+σ(w)+1 iff W2[0]=(1,2), b2[0]=1")

# ================= S1.3: pair 48 hand spot-check =================

p48 = PAIRS[48]
rep48 = STREAMS["frozen-sub"][p48["rep"][1]]
vs48 = STREAMS["frozen-sub"][p48["vs"][1]]
log(f"\n=== S1.3: pair {p48['i']} rep={p48['rep']} vs={p48['vs']} ===")
vals_rep = set(f_eval(rep48, x0, x1) for (x0, x1) in GRID)
vals_vs = set(f_eval(vs48, x0, x1) for (x0, x1) in GRID)
log("rep grid-1089 value set:", vals_rep)
log("vs  grid-1089 value set:", vals_vs)
log("both sides ≡ −1 on the box:", vals_rep == {F(-1)} and vals_vs == {F(-1)})

with open(f"{ROOT}/audits/lambda132-review-fresh-surface/verify-chains-output.txt", "w") as fh:
    fh.write("\n".join(OUT) + "\n")
log("\n[output preserved to verify-chains-output.txt]")
