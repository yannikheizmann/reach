#!/usr/bin/env python3
"""Generate projects/research/GRAPH.json for research-visualization.

Framework-side tool: everything here is project-specific CURATION
(metadata + cross-edges) — the framework itself (crawler, kernel,
style pack) contains none of this.

Sources of truth, in order:
  1. The copied repo's own artifacts (folder scans; status
     inferred from result files when not curated).
  2. hypotheses/PORTFOLIO.md — parsed for each hypothesis record's
     title + status line (no hand-invented facts).
  3. The curated tables below — statuses/titles/summaries written
     by the research programme's own bookkeeping (LEDGER, records,
     checkpoints), kept short and plain-language.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.normpath(os.path.join(
    HERE, "..", "projects", "research"))


def rels(sub):
    d = os.path.join(PROJ, sub)
    return sorted(e for e in os.listdir(d)
                  if os.path.isdir(os.path.join(d, e)))


# --------------------------------------------------------------- 1. parse
# PORTFOLIO.md: "- **H040 — title** [status...]. Record: `file.md`."
portfolio = os.path.join(PROJ, "hypotheses", "PORTFOLIO.md")
hyp_info = {}
rx = re.compile(
    r"^- \*\*(H\d+) — ([^*]+)\*\* \[([^\]]*)", re.M)
for hnum, title, status in rx.findall(open(portfolio).read()):
    hyp_info[hnum] = {
        "title": ("H%s — %s" % (hnum[1:], title)).strip(),
        # keep the first clause of the bracket text as status
        "status": re.split(r"[.;(]", status, 1)[0].strip(),
    }


def hyp_file(hnum):
    d = os.path.join(PROJ, "hypotheses")
    for f in sorted(os.listdir(d)):
        if f.startswith(hnum + "-") and f.endswith(".md"):
            return "hypotheses/" + f
    return None


def audit_of(hnum):
    return ["audits/" + a for a in rels("audits")
            if a.startswith(hnum.lower() + "-")]


def audit_state(folder):
    """Infer an audit unit's state from its artifacts (honest,
    no fabrication): results present -> landed; skeleton+executor
    -> registered/unfired; only files -> see curation."""
    p = os.path.join(PROJ, folder)
    files = os.listdir(p)
    if any(f.startswith("results-") for f in files):
        return "landed"
    if any(f.startswith("skeleton") for f in files):
        return "registered (unfired)"
    return None


# --------------------------------------------------------------- 2. nodes
nodes = {}

# --- key top-level file-nodes
nodes["STATE.md"] = {
    "type": "record", "title": "STATE — restart head",
    "status": "current",
    "summary": "The programme's restart document: regime, grounding "
               "checks, in-flight blocks, and the fire queue."}
nodes["hypotheses/PORTFOLIO.md"] = {
    "type": "record", "title": "PORTFOLIO — the hypothesis index",
    "status": "current",
    "summary": "One line per hypothesis with its registration and "
               "landing status — the index this graph is built from."}
nodes["knowledge/LEDGER.md"] = {
    "type": "record", "title": "LEDGER — the results ledger",
    "status": "current",
    "summary": "One dated line per landed outcome: the atomic "
               "results, newest first."}
nodes["knowledge/CHECKPOINT-2026-11-24.md"] = {
    "type": "note", "title": "CHECKPOINT 2026-11-24 — full-state review",
    "status": "current (final snapshot delta in §10)",
    "summary": "The ordered, verified snapshot of the whole "
               "programme for review, incl. errata and limitations."}
nodes["knowledge/open-questions.md"] = {
    "type": "open-question", "title": "Open questions",
    "status": "open",
    "summary": "The programme's standing open questions."}
nodes["knowledge/MOTHER-FORMULATION.md"] = {
    "type": "idea", "title": "The mother formulation",
    "status": "active framing",
    "summary": "The single formulation the whole programme attacks; "
               "its notes MF-1..MF-6 are in knowledge/notes."}
nodes["knowledge/FRONTIERS.md"] = {
    "type": "direction", "title": "FRONTIERS — strand line-of-sight",
    "status": "current",
    "summary": "Per-strand state and next falsifiers; strands "
               "detailed under knowledge/frontiers/FA..FH."}
nodes["knowledge/STRATEGIC-REVIEW-2026-11-23.md"] = {
    "type": "note", "title": "Strategic review 2026-11-23",
    "status": "superseded in part by CHECKPOINT-2026-11-24",
    "summary": "The proven/open/parked/user-gated strategic map."}
nodes["research_two/joint-slicing-ordering-sparse-index-approximation.md"] = {
    "type": "idea", "title": "research_two — sparse-index approximation",
    "status": "parked",
    "summary": "A follow-up direction document."}

# --- knowledge/notes file-nodes (MF-* = mother-formulation notes,
#     NOTE-* = consolidation notes; types from their content class)
NOTE_TYPE = {
    "MF": "idea", "NOTE": "proven",
}
notes_dir = os.path.join(PROJ, "knowledge", "notes")
for f in sorted(os.listdir(notes_dir)):
    if f.endswith(".md"):
        nodes["knowledge/notes/" + f] = {
            "type": NOTE_TYPE.get(f.split("-")[0], "note")}

# --- hypothesis record file-nodes: enumerate the records
# themselves (title = the record's first heading, via the
# crawler); PORTFOLIO's recent bold lines enrich status where
# present; curated plain-language summaries for the recent
# strand. PORTFOLIO's own body (the E1..E* embryonic ideas)
# stays one file-node — its sections are content, not nodes.
CURATED_HYP = {
    "H040": "Can a net's exact input symmetries (B2 group) be "
            "discovered from its stored wall arrangement alone, "
            "with exact certificates? Landed: all recall nets "
            "function-const; trained nets trivially symmetric.",
    "H041": "Does a trajectory's wall-crossing count carry a "
            "quantifiable 'viscosity'? Registered; its run "
            "(P-V41) is held for user review.",
    "H042": "Self-dedup rates: how often do distinct stored "
            "artifacts represent the same function? (Feeds the "
            "storage lanes.)",
    "H043": "Gauge membership: exact witnesses for when a net "
            "lies in the gauge class of a canonical form.",
    "H044": "SMT proof-carrying extraction: extract an exact "
            "representation together with a machine-checkable "
            "certificate. Landed clean.",
    "H045": "Function-description floors: proven lower bounds "
            "on how many bits a function's exact description "
            "needs. Landed clean.",
    "H046": "Cut communication: how much information crosses "
            "region cuts? Landed clean.",
    "H048": "Blackbox identity: how many exact queries does it "
            "cost to decide whether two nets are the same "
            "function? Landed clean.",
    "H049": "Rate distortion for region complexes: the exact "
            "tradeoff between stored size and recoverable "
            "fidelity. Landed clean.",
    "H050": "Active recovery: can a corrupted artifact be "
            "repaired with a bounded number of exact probes? "
            "Landed clean.",
    "H051": "Certified axis-aligned locators: smallest sets of "
            "axis-aligned lines that pin a function down "
            "exactly. Landed clean.",
    "H052": "The exact query cost of certified equivalence "
            "testing. Registered; executor smoke-green; the "
            "registered fire is held for user review.",
    "H053": "Gauge connectivity between equal-function pairs. "
            "Registered; gated behind P-V41.",
    "H054": "The roundoff price: what does exactness cost when "
            "arithmetic is rounded to p bits? Registered; "
            "executor smoke-green; fire held for user review.",
    "H055": "Interpretation-stability radius: how far can you "
            "drift before an interpretation becomes false? "
            "Registered; the executor design is complete and "
            "preserved; no instrument (halted by user order).",
    "H056": "Cheap rejection digests with a measured blind "
            "spot. Landed: T1 (piece count + corner values) "
            "catches every function-changing lie measured; "
            "X fired on a one-line edge-count defect.",
    "H057": "Corruption-damage geometry: what does corruption "
            "damage look like, and does storage format "
            "localize it? Landed: W fires — damage is wall-band "
            "shaped, not unit-local.",
}
hyp_dir = os.path.join(PROJ, "hypotheses")
for f in sorted(os.listdir(hyp_dir)):
    if not (f.startswith("H") and f.endswith(".md")):
        continue
    rel = "hypotheses/" + f
    entry = {"type": "hypothesis"}
    m = re.match(r"(H\d+)-", f)
    if m and m.group(1) in hyp_info:
        entry["title"] = hyp_info[m.group(1)]["title"]
        entry["status"] = hyp_info[m.group(1)]["status"] \
            or "registered"
    if m and m.group(1) in CURATED_HYP:
        entry["summary"] = CURATED_HYP[m.group(1)]
    nodes[rel] = entry

# --- audit unit folder-nodes (curated statuses/titles; fallback:
#     artifact-inferred)
AUDITS = {
    "h035-distributional-standard": (
        "H035 — distributional standard (run of record)",
        "in-flight: certified census running 26+ h, healthy",
        "Exact L1 certificates against the distributional "
        "standard; the longest-running compute of the programme."),
    "h040-input-symmetry-discovery": (
        "H040 — input-symmetry discovery (P-S40)",
        "landed: X-S40 fired by the letter, diagnosed benign; "
        "K-reading delivered",
        "56 recall events against the frozen 0-bar; diagnosis: "
        "recall nets are function-const with unclipped stored "
        "walls — a bar-phrasing gap, certificate unfalsified. "
        "All 22 nonconst trained nets have trivial B2 groups."),
    "h041-trajectory-viscosity": (
        "H041 — trajectory viscosity (P-V41)",
        "registered-unfired (held for user review)",
        "Executor committed (prereg 83efbc7); fires after P-S40 "
        "per its registered protocol."),
    "h042-function-space-dedup": (
        "H042 — function-space dedup", None, None),
    "h043-gauge-membership": (
        "H043 — gauge membership", None, None),
    "h044-smt-proof-carrying-extraction": (
        "H044 — SMT proof-carrying extraction", None, None),
    "h045-function-description-floors": (
        "H045 — function-description floors", None, None),
    "h046-cut-communication": (
        "H046 — cut communication", None, None),
    "h048-blackbox-identity": (
        "H048 — blackbox identity", None, None),
    "h049-rate-distortion": (
        "H049 — rate distortion", None, None),
    "h050-active-recovery": (
        "H050 — active recovery", None, None),
    "h051-axis-aligned-locators": (
        "H051 — certified axis-aligned locators", None, None),
    "h052-equivalence-testing-cost": (
        "H052 — equivalence-testing cost",
        "registered-unfired: executor smoke-green (96/96), fire "
        "held for user review", None),
    "h054-roundoff-representation-price": (
        "H054 — roundoff representation price",
        "registered-unfired: executor smoke-green (119/119), fire "
        "held for user review", None),
    "h055-interpretation-stability-radius": (
        "H055 — interpretation-stability radius",
        "registered: executor design preserved in skeleton §9; no "
        "instrument (halted by user finalization order)",
        "The full implementable design — per-occurrence storage "
        "model, E1–E4 event classes, dense-side model, battery "
        "pins — is recorded in the skeleton's authoring-halt note."),
    "h056-digest-blind-spot": (
        "H056 — rejection digests & blind spot",
        "landed: X-H56 fired by the letter, diagnosed "
        "benign-instrument; census stands",
        "T1 is the power tier (91/91 pairs sound at all tiers; "
        "BUMP separates 8/8; PHANTOM collides 4/4; TERM-SWAP "
        "separates 3/3 at T1+T2). The X-fire is a one-line "
        "edge-count defect under 3+-wall concurrency, diagnosed "
        "first-hand."),
    "h057-corruption-damage-geometry": (
        "H057 — corruption-damage geometry",
        "landed: W-H57 fires",
        "The damage census: wall-band-shaped damage (the "
        "containment prediction honestly falsified), robustness "
        "corridor-width-conditioned, both formats most fragile at "
        "the finest scale."),
    "fe-p3-gluing-separation": (
        "FE-P3 — gluing & separation",
        "registered-unfired: executor committed (AMENDMENT-1 "
        "items 1-11); fires after P-V41", None),
    "h033-ibp-looseness": ("H033 — IBP looseness", None, None),
    "h033b-crown-looseness": ("H033b — crown looseness", None, None),
    "h033c-subdivision-depth": ("H033c — subdivision depth",
                                None, None),
    "h034-distributional-locator": ("H034 — distributional locator",
                                    None, None),
    "h038-joint-slicing-index": ("H038 — joint slicing index",
                                 None, None),
    "exp016-E4-antisigned-pair": ("exp016 — E4 anti-signed pair",
                                  None, None),
}
for a in rels("audits"):
    path = "audits/" + a
    if a in AUDITS:
        title, status, summary = AUDITS[a]
        entry = {"type": "test", "title": title}
        if status:
            entry["status"] = status
        if summary:
            entry["summary"] = summary
    else:
        entry = {"type": "test"}
        st = audit_state(path)
        if st:
            entry["status"] = st
    nodes[path] = entry

# --- experiments: type only; titles/docs come from their READMEs
for e in rels("experiments"):
    if e.startswith("exp-"):
        nodes["experiments/" + e] = {"type": "experiment"}
nodes["experiments/environment"] = {"type": "tool", "hide": True}

# --- notable audits/ file-nodes
nodes["audits/FINDING-2026-11-20-restriction-sign-drop.md"] = {
    "type": "finding",
    "title": "FINDING — restriction sign drop (2026-11-20)"}
nodes["audits/creative-wave2-2026-11-21.md"] = {
    "type": "idea",
    "title": "Creative wave 2 (2026-11-21)"}

# --------------------------------------------------------------- 3. edges
edges = []


def E(f, t, typ, note=""):
    edges.append({"from": f, "to": t, "type": typ, "note": note})


# record <-> audit (every hypothesis record that has a matching
# audits/hXXX-* unit)
hyp_dir_p = os.path.join(PROJ, "hypotheses")
for f in sorted(os.listdir(hyp_dir_p)):
    m = re.match(r"(H\d+)-", f)
    if not m:
        continue
    rel = "hypotheses/" + f
    for a in audit_of(m.group(1)):
        E(rel, a, "tested-by", "the P-instrument / audit unit")

# curated cross-edges (semantic connections the tree can't show)
E("hypotheses/H056-cheap-rejection-certificates-blind-spot.md",
  "hypotheses/H054-certified-roundoff-representation-price.md",
  "informs", "the dead-unit phantom-wall datum (H054 AMENDMENT-1 A2)")
E("hypotheses/H055-certified-interpretation-stability-radius.md",
  "hypotheses/H056-cheap-rejection-certificates-blind-spot.md",
  "informs", "tr-bump-a0-s0's 4-cells-one-term datum feeds the "
             "H055 battery pins")
E("hypotheses/H057-certified-corruption-damage-geometry.md",
  "hypotheses/H056-cheap-rejection-certificates-blind-spot.md",
  "same-family", "storage-format robustness strands")
E("hypotheses/H042-function-space-dedup-rates.md",
  "hypotheses/H040-exact-input-symmetry-discovery.md",
  "informs", "a symmetry is a self-dedup case")
E("hypotheses/H049-rate-distortion-region-complex.md",
  "hypotheses/H052-certified-equivalence-testing-cost.md",
  "reuses", "the H049 probe idiom underlies the H052 executor")
E("hypotheses/H048-blackbox-identity-query-cost.md",
  "hypotheses/H056-cheap-rejection-certificates-blind-spot.md",
  "reuses", "net_cells / function-complex machinery")
E("audits/h040-input-symmetry-discovery",
  "audits/h041-trajectory-viscosity", "follows",
  "P-V41 fires after P-S40 per the registered protocol")
E("audits/h041-trajectory-viscosity",
  "audits/fe-p3-gluing-separation", "follows",
  "FE-P3 fires after P-V41")
E("audits/h052-equivalence-testing-cost",
  "audits/h054-roundoff-representation-price", "same-family",
  "representation-price equivalence pair (AMENDMENT-1 conventions)")
E("hypotheses/H053-gauge-connectivity-equal-function-pairs.md",
  "audits/h041-trajectory-viscosity", "follows",
  "H053 gated behind P-V41")
E("knowledge/CHECKPOINT-2026-11-24.md",
  "knowledge/STRATEGIC-REVIEW-2026-11-23.md", "supersedes",
  "supersedes-in-part with first-hand re-verification")
E("knowledge/LEDGER.md", "knowledge/CHECKPOINT-2026-11-24.md",
  "informs", "the checkpoint re-verifies the ledger's landings")

graph = {
    "meta": {
        "title": "Alternative representations of neural networks",
        "subtitle": "a sustained autonomous research programme "
            "— graph view of hypotheses, tests, results, and "
            "open questions (2026-11-24)",
        "ignore": ["logs", "math", "__pycache__", ".git"],
        "startCollapsed": ["audits", "experiments"],
    },
    "nodes": dict({
        ".": {
            "type": "goal",
            "title": "GOAL — the programme charter",
            "summary": "The binding goal file: a sustained, "
                "autonomous research programme into alternative "
                "representations of neural networks (the full "
                "text is the root node's content, and the ★ "
                "button shows it anywhere).",
        },
    }, **nodes),
    "edges": edges,
}

out = os.path.join(PROJ, "GRAPH.json")
with open(out, "w") as f:
    json.dump(graph, f, indent=1, ensure_ascii=False)
print("wrote %s: %d nodes, %d edges" % (out, len(nodes), len(edges)))
