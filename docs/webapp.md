# Reading the graph — the webapp guide

*Where to click, and what every part of the picture means. The
webapp is the reader's side of reach: it renders the compiled
graph (compiled? see [authoring](authoring.md)) and never touches
your files.*

Open it with `uv run reach <project> -o webapp --serve` (a local
server on :8734) — or open `webapp/index.html` directly; the data
is embedded, so `file://` works too.

## The canvas

**The hub** at the center is the root: the reach mark above the
broad question. From it, the topic fans out:

- **Strands** — the first fan-out, one colored strand per family.
  The palette walks a defined ramp (pink → lavender → periwinkle
  → teal); enough strands fold the ramp over the circle so every
  strand still reads.
- **Rings** — depth. Every ring out is one level more specific.
- **Boxes** are topic nodes (soft rectangles, filled with the
  strand's color); **circles** are literature. A node carrying
  papers shows small **chips** at its crown — one per paper; hover
  one and it lifts and grows; click it to open the paper.
- A node with a folded-away subtree shows **`+`** after its title.
  Folds come from the project's `GRAPH.json`
  (`startCollapsed`); navigating into a folded branch expands it.

**Hovering** a node lifts its card: the title and the *breath* —
the opening of the node's `.meta` body, rendered (math included).
The path from the hub dims the rest: the spine tells you where
you are.

**Click** a node to select it. The whole graph **turns** so the
selection sits at the left of the view, its cross-references
become visible dashed arcs, and the pane (right) opens the node's
page. Click the background to deselect — the pane keeps its page.
**Double-click** anywhere is *home*: deselect and fit the whole
graph back into view. **Wheel / pinch** zooms; **drag** pans.

**Cross-edges** (`informs`, `supersedes`, … — the declared
relations) draw as faint dashed arcs. They sleep hidden while you
roam; selecting or hovering either end wakes them.

## The search bar

Type, and the graph answers live: every hit gets a **ring**, the
world greys to the hits, and the counter says how many landings
the query found — a landing is one place the query *is*, not one
node.

- **Enter / arrows** walk the landings; each landing's window
  shows the hit in its own words.
- The **scope button** (right of the input) chooses the fields
  the search reads: `title`, `summary` (the bodies), `abstract`
  (the papers' abstracts). Default: all but abstract. Hover the
  button and its card explains.

## The rail

The thin toggle at the left edge opens the rail. It has two
parts:

- **Graph tabs** — the *worlds*. Tab one is the home: the whole
  graph around the hub. "Open graph" on any node with children
  (its context menu, or the tree) stands the canvas inside that
  node instead — its subtree becomes the whole world, its hub
  the node itself. The goal is the home and never a world.
- **The tree** — every node as an indented outline. Click any
  line to select it; the canvas follows.

## The pane

The pane on the right opens on selection. Its header carries the
history arrows (**back / forward** like a browser), the **locate
button ⌖** — it re-pairs the pane with the canvas: selects and
centers the node you are reading (a paper's page greys it out;
a literature bundle's locate speaks its owner) — and the **close
chevron / ✕**. Nothing on the canvas ever closes the pane: once
open, it is yours to fold.

- **A node's page** shows its badges (kind, depth), the `.meta`
  body rendered as markdown — headings, links, tables, math —
  and its **connections**: every declared relation in and out as
  a line ("informs ← Adam — the optimizer the program trains
  on"); click one to jump. The files list rides at the end.
- **A paper's page** speaks the bib entry: the paper's real title,
  the authors, the abstract (your note if you wrote one, else the
  fetched public abstract), and a **pdf fold** — the embedded
  reader opens right in the page.
- **Folds** (connections, pdf) remember their open/closed state
  per node while you browse.
- **Context menus** (on a search landing's window, on connections)
  offer *open in new tab* — a second pane tab — and *open graph*.

## The URL is a deep link

The hash mirrors where you stand, so every view is shareable:

```
index.html#n=<node-id>&g=<world-root>&rail=1
```

All three parts optional: `n=` selects a node (boots the app open
on it), `g=` stands in a world, `rail=1` keeps the rail open. Paste
a link and the app lands exactly there.

## Selftest

`index.html?selftest=1` runs the kernel's end-to-end check suite
(model, layout, selection, pane, search, folds) and prints a JSON
report — the same battery CI runs. If the app ever misbehaves, this
tells you whether it is the app or the data.
