#!/usr/bin/env python3
"""Parse PyPI simple-index HTML pages and pick the newest cp312 macOS-arm64
wheel URL for each requested package. Used by tools/bootstrap_python_pkgs.sh
(see STATE.md: system DNS is broken, so downloads go through hardcoded IPs)."""
import re
import sys
from pathlib import Path


def latest_wheel_url(html_text: str) -> str:
    entries = re.findall(r'href="([^"]+\.whel)(?:#[^"]*)?"', html_text)
    entries += re.findall(r'href="([^"]+\.whl)(?:#[^"]*)?"', html_text)
    cands = []
    for e in set(entries):
        u = e if e.startswith("http") else "https://files.pythonhosted.org" + e.lstrip(".")
        fn = u.rsplit("/", 1)[-1]
        if not re.search(r"-cp312-cp312-macosx[0-9_]+_arm64\.whl$", fn):
            continue
        ver = fn.split("-")[1]
        try:
            key = tuple(int(p) for p in ver.split("."))
        except ValueError:
            continue
        cands.append((key, fn, u))
    if not cands:
        raise SystemExit("no cp312 macOS-arm64 wheel found")
    cands.sort()
    return cands[-1][2]


def main() -> None:
    scratch = Path(sys.argv[1])
    for pkg in sys.argv[2:]:
        print(latest_wheel_url((scratch / f"{pkg}.html").read_text()))


if __name__ == "__main__":
    main()
