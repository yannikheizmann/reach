<p align="center">
  <img src="docs/assets/reach-chip.svg" alt="reach" width="300">
</p>

<p align="center"><b>Stop re-searching. Reach for knowledge.</b></p>

<p align="center">
  reach compiles a folder tree of Markdown files into an interactive graph of a topic:<br>
  its subtopics, its literature, and the relations between them. People read it in the browser;<br>
  AI agents query it through MCP.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: source-available" src="https://img.shields.io/badge/license-source--available-DA8C8C?style=flat-square&labelColor=2A0000"></a>
  <a href="https://yannikheizmann.github.io/reach/"><img alt="Documentation" src="https://img.shields.io/badge/docs-online-DA8C8C?style=flat-square&labelColor=2A0000"></a>
  <a href="https://yannikheizmann.github.io/reach/demo/"><img alt="Live demo" src="https://img.shields.io/badge/demo-live-DA8C8C?style=flat-square&labelColor=2A0000"></a>
  <img alt="Python 3.9+" src="https://img.shields.io/badge/python-3.9%2B-DA8C8C?style=flat-square&labelColor=2A0000">
</p>

<p align="center">
  <a href="https://yannikheizmann.com/reach/">Website</a> ·
  <a href="https://yannikheizmann.github.io/reach/">Documentation</a> ·
  <a href="https://yannikheizmann.github.io/reach/authoring.html">Authoring guide</a> ·
  <a href="https://yannikheizmann.github.io/reach/webapp.html">Reading the graph</a> ·
  <a href="FORMAT.md">Format specification</a>
</p>

<p align="center">
  <a href="https://yannikheizmann.github.io/reach/assets/demo/trailer.mp4"><img src="docs/assets/demo/trailer.webp" width="900" alt="reach trailer: the webapp in a browser window showing the example project on deep learning: the whole graph, a topic's page, its literature graph and a paper, search, a branch opened as its own graph, and the MCP tools for agents."></a>
  <br>
  <a href="https://yannikheizmann.github.io/reach/assets/demo/trailer.mp4"><b>▶ Watch in 4K</b></a> · <a href="https://yannikheizmann.github.io/reach/demo/"><b>Try the live demo</b></a>
</p>

## Features

- **A whole field at a glance.** Topics within topics, laid out as
  rings around one question, each family in its own color.
- **Every topic explained.** Select a node and its page opens beside
  the graph: the summary, the papers, the connections.
- **Plain Markdown.** One folder and one short `.meta` file per topic.
  Summaries render Markdown and LaTeX math.
- **Literature built in.** BibTeX in. Authors, abstracts and PDFs,
  one click away.
- **Connections across branches.** Declared relations such as
  `informs` or `reuses` are drawn as arcs.
- **Search everything.** Titles, summaries and paper abstracts at
  once.
- **Built for agents.** An MCP server lets AI agents write, check and
  query the same graph.
- **Local and dependency-free.** Python standard library only; the
  webapp runs offline.

## Why

AI lets research fields grow exponentially. What has not kept up
is a person's ability to understand them thoroughly. The knowledge
accumulates as long text, a form machines read easily and humans
read poorly. A student entering a field today faces more papers,
notes and threads of work than anyone can read, and the days go to
*re-searching*: running the same queries again and skimming the same
lists again while the field moves on.

Research should be *reaching*: grasping the knowledge once, and
keeping it in view. Every research field is topics within topics,
and each subtopic is a complete branch again, with the same shape
all the way down. Written down once as plain Markdown folders, by you or by an
agent summarizing the field, reach compiles that tree into a graph
a person can take in at a glance.

## How it works

A project is a folder tree. Each folder that holds a `.meta` file
is a topic; its subfolders are its subtopics, one ring further out.
This is `attention/.meta` from the Deep Learning example:

```markdown
---
id: attention
---
# Attention

Attention computes a weighted average of values, with weights given by how well each key matches a query: $\mathrm{Attention}(Q,K,V) = \mathrm{softmax}(QK^\top/\sqrt{d})\,V$. It was introduced to let a translation model look back at the relevant source words instead of compressing the sentence into one vector.
```

- **Topics.** The first `#` line of a `.meta` is the topic's title;
  the text below is its summary, in Markdown with math.
- **Literature.** Entries in `_literature/references.bib` become
  paper nodes. reach attaches local PDFs and fetches public
  abstracts.
- **Relations.** An `.edges` file declares links to topics in other
  branches, such as `informs` or `reuses`.

The [authoring guide](https://yannikheizmann.github.io/reach/authoring.html)
covers the full format.

## Quickstart

reach needs Python 3.9+ and [uv](https://docs.astral.sh/uv/). It
has no other dependencies. Start with the Transformer example in
[`examples/transformers`](examples/transformers).

```sh
git clone https://github.com/yannikheizmann/reach.git
cd reach
uv run reach examples/transformers -o webapp --serve
```

The graph opens at `http://127.0.0.1:8734`. Replace
`examples/transformers` with the path to your own project. Without
`--serve`, reach writes the webapp only; `webapp/index.html` then
opens directly from disk.

To look around before installing, open the
[live demo](https://yannikheizmann.github.io/reach/demo/), which runs
the same example in the browser.

The [Deep Learning example](examples/deep-learning) is also included.
It is the project shown in the trailer and documentation recordings.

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

reach is source-available under the
[reach Noncommercial Sharing and Internal Use License](LICENSE).
Personal use, internal business use, modification, and free noncommercial
sharing of projects and viewers are permitted. Selling projects, charging
for graph access, and commercial external products or services require
separate written permission. The license contains the complete terms.

## Example projects

| Project | Creator | Avatar | About |
|---|---|:---:|---|
| [**reach-machine-learning**](https://github.com/yannikheizmann/reach-machine-learning) | [Yannik Heizmann](https://github.com/yannikheizmann) | <a href="https://github.com/yannikheizmann"><img src="https://github.com/yannikheizmann.png?size=64" width="28" height="28" alt="Yannik Heizmann"></a> | An agent-created machine-learning encyclopedia with topic explanations, literature, and connections across the field. |

Built a public project with reach? [Get in touch by opening an issue](https://github.com/yannikheizmann/reach/issues/new?title=Example%20project)
with a project link, a short description, and your GitHub profile so I can add it here with credit to you.
