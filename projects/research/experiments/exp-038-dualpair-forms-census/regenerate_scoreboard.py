#!/usr/bin/env python3
"""CENSUS-SCOREBOARD.md regeneration (mechanical; persisted 2026-11-20
so the landing procedure never has to reconstruct the extraction).

Usage: python3 regenerate_scoreboard.py [transcript-path]
  (default transcript: run-output-b2.txt in this directory)

Emits to stdout: the main per-rung table, the totals line, the
aggregate-sparsity block, and the per-rung cost table — in the
scoreboard's exact table formats. Narrative lines stay hand-edited.

Transcript line formats parsed:
  NET randNN: W walls, T triple points
    forms F (walls W), atoms A
    iter K: INCONSISTENT over P pts (rank R) (Ts)
    certificate: X weights, A/A atoms, integral f = 1, verified=True
(consistent iterations, cell-wise lines, localization lines ignored)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    HERE, "run-output-b2.txt")

rows = []          # (net, rung, atoms, iter, weights, verified, secs)
net = rung = atoms = None
inc_iter = inc_secs = None

for line in open(path):
    m = re.match(r"NET (rand\d+):", line)
    if m:
        net, rung = m.group(1), 0
        continue
    m = re.match(r"\s+forms \d+ \(walls \d+\), atoms (\d+)", line)
    if m:
        rung += 1
        atoms = int(m.group(1))
        inc_iter = inc_secs = None
        continue
    m = re.match(r"\s+iter (\d+): INCONSISTENT over \d+ pts "
                 r"\(rank \d+\) \(([\d.]+)s\)", line)
    if m:
        inc_iter, inc_secs = int(m.group(1)), float(m.group(2))
        continue
    m = re.match(r"\s+certificate: (\d+) weights, \d+/\d+ atoms, "
                 r"integral f = (\d+), verified=(\S+)", line)
    if m:
        rows.append((net, rung, atoms, inc_iter, int(m.group(1)),
                     "integral " + m.group(2),
                     "verified=" + m.group(3), inc_secs))

print("| net | rung | atoms | INCONSISTENT at iter | cert weights "
      "| integral | verified |")
print("|---|---|---|---|---|---|---|")
for r in rows:
    print("| %s | %d | %d | %d | %d | %s | %s |" % r[:7])

nets_done = {}
for r in rows:
    nets_done.setdefault(r[0], []).append(r[1])
full = sorted(n for n, rs in nets_done.items() if rs == [1, 2])
part = sorted(n for n, rs in nets_done.items() if rs != [1, 2])
n_res = sum(1 for r in rows if r[4] is not None and r[4] > 0)
print()
print("Totals: %d verified certificates; %d nets fully resolved "
      "both rungs (%s); rung-1-only: %s." % (
          len(rows), len(full), ", ".join(full), ", ".join(part)))

# aggregate sparsity
rats = [(r[0], r[1], r[4] / r[2]) for r in rows]
rat_only = sorted(x[2] for x in rats)
mean = sum(rat_only) / len(rat_only)
med = rat_only[len(rat_only) // 2]
best = min(rats, key=lambda x: x[2])
worst = max(rats, key=lambda x: x[2])
print()
print("Aggregate sparsity (cert weights / atoms, %d certificates):"
      % len(rows))
print("- mean %.2f%%, median %.2f%%" % (100 * mean, 100 * med))
print("- Best: %s rung-%d — %d weights / %d atoms = %.2f%% (%.1f:1)"
      % (best[0], best[1],
         [r for r in rows if r[0] == best[0] and r[1] == best[1]][0][4],
         [r for r in rows if r[0] == best[0] and r[1] == best[1]][0][2],
         100 * best[2], 1 / best[2]))
print("- Worst: %s rung-%d — %d weights / %d atoms = %.2f%% (%.1f:1)"
      % (worst[0], worst[1],
         [r for r in rows if r[0] == worst[0] and r[1] == worst[1]][0][4],
         [r for r in rows if r[0] == worst[0] and r[1] == worst[1]][0][2],
         100 * worst[2], 1 / worst[2]))
sparser, denser = [], []
for n in sorted(nets_done):
    if nets_done[n] != [1, 2]:
        continue
    r1 = [x for x in rats if x[0] == n and x[1] == 1][0][2]
    r2 = [x for x in rats if x[0] == n and x[1] == 2][0][2]
    (sparser if r2 < r1 else denser).append(n)
print("- Rung-2 sparser than rung-1 in: %s; denser in: %s."
      % (", ".join(sparser) or "none", ", ".join(denser) or "none"))

print()
print("Per-rung compute cost accounting (ladder solve only; "
      "cumulative secs at INCONSISTENT):")
print("| net | rung | atoms | iters to INCONSISTENT | cum. solve secs |")
print("|---|---|---|---|---|")
for r in rows:
    print("| %s | %d | %d | %d | %.1f |" % (r[0], r[1], r[2], r[3],
                                            r[7] or 0))
