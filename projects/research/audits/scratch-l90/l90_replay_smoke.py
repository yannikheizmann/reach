# l90 replay duty 1b: re-run the registered SMOKE and compare to
# smoke-output.txt modulo timing.
import subprocess, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RUN = os.path.join(ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton")

out = subprocess.run(
    [sys.executable, "run_fg2.py", "--smoke"],
    cwd=RUN, capture_output=True, text=True)
with open(os.path.join(HERE, "smoke-replay-stdout.txt"), "w") as fh:
    fh.write(out.stdout)
    if out.stderr:
        fh.write("\nSTDERR:\n" + out.stderr)
print("exit:", out.returncode)

def norm(t):
    # strip timing parentheses like (2.5s) and trailing "total Xs"
    t = re.sub(r"\(\d+(\.\d+)?s\)", "(Xs)", t)
    t = re.sub(r"total \d+(\.\d+)?s", "total Xs", t)
    t = re.sub(r", \d+(\.\d+)?s$", ", Xs", t, flags=re.M)
    return t

stored = open(os.path.join(RUN, "smoke-output.txt")).read()
a, b = norm(stored), norm(out.stdout)
print("SMOKE REPLAY MATCH (modulo timing):", a == b)
if a != b:
    import difflib
    for line in difflib.unified_diff(a.splitlines(), b.splitlines(),
                                     "stored", "replay", lineterm=""):
        print(line)
