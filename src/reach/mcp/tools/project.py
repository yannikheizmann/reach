"""reach_project_new — scaffold a reach project on disk.

The authoring entry point: the minimal valid shape of a project
(GOAL.md, the charter, plus the _reach entry folder with the
root node's .meta), so every other authoring tool has something
to act on. The scaffold carries no opinions beyond the format
itself — the root node says the broad question, the families
grow under it via reach_node_write."""
import os

from ... import crawler
from ..registry import register
from . import _site


@register(
    "reach_project_new",
    """Create a new reach project folder: GOAL.md (the project
charter) plus the _reach entry folder carrying the root node's
.meta. The project compiles and serves right after; grow it with
reach_node_write, gate it with reach_check. Refuses a folder
that exists and is not empty.""",
    [("project", "string", "path of the project folder to create",
      True),
     ("title", "string", "the root node's display title: the "
      "broad question the project investigates", True),
     ("question", "string", "the root node's opening summary: a "
      "sentence or a few saying what the project asks and what "
      "it covers", True),
     ("goal", "string", "optional charter text for GOAL.md — "
      "history, operating rules, boundaries; without it a "
      "minimal charter is scaffolded", False),
     ("id", "string", "optional stable handle for the root node "
      "(default: the slug of the title)", False)])
def reach_project_new(project, title, question, goal=None, id=None):
    root = os.path.abspath(project)
    if os.path.isdir(root) and os.listdir(root):
        raise ValueError("project folder exists and is not "
                         "empty: %r" % root)
    handle = _site.slugify(id or title)

    os.makedirs(os.path.join(root, "_reach"), exist_ok=True)
    if goal and goal.strip():
        charter = goal.strip() + "\n"
    else:
        charter = "\n".join([
            "# %s" % (title or handle),
            "",
            question.strip(),
            "",
            "## Questions",
            "",
            "- (the open questions, one bullet each)",
            "",
            "## Editorial rules",
            "",
            "(what every node's text must satisfy: sourced "
            "claims, stated assumptions)",
            "",
            "## Boundaries",
            "",
            "(what this project deliberately does not cover)",
            ""]) 
    goal_path = os.path.join(root, "GOAL.md")
    with open(goal_path, "w", encoding="utf-8") as f:
        f.write(charter)

    meta = ["---", "id: %s" % handle, "---",
            "# %s" % (title or handle).strip(), ""]
    meta.append(question.strip())
    meta.append("")
    meta_path = os.path.join(root, "_reach", ".meta")
    with open(meta_path, "w", encoding="utf-8") as f:
        f.write("\n".join(meta))

    return "\n".join([
        "# project created — %s" % root,
        "",
        "root node @%s — %s" % (handle, (title or "").strip()),
        "entry folder: _reach/ (the graph lives inside it; "
        "everything beside it is project context)",
        "charter: GOAL.md (read it via reach_node on the root)",
        "",
        "the project compiles as it stands (one node). Next:",
        "- reach_node_write to add families and topics "
        "(entry-relative slug paths)",
        "- reach_check / reach_compile to gate and build",
        "- reach_serve to open it as a live local graph",
    ])
