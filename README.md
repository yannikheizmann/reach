<p align="center">
  <img src="docs/assets/reach-chip.svg" alt="reach" width="300">
</p>

<p align="center"><b>Stop re-searching. Reach for knowledge.</b></p>

<p align="center">
  Break down topics into interactive knowledge graphs.<br>
  Explore ideas, subtopics, and literature, or ask an AI agent questions about them.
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
- **Videos built in.** A curated watchlist per topic: platform
  embeds or local recordings, each with its own page.
- **Your own notes.** A shelf of the reader's pages, each card
  previewing the page itself: photographed handwriting,
  note-app PDFs, and A3 scenes in Excalidraw's format, written
  by the agent tools and searchable through their transcriptions.
- **Connections across branches.** Declared relations such as
  `informs` or `reuses` are drawn as arcs.
- **Search everything.** Titles, summaries and paper abstracts at
  once.
- **At home on a phone.** The same graph folds into a touch shell:
  bottom-sheet pages, a full-screen rail, and a camera that
  pans, pinches, and double-taps home.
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

Add `--watch` and the open tab stays live: every quiet change to the
project recompiles and reaches the browser without a manual reload,
and agents can follow and steer the reader's view through the
viewer tools below.

To look around before installing, open the
[live demo](https://yannikheizmann.github.io/reach/demo/), which runs
the same example in the browser.

The [Deep Learning example](examples/deep-learning) is also included.
It is the project shown in the trailer and documentation recordings.

## For agents

reach includes an MCP server, so an agent can write a project,
check it, and read it back. A chat client that speaks MCP can
do the same: asked to draw a topic up as a graph, it creates
the project on your machine and opens it in your browser.

No checkout is needed. [uv](https://docs.astral.sh/uv/) runs
reach straight from this repository, and every client below
starts the server with the same command:

```sh
uvx --from git+https://github.com/yannikheizmann/reach reach-mcp
```

### Updates

`uvx` checks the repository each time a client starts the
server. A change pushed to reach therefore arrives on the next
start of the client, with no command to run. Three consequences
are worth knowing:

- Starting the server needs a network connection. Without one
  it does not start.
- A normal start takes about a second. The first start
  downloads the repository, and the first start after an update
  rebuilds reach; both can take longer than ten seconds, which
  matters for clients with a startup limit (see ChatGPT below).
- The default follows the `main` branch. To stay on one release,
  append its tag to the address:
  `git+https://github.com/yannikheizmann/reach@v0.5.0`.

To update only when you choose, and to work offline, install
reach as a program instead:

```sh
uv tool install --from git+https://github.com/yannikheizmann/reach reach
which reach-mcp
```

Register the path that `which` prints as the command, with no
arguments. `uv tool upgrade reach` then fetches the newest
version, and restarting the client starts it.

### OpenCode

```sh
opencode mcp add reach -- uvx --from git+https://github.com/yannikheizmann/reach reach-mcp
```

From a checkout of this repository, use
`uv run --directory /path/to/reach reach-mcp` as the command
instead.

### Claude Code

```sh
claude mcp add --scope user reach -- uvx --from git+https://github.com/yannikheizmann/reach reach-mcp
```

`--scope user` registers reach for every project. Without it,
the server is added for the current folder only. `claude mcp
list` then shows reach as connected.

### ChatGPT desktop app and Codex

The ChatGPT desktop app, the Codex CLI and the Codex IDE
extension share one configuration file, `~/.codex/config.toml`.
Add this block to it, with the path that `which uvx` prints on
your machine:

```toml
[mcp_servers.reach]
command = "/opt/homebrew/bin/uvx"
args = ["--from", "git+https://github.com/yannikheizmann/reach", "reach-mcp"]
startup_timeout_sec = 120
```

Quit the app and open it again. Typing `/mcp` in a chat lists
reach with its tools. The same fields can be entered in the app
under Settings, MCP servers, Add server, with the type STDIO.

Two details in that block are required:

- The full path of `uvx`. A desktop app does not see the
  shell's `PATH`, so the bare name `uvx` is not found.
- `startup_timeout_sec`. The default limit is ten seconds, and
  a first start or a start after an update can take longer.

If reach is listed but has no tools:

- "Auth unsupported" is the normal label of a local server and
  not an error.
- "Startup failed" after a few milliseconds means the command
  is not an existing file. Compare it with what `which uvx`
  prints; a path that starts with `~`, arguments typed into the
  command field, or a trailing space all cause it.
- A startup that times out means the `startup_timeout_sec` line
  is missing.
- On a company-managed installation, an administrator can
  restrict which MCP servers may run. A server that is not on
  that list stays disabled whatever its configuration says.

### Claude Desktop

In `claude_desktop_config.json`, again with the full path of
`uvx`:

```json
{
  "mcpServers": {
    "reach": {
      "command": "/opt/homebrew/bin/uvx",
      "args": ["--from", "git+https://github.com/yannikheizmann/reach",
               "reach-mcp"]
    }
  }
}
```

### ChatGPT on the web

ChatGPT on the web, and any other client that connects to a URL
instead of starting a program, uses the HTTP transport. The
server runs on the machine the graph should appear on, and a
tunnel gives the chat a way in:

```sh
uvx --from git+https://github.com/yannikheizmann/reach \
  reach-mcp --http 8790
cloudflared tunnel --url http://127.0.0.1:8790
```

In ChatGPT on the web: Plugins, the plus button, Add custom MCP
server, and paste the tunnel's URL with `/mcp` on the end. The
graph then opens in the browser of the machine that runs
`reach-mcp --http`. The server binds the loopback only, so the
tunnel is the single exposed thing: anyone who has its URL can
use the tools while it runs. Keep it short-lived (a free
tunnel's URL changes every run, which retires the old
connection by itself) and pass `--token <secret>` if the client
can send a bearer key.

### What the tools do

The server carries both halves of working with a project. The
reading tools traverse a compiled graph; the authoring tools
write one: a chat can scaffold a project with
`reach_project_new`, grow it node by node with
`reach_node_write`, gate it with `reach_check`, and then
`reach_serve` it into a live localhost graph that opens in the
browser. While the serve runs with watch on (the default), every
node the chat writes appears on the open page without a reload,
and the viewer tools below can steer the reader through it.

When the graph is served with `--serve --watch`, the viewer tools
open a live session between the reader's tab and the agent: the
agent can ask what the reader is looking at right now, glide
their camera to a topic while the explanation reaches it, walk
the reader's open page through a long topic section by section,
highlight a sentence of it while quoting it, and rest a dot on
a node or an edge that has no text to quote. Every command is
verified against what the reader's tab publishes back, every
compiled update reaches the open tab without a manual reload. The
bridge URL travels in `REACH_BRIDGE_URL` (default
`http://127.0.0.1:8734`), so the agent and the browser can sit on
different machines, an SSH forward apart. The reader stays in
charge: a follow button under the canvas crown's center button
lights rose while the agent steers, the reader's first touch on
the graph decouples it, and one tap (or Shift-F) rejoins the
explanation wherever it has gone meanwhile. The explanation
ends by the agent's closing word (`reach_viewer_end`) or five
silent minutes, and the button sleeps grey until the next
story.

| Tool | Purpose |
|---|---|
| `reach_project_new` | Scaffold a project folder: GOAL.md charter plus the `_reach` entry folder with the root node |
| `reach_node_write` | Write (or rewrite) one node: its folder, `.meta` and optional `.edges`; folder names are slugs, reserved folders are refused |
| `reach_compile` | Build the project's own site (`.reach/site`): webapp code plus graph data, with the compiler's warnings verbatim |
| `reach_serve` | Serve the project as a live localhost graph, open the browser, and record port and pid; with watch on, writes reach the open page |
| `reach_link` | The deep link into the served graph that opens it standing on one node |
| `reach_notes` | A node's own pages: type, title, date, newest first |
| `reach_note_import` | Import a PDF or image as a page, with its transcription |
| `reach_note_new` | Create a blank scene in a node's notes |
| `reach_note_draw` | Draw into a scene: Excalidraw elements, appended or replaced |
| `reach_note_page` | One page as an image, rendered by the reader's open tab |
| `reach_check` | Compile a project and list every warning, plus checks on titles, summaries, folder names and BibTeX |
| `reach_graph_overview` | Families, node counts, declared and dangling relations |
| `reach_literature_pdfs` | For each BibTeX entry: PDF attached, fetchable, or missing |
| `reach_search` | Find nodes by title, id or body text |
| `reach_node` | One node in full: its text, children, relations and files |
| `reach_tree` | A subtree as an indented outline |
| `reach_neighbors` | Every relation touching a node, in both directions |
| `reach_viewer_status` | The live session: connected viewers, watch state, the freshest published view |
| `reach_viewer_state` | What the reader is looking at right now: selection, world, camera, follow state |
| `reach_viewer_focus` | Glide the reader's camera to a node as the explanation reaches it; each click leaves a brief vibrating echo on the node, a beat before the move |
| `reach_viewer_scroll` | Walk the reader's open page: to a fraction of its height, or to a heading |
| `reach_viewer_mark` | Highlight a quote of the reader's open page; remove=true lifts that one mark, clear=true wipes them all (session-scoped, verified through the published view) |
| `reach_viewer_point` | Rest a dot on a node, an edge, or page text, with circle and blink gestures |
| `reach_viewer_reading` | What the reader has underlined with their own hand on the open page right now |
| `reach_viewer_hand` | Where the reader's own hand points right now: mean position, spread, region, what it hovers (nodes, the page's lit graph, pane buttons and headings) |
| `reach_viewer_pins` | The reader's frozen moments: each press of `p` in their tab queues the underline and hand state (last ten); `a` rings the bell that asks the agent to look; answered pins stay queued and marked, clear=true empties only on request |
| `reach_viewer_end` | Close the explanation: the follow button goes grey until the next story begins |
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
- [Converting notes between apps](docs/notes-conversion-guide.md):
  the commands, what each format carries, and how to verify a
  conversion.
- [The `.reachnotes` specification](docs/reachnotes-spec.md):
  the normative model, the vendor object bucket, the fidelity
  contract and the adapter interface, with a machine-readable
  [JSON Schema](docs/reachnotes.schema.json).
- [Notes adapters](docs/notes-adapters.md): the `.reachnotes`
  interchange document, its fidelity rulebook, and
  `reach-notes` (inspect or convert any note file, with the
  report of what the conversion carried). `reach-notes
  conformance <dir>` builds the same note in every format for a
  side-by-side comparison.
- [The notes format landscape](docs/notes-format-landscape.md):
  every established note format family, how open it is, and the
  adapter tiers the interchange grows in.
- [Component coverage](docs/notes-coverage.md): each vendor
  component against the canonical model, with what stays
  impossible and how it is flagged.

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

| Project | Creator | About |
|---|:---:|---|
| [**reach-machine-learning**](https://github.com/yannikheizmann/reach-machine-learning) | <a href="https://github.com/yannikheizmann"><img src="https://github.com/yannikheizmann.png?size=64" width="28" height="28" alt="Yannik Heizmann"><br>Yannik Heizmann</a> | An agent-created machine-learning encyclopedia with topic explanations, literature, and connections across the field. |

Built a public project with reach? [Get in touch by opening an issue](https://github.com/yannikheizmann/reach/issues/new?title=Example%20project)
with a project link, a short description, and your GitHub profile so I can add it here with credit to you.
