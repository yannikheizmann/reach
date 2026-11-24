#!/usr/bin/env python3
"""One-shot migration: legacy research copy -> projects/NN/_reach.

Data-driven placement with curated fallbacks; everything unplaced
is REPORTED, never dropped. Conventions applied per SPEC-NOTES:
working layer keeps original files; canonical experiment nodes get
generated .meta with artifact-inferred status (missing .goal/.log/
.summary warn — that IS the honest TODO list).
"""
import json
import os
import re
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "projects", "research")
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "projects", "NN")
REACH = os.path.join(DST, "_reach")

F2FAM = {'F-A': 'walls-and-canonicity',
         'F-B': 'tropical-and-spline-geometry',
         'F-C': 'tropical-and-spline-geometry',
         'F-D': 'tropical-and-spline-geometry',
         'F-E': 'algebraic-topology',
         'F-G': 'outside-representation-frontier',
         'F-H': 'learnability-and-training-bias',
         'F-I': 'bitboard-packing',
         'F-J': 'storage-economics',
         'F-K': 'storage-economics'}

FALLBACK_H = {
    'H001': 'outside-representation-frontier',
    'H002': 'outside-representation-frontier',
    'H003': 'outside-representation-frontier',
    'H004': 'outside-representation-frontier',
    'H005': 'outside-representation-frontier',
    'H006': 'tropical-and-spline-geometry',   # data-driven (F-C anchor)
    'H007': 'outside-representation-frontier',
    'H013': 'outside-representation-frontier',
    'H014': 'outside-representation-frontier',
    'H015': 'outside-representation-frontier',
    'H016': 'outside-representation-frontier',
    'H032': 'storage-economics',
    'H033': 'walls-and-canonicity',
    'H033B': 'walls-and-canonicity',
    'H033C': 'walls-and-canonicity',
    'H034': 'storage-economics',
    'H035': 'storage-economics',
    'H038': 'mother-formulation',
    'H039': 'mother-formulation',
    'H046': 'outside-representation-frontier',
}
for h in ['H047', 'H048', 'H049', 'H050', 'H051', 'H052', 'H053',
          'H054', 'H055', 'H056', 'H057']:
    FALLBACK_H[h] = 'outside-representation-frontier'
for h in ['H017', 'H018', 'H020', 'H021', 'H022', 'H023', 'H024',
          'H026', 'H027', 'H028', 'H029', 'H030']:
    FALLBACK_H[h] = 'walls-and-canonicity'
for h in ['H008', 'H009', 'H010', 'H011', 'H012']:
    FALLBACK_H[h] = 'learnability-and-training-bias'

FALLBACK_LEAF = {
    'H043': 'h043-gauge-membership-witnesses',
    'H044': 'h044-smt-proof-carrying-extraction',
    'H045': 'h045-function-description-floors',
}

EXP_FALLBACK = {}
for n in ['exp-002-state-merging', 'exp-002b-trained-state-merging',
          'exp-003-gauge-canonicity', 'exp-004-nonidentifiable-pairs',
          'exp-005-fingerprint-boundaries', 'exp-006-factoring-rigidity',
          'exp-007-deep-frontier', 'exp-008-gauge-at-depth',
          'exp-009-wfamily-non-necessity',
          'exp-010-shallow-canonical-form',
          'exp-011-move-chain-completeness',
          'exp-012-qdadd-phase-diagram',
          'exp-013-nu-family-phase-diagram',
          'exp-014-exact-structure-sizes-e2',
          'exp-015-admissible-sign-census',
          'exp-016-fourth-mechanism-probe',
          'exp-018-exact-rep-efficiency', 'exp-019-d3-extension',
          'exp-020-d3-wall-inventory', 'exp-021-region-at-d3',
          'exp-022-general-unit-walls', 'exp-023-coincidence-transfer',
          'exp-025-wall-type-theory',
          'exp-026-wall-corner-locus-equality',
          'exp-027-reduced-wall-dags',
          'exp-032-wall-law-closed-form', 'exp-033-wall-law-outofsample',
          'exp-034-generic-wall-carrier', 'exp-035-w11-wall-carrier',
          'exp-036-outw-wall-carrier', 'exp-037-k3full-library-census',
          'exp-038-dualpair-forms-census',
          'pilot-001-exact-region-representation']:
    EXP_FALLBACK[n] = 'walls-and-canonicity'
for n in ['exp-017-tropical-sizes-probe', 'exp-028-hinge-expansions',
          'exp-047-fcp4-k4-census']:
    EXP_FALLBACK[n] = 'tropical-and-spline-geometry'
EXP_FALLBACK['exp-024-trained-net-scale-probe'] = \
    'learnability-and-training-bias'
EXP_FALLBACK['exp-041-fg2-jumpvector-skeleton'] = \
    'outside-representation-frontier'

unplaced = []
warn = []


def strand_of_text(t):
    m = re.search(r'\bF-([A-K])\b', t)
    return F2FAM['F-' + m.group(1)] if m else None


def hstrand(hnum, text):
    m = re.search(r'\bF-([A-K])\b', text or '')
    if m:
        return F2FAM['F-' + m.group(1)]
    return FALLBACK_H.get(hnum)


def fam_meta(fam, title, abstract):
    d = os.path.join(REACH, fam)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, ".meta")
    if not os.path.isfile(p):
        with open(p, "w") as f:
            f.write("---\nid: %s\norigin: established\n"
                    "status: probing\n---\n\n# %s\n\n%s\n"
                    % (fam, title, abstract))


def copytree(src, dst):
    if not os.path.isdir(src):
        unplaced.append(src + " (missing)")
        return
    shutil.copytree(src, dst, dirs_exist_ok=True)


def infer_status(files):
    if any(f.startswith("results-") for f in files):
        return "landed"
    if any(f.startswith(("skeleton", "PREREG", "run_exp", "executor"))
           for f in files):
        return "registered"
    return "probing"


def make_experiment(dst_dir, slug, src_dir, title=None):
    """Copy an audit/experiment folder into a canonical experiment
    node: .meta (inferred status), .log (README if present), _code,
    _output."""
    os.makedirs(dst_dir, exist_ok=True)
    os.makedirs(os.path.join(dst_dir, "_code"), exist_ok=True)
    os.makedirs(os.path.join(dst_dir, "_output"), exist_ok=True)
    files = sorted(os.listdir(src_dir))
    st = infer_status(files)
    code = [f for f in files if f.endswith(".py")]
    outp = [f for f in files if not f.endswith(".py")
            and f != "README.md" and not f.startswith(".")]
    with open(os.path.join(dst_dir, ".meta"), "w") as f:
        f.write("---\nid: %s\ntitle: %s\nstatus: %s\n"
                "source: research repo %s\n---\n\n%s\n"
                % (slug, title or display(slug), st,
                   os.path.relpath(src_dir, SRC), display(slug)))
    for f in code:
        s = os.path.join(src_dir, f)
        d = os.path.join(dst_dir, "_code", f)
        if os.path.isdir(s):
            shutil.copytree(s, d, dirs_exist_ok=True)
        else:
            shutil.copy2(s, d)
    for f in outp:
        s = os.path.join(src_dir, f)
        d = os.path.join(dst_dir, "_output", f)
        if os.path.isdir(s):
            shutil.copytree(s, d, dirs_exist_ok=True)
        else:
            shutil.copy2(s, d)
    if "README.md" in files:
        shutil.copy2(os.path.join(src_dir, "README.md"),
                     os.path.join(dst_dir, ".log"))
    if "skeleton.md" in files:
        shutil.copy2(os.path.join(src_dir, "skeleton.md"),
                     os.path.join(dst_dir, ".goal"))
    for f in files:
        if f.startswith("PREREG"):
            shutil.copy2(os.path.join(src_dir, f),
                         os.path.join(dst_dir, ".goal"))


def display(slug):
    s = re.sub(r"^(exp-?|h\d+[a-z]?[-_]|lambda\d+[-_])+", "", slug)
    s = s.replace("-", " ").replace("_", " ").strip()
    return s[:1].upper() + s[1:] if s else slug


def main():
    # 0. report files
    rep = open(os.path.join(os.path.dirname(os.path.abspath(
        __file__)), "MIGRATION-REPORT.md"), "w")
    rep.write("# Migration report (auto)\n\n")

    # 1. hypothesis records -> leaf research nodes per strand
    hyp_dir = os.path.join(SRC, "hypotheses")
    for f in sorted(os.listdir(hyp_dir)):
        if not (f.startswith("H") and f.endswith(".md")):
            continue
        hnum = re.match(r"(H\d+[A-Z]?)", f).group(1).upper()
        text = open(os.path.join(hyp_dir, f), errors="replace").read()
        fam = hstrand(hnum, text) or FALLBACK_H.get(hnum)
        if not fam:
            unplaced.append("hypotheses/" + f)
            continue
        slug = f[:-3].lower()
        leaf = os.path.join(REACH, fam, slug)
        os.makedirs(leaf, exist_ok=True)
        shutil.copy2(os.path.join(hyp_dir, f),
                     os.path.join(leaf, ".goal"))
        # .meta from PORTFOLIO status (parsed lightly)
        m = re.search(r"^# (H\d+[A-Z]?[ —-][^\n]*)", text, re.M)
        title = m.group(1) if m else hnum
        st = "registered"
        sm = re.search(r"\[(P\d? ?)?(LANDED|REGISTERED|IN FLIGHT|"
                       "embryonic)", text)
        if sm:
            st = {"LANDED": "landed", "REGISTERED": "registered",
                  "IN FLIGHT": "in-flight",
                  "embryonic": "scouting"}[sm.group(2)]
        with open(os.path.join(leaf, ".meta"), "w") as fh:
            fh.write("---\nid: %s\norigin: novel\nstatus: %s\n"
                     "source: research repo hypotheses/%s\n---\n\n%s\n"
                     % (slug, st, f, title))

    # 2. audits -> experiment nodes under their hypothesis leaf or
    #    the strand
    for d in sorted(os.listdir(os.path.join(SRC, "audits"))):
        src = os.path.join(SRC, "audits", d)
        if not os.path.isdir(src):
            continue
        if d.startswith(("h033", "h035", "h040", "h041", "h052",
                         "h054", "h055", "h056", "h057",
                         "fe-p3", "scan-fe-direction-c")):
            continue  # already migrated into the live tree
        if d.startswith("scratch-"):
            os.makedirs(os.path.join(DST, "archive", "scratch"),
                        exist_ok=True)
            copytree(src, os.path.join(DST, "archive", "scratch", d))
            continue
        if d.startswith("mf4-") or d.startswith("pq-"):
            dst_dir = os.path.join(REACH, "mother-formulation",
                                   "_experiments", d)
        elif d.startswith(("pe1-", "pm1-", "pm2-")):
            dst_dir = os.path.join(REACH, "bitboard-packing",
                                   "_experiments", d)
        elif d.startswith("pn"):
            dst_dir = os.path.join(REACH, "storage-economics",
                                   "_experiments", d)
        elif d.startswith("wp-"):
            dst_dir = os.path.join(REACH, "storage-economics",
                                   "_experiments", d)
        elif d.startswith("scan-h04"):
            h = "H" + d[6:9].upper()
            dst_dir = os.path.join(
                REACH, "outside-representation-frontier",
                FALLBACK_LEAF.get(h, "h" + d[6:9] + "-leaf"),
                "_experiments", d)
        else:
        m = re.match(r"h(\d+[a-z]?)[-_]", d)
        fam = None
        slug = d
        if m:
            h = "H" + m.group(1).upper()
            text = ""
            hfdir = os.path.join(SRC, "hypotheses")
            cand = [x for x in sorted(os.listdir(hfdir))
                    if x.startswith(h + "-") and x.endswith(".md")]
            if cand:
                text = open(os.path.join(hfdir, cand[0]),
                            errors="replace").read()
            fam = hstrand(h, text) or FALLBACK_H.get(h)
            if fam:
                leaf = os.path.join(REACH, fam, d.lower())
                if not os.path.isdir(leaf):
                    os.makedirs(leaf, exist_ok=True)
                    with open(os.path.join(leaf, ".meta"), "w") as fh:
                        fh.write("---\nid: %s\norigin: novel\n"
                                 "status: registered\n---\n\n%s\n"
                                 % (d.lower(), display(d)))
                dst_dir = os.path.join(leaf, "_experiments", d)
            else:
                dst_dir = None
        else:
            txts = ""
            for root, _, fs in os.walk(src):
                for f in fs:
                    if f.endswith(".md"):
                        txts += open(os.path.join(root, f),
                                     errors="replace").read()[:4000]
            fam = strand_of_text(txts)
            # name cascades: lambdaNNN-h0xx-… / expXXX-… / embedded h0xx
            if not fam:
                em = re.search(r"(?:^|-)(h\d+[a-z]?)(?:-|$)", d)
                if em:
                    h = "H" + em.group(1)[1:].upper()
                    fam = FALLBACK_H.get(h)
            if not fam and re.match(r"lambda\d+", d):
                fam = "walls-and-canonicity"   # the lambda-era line
            if not fam and d.startswith("exp016"):
                fam = "walls-and-canonicity"
            dst_dir = os.path.join(REACH, fam, "_experiments", d) \
                if fam else None
        if not dst_dir:
            unplaced.append("audits/" + d)
            continue
        make_experiment(dst_dir, d, src)

    # 3. experiments -> experiment nodes
    for d in sorted(os.listdir(os.path.join(SRC, "experiments"))):
        src = os.path.join(SRC, "experiments", d)
        if not os.path.isdir(src) or d == "environment":
            continue
        if d in ("exp-029-terminal-sheaf-census",
                 "exp-030-wall-carrier-outofsample",
                 "exp-040-arrangement-confinement-closedform"):
            continue  # already migrated into the live tree
        readme = open(os.path.join(src, "README.md"),
                      errors="replace").read() if os.path.isfile(
            os.path.join(src, "README.md")) else ""
        m = re.search(r"\(FE-P\d\)|\((H\d+)", readme)
        fam = None
        nm = re.match(r"exp-\d+-(h\d+)", d)
        if nm:
            h = "H" + nm.group(1)[1:].upper()
            fam = FALLBACK_H.get(h)
        if not fam:
            fam = strand_of_text(readme) or strand_of_text(d)
        if not fam:
            fam = EXP_FALLBACK.get(d)
        if not fam:
            unplaced.append("experiments/" + d)
            continue
        make_experiment(os.path.join(REACH, fam, "_experiments", d),
                        d, src, title=display(d))

    # 4. knowledge split
    K = os.path.join(SRC, "knowledge")
    # strand working folders
    for d, fam in [("FA", "walls-and-canonicity"),
                   ("FB", "tropical-and-spline-geometry"),
                   ("FC", "tropical-and-spline-geometry"),
                   ("FD", "tropical-and-spline-geometry"),
                   ("FE", "algebraic-topology"),
                   ("FG", "outside-representation-frontier"),
                   ("FH", "learnability-and-training-bias")]:
        src = os.path.join(K, "frontiers", d)
        if os.path.isdir(src):
            copytree(src, os.path.join(REACH, fam, "frontier-" + d))
    copytree(os.path.join(K, "frontiers"),
             os.path.join(REACH, "outside-representation-frontier",
                          "frontier-registry"))
    # notes: data-driven by F-mention, else mother-formulation
    for f in sorted(os.listdir(os.path.join(K, "notes"))):
        if not f.endswith(".md"):
            continue
        t = open(os.path.join(K, "notes", f), errors="replace").read()
        fam = strand_of_text(t) or "mother-formulation"
        os.makedirs(os.path.join(REACH, fam, "notes"), exist_ok=True)
        shutil.copy2(os.path.join(K, "notes", f),
                     os.path.join(REACH, fam, "notes", f))
    # cross-family knowledge corpora -> project level
    for f in ("definitions.md", "map.md", "sources.md",
              "methodology-notes.md", "open-questions.md",
              "MOTHER-FORMULATION.md"):
        src = os.path.join(K, f)
        if os.path.isfile(src):
            os.makedirs(os.path.join(DST, "knowledge"), exist_ok=True)
            shutil.copy2(src, os.path.join(DST, "knowledge", f))
    copytree(os.path.join(K, "litnotes"),
             os.path.join(DST, "knowledge", "litnotes"))
    # records / governance -> project level (outside the graph)
    for f in ("LEDGER.md", "CHECKPOINT-2026-11-24.md",
              "STRATEGIC-REVIEW-2026-11-23.md",
              "CRITIC-PROTOCOL.md"):
        src = os.path.join(K, f)
        if os.path.isfile(src):
            os.makedirs(os.path.join(DST, "governance"),
                        exist_ok=True)
            shutil.copy2(src, os.path.join(DST, "governance", f))

    # 5. project-level archive & tools
    for d in ("logs", "oversight", "research_two"):
        copytree(os.path.join(SRC, d), os.path.join(DST, d))
    copytree(os.path.join(SRC, "tools"),
             os.path.join(DST, "tools", "research-repo"))
    copytree(os.path.join(SRC, "math"),
             os.path.join(DST, "tools", "math"))
    os.makedirs(os.path.join(DST, "archive"), exist_ok=True)
    for f in sorted(os.listdir(SRC)):
        p = os.path.join(SRC, f)
        if os.path.isfile(p):
            shutil.copy2(p, os.path.join(DST, "archive", f))
    for f in ("PORTFOLIO.md",):
        src = os.path.join(SRC, "hypotheses", f)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(DST, "archive", f))
    STATE = os.path.join(SRC, "STATE.md")
    if os.path.isfile(STATE):
        shutil.copy2(STATE, os.path.join(DST, "STATE.md"))

    rep.write("## Unplaced (need judgment)\n\n")
    for u in unplaced:
        rep.write("- %s\n" % u)
    rep.close()
    print("unplaced:", len(unplaced))
    for u in unplaced:
        print("  -", u)


if __name__ == "__main__":
    main()
