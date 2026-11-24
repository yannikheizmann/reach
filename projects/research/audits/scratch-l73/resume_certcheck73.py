"""resume_certcheck73.py — SERVER-RESTART RECOVERY driver
(2026-11-20 ~16:08, per the §28 ps-audit amendment).

The server restart killed the λ73 replay process (85983) mid-rand04
(secondary), after 25 nets were verified ALL reg_match=True in
certcheck-results.json (partial preserved as
certcheck-results-partial-before-restart-20261120T1608.json).
This driver imports certcheck73.py as a module (its main() is
__main__-guarded) and completes EXACTLY the remaining work with
main()'s logic verbatim: net 4 (secondary ladder) + the two
continuations (1, 25) + the NOFALS dump. Results merge into the
same certcheck-results.json. NEVER a relaunch of the λ73 subagent
session — that remains a CONTINUE when adjudication time comes.
"""
import importlib.util
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


ck = _load("ck", os.path.join(HERE, "certcheck73.py"))
OUT, NOFALS, REG = ck.OUT, ck.NOFALS, ck.REG

data = json.load(open(OUT))
out, nofals_store = data["nets"], data["nofals"]
print("RESUME: %d nets already in results (all reg_match: %s); "
      "remaining: net 4 + continuations 1, 25"
      % (len(out),
         all(v.get("reg_match") for v in out.values())), flush=True)

# ---- net 4 (secondary) — main()'s per-net logic verbatim --------
for netk in [4]:
    grp = ("primary" if str(netk) in REG["primary"] else "secondary")
    print("NET rand%02d (%s)" % (netk, grp), flush=True)
    t0 = time.time()
    r = ck.ladder_net(netk)
    nf = r.pop("nofals_detail", [])
    if nf:
        nofals_store[str(netk)] = nf
    reg = REG[grp][str(netk)]
    r["reg_match"] = (
        r.get("verdict") == reg["verdict"] and
        r.get("constraint_pts") == reg["constraint_pts"] and
        r.get("cert_weights") == reg.get("cert_weights") and
        r.get("cells") == reg.get("cells") and
        r.get("cells_bad") == reg.get("cells_bad"))
    r["seconds"] = round(time.time() - t0, 1)
    out[str(netk)] = r
    print("  -> %s pts %s wts %s | registered %s %s %s | "
          "match=%s" % (r["verdict"], r.get("constraint_pts"),
                        r.get("cert_weights"), reg["verdict"],
                        reg["constraint_pts"],
                        reg.get("cert_weights"), r["reg_match"]),
          flush=True)
    json.dump({"nets": out, "nofals": nofals_store},
              open(OUT, "w"), indent=1)

# ---- continuations 1, 25 — main()'s tail verbatim ---------------
for netk in (1, 25):
    print("CONTINUATION rand%02d" % netk, flush=True)
    t0 = time.time()
    r = ck.continuation(netk)
    nf = r.pop("nofals_detail", [])
    if nf:
        nofals_store[str(netk)] = nf
    r["seconds"] = round(time.time() - t0, 1)
    out[str(netk)] = r
    print("  ->", r.get("verdict"), r.get("cert_weights"),
          "pts", r.get("constraint_pts"), flush=True)
    json.dump({"nets": out, "nofals": nofals_store},
              open(OUT, "w"), indent=1)

json.dump({"nets": out, "nofals": nofals_store},
          open(OUT, "w"), indent=1)
json.dump(nofals_store, open(NOFALS, "w"), indent=1)
print("DONE (resume complete: %d nets total)" % len(out), flush=True)
