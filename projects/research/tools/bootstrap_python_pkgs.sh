#!/bin/bash
# One-time bootstrap: install numpy + scipy from PyPI via direct-IP download.
# Rationale: the machine's system DNS resolver is broken (scutil --dns is empty,
# git/pip/curl cannot resolve hostnames), but raw connectivity works.
# The harness's web tools are unaffected. See STATE.md "Environment".
# This script is kept for provenance/reproducibility; rerun only if needed.
set -euo pipefail

PYPI_IP="${PYPI_IP:-151.101.128.223}"
SCRATCH="/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/wheels"
mkdir -p "$SCRATCH"

for pkg in numpy scipy; do
  curl -s --resolve pypi.org:443:"$PYPI_IP" "https://pypi.org/simple/$pkg/" -o "$SCRATCH/$pkg.html"
done

python3 tools/pick_wheels.py "$SCRATCH" numpy scipy > "$SCRATCH/urls.txt"
while read -r url; do
  fname="$SCRATCH/$(basename "$url")"
  curl -sL --resolve files.pythonhosted.org:443:"$PYPI_IP" "$url" -o "$fname"
done < "$SCRATCH/urls.txt"

python3 -m pip install --user --no-index --find-links="$SCRATCH" numpy scipy
python3 -c "import numpy, scipy; print('bootstrap OK: numpy', numpy.__version__, 'scipy', scipy.__version__)"
