#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""diagnose-x-h44.py — SCRATCH first-hand X-H44 diagnosis
(NOT part of the frozen prereg; never staged/committed).

Context: the first full P-C44 fire exited 1 with "X-H44: P-DET
divergence" — the two in-process measure(subset=False) records
were not byte-identical. Prime suspect from code reading: the
full-mode crossover table (rec["stats"]["crossover"]) embeds
per-pass CPU timing strings (t_R_ms / t_SMT_ms / SMT_over_R),
which AMENDMENT 3 already declared OUTSIDE the P-DET deterministic
core but which leaked into the compared record.

This scratch reproduces the executor's failing comparison
exactly (two in-process full measures), then prints EVERY
diverging leaf field so the divergence source is proven
first-hand, not inferred. Expected honest outcomes:
  (a) ONLY stats/crossover timing leaves differ  -> instrument
      artifact of the registered-excluded class; deterministic
      core (complexes/counts/proof hashes) is clean.
  (b) any OTHER leaf differs -> genuine nondeterminism in an
      arm; escalated diagnosis required.
Cost: ~2 x 270 s CPU. Nice 19, background.
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import executor as X  # noqa: E402  (pins import clean; __main__ guard)


def flatten(o, prefix=""):
    """Yield (path, value) for every leaf."""
    if isinstance(o, dict):
        for k, v in o.items():
            yield from flatten(v, prefix + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from flatten(v, prefix + "[" + str(i) + "]")
    else:
        yield (prefix, o)


def main():
    t0 = time.time()
    print("[diagnose-x-h44] two in-process full measures, "
          "diffing the P-DET compared records", flush=True)
    r1, _ = X.measure(subset=False)
    print(f"[diagnose-x-h44] pass 1 done, cpu "
          f"{time.process_time():.1f}s", flush=True)
    r2, _ = X.measure(subset=False)
    print(f"[diagnose-x-h44] pass 2 done, cpu "
          f"{time.process_time():.1f}s", flush=True)

    j1 = json.dumps(r1, sort_keys=True)
    j2 = json.dumps(r2, sort_keys=True)
    if j1 == j2:
        print("[diagnose-x-h44] RESULT: records byte-identical "
              "(no divergence reproduced)", flush=True)
        return 0

    print("[diagnose-x-h44] RESULT: DIVERGENT — leaf-level diff:",
          flush=True)
    f1 = dict(flatten(r1))
    f2 = dict(flatten(r2))
    n_diff = 0
    for k in sorted(set(f1) | set(f2)):
        if f1.get(k) != f2.get(k):
            n_diff += 1
            print(f"DIFF {k}\n  pass1 = {f1.get(k)!r}\n"
                  f"  pass2 = {f2.get(k)!r}", flush=True)
    print(f"[diagnose-x-h44] total differing leaves: {n_diff}",
          flush=True)
    # Preserve both records as scratch evidence for the amendment.
    with open(os.path.join(HERE, "diagnose-x-h44-pass1.json"),
              "w") as fh:
        fh.write(j1 + "\n")
    with open(os.path.join(HERE, "diagnose-x-h44-pass2.json"),
              "w") as fh:
        fh.write(j2 + "\n")
    print(f"[diagnose-x-h44] both records dumped; wall "
          f"{time.time()-t0:.1f}s", flush=True)
    return 1


if __name__ == "__main__":
    sys.exit(main())
