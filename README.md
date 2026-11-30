<p align="center">
  <img src="docs/assets/reach-chip.svg" alt="reach" width="300">
</p>

<p align="center"><b>Stop re-searching — reach for knowledge.</b></p>

<p align="center">
  reach compiles a folder tree of Markdown files into an interactive graph of a topic:<br>
  its subtopics, its literature, and the relations between them. People read it in the browser;<br>
  AI agents query it through MCP.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-DA8C8C?style=flat-square&labelColor=2A0000"></a>
  <a href="https://yannikheizmann.github.io/reach/"><img alt="Documentation" src="https://img.shields.io/badge/docs-online-DA8C8C?style=flat-square&labelColor=2A0000"></a>
  <img alt="Python 3.9+" src="https://img.shields.io/badge/python-3.9%2B-DA8C8C?style=flat-square&labelColor=2A0000">
</p>

<p align="center">
  <a href="https://yannikheizmann.github.io/reach/">Documentation</a> ·
  <a href="https://yannikheizmann.github.io/reach/authoring.html">Authoring guide</a> ·
  <a href="https://yannikheizmann.github.io/reach/webapp.html">Reading the graph</a> ·
  <a href="FORMAT.md">Format specification</a>
</p>

<p align="center">
  <img src="docs/assets/diagrams/how-reach-works.png" width="800" alt="A person or an agent writes a project as folders of Markdown; reach compiles it into a graph that people read in the webapp and agents query through MCP tools.">
</p>

## Why

AI lets research fields grow exponentially. What has not kept up
is a person's ability to understand them thoroughly: the
knowledge accumulates as long text — the form machines read
easily, and humans read poorly. A student entering a field today
faces more papers, notes, and threads of work than anyone can
read; the days go to *re-searching* — running the same queries
again, skimming the same lists again, tedium while the field
moves on.

Research should be *reaching*: grasping the knowledge once, and
keeping it in view. Every research field is topics within topics —
each subtopic a complete branch again, the same shape all the way
down. Written down once as plain Markdown folders, by you or by an
agent summarizing the field, reach compiles that tree into a graph
a person can take in at a glance.

## How it works

A project is a folder tree. Each folder that holds a `.meta` file
is a node; its subfolders are its subtopics, one ring further out.

<p align="center">
  <img src="docs/assets/diagrams/project-to-graph.png" width="800" alt="A project folder tree beside the graph it compiles into: the entry folder becomes the root, each folder with a .meta file becomes a topic node one ring further out, BibTeX entries become literature nodes, and an .edges file adds a relation across branches.">
</p>

- **Topics.** A folder becomes a node through its `.meta` file. The
  first `#` line is the node's title; the text below is its summary.
- **Literature.** Entries in `_literature/references.bib` become
  paper nodes. reach attaches local PDFs and fetches public
  abstracts.
- **Relations.** An `.edges` file declares links to nodes in other
  branches, such as `informs` or `reuses`.

The [authoring guide](https://yannikheizmann.github.io/reach/authoring.html)
covers the full format.

## Quickstart

reach needs Python 3.9+ and [uv](https://docs.astral.sh/uv/). It
has no other dependencies.

```sh
git clone https://github.com/yannikheizmann/reach.git
cd reach
uv run reach path/to/project -o webapp --serve
```

The graph opens at `http://127.0.0.1:8734`. Without `--serve`,
reach writes the webapp only; `webapp/index.html` then opens
directly from disk.

## For agents

reach includes an MCP server, so an agent can write a project,
check it, and read it back.

```sh
uv run --directory /path/to/reach reach-mcp
```

Register that command with any MCP client. In OpenCode:

```sh
opencode mcp add reach -- uv run --directory /path/to/reach reach-mcp
```

| Tool | Purpose |
|---|---|
| `reach_check` | Compile a project and list every warning, plus checks on titles, summaries, folder names and BibTeX |
| `reach_graph_overview` | Families, node counts, declared and dangling relations |
| `reach_literature_pdfs` | For each BibTeX entry: PDF attached, fetchable, or missing |
| `reach_search` | Find nodes by title, id or body text |
| `reach_node` | One node in full: its text, children, relations and files |
| `reach_tree` | A subtree as an indented outline |
| `reach_neighbors` | Every relation touching a node, in both directions |
| `reach_tools_overview` | The tools and their arguments |

Agents that write projects follow the `reach-author` skill in
[`.opencode/skill/reach-author/SKILL.md`](.opencode/skill/reach-author/SKILL.md).

## Documentation

- [Authoring guide](https://yannikheizmann.github.io/reach/authoring.html):
  structure a topic into folders, write `.meta` files, add
  literature and relations, read the compile's warnings.
- [Reading the graph](https://yannikheizmann.github.io/reach/webapp.html):
  the canvas, search, the rail, the pane, and deep links.
- [Format specification](FORMAT.md): the concise reference.

## Contributing

Contributions are welcome. [CONTRIBUTING.md](CONTRIBUTING.md)
covers the setup, the repository layout, and how changes are
verified.

## License

reach is released under the [MIT License](LICENSE).
