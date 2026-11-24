#!/usr/bin/env python3
"""exp045-h035-pathology-diagnostic.py — SCRATCH (not a registered
run): per-net certified-box size (M), masked-forms state count,
and H035-partition cost over the exp-024 trained cohort, with a
hard per-net timeout. Identifies the pathological nets behind
exp-045's blown ceiling and bounds H035's production cost."""

import importlib.util
import json
import multiprocessing as mp
import os
import queue
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def _task(tag):
    spec = importlib.util.spec_from_file_location(
        "ex", os.path.join(HERE, "executor.py"))
    ex = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ex)
    frozen, trained, random = ex.WPH.rebuild_corpus()
    net = trained[tag]["net"]
    out = {"tag": tag}
    t0 = time.time()
    sigma1 = ex.R.tropics.net_sigma1(net)
    forms_all = ex.R.tropics.masked_forms_direct(net)
    big, M = ex.R.tropics.certified_box(net)
    out["M"] = str(M)
    out["n_states"] = len(forms_all)
    t1 = time.time()
    cells, _, _ = ex.partition(net)
    out["n_cells"] = len(cells)
    out["t_pre"] = round(t1 - t0, 1)
    out["t_partition"] = round(time.time() - t1, 1)
    return out


def main():
    spec = importlib.util.spec_from_file_location(
        "ex", os.path.join(HERE, "executor.py"))
    ex = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ex)
    frozen, trained, _ = ex.WPH.rebuild_corpus()
    tags = sorted(trained)
    print(f"cohort: {len(tags)} trained nets", flush=True)
    ctx = mp.get_context("spawn")
    results = []
    for i, tag in enumerate(tags):
        p = ctx.Process(target=_worker, args=(tag,))
        p.start()
        p.join(timeout=240)
        if p.is_alive():
            p.terminate()
            p.join()
            print(f"{i+1:2d}/36 {tag:14s} PATHOLOGICAL (>240s)", flush=True)
            results.append({"tag": tag, "pathological": True})
        # result delivered via file per tag (spawn-safe)
        fp = os.path.join(HERE, f".diag-{tag}.json")
        if os.path.exists(fp):
            with open(fp) as fh:
                r = json.load(fh)
            os.remove(fp)
            print(f"{i+1:2d}/36 {tag:14s} M={r['M']:>12s} "
                  f"states={r['n_states']:2d} cells={r['n_cells']:3d} "
                  f"pre={r['t_pre']}s part={r['t_partition']}s",
                  flush=True)
            results.append(r)
    slow = [r for r in results if not r.get("pathological")
            and (r["t_pre"] + r["t_partition"]) > 60]
    print(f"\nSLOW (>60s): {[r['tag'] for r in slow]}")
    print(f"PATHOLOGICAL: {[r['tag'] for r in results if r.get('pathological')]}")
    tot = sum(r.get("t_pre", 0) + r.get("t_partition", 0)
              for r in results)
    print(f"total partition cost over measurable nets: {round(tot,1)}s")


def _worker(tag):
    try:
        r = _task(tag)
    except Exception as e:
        r = {"tag": tag, "error": repr(e)[:200]}
    fp = os.path.join(HERE, f".diag-{tag}.json")
    with open(fp, "w") as fh:
        json.dump(r, fh)


if __name__ == "__main__":
    main()
