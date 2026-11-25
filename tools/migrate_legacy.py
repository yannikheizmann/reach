#!/usr/bin/env python3
"""Legacy research copy -> projects/NN/_reach migration.

Idempotent: careful work (existing .meta files) is never
overwritten. Unplaced items are REPORTED in MIGRATION-REPORT.md,
never dropped.
"""
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, "..", "projects", "research"))
DST = os.path.normpath(os.path.join(HERE, "..", "projects", "NN"))
REACH = os.path.join(DST, "_reach")

F2FAM = {'F-A': 'walls-and-canonicality',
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
    'H006': 'tropical-and-spline-geometry',
    'H007': 'outside-representation-frontier',
    'H008': 'learnability-and-training-bias',
    'H009': 'learnability-and-training-bias',
    'H010': 'learnability-and-training-bias',
    'H011': 'learnability-and-training-bias',
    'H012': 'learnability-and-training-bias',
    'H013': 'outside-representation-frontier',
    'H014': 'outside-representation-frontier',
    'H015': 'outside-representation-frontier',
    'H016': 'outside-representation-frontier',
    'H017': 'walls-and-canonicality',
    'H018': 'walls-and-canonicality',
    'H019': 'tropical-and-spline-geometry',
    'H020': 'walls-and-canonicality',
    'H021': 'walls-and-canonicality',
    'H022': 'walls-and-canonicality',
    'H023': 'walls-and-canonicality',
    'H024': 'walls-and-canonicality',
    'H026': 'walls-and-canonicality',
    'H027': 'walls-and-canonicality',
    'H028': 'walls-and-canonicality',
    'H029': 'walls-and-canonicality',
    'H030': 'walls-and-canonicality',
    'H031': 'bitboard-packing',
    'H032': 'storage-economics',
    'H033': 'walls-and-canonicality',
    'H033B': 'walls-and-canonicality',
    'H033C': 'walls-and-canonicality',
    'H034': 'storage-economics',
    'H035': 'storage-economics',
    'H036': 'mother-formulation',
    'H037': 'storage-economics',
    'H038': 'mother-formulation',
    'H039': 'mother-formulation',
    'H040': 'outside-representation-frontier',
    'H041': 'outside-representation-frontier',
    'H042': 'outside-representation-frontier',
    'H043': 'outside-representation-frontier',
    'H044': 'outside-representation-frontier',
    'H045': 'outside-representation-frontier',
    'H046': 'outside-representation-frontier',
    'H047': 'outside-representation-frontier',
    'H048': 'outside-representation-frontier',
    'H049': 'outside-representation-frontier',
    'H050': 'outside-representation-frontier',
    'H051': 'outside-representation-frontier',
    'H052': 'outside-representation-frontier',
    'H053': 'outside-representation-frontier',
    'H054': 'outside-representation-frontier',
    'H055': 'outside-representation-frontier',
    'H056': 'outside-representation-frontier',
    'H057': 'outside-representation-frontier',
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
    EXP_FALLBACK[n] = 'walls-and-canonicality'
for n in ['exp-017-tropical-sizes-probe', 'exp-028-hinge-expansions',
          'exp-047-fcp4-k4-census']:
    EXP_FALLBACK[n] = 'tropical-and-spline-geometry'
EXP_FALLBACK['exp-024-trained-net-scale-probe'] = \
    'learnability-and-training-bias'
EXP_FALLBACK['exp-041-fg2-jumpvector-skeleton'] = \
    'outside-representation-frontier'

ALREADY_CAREFUL = {
    # hypothesis leaves ported carefully (never overwrite)
    'H017', 'H018', 'H020', 'H021', 'H022', 'H023', 'H024', 'H026',
    'H027', 'H028', 'H029', 'H030', 'H033',
    # audit units ported carefully or already in the live tree
    'h033-ibp-looseness', 'h033b-crown-looseness',
    'h033c-subdivision-depth', 'fe-p3-gluing-separation',
    'h035-distributional-standard', 'h040-input-symmetry-discovery',
    'h041-trajectory-viscosity', 'h052-equivalence-testing-cost',
    'h054-roundoff-representation-price',
    'h055-interpretation-stability-radius', 'h056-digest-blind-spot',
    'h057-corruption-damage-geometry',
}
ALREADY_EXP = {
    'exp-029-terminal-sheaf-census',
    'exp-030-wall-carrier-outofsample',
    'exp-040-arrangement-confinement-closedform',
}

unplaced = []


def strand_of_text(t):
    m = re.search(r'\bF-([A-K])\b', t)
    return F2FAM['F-' + m.group(1)] if m else None


def display(slug):
    s = re.sub(r"^(exp-?|h\d+[a-z]?[-_]|lambda\d+[-_])+",
               "", slug)
    s = s.replace("-", " ").replace("_", " ").strip()
    return s[:1].upper() + s[1:] if s else slug


def infer_status(files):
    if any(f.startswith("results-") for f in files):
        return "landed"
    if any(f.startswith(("skeleton", "PREREG", "run_exp", "executor"))
           for f in files):
        return "registered"
    return "probing"


def copy_code_output(src_dir, dst_dir, files):
    os.makedirs(os.path.join(dst_dir, "_code"), exist_ok=True)
    os.makedirs(os.path.join(dst_dir, "_output"), exist_ok=True)
    for f in files:
        s = os.path.join(src_dir, f)
        if f.endswith(".py"):
            d = os.path.join(dst_dir, "_code", f)
        else:
            d = os.path.join(dst_dir, "_output", f)
        if os.path.isdir(s):
            shutil.copytree(s, d, dirs_exist_ok=True)
        else:
            shutil.copy2(s, d)


def make_experiment(dst_dir, slug, src_dir, title=None):
    os.makedirs(dst_dir, exist_ok=True)
    files = sorted(os.listdir(src_dir))
    st = infer_status(files)
    if not os.path.isfile(os.path.join(dst_dir, ".meta")):
        with open(os.path.join(dst_dir, ".meta"), "w") as f:
            f.write("---\nid: %s\ntitle: %s\nstatus: %s\n"
                    "source: research repo %s\n---\n\n%s\n"
                    % (slug, title or display(slug), st,
                       os.path.relpath(src_dir, SRC), display(slug)))
    copy_code_output(src_dir, dst_dir, files)
    if "README.md" in files and not os.path.isfile(
            os.path.join(dst_dir, ".log")):
        shutil.copy2(os.path.join(src_dir, "README.md"),
                     os.path.join(dst_dir, ".log"))
    if "skeleton.md" in files and not os.path.isfile(
            os.path.join(dst_dir, ".goal")):
        shutil.copy2(os.path.join(src_dir, "skeleton.md"),
                     os.path.join(dst_dir, ".goal"))
    for f in files:
        if f.startswith("PREREG") and not os.path.isfile(
                os.path.join(dst_dir, ".goal")):
            shutil.copy2(os.path.join(src_dir, f),
                         os.path.join(dst_dir, ".goal"))


def hyp_record(hnum):
    d = os.path.join(SRC, "hypotheses")
    for f in sorted(os.listdir(d)):
        if f.startswith(hnum + "-") and f.endswith(".md"):
            return os.path.join(d, f), f
    return None, None


def main():
    # 1. hypothesis records -> leaf research nodes
    for f in sorted(os.listdir(os.path.join(SRC, "hypotheses"))):
        if not (f.startswith("H") and f.endswith(".md")):
            continue
        hnum = re.match(r"(H\d+[A-Z]?)", f).group(1).upper()
        if hnum in ALREADY_CAREFUL and hnum != 'H033':
            pass  # H033's leaf is certified-epsilon-boundary (careful)
        text = open(os.path.join(SRC, "hypotheses", f),
                    errors="replace").read()
        fam = strand_of_text(text) or FALLBACK_H.get(hnum)
        if not fam:
            unplaced.append("hypotheses/" + f)
            continue
        slug = f[:-3].lower()
        leaf = os.path.join(REACH, fam, slug)
        if os.path.isfile(os.path.join(leaf, ".meta")):
            continue  # careful port exists
        os.makedirs(leaf, exist_ok=True)
        shutil.copy2(os.path.join(SRC, "hypotheses", f),
                     os.path.join(leaf, ".goal"))
        m = re.search(r"^# ([^\n]*)", text, re.M)
        title = m.group(1) if m else hnum
        st = "registered"
        sm = re.search(r"(LANDED|IN FLIGHT|embryonic|SEED-TESTED)",
                       text[:2000])
        if sm:
            st = {"LANDED": "landed", "IN FLIGHT": "in-flight",
                  "embryonic": "scouting",
                  "SEED-TESTED": "landed"}.get(sm.group(1), "landed")
        with open(os.path.join(leaf, ".meta"), "w") as fh:
            fh.write("---\nid: %s\norigin: novel\nstatus: %s\n"
                     "source: research repo hypotheses/%s\n---\n\n%s\n"
                     % (slug, st, f, title[:300]))

    # 2. audits -> experiment nodes
    for d in sorted(os.listdir(os.path.join(SRC, "audits"))):
        src = os.path.join(SRC, "audits", d)
        if not os.path.isdir(src) or d in ALREADY_CAREFUL:
            continue
        if d.startswith("scratch-"):
            dst = os.path.join(DST, "archive", "scratch", d)
            if not os.path.isdir(dst):
                shutil.copytree(src, dst, symlinks=True)
            continue
        fam, dst_dir = None, None
        m = re.match(r"h(\d+[a-z]?)[-_]", d)
        if m:
            h = "H" + m.group(1).upper()
            hfp, _ = hyp_record(h)
            text = open(hfp, errors="replace").read() if hfp else ""
            fam = strand_of_text(text) or FALLBACK_H.get(h)
            if fam:
                leaf = os.path.join(REACH, fam, d.lower())
                if not os.path.isdir(leaf):
                    os.makedirs(leaf, exist_ok=True)
                    if not os.path.isfile(os.path.join(leaf, ".meta")):
                        with open(os.path.join(leaf, ".meta"),
                                  "w") as fh:
                            fh.write("---\nid: %s\norigin: novel\n"
                                     "status: registered\n---\n\n%s\n"
                                     % (d.lower(), display(d)))
                dst_dir = os.path.join(leaf, "_experiments", d)
        else:
            txts = ""
            for root, _, fs in os.walk(src):
                for f in fs:
                    if f.endswith(".md"):
                        txts += open(os.path.join(root, f),
                                     errors="replace").read()[:4000]
            fam = strand_of_text(txts)
            if not fam:
                em = re.search(r"(?:^|-)(h\d+[a-z]?)(?:-|$)", d)
                if em:
                    fam = FALLBACK_H.get("H" + em.group(1)[1:].upper())
            if not fam and re.match(r"lambda\d+", d):
                fam = "walls-and-canonicality"
            if not fam and d.startswith("exp016"):
                fam = "walls-and-canonicality"
            if fam:
                dst_dir = os.path.join(REACH, fam, "_experiments", d)
            elif d.startswith(("mf4-", "pq-")):
                dst_dir = os.path.join(REACH, "mother-formulation",
                                       "_experiments", d)
            elif d.startswith(("pe1-", "pm1-", "pm2-")):
                dst_dir = os.path.join(REACH, "bitboard-packing",
                                       "_experiments", d)
            elif d.startswith(("pn", "wp-")):
                dst_dir = os.path.join(REACH, "storage-economics",
                                       "_experiments", d)
            elif d.startswith("scan-h04"):
                h = "H" + d[6:9].upper()
                dst_dir = os.path.join(
                    REACH, FALLBACK_H.get(h,
                    "outside-representation-frontier"),
                    "_experiments", d)
        if not dst_dir:
            unplaced.append("audits/" + d)
            continue
        make_experiment(dst_dir, d, src)

    # 3. experiments -> experiment nodes
    for d in sorted(os.listdir(os.path.join(SRC, "experiments"))):
        src = os.path.join(SRC, "experiments", d)
        if not os.path.isdir(src) or d == "environment" \
                or d in ALREADY_EXP:
            continue
        readme = ""
        rp = os.path.join(src, "README.md")
        if os.path.isfile(rp):
            readme = open(rp, errors="replace").read()
        fam = None
        nm = re.match(r"exp-\d+-(h\d+)", d)
        if nm:
            fam = FALLBACK_H.get("H" + nm.group(1)[1:].upper())
        if not fam:
            fam = strand_of_text(readme) or strand_of_text(d) \
                or EXP_FALLBACK.get(d)
        if not fam:
            unplaced.append("experiments/" + d)
            continue
        make_experiment(os.path.join(REACH, fam, "_experiments", d),
                        d, src, title=display(d))

    # 4. knowledge split
    K = os.path.join(SRC, "knowledge")
    for d, fam in [("FA", "walls-and-canonicality"),
                   ("FB", "tropical-and-spline-geometry"),
                   ("FC", "tropical-and-spline-geometry"),
                   ("FD", "tropical-and-spline-geometry"),
                   ("FE", "algebraic-topology"),
                   ("FG", "outside-representation-frontier"),
                   ("FH", "learnability-and-training-bias")]:
        src = os.path.join(K, "frontiers", d)
        if os.path.isdir(src):
            dst = os.path.join(REACH, fam, "frontier-" + d)
            if not os.path.isdir(dst):
                shutil.copytree(src, dst)
    for f in sorted(os.listdir(os.path.join(K, "notes"))):
        if not f.endswith(".md"):
            continue
        t = open(os.path.join(K, "notes", f), errors="replace").read()
        fam = strand_of_text(t) or "mother-formulation"
        os.makedirs(os.path.join(REACH, fam, "notes"), exist_ok=True)
        dst = os.path.join(REACH, fam, "notes", f)
        if not os.path.isfile(dst):
            shutil.copy2(os.path.join(K, "notes", f), dst)
    os.makedirs(os.path.join(DST, "knowledge"), exist_ok=True)
    for f in ("definitions.md", "map.md", "sources.md",
              "methodology-notes.md", "open-questions.md",
              "MOTHER-FORMULATION.md"):
        src = os.path.join(K, f)
        if os.path.isfile(src):
            dst = os.path.join(DST, "knowledge", f)
            if not os.path.isfile(dst):
                shutil.copy2(src, dst)
    lt = os.path.join(K, "litnotes")
    if os.path.isdir(lt):
        shutil.copytree(lt, os.path.join(DST, "knowledge", "litnotes"),
                        dirs_exist_ok=True)
    os.makedirs(os.path.join(DST, "governance"), exist_ok=True)
    for f in ("LEDGER.md", "CHECKPOINT-2026-11-24.md",
              "STRATEGIC-REVIEW-2026-11-23.md", "CRITIC-PROTOCOL.md"):
        src = os.path.join(K, f)
        if os.path.isfile(src):
            dst = os.path.join(DST, "governance", f)
            if not os.path.isfile(dst):
                shutil.copy2(src, dst)

    # 5. project-level archive & tools
    for d in ("logs", "oversight", "research_two"):
        src = os.path.join(SRC, d)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(DST, d), dirs_exist_ok=True,
                            symlinks=True)
    for sub, name in (("tools", "research-repo"), ("math", "math")):
        src = os.path.join(SRC, sub)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(DST, "tools", name),
                            dirs_exist_ok=True)
    os.makedirs(os.path.join(DST, "archive"), exist_ok=True)
    for f in sorted(os.listdir(SRC)):
        p = os.path.join(SRC, f)
        if os.path.isfile(p):
            dst = os.path.join(DST, "archive", f)
            if not os.path.isfile(dst):
                shutil.copy2(p, dst)
    pf = os.path.join(SRC, "hypotheses", "PORTFOLIO.md")
    if os.path.isfile(pf):
        dst = os.path.join(DST, "archive", "PORTFOLIO.md")
        if not os.path.isfile(dst):
            shutil.copy2(pf, dst)
    st = os.path.join(SRC, "STATE.md")
    if os.path.isfile(st):
        dst = os.path.join(DST, "STATE.md")
        if not os.path.isfile(dst):
            shutil.copy2(st, dst)

    rep = os.path.join(HERE, "MIGRATION-REPORT.md")
    with open(rep, "w") as f:
        f.write("# Migration report (auto)\n\n## Unplaced\n\n")
        for u in unplaced:
            f.write("- %s\n" % u)
    print("unplaced:", len(unplaced))
    for u in unplaced:
        print("  -", u)


if __name__ == "__main__":
    main()
