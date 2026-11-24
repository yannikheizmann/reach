"""H009 precondition smoke (2026-11-20 evening) — checkpointed
training replay cost measurement + trajectory preview.

Sanctioned seconds-scale probe per the CPU policy (nice 19; the
serial queue head is the λ73 resume/rand25).

PURPOSE (recorded BEFORE the run):
  (1) MEASURE the per-checkpoint census cost (the H010-arc
      pattern: preconditions measured, not estimated) — the cost
      model for the H009 prereg's frozen checkpoint schedule.
  (2) PREVIEW the arr_key/func_key trajectories on 3 nets
      (pwl3-a0-s0, fold-a1-s0, bump-a0-s0 — one easy teacher, one
      mid, one hard) — a PIPELINE DATUM ONLY: 3 nets cannot test
      the prereg bars; the 36-net run decides.
  (3) Validate the checkpointed replay reproduces the registered
      training VERBATIM (same float ops; final epoch state must
      equal train_mlp's output bit-for-bit — checked).

Conventions verbatim from exp-024 census.py: TASKS/TASK_SEED/
ARCHS/make_task/train_mlp/rationalized_net/max_drift; arr_key/
func_key verbatim from exp-043 (H007's key). Checkpoint schedule
for the smoke: epochs {0, 25, 50, ..., 375, 399} (17 per net).
"""
import importlib.util, os, json, hashlib, time
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
CEN = os.path.join(R, "experiments/exp-024-trained-net-scale-probe",
                   "census.py")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


cen = _load("cen", CEN)
rp = cen.rp
reps = cen.R          # census.py: R = _load("reps", ...); reps.build = R.build


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True,
                                      default=str).encode()).hexdigest()


def train_mlp_ckpts(sizes, X, y, seed, ckpts, epochs=400, lr=0.1,
                    mu=0.9):
    """census.py's train_mlp VERBATIM + snapshots at the listed
    epochs (same float op order; snapshot taken BEFORE the epoch's
    update)."""
    import numpy as np
    rng = np.random.default_rng(seed)
    L = len(sizes) - 1
    Ws = [rng.normal(0.0, 0.8, size=(sizes[i + 1], sizes[i]))
          for i in range(L)]
    bs = [rng.normal(0.0, 0.5, size=sizes[i + 1]) for i in range(L)]
    vWs = [np.zeros_like(W) for W in Ws]
    vbs = [np.zeros_like(b) for b in bs]
    n = X.shape[0]
    snaps = {}
    want = set(ckpts)
    for ep in range(epochs):
        if ep in want:
            snaps[ep] = ([W.copy() for W in Ws],
                         [b.copy() for b in bs])
        acts = [X]
        for i in range(L):
            z = acts[-1] @ Ws[i].T + bs[i]
            acts.append(z if i == L - 1 else np.maximum(z, 0.0))
        out = acts[-1]
        delta = 2.0 * (out - y.reshape(-1, 1)) / n
        grads_W = [None] * L
        grads_b = [None] * L
        for i in range(L - 1, -1, -1):
            grads_W[i] = delta.T @ acts[i]
            grads_b[i] = delta.sum(axis=0)
            if i > 0:
                delta = (delta @ Ws[i]) * (acts[i] > 0.0)
        for i in range(L):
            vWs[i] = mu * vWs[i] - lr * grads_W[i]
            vbs[i] = mu * vbs[i] - lr * grads_b[i]
            Ws[i] += vWs[i]
            bs[i] += vbs[i]
    return snaps, (Ws, bs)


def main():
    t0 = time.time()
    ckpts = list(range(0, 400, 25)) + [399]
    cases = [("pwl3", 0, 0, 0),      # T1, arch0, seed0
             ("fold", 2, 1, 0),      # T3, arch1, seed0
             ("bump", 3, 0, 0)]      # T4, arch0, seed0
    out = {"cases": {}, "census_sec": []}
    for task, ti, ai, si in cases:
        sizes = cen.ARCHS[ai]
        seed = 1000 + 100 * ti + 10 * ai + si
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        snaps, final = train_mlp_ckpts(sizes, X, y, seed, ckpts)

        # verbatim-replay check: the checkpointed loop's final
        # state must equal census.train_mlp's output exactly
        ref = cen.train_mlp(sizes, X, y, seed)
        same = all((w == rw).all() for w, rw in
                   zip(final[0], ref[0])) and \
            all((b == rb).all() for b, rb in zip(final[1], ref[1]))
        print("%s-a%d-s%d (seed %d): replay==registered: %s"
              % (task, ai, si, seed, same))
        assert same, "checkpointed replay DIVERGES from train_mlp"

        traj = []
        prev_fk = prev_ak = None
        last_fk = last_ak = None
        for ep in ckpts:
            Ws, bs = snaps[ep]
            net = cen.rationalized_net(sizes, Ws, bs)
            drift = float(cen.max_drift(net, Ws, bs))
            tc = time.time()
            try:
                region = reps.build(net)["region"]
                fk = sha(region)
                arr = sorted([[str(a), str(b), str(c)]
                              for (a, b, c) in region["walls"]])
                ak = sha(arr)
                walls = len(region["walls"])
                csec = time.time() - tc
                out["census_sec"].append(csec)
                if fk != prev_fk:
                    last_fk = ep
                if ak != prev_ak:
                    last_ak = ep
                prev_fk, prev_ak = fk, ak
                traj.append({"ep": ep, "fk": fk[:8], "ak": ak[:8],
                              "walls": walls, "drift": drift,
                              "census_s": round(csec, 2)})
            except Exception as e:
                traj.append({"ep": ep, "skip": type(e).__name__,
                             "drift": drift})
        out["cases"]["%s-a%d-s%d" % (task, ai, si)] = {
            "traj": traj, "tau_func_last_change": last_fk,
            "tau_arr_last_change": last_ak}
        print("  tau_func last change @ ep %s | tau_arr last "
              "change @ ep %s" % (last_fk, last_ak))
        print("  traj: " + " ".join(
            ("%d:%s%s" % (t["ep"], t.get("fk", "SKIP")[:4],
                          "*" if t.get("fk") and t["ep"] ==
                          last_fk else "")
             for t in traj)))

    secs = out["census_sec"]
    out["cost_model"] = {
        "n_censuses": len(secs),
        "mean_s": round(sum(secs) / len(secs), 2),
        "max_s": round(max(secs), 2),
        "projected_36net_K25": round(36 * 17 * (sum(secs) /
                                                len(secs)) / 60, 1),
        "projected_36net_K10": round(36 * 41 * (sum(secs) /
                                                len(secs)) / 60, 1),
    }
    print("cost model: mean %.2fs max %.2fs | 36-net @K=25: ~%.0f "
          "min | @K=10: ~%.0f min"
          % (out["cost_model"]["mean_s"], out["cost_model"]["max_s"],
             out["cost_model"]["projected_36net_K25"],
             out["cost_model"]["projected_36net_K10"]))
    out["seconds"] = round(time.time() - t0, 1)
    json.dump(out, open(os.path.join(HERE, "smoke-results.json"),
                        "w"), indent=1)
    print("-> smoke-results.json (%.0fs total)" % out["seconds"])


if __name__ == "__main__":
    main()
