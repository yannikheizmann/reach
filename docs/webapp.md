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

With `--serve --watch` the tab stays live: every quiet change to the
project recompiles and reaches the open browser, which reloads and
lands exactly where you stood (selected node, open world, rail
fold). While a serve process answers, a follow button also appears
under the canvas crown's center button: grey until an agent starts
steering, rose and breathing while an explanation runs. The agent
may then glide your camera, walk and highlight the open page (lifting
one mark or leaving it, quote by quote), and
rest, circle, or blink a dot on the graph. Every click it makes
leaves a brief vibrating echo on the node it clicked, a beat
before the camera moves, so you always see what was clicked. Your
own answers travel the other way: the text you underline on the
open page (`reach_viewer_reading`) and where your hand rests or
roams (`reach_viewer_hand`, with the position's spread telling a
held target from a circling sweep, and what the hand hovers:
a node, the page's lit graph, or the pane's own buttons and
headings) are part of the published
view, so the agent can pick them up without asking you to type
anything. You can also freeze a moment for the agent: press
`p` and whatever you have underlined plus where your hand rests
joins a queue of your last ten pins (`reach_viewer_pins`),
answered together or one by one, with a rose ring as the
receipt. The pins queue silently; when you want the agent to
look, press `a` to ring the bell (one gold ring as the
receipt). Answered pins stay queued and marked, so you can
ask about one again; the agent empties the queue only when
you ask. Your
first touch on the
graph decouples
you (the story keeps a ghost of where it goes), and one tap on the
button, or Shift-F, rejoins it exactly where it has arrived. When
the agent closes the explanation (`reach_viewer_end`) or falls
silent for five minutes, the button goes grey until the next
story begins. On
static hosting, none of this exists: the page is just the compiled
graph.

<video src="assets/demo/clips/session.mp4" poster="assets/demo/clips/session.png" autoplay loop muted playsinline aria-label="An agent steers the reader's view: the camera glides to Attention and its page opens, a phrase is highlighted, and a dot circles the Transformers node. The reader then underlines a phrase, pins it with the p key and rings for the agent with the a key."></video>

The recordings below use the Deep Learning example. The
[live demo](demo/) uses the Transformer example; both are included
in the repository.

## The canvas

<video src="assets/demo/clips/canvas.mp4" poster="assets/demo/clips/canvas.png" autoplay loop muted playsinline aria-label="Hovering nodes shows their cards; clicking Training selects it and opens its page; a double-click returns home; the wheel zooms and dragging pans."></video>

The root sits at the center: the reach mark above the project's
question. The project fans out from it.

The button beside the crosshair opens the same tree a second way:
**layered**, with the root at the top, every layer beneath its
parent, siblings spread horizontally, and each parent centered over
its children. Dense layers split into vertical sublevels so a wide
fan packs compactly instead of stretching the tree sideways; on very
dense graphs those levels deepen further while families stay side by
side. The rings stay the default; the button shows the view it opens,
and the URL carries the choice.

- **Strands.** Each family gets its own color, taken from a fixed
  range from pink through lavender and periwinkle to teal.
- **Rings.** Each ring outward is one level more specific.
- **Nodes.** Rectangles are topics, filled with their strand's
  color. Circles are papers and videos. Small colored dots above a
  node mark its special shelves: green for literature, dark red for
  videos, blue for notes; click a dot to open that shelf. On the root
  node the dots sit beneath the title.
- **Folded branches.** A `+` after a title marks a folded subtree.
  Folds come from `startCollapsed` in the project's `GRAPH.json`.
  Navigating into a folded branch expands it.

**Hover** a node to see its title and the opening of its summary.
The path from the root to the node stays highlighted.

**Click** a node to select it. The rings rotate the selection to
the left, show its relations as dashed arcs, and open its page in
the pane. In the layered view nothing turns: the same pane opens and
the camera centers the chosen node. Click the background to deselect;
the pane keeps its page.
**Double-click** anywhere to deselect and fit the whole graph; the
crosshair button beneath the search glass speaks the same command.
Use the wheel or a pinch to zoom, and drag to pan.

**Relations** declared in `.edges` (`informs`, `supersedes`, and the
others) appear as dashed arcs when either end is selected or
hovered. When zoomed in closely, the reference arcs touching nodes
currently in view surface automatically.

## Search

<video src="assets/demo/clips/search.mp4" poster="assets/demo/clips/search.png" autoplay loop muted playsinline aria-label="The glass opens the search; typing attention highlights the matches; Enter walks from one match to the next; the scope button lists the searched fields."></video>

The search lives behind a magnifier glass at the canvas's crown,
at every width the same door. Clicking the glass opens the bar and
hands it the keyboard in the same touch; the glass then speaks the
collapse, and closing ends the search. The bar waits closed until
asked, so the crown stays bare. The keyboard chord Command-F (or
Ctrl-F) opens the search too, wherever you are reading.

The search field highlights matches as you type and dims everything
else. The counter shows the number of matches.

- Enter or the arrow keys move between matches. Each match shows the
  matching text in context, with its math typeset. A match inside a
  formula highlights the whole formula.
- The scope button next to the field selects what is searched:
  `title`, `summary` (node bodies and notebook summaries), and
  `abstract` (paper abstracts). By default, everything except
  abstracts is searched.

## The rail

The toggle at the left edge opens the rail. It has two parts:

<video src="assets/demo/clips/rail.mp4" poster="assets/demo/clips/rail.png" autoplay loop muted playsinline aria-label="The rail opens; right-clicking Generative Models and choosing open graph shows that branch as its own graph in a new tab; the first tab returns to the whole project."></video>

- **Graph tabs.** The first tab shows the whole project. "Open
  graph" on a node with children, from its context menu or the tree,
  opens a tab that shows only that node's subtree, with the node at
  the center.
- **The tree.** All nodes as an indented outline. Click a line to
  select the node on the canvas.

## The pane

The pane on the right opens when a node is selected; after closing
it, the chevron at the right edge opens it again. Its header has
back and forward buttons, a locate button (⌖) that selects and
centers the current node on the canvas, and a close button. The pane
stays open until you close it. A page's title never scrolls away: it
pins to the pane's top wearing the pane's own ground. On a bundle
page a magnifier glass beside the close button opens that page's own
search bar, which waits folded behind it at every width; open, the
bar keeps its place beneath the title and the graph slides
underneath it.

<video src="assets/demo/clips/pane.mp4" poster="assets/demo/clips/pane.png" autoplay loop muted playsinline aria-label="On Transformers' page, clicking the Vision Transformers connection opens it; back and forward move through the history; locate centers the node."></video>

- **A topic's page** shows its summary rendered as Markdown, its
  special shelves (papers, videos, notes), and its relations in both
  directions. Click a relation to go to that node. The node's files
  are listed at the end.
- **A paper's page** shows the title, authors and abstract from the
  BibTeX entry (or your note, if there is one), and a PDF viewer.
- **A Notes shelf** lists its folders and notebooks as cards, or as
  the rail's tree via the switch at the top right. Opening a folder
  keeps the title `Notes` and shows the folder path beneath it as
  clickable breadcrumbs. A notebook opens its own page: its optional
  Markdown summary, its exported PDF preview when a sibling `.pdf`
  exists, and a download for the original `.goodnotes` file. Notes
  are read-only; `.goodnotes` files alone still appear without a
  preview or summary.
- **Attachment pages** carry browser and download icons at the top
  right: open the PDF or video in a browser tab, or download the PDF
  or `.goodnotes` file. A greyed icon explains when that file is not
  available.
- **A videos page** opens on the same graph a literature page
  does: one implementation, not a sibling. The shelf's
  recordings ride the rings as dots in the video kind's own
  red, grouped by what they share, exactly the way papers
  group: the speaker is the claimed keyword (recordings from
  the same channel hang under its bracket), and title terms
  score in. A hand-added recording with no speaker and no
  shared term simply rides ungrouped; nothing is invented. The
  camera, the collapsing labels, the hover cards, the search
  bar over the graph are the literature graph's own. Each dot
  opens a video's page: the player (a platform embed for a
  link, reach's own frame for a local file), the speaker, and
  the note. A shelf with no recordings falls back to the
  watchlist rows.

<video src="assets/demo/clips/literature.mp4" poster="assets/demo/clips/literature.png" autoplay loop muted playsinline aria-label="A literature graph; clicking a paper opens its page with authors, abstract and PDF."></video>

<video src="assets/demo/clips/videos.mp4" poster="assets/demo/clips/videos.png" autoplay loop muted playsinline aria-label="Backpropagation's videos page: three recordings on a ring, grouped by speaker; clicking one opens its page with the note and the player."></video>
- **Sections** such as relations and PDF remember whether they are
  open, per node.
- **Context menus** on search results and relations offer *open in
  new tab* and *open graph*.

## Links

The URL reflects the current view, so any view can be shared:

```
index.html#n=<node-id>&g=<subtree-root>&view=layers&rail=1
```

All four parts are optional. `n=` selects a node, `g=` opens a
subtree tab, `view=layers` opens the top-down view, and `rail=1`
opens the rail.

## Small screens

On a phone or any window up to 900 pixels wide, the same graph
folds into a touch shell. The rail becomes a full-screen overlay
that slides in from the left and leaves through its close
button; the brand chip keeps its place above it, its glass
passing every touch through. The pane becomes a bottom sheet:
it rises over the graph, the open page's title stays pinned
while its text scrolls beneath, and dragging the sheet's head
down dismisses it.

The camera answers the fingers. One finger pans, a pinch zooms
around the selected node, and a double-tap returns to the whole
graph. A picked node centers in the clear strip above the
sheet, so the sheet never covers what was just chosen, and the
zoom stays untouched.

The search keeps its corner glass. It opens the bar full width
beneath the chip and is also the only way to close it; the
bar's own x clears the text. The bar speaks a slightly smaller
dialect on a phone: the scope stays as a bare dropdown, and the
hit card parks below the open bar.

## Self-test

`index.html?selftest=1` runs the webapp's end-to-end checks (model,
layout, selection, pane, search, folds) and prints a JSON report. It
shows whether a problem lies in the webapp or in the data.
