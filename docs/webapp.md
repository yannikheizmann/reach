# Reading the graph

The webapp renders a compiled project. It reads the compiled data
only and never changes your files. See [Authoring a project](authoring.md)
for how a project is written and compiled.

```sh
uv run reach my-topic -o webapp --serve
```

This serves the graph at `http://127.0.0.1:8734`. The data is
embedded in the page, so `webapp/index.html` also opens directly
from disk.

## The canvas

![The reach webapp showing the whole example project: the root at the center and the families around it.](assets/demo/graph.png)

The root sits at the center: the reach mark above the project's
question. The project fans out from it.

- **Strands.** Each family gets its own color, taken from a fixed
  range from pink through lavender and periwinkle to teal.
- **Rings.** Each ring outward is one level more specific.
- **Nodes.** Rectangles are topics, filled with their strand's
  color. Circles are papers. A topic with literature shows one small
  chip per paper; click a chip to open the paper.
- **Folded branches.** A `+` after a title marks a folded subtree.
  Folds come from `startCollapsed` in the project's `GRAPH.json`.
  Navigating into a folded branch expands it.

**Hover** a node to see its title and the opening of its summary.
The path from the root to the node stays highlighted.

**Click** a node to select it. The graph rotates the selection to
the left, shows its relations as dashed arcs, and opens its page in
the pane. Click the background to deselect; the pane keeps its page.
**Double-click** anywhere to deselect and fit the whole graph. Use
the wheel or a pinch to zoom, and drag to pan.

**Relations** declared in `.edges` (`informs`, `supersedes`, and the
others) appear as dashed arcs when either end is selected or
hovered.

## Search

The search field highlights matches as you type and dims everything
else. The counter shows the number of matches.

- Enter or the arrow keys move between matches. Each match shows the
  matching text in context.
- The scope button next to the field selects what is searched:
  `title`, `summary` (node bodies), and `abstract` (paper
  abstracts). By default, everything except abstracts is searched.

## The rail

The toggle at the left edge opens the rail. It has two parts:

![The rail open on the left, listing every topic as an outline.](assets/demo/tree.png)

- **Graph tabs.** The first tab shows the whole project. "Open
  graph" on a node with children, from its context menu or the tree,
  opens a tab that shows only that node's subtree, with the node at
  the center.
- **The tree.** All nodes as an indented outline. Click a line to
  select the node on the canvas.

## The pane

The pane on the right opens when a node is selected. Its header has
back and forward buttons, a locate button (⌖) that selects and
centers the current node on the canvas, and a close button. The pane
stays open until you close it.

![A topic's page in the pane.](assets/demo/node-page.png)

- **A topic's page** shows its kind and depth, its summary rendered
  as Markdown, and its relations in both directions. Click a
  relation to go to that node. The node's files are listed at the
  end.
- **A paper's page** shows the title, authors and abstract from the
  BibTeX entry (or your note, if there is one), and a PDF viewer.

![A paper's page in the pane.](assets/demo/paper-page.png)
- **Sections** such as relations and PDF remember whether they are
  open, per node.
- **Context menus** on search results and relations offer *open in
  new tab* and *open graph*.

## Links

The URL reflects the current view, so any view can be shared:

```
index.html#n=<node-id>&g=<subtree-root>&rail=1
```

All three parts are optional. `n=` selects a node, `g=` opens a
subtree tab, and `rail=1` opens the rail.

## Self-test

`index.html?selftest=1` runs the webapp's end-to-end checks (model,
layout, selection, pane, search, folds) and prints a JSON report. It
shows whether a problem lies in the webapp or in the data.
