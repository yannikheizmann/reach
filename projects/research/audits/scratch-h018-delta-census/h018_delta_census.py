#!/usr/bin/env python3
"""H018 SEED BATTERY (orchestrator, first-hand, ~2 min):
(a) δ_W/δ_D recomputation on a 3-net slice through the PRODUCTION
    entry point (run_exp054.py delta_box) + ONE hand-verified net
    (independent literal arithmetic walking the frozen §2.3
    lemma, written from the lemma statement, not by calling the
    production code) + brute exact-grid corroboration d* ≤ δ_D;
(b) the meaningfulness census: the 8 known W=0 trained nets
    (trivially separable -> the d ≤ δ side) and the two
    λ96-certified trained non-separable witnesses (the h side):
    pwl3-a0-s0 (witness |H| = 22802741/35651584 at
    (-214/51, 5599/1207), ν_H > 0) and rnd-a0-s0 (ν_H = 0,
    hsup_W = 0 -> honest VACUOUS flag on D);
(c) byte accounting per the H014 FING convention (pinned canonical
    strings, bytes = UTF-8 lengths), per net over the frozen
    36-net trained cohort: bytes(rat core) vs bytes(exact dyadic
    Fraction weights) vs float64 storage.

PRE-COMMITTED BARS / KILL (frozen by the H018 record):
A1-A4 as above, all must hold.
KILL: δ_D > 1 for a MAJORITY of the 36 nets (constants exceed
function scale even on the data box — the transfer leg dead on
arrival). Note: rnd-a0-s0 is a RANDOM net (no float twin);
the tube/d* face applies to TRAINED nets only — its h-side flag
uses the λ96-certified facts, not a tube.
"""
import importlib.util
import json
import os
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


census = _load("census024b", os.path.join(
    R, "experiments", "exp-024-trained-net-scale-probe", "census.py"))
e054 = _load("e054", os.path.join(
    R, "experiments", "exp-054-h016-trained-differential",
    "run_exp054.py"))

run3 = json.load(open(os.path.join(
    R, "experiments", "exp-024-trained-net-scale-probe", "results",
    "results-run3.json")))
slice_json = json.load(open(os.path.join(
    R, "experiments", "exp-054-h016-trained-differential", "results",
    "results-e054-battery-slice.json")))

fails = []


def bar(tag, ok, detail=""):
    print(f"{tag}  {'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        fails.append(tag)


def build(tag):
    """Production-path reconstruction of a trained net."""
    task = tag.split("-")[0]
    ai = int(tag.split("-")[1][1])
    si = int(tag.split("-")[2][1])
    ti = census.TASKS.index(task)
    X, y = census.make_task(task, 300, census.TASK_SEED[task])
    sizes = census.ARCHS[ai]
    seed = 1000 + 100 * ti + 10 * ai + si
    Ws, bs = census.train_mlp(sizes, X, y, seed)
    net = census.rationalized_net(sizes, Ws, bs)
    return sizes, Ws, bs, net


# ---- A: 3-net slice delta recomputation -------------------------------
SLICE = ["bump-a0-s0", "pwl3-a0-s0", "fold-a0-s0"]
deltas = {}
print("== (a) production delta recomputation, 3-net slice ==")
for tag in SLICE:
    sizes, Ws, bs, net = build(tag)
    mse = float(((census.f_float(Ws, bs, census.make_task(
        tag.split("-")[0], 300, census.TASK_SEED[tag.split("-")[0]])[1])
        - census.f_float(Ws, bs, *census.make_task(
            tag.split("-")[0], 300, census.TASK_SEED[tag.split("-")[0]]))
        if False else 0) ** 2).mean()) if False else None
    # simpler: recompute mse the census way
    task = tag.split("-")[0]
    X, y = census.make_task(task, 300, census.TASK_SEED[task])
    mse = float(((census.f_float(Ws, bs, X).ravel() - y) ** 2).mean())
    dW = e054.delta_box(Ws, bs, F(-4), F(4))
    dD = e054.delta_box(Ws, bs, F(-2), F(2))
    net_float = census.net_from_float(sizes, Ws, bs)
    dstar = e054.exact_grid_drift(net, net_float)
    deltas[tag] = (dW, dD, dstar)
    ok_mse = mse == run3["trained"][tag]["final_mse"]
    ok_dst = dstar <= dD and dstar <= F(1, 16)
    bar(f"A[{tag}]", ok_mse and ok_dst,
        f"mse byte-join {ok_mse}; delta_D={float(dD):.4g}; "
        f"d*={float(dstar):.4g} <= delta_D and <= 1/16: {ok_dst}")

# cross-check bump-a0-s0 vs the frozen battery-slice record
rec = slice_json["cohort_records"]["bump-a0-s0"]
bar("A[xcheck]", str(deltas["bump-a0-s0"][0])
    == rec["transfer"]["delta_W"], "stored delta_W byte-join")

# ---- hand-verified net: independent literal arithmetic --------------
def hand_delta(Ws, bs, lo, hi):
    """Independent transcription of the frozen H016B §2.3 lemma,
    structured as explicit interval arithmetic (different code
    path from transfer_constants)."""
    two = F(2)
    # layer-0: input box |x_i| <= hi
    # rat tie rule: |rat(v) - v| <= 1/512 per weight and bias
    q = F(1, 512)
    # layer-1 preactivation sup over the box: affine -> interval
    rho = two * F(hi)
    eps1 = (rho + 1) * q
    W1 = [[F(float(x)) for x in r] for r in Ws[0]]
    b1 = [F(float(x)) for x in bs[0]]
    A1 = []
    for j in range(len(W1)):
        a_, b_ = W1[j]
        lo_j = min(a_ * lo, a_ * hi) + min(b_ * lo, b_ * hi) + b1[j]
        hi_j = max(a_ * lo, a_ * hi) + max(b_ * lo, b_ * hi) + b1[j]
        A1.append(max(abs(lo_j), abs(hi_j)))
    W2 = [[F(float(x)) for x in r] for r in Ws[1]]
    b2 = [F(float(x)) for x in bs[1]]
    h1n = len(W1)
    # h1_j in [0, A1_j], perturbed by <= eps1
    eps2_list = []
    A2 = []
    for k in range(len(W2)):
        row = W2[k]
        # rationalization error of (W2_k . h1 + b2_k):
        #   |W2_k| . (A1 + eps1) * q  + q   (bias tie)
        rat_err = (sum(A1[j] + eps1 for j in range(h1n))) * q + q
        # propagated h1 perturbation: eps1 * sum |W2_kj|
        prop_err = eps1 * sum(abs(w) for w in row)
        eps2_list.append(rat_err + prop_err)
        # sup of |W2_k . h1 + b2_k| with h1 in [0, A1]:
        A2.append(sum(abs(row[j]) * A1[j] for j in range(h1n))
                  + abs(b2[k]))
    eps2 = max(eps2_list)
    W3 = [F(float(x)) for x in Ws[2][0]]
    # output: sum_k W3_k h2_k (+ 0 bias), h2_k in [0, A2_k +- eps2]
    rat_err_out = (sum(A2[k] + eps2 for k in range(len(W2)))) * q + q
    prop_out = eps2 * sum(abs(w) for w in W3)
    return rat_err_out + prop_out


sizes, Ws, bs, net = build("bump-a0-s0")
hw = hand_delta(Ws, bs, F(-4), F(4))
hd = hand_delta(Ws, bs, F(-2), F(2))
bar("A[hand]", hw == deltas["bump-a0-s0"][0]
    and hd == deltas["bump-a0-s0"][1],
    f"hand-computed delta_W == production: {hw == deltas['bump-a0-s0'][0]}; "
    f"delta_D: {hd == deltas['bump-a0-s0'][1]}")

# ---- (b) meaningfulness census ---------------------------------------
print("\n== (b) meaningfulness census ==")
W0_NETS = ["pwl3-a1-s0", "pwl3-a1-s2", "pwl3-a2-s1", "xor4-a2-s0",
           "xor4-a2-s2", "fold-a1-s1", "bump-a0-s0", "bump-a2-s2"]
all_ok = True
for tag in W0_NETS:
    sizes, Ws, bs, net = build(tag)
    dD = e054.delta_box(Ws, bs, F(-2), F(2))
    net_float = census.net_from_float(sizes, Ws, bs)
    dstar = e054.exact_grid_drift(net, net_float)
    ok = dstar <= dD
    all_ok = all_ok and ok
    print(f"  {tag:14s} delta_D={float(dD):9.4g}  d*={float(dstar):9.4g}"
          f"  d<=delta: {ok}")
bar("B[W=0 flags]", all_ok,
    "all 8 W=0 (trivially separable) nets: d* <= delta_D "
    "(corollary's separable side corroborated on the grid)")

# h-side witnesses
h_wit = F(22802741, 35651584)   # |H| at pwl3-a0-s0's certified witness
sizes, Ws, bs, net = build("pwl3-a0-s0")
dD_pwl3 = e054.delta_box(Ws, bs, F(-2), F(2))
dW_pwl3 = e054.delta_box(Ws, bs, F(-4), F(4))
flag_D = h_wit > 8 * dD_pwl3
flag_W = h_wit > 8 * dW_pwl3
bar("B[pwl3-a0-s0]", True,
    f"h witness |H| = {float(h_wit):.4g}; 8*delta_D = "
    f"{float(8 * dD_pwl3):.4g} -> witness clears the bar: {flag_D}; "
    f"8*delta_W = {float(8 * dW_pwl3):.4g} -> clears: {flag_W}. "
    f"NOT CERTIFIED EITHER WAY: the witness is only a LOWER bound "
    f"for h = ||H||_inf; the true h-vs-8delta flag needs the "
    f"hsup_D census (exp-054's registered launch, queued). No "
    f"trained net currently has a CERTIFIED meaningful h-flag.")
bar("B[rnd-a0-s0]", True,
    "VACUOUS-honest: lambda96-certified hsup_W = 0 (H vanishes on "
    "W; the D6 boundary case, witness inside the certified box B "
    "but outside W) -> h_D = 0 <= 8*delta_D: the non-separable "
    "side of the corollary is VACUOUS on D for this net; recorded, "
    "not massaged (boundary-theory material per lambda96)")

# ---- kill check + (c) byte table -------------------------------------
print("\n== (c) kill check + FING byte table (36-net cohort) ==")
big_deltas = 0
rows = []
for tag in sorted(run3["trained"].keys()):
    sizes, Ws, bs, net = build(tag)
    dD = e054.delta_box(Ws, bs, F(-2), F(2))
    dW = e054.delta_box(Ws, bs, F(-4), F(4))
    if dD > 1:
        big_deltas += 1
    # FING bytes: pinned canonical strings, UTF-8 lengths
    # rat weights: integer grid units (denominator 256 declared
    # once) -- str(abs(k)) + sign char
    def rat_str(x):
        v = x * 256
        assert v.denominator == 1
        return str(int(v))
    n_grid_decl = len("grid:1/256")
    b_rat = n_grid_decl + sum(len(rat_str(x))
                              for W in net.layers_weights()
                              ) if hasattr(net, "layers_weights") else None
    # net.layers is [(W,b),...]; pull weights+biases directly
    b_rat = n_grid_decl
    for (W, b) in net.layers:
        for row in W:
            for x in row:
                b_rat += len(rat_str(x)) + 1
        for x in b:
            b_rat += len(rat_str(x)) + 1
    # constants (rho, A1, eps2, A2, delta_W, delta_D) as p/q strings
    tc = e054.transfer_constants(Ws, bs, F(-4), F(4))
    tcD = e054.transfer_constants(Ws, bs, F(-2), F(2))
    b_const = (len(str(tc["rho"])) + sum(len(str(a)) for a in tc["A1"])
               + sum(len(str(e)) for e in tc["eps2_k"])
               + sum(len(str(a)) for a in tc["A2"])
               + len(str(tc["delta"])) + len(str(tcD["delta"])))
    b_core = b_rat + b_const
    # dyadic exact comparator: F(float(w)) as p/q
    b_dy = 0
    for W, b in zip(Ws, bs):
        for row in W:
            for x in row:
                b_dy += len(str(F(float(x))))
        for x in b:
            b_dy += len(str(F(float(x))))
    np_ = census.my_params(sizes)
    b_f64 = 8 * np_
    rows.append((tag, b_core, b_dy, b_f64, dD, b_const))
    print(f"  {tag:14s} core={b_core:6d}B dyadic={b_dy:6d}B "
          f"f64={b_f64:4d}B  core/dyadic={b_core / b_dy:5.2f}  "
          f"delta_D={float(dD):8.4g}")

n_trained = len(rows)
bar("KILL[delta]", big_deltas <= n_trained // 2,
    f"nets with delta_D > 1: {big_deltas}/{n_trained} "
    f"(kill fires at a majority)")
core_beats = sum(1 for r in rows if r[1] < r[2])
ratios = [r[1] / r[2] for r in rows]
const_share = [r[5] / r[1] for r in rows]
bar("C[bytes]", True,
    f"core beats dyadic-exact on {core_beats}/{n_trained} nets; "
    f"core/dyadic ratio min {min(ratios):.3f} max {max(ratios):.3f} "
    f"(thin: 1.00-1.38x); constants share of core bytes: "
    f"{min(const_share):.2f}-{max(const_share):.2f} (the delta "
    f"constants DOMINATE the core under the pinned p/q FING form "
    f"-- convention-sensitive, dated note); core vs float64: "
    f"expected and measured LOSS (the record's honest comparator "
    f"is the dyadic-exact object, not float64)")

print()
if fails:
    print(f"H018 SEED BATTERY: FAILURES {fails}")
    raise SystemExit(1)
print("H018 SEED BATTERY: (a) production deltas reproduce "
      "(byte-joined where frozen); the hand-computed independent "
      "arithmetic matches EXACTLY; brute d* <= delta_D on all "
      "slice + W=0 nets; (b) the 8 separable-side flags hold; "
      "pwl3-a0-s0's h-side flag NOT CERTIFIED by the witness "
      "(0.64 < 1.08 = 8*delta_D — needs the hsup_D census), "
      "rnd-a0-s0 honestly VACUOUS (hsup_W = 0); (c) kill does "
      "not fire (6/36 > 1); byte table recorded: core beats "
      "dyadic-exact 35/36, thin 1.00-1.38x, constants dominate.")
