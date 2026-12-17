/**
 * ui/detail — DetailPanel: a reading surface with
 * browser-like navigation. A chrome bar at the top carries the
 * back/forward arrows and the open tabs, each with its own
 * history. Clicking a link (or a canvas node) navigates the
 * active tab; right-clicking a link — or middle-clicking it —
 * opens it in a new tab. Papers open as tabs without moving
 * the fixed view; everything else also selects on the canvas
 * — except GOING to an older tab: the strip is the pane's own
 * surface, and standing on an existing page is pane-local —
 * no select, no pan (the chevron reopen's law, not the new
 * tab's).
 */
import { createPdfView, pdfTextOf } from "./pdfview.js";
import { md } from "../kernel/md.js";
import { fitClamp } from "../kernel/cardfit.js";
import { scopeWording, scopeMount, scopeCard } from "../kernel/findbar.js";
import { kinds, hueKey } from "../core/kinds.js";
import { pdfThumb } from "./pdfthumb.js";

const esc = (s) => s.replace(/&/g, "&amp;")
  .replace(/</g, "&lt;").replace(/>/g, "&gt;");
// the lit labels' base size at the fit — every measure that
// sizes or cuts a paper name speaks this size
const LIT_FS = 11.5;

// a notebook with no exported preview: the archive's own glyph, in
// the card's ink — the note is there, its pages are just not drawn
const NOTE_FILE_GLYPH =
  `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"` +
  ` stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">` +
  `<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/>` +
  `<path d="M9 11h6M9 14h6M9 17h4"/></svg>`;

// a notes folder's card: one glyph, painted in the note kind's ink
// by the card's own colour
const NOTE_FOLDER_GLYPH =
  `<svg viewBox="0 0 24 24" fill="currentColor">` +
  `<path d="M3 7a2 2 0 0 1 2-2h3.5l2 2H19a2 2 0 0 1 2 2v8a2 2 0 0 1` +
  `-2 2H5a2 2 0 0 1-2-2z"/></svg>`;

// a literature search the reader walks away from is not over:
// its query, its scopes and its walked hit wait in the
// bundle's own memory and rise again when the view comes back
const litSearchMem = new Map();

// the bundle search bar's markup — the graph's bar and the
// rows' own speak it alike: the ▾ pill (the fields the search
// reads, said by its hover card alone), the field flexing to
// fill whatever ground the bar's width leaves, then the
// walk's tally riding LEFT of its arrows — 2/20 ‹ › — sized
// by its own text alone, and the arrows beside it with
// nothing riding between. The margins flanking every piece
// are the bar's one fixed gap; only the field gives and
// takes, so a longer count shrinks the field, never moves
// its neighbours
const findBarMarkup = (vid) =>
  `<button class="pdf-btn lit-find-scope"></button>` +
  `<input class="lit-find-q" placeholder="search the ` +
  `${vid ? "videos" : "papers"}" spellcheck="false" />` +
  `<span class="lit-find-n"></span>` +
  `<button class="pdf-btn lit-find-prev">‹</button>` +
  `<button class="pdf-btn lit-find-next">›</button>` +
  `<button class="pdf-btn lit-find-x">×</button>`;

// the folds that stand OPEN on a fresh node: the summary, the
// paper's pdf reader, its citations, and the connections. The
// special shelves — a topic's literature and videos — stay
// CLOSED per default: one quiet line each, waiting at the end
// of the page beneath the connections
const OPEN_BY_DEFAULT = new Set(["summary", "citations", "connections", "pdf",
  "Folders", "Notes"]);

export const DetailPanel = {
  meta: { name: "sheet", kind: "DetailPanel" },

  mount(el, ctx) {
    this.el = el;
    this.ctx = ctx;
    this.tabs = [];        // [{ hist: [node ids], pos }]
    this.active = -1;      // index into tabs
    this._menuEl = null;
    this._shownId = null;      // the node currently rendered
    // node id -> Map(fold label -> the visitor's last say, open
    // or closed). Labels without a say stand open
    this._foldState = new Map();
    el.innerHTML =
      `<div class="detail-chrome">
         <button class="nav-btn nav-back">‹</button>
         <button class="nav-btn nav-fwd">›</button>
         <button class="nav-btn detail-locate" aria-label="show in graph"
           disabled><svg width="12" height="12" viewBox="0 0 12 12">
           <circle cx="6" cy="6" r="3.1" fill="none"
             stroke="currentColor" stroke-width="1.4"/>
           <path d="M6 0v2.3M6 9.7V12M0 6h2.3M9.7 6H12"
             stroke="currentColor" stroke-width="1.4"/></svg></button>
         <div class="tab-strip"></div>
         <button class="detail-close">✕</button>
       </div>
       <div class="detail-inner">
         <div class="detail-head">
           <h2 class="detail-title"></h2>
         </div>
         <p class="detail-authors" hidden></p>
         <div class="detail-summary"></div>
         <div class="detail-sections"></div>
       </div>`;
    el.querySelector(".detail-close")
      .addEventListener("click", () => ctx.app.paneFold(false));
    this._backBtn = el.querySelector(".nav-back");
    this._fwdBtn = el.querySelector(".nav-fwd");
    this._locBtn = el.querySelector(".detail-locate");
    this._strip = el.querySelector(".tab-strip");
    this._backBtn.addEventListener("click", () => this._back());
    this._fwdBtn.addEventListener("click", () => this._fwd());
    this._locBtn.addEventListener("click", () => this._locate());
    // the button's own card, the strip's own patience: a
    // breath on it explains what the ⌖ does — the app's box,
    // never the platform's grey one (banned app-wide) —
    // parked under the button, and leaving lays it down
    this._locBtn.addEventListener("pointerenter", () => {
      this._tabCardKill();
      this._tabCardTimer = setTimeout(() => {
        this._tabCardTimer = null;
        this._locCard();
      }, 800);
    });
    this._locBtn.addEventListener("pointerleave",
      () => this._tabCardKill());
    this._locBtn.addEventListener("click", () => this._locate());
    this._sections = el.querySelector(".detail-sections");
    this._inner = el.querySelector(".detail-inner");
    // the pane's side margins sit outside the reading scroller:
    // a wheel over that bare ground still drives the page scroll,
    // so the reader can pass a full-height PDF frame from the
    // margin as well as over the page itself
    el.addEventListener("wheel", (ev) => {
      if (ev.defaultPrevented || ev.ctrlKey || ev.target !== el) return;
      const inner = this._inner;
      if (!inner) return;
      const step = ev.deltaMode === 1 ? ev.deltaY * 16
        : ev.deltaMode === 2 ? ev.deltaY * inner.clientHeight
        : ev.deltaY;
      if (!step) return;
      inner.scrollTop += step;
      ev.preventDefault();
    }, { passive: false });
    // one delegated listener drives every fold rendered into
    // the sections (literature, connections, the pdf); every
    // fold remembers the visitor's last say per node, so
    // returning to a node restores it
    el.addEventListener("click", (ev) => {
      if (ev.target.closest(".pdf-act")) return;   // wired apart
      const h = ev.target.closest(".detail-fold-head");
      if (!h) return;
      const fold = h.closest(".detail-fold");
      const open = fold.classList.toggle("open");
      h.setAttribute("aria-expanded", String(open));
      // the reader inside a pdf fold renders only while shown
      if (this._foldView && fold.contains(this._foldView.el))
        this._foldView.show(open);
      if (!this._shownId ||
          !this._sections.contains(fold)) return;
      const label = h.querySelector("span").textContent;
      let s = this._foldState.get(this._shownId);
      if (!s) { s = new Map(); this._foldState.set(this._shownId, s); }
      s.set(label, open);
    });
    // right-click a link → its context menu; middle-click → new
    // tab. The title badges speak the same grammar: a
    // right-click on the green book is a right-click on the
    // page it opens
    el.addEventListener("contextmenu", (ev) => {
      const link = ev.target.closest(
        ".edge-link, .conn-block, .title-badge");
      if (!link) return;
      ev.preventDefault();
      this._menu(link, link.dataset.id);
    });
    el.addEventListener("auxclick", (ev) => {
      if (ev.button !== 1) return;
      const link = ev.target.closest(
        ".edge-link, .conn-block, .title-badge");
      if (!link) return;
      ev.preventDefault();
      this._open(link.dataset.id, true);
    });
    // the context menu closes on any click or Escape anywhere
    document.addEventListener("click", (ev) => {
      if (this._menuEl && !this._menuEl.contains(ev.target))
        this._menuClose();
    }, true);
    document.addEventListener("keydown", (ev) => {
      if (this._menuEl && ev.key === "Escape") {
        this._menuClose();
        ev.stopPropagation();
      }
    }, true);
  },

  /** the pane's navigation and a live search share one law:
   *  navigating to a node the query found keeps the search's
   *  stage — the pane connects, the canvas stays the query's,
   *  the pick raising the hit's window. Navigating ANYWHERE
   *  else — a plain node, a paper — ends the search: the
   *  reading moved on, and the usual connection language takes
   *  the canvas back, the view panning to the selected node as
   *  ever */
  _searchLeave(id) {
    const app = this.ctx.app;
    const s = app && app.state.search;
    if (s && s.hits && !s.hits.has(id)) app._searchKill();
  },

  /** the kernel's entry: a canvas selection navigates the active
   *  tab — a re-show of the node it is already on (back/forward,
   *  tab switch, canvas re-click) only repaints */
  show(node) {
    this.el.classList.add("open");
    this._nav(node.id, false);
    this._render(node);
  },

  /** the canvas speaks the strip's language too: a node menu's
   *  "open in new tab" pushes a fresh tab here, exactly like a
   *  pane link's middle-click */
  openTab(id) { this._open(id, true); },

  /** the locate button — the re-pair: the CONNECTION's own
   *  law says a rimmed, camera-owned node is the node whose
   *  page stands in the active tab. Background clicks, the
   *  pane's ✕, a closed active tab — they all split the pair
   *  and free the camera. This button asks for the page the
   *  reader is on: it selects the active tab's node, which
   *  pans the camera onto it and gives it back its rim. It
   *  rests greyed wherever the graph has nothing to say —
   *  no tab standing, or a page the main graph does not
   *  carry (a paper). A literature bundle stands FOR its
   *  owner: its tab locates the owner's node, and takes the
   *  jump's voice when the owner carries a live search's
   *  hit */
  _locate() {
    const tb = this.tabs[this.active];
    if (!tb) return;
    const { model } = this.ctx.getState();
    const id = tb.hist[tb.pos];
    const n = id && model.get(id);
    const kids = n && model.children(id);
    // a record is no graph node — nothing to focus. But a
    // special bundle stands FOR its owner: its tab locates the
    // owner, the canvas reading the bundle's selection as the
    // owner's own. The registry says which kinds own bundles,
    // and the owner of the root's own bundle is the root
    // itself — the no-slash id question is asked once, there
    const bm = n && kinds.get(n.kind);
    const bundle = !!(bm && bm.bundle && kids && kids.length);
    if (!n || (bm && bm.bundle && !bundle)) return;
    const own = bundle ? kinds.bundleOwner(id) : id;
    this._searchLeave(own);   // the leave-law speaks the owner's name
    this.ctx.select(id);   // the active tab already shows it —
                           // the select re-shows, no push
    // a hit under the STANDING search takes the jump's own
    // voice too: the index moves to this node's first
    // landing, the rose ring follows it, the count tells it
    // — the locate re-pairs the connection without ever
    // displacing the query's stage. The bundle speaks its
    // owner's name here too
    const app = this.ctx.app;
    const s = app && app.state.search;
    if (s && s.hits && s.hits.has(own)) app._searchJump(own);
  },

  /** the pane's own fold — the reader's, exactly the rail's:
   *  the ✕ in the chrome closes it, the canvas-edge chevron
   *  opens it, and a canvas pick opens it too. Closing breaks
   *  the CONNECTION — the app deselects on it (the rim is
   *  gone, the camera holds its view but goes free) — while
   *  the fold itself never unloads anything: the tabs keep
   *  their history, and reopening stands on the tab it left
   *  without re-selecting (the locate button re-pairs the two).
   *  A pane opened on nothing stands at its empty state */
  fold(open) {
    if (open) {
      this.el.classList.add("open");
      this._renderTabs();   // the strip decides the empty state
    } else {
      this.el.classList.remove("open");
      // the floats the view raised on the body — the search's
      // hit window, the hover cards, the scope menu — point into
      // THIS pane; a closed pane orphans them. The search itself
      // is not over: its memory (litSearchMem) rises the view
      // back with its window when the bundle returns. The
      // sweep speaks for THIS pane's floats alone: the crown
      // search's own window lives in the canvas and a closed
      // pane must not take it down — the query's stage is the
      // canvas's, whatever the pane does
      for (const el of document.querySelectorAll(
        ".lit-card, .lit-findwin, .lit-find-menu"))
        if (!el.closest("#app-canvas")) el.remove();
    }
  },

  /* ---------------- worlds: a session per graph tab --------
   * The pane is a browser, and every world carries its own:
   * its strip, its histories, its own pair with the canvas.
   * Standing in another world swaps the whole reader; coming
   * back restores it exactly as it stood. A world never
   * visited arrives standing on its hub's own page — the
   * connection's own moment, the world already read at its
   * center. The app owns the sessions (they ride the graph
   * entries); the pane only applies one when it lands */
  sessionApply(entry) {
    const saved = entry && entry.pane;
    if (saved) {
      this.tabs = saved.tabs;
      this.active = saved.active;
    } else if (entry && entry.root) {
      // a fresh world: one tab, one page — the hub's own
      this.tabs = [{ hist: [entry.root], pos: 0 }];
      this.active = 0;
    } else {
      // the home, never yet left: the boot's own empty pane
      this.tabs = [];
      this.active = -1;
    }
    this._shownId = null;
    this._renderTabs();
    const { model } = this.ctx.getState();
    const tb = this.tabs[this.active];
    const n = tb && model.get(tb.hist[tb.pos]);
    if (n) this._render(n);
  },

  /* ---------------- tab + history model ---------------- */

  /** record a visit: the active tab navigates (its forward
   *  history dies, like in a browser); newTab pushes a fresh tab */
  _nav(id, newTab) {
    if (newTab || !this.tabs.length) {
      this.tabs.push({ hist: [id], pos: 0 });
      this.active = this.tabs.length - 1;
    } else {
      const tb = this.tabs[this.active];
      if (tb.hist[tb.pos] !== id) {
        tb.hist = tb.hist.slice(0, tb.pos + 1);
        tb.hist.push(id);
        tb.pos = tb.hist.length - 1;
      }
    }
    this._renderTabs();
  },

  _open(id, newTab) {
    const { model } = this.ctx.getState();
    const n = model.get(id);
    if (!n) return;
    // the world's door: the pane of a closed graph never steps
    // outside it — the link was never there
    if (!this.ctx.app.inWorld(id)) return;
    // the pane's navigation speaks the search's leave-law first:
    // a destination the query did not find ends the search
    // before the pick paints
    this._searchLeave(id);
    const kids = model.children(id);
    // a bundle's RECORD (a leaf — papers, videos) opens as its
    // own tab in the panel, not as the selected node
    const rm = kinds.get(n.kind);
    const record = !!(rm && rm.bundle) && !(kids && kids.length);
    // tab bookkeeping first: the select below re-shows the node,
    // and that re-show must land on the tab that already holds it
    this._nav(id, newTab);
    if (record || n.noteFolder)
      this._render(n);          // records and folders never move the fixed view
    else
      this.ctx.select(id);      // select re-shows → no double push
  },

  _goto(id) {
    const { model } = this.ctx.getState();
    // the world's door — history and tab switches are in-world
    // by construction, but the door holds for every voice
    if (!this.ctx.app.inWorld(id)) return;
    // the leave-law rides every history and tab navigation: a
    // destination the query did not find ends the search
    this._searchLeave(id);
    this._renderTabs();
    const n = model.get(id);
    if (!n) return;
    const kids = model.children(id);
    // a bundle's RECORD — any special kind, asked of the
    // registry — opens in the panel as its own page, never as
    // the canvas's selection: papers and videos one law
    const km = kinds.get(n.kind);
    const record = !!(km && km.bundle) && !(kids && kids.length);
    this._renderTabs();
    if (record || n.noteFolder)
      this._render(n);
    else
      this.ctx.select(id);      // pan: the canvas follows history
  },

  _back() {
    const tb = this.tabs[this.active];
    if (tb && tb.pos > 0) {
      tb.pos--;
      this._goto(tb.hist[tb.pos]);
    }
  },

  _fwd() {
    const tb = this.tabs[this.active];
    if (tb && tb.pos < tb.hist.length - 1) {
      tb.pos++;
      this._goto(tb.hist[tb.pos]);
    }
  },

  _switchTab(i) {
    if (i === this.active || !this.tabs[i]) return;
    // GOING to an older tab is the pane's own act — the
    // chevron reopen's law, not the new tab's: the strip
    // stands on its page and the canvas keeps its own —
    // nothing selects, nothing pans, no highlight rises on
    // the node behind the tab. Only a NEW tab owns the
    // connection moment; an older tab's page never re-claims
    // it (the locate button re-pairs, when the reader asks)
    this.active = i;
    const tb = this.tabs[i];
    const { model } = this.ctx.getState();
    const n = model.get(tb.hist[tb.pos]);
    this._renderTabs();
    if (n) this._render(n);
  },

  _closeTab(i) {
    if (!this.tabs[i]) return;
    // the CONNECTION's law at the strip: only the reader's own
    // NAVIGATIONS keep the pair — a link, the history buttons,
    // a new tab. Closing the tab the reader stands on is
    // the SYSTEM's focus change: the neighbor takes the strip's
    // focus and its page renders, but the canvas selects
    // nothing and pans nowhere — the pair stays split until
    // the reader asks for it (the locate button). A background
    // tab's close changes no focus at all
    const wasActive = i === this.active;
    this.tabs.splice(i, 1);
    if (!this.tabs.length) {
      this.active = -1;
      // the last tab's close is not the pane's: the empty state
      // stands in — the ✕ alone folds the pane
      this._renderTabs();
      if (wasActive) this.ctx.select(null);
      return;
    }
    if (this.active >= this.tabs.length)
      this.active = this.tabs.length - 1;
    else if (i < this.active)
      this.active--;            // keep the same tab focused
    const tb = this.tabs[this.active];
    this._renderTabs();
    if (wasActive) {
      // the connection drops: the rim is gone, the camera
      // keeps the view it held and goes free — and the
      // neighbor's page stands in the pane, unselected
      this.ctx.select(null);
      const { model } = this.ctx.getState();
      const n = model.get(tb.hist[tb.pos]);
      if (n) this._render(n);
    }
  },

  _renderTabs() {
    const { model } = this.ctx.getState();
    this._tabCardKill();
    // the pane's empty state follows the strip alone: a pane
    // standing open with no tab shows its empty face — the
    // fresh one a chevron raises, and the one left after the
    // last tab closes
    this.el.classList.toggle("pane-empty", !this.tabs.length);
    const tb = this.tabs[this.active];
    this._backBtn.disabled = !tb || tb.pos === 0;
    this._fwdBtn.disabled = !tb || tb.pos >= tb.hist.length - 1;
    this._strip.innerHTML = this.tabs.map((t, i) => {
      const n = model.get(t.hist[t.pos]);
      let title = n ? (n.paperTitle || n.videoTitle || n.title) : "·";
      let tone = null;
      // a special bundle is its owner's reading list — every
      // one of them would share one name, so the tab names
      // the research it belongs to, the kind's own disc
      // marking what kind of view it is. The root's own
      // bundle is the one node whose id is the bare suffix,
      // no slash — and it follows the same law, named for
      // the whole project
      let bm = n && kinds.bundleOf(n.id);
      let bundleId = n && n.id;
      // a folder inside a notes shelf is still the topic's notes:
      // its tab keeps the shelf's own blue mark and the topic's
      // name, never the folder's. A notebook opens its own page,
      // so its tab speaks its own title as ever
      if (n && n.noteFolder && !bm) {
        for (let id = n.id, i = 0; id && i < 64; i++) {
          const nb = kinds.bundleOf(id);
          if (nb) { bm = nb; bundleId = id; break; }
          id = model.parent(id);
        }
      }
      if (bm) {
        const owner = model.get(kinds.bundleOwner(bundleId));
        if (owner) { title = owner.title; tone = bm.tone; }
      }
      return `<div class="tab${i === this.active ? " active" : ""}${tone ? " " + tone : ""}"` +
        ` data-i="${i}"><span class="tab-title${tone ? " t-" + tone : ""}">` +
        `${esc(title)}</span>` +
        `<button class="tab-x" data-i="${i}">✕</button></div>`;
    }).join("");
    this._strip.querySelectorAll(".tab").forEach(t =>
      t.addEventListener("click", (ev) => {
        if (ev.target.closest(".tab-x")) return;
        this._switchTab(+t.dataset.i);
      }));
    this._strip.querySelectorAll(".tab-x").forEach(x =>
      x.addEventListener("click", (ev) => {
        ev.stopPropagation();
        this._closeTab(+x.dataset.i);
      }));
    // the locate button's grey state rides the strip: it can
    // pan onto the page the reader stands on when that page
    // is a node the main graph carries. A special bundle
    // stands FOR its owner, so its tab locates the owner's
    // node. No tab standing, or a page the graph truly does
    // not carry (a bundle's record — a paper, a video),
    // leaves it greyed — "not applicable right now"
    const ltb = this.tabs[this.active];
    const lid = ltb && ltb.hist[ltb.pos];
    const ln = lid && model.get(lid);
    const lkids = ln && model.children(ln.id);
    const lkm = ln && kinds.get(ln.kind);
    // ...and the page's node must live INSIDE the active world:
    // a graph tab shows one subtree, and the focus button can
    // only pan onto what the view carries
    const inView = lid && this.ctx.app.visibleIds().has(lid);
    this._locBtn.disabled = !ln ||
      (lkm && lkm.bundle && !(lkids && lkids.length)) ||
      !inView;
    // the tab's own card: when the strip cuts a name short,
    // hovering its tab tells the whole of it — the app's card,
    // white on its shadow, the title in the family serif —
    // ours where the platform's grey box once spoke. It waits
    // a breath on the tab before speaking (the native boxes'
    // own patience — a quick pass stays silent), then parks
    // under the tab, never under the cursor, never takes the
    // pointer; leaving the tab lays it down
    this._strip.querySelectorAll(".tab").forEach(t => {
      const span = t.querySelector(".tab-title");
      t.addEventListener("pointerenter", () => {
        if (span.scrollWidth <= span.clientWidth) return;
        this._tabCardKill();
        this._tabCardTimer = setTimeout(() => {
          this._tabCardTimer = null;
          // a menu speaking under the strip keeps the name
          // silent — one voice under a mark at a time
          if (!this._menuEl) this._nameCard(t, span.textContent);
        }, 800);
      });
      t.addEventListener("pointerleave",
        () => this._tabCardKill());
    });
  },

  /* the hover name-card: the app's own info box — white on
     its shadow, the name in the family serif, hugging its
     wrapped text, parked under its anchor, never under the
     cursor, and it never takes the pointer. The tab strip
     speaks it for a name the strip cut short; the title
     badges speak it for the special pages they carry */
  _nameCard(anchor, text, kind) {
    this._tabCardKill();
    const card = document.createElement("div");
    // a special page's card wears its kind's tone — plain
    // white for a tab's cut-off name, the kind's color for a
    // badge's page
    card.className = "lit-card lit-tabname" +
      (kind ? " tone-" + kind : "");
    card.innerHTML =
      `<div class="lit-card-t">${esc(text)}</div>`;
    // the card rides the pane's own coordinate space, not
    // the window's: under browser zoom (and Safari's
    // pinch) fixed elements and element rects drift
    // apart, and a window-anchored card landed somewhere
    // else entirely. Both rects measured in one space,
    // against one anchor — the card can never drift
    // from its anchor
    card.style.position = "absolute";
    this.el.appendChild(card);
    this._tabCard = card;
    // the card is only as wide as its name NEEDS — never a
    // fixed slab. Shrink-to-fit alone can't do this: it
    // measures the UNWRAPPED name, then just caps it at
    // the max, leaving a full-width card around two short
    // lines. So: count the lines the max allows, then
    // binary-search the tightest width that still holds
    // that count — the card hugs its wrapped text. The
    // height rides the lines and the padding is
    // symmetric, so the name sits centered both ways
    {
      const ct = card.firstChild;
      const lcs = getComputedStyle(ct);
      const lh = parseFloat(lcs.lineHeight) ||
        1.3 * parseFloat(lcs.fontSize);
      const ccs = getComputedStyle(card);
      const cap = parseFloat(ccs.maxWidth) || 300;
      const padX = parseFloat(ccs.paddingLeft) +
        parseFloat(ccs.paddingRight);
      const lines = (w) => {
        card.style.width = w + "px";
        return Math.round(
          ct.getBoundingClientRect().height / lh);
      };
      // the widest unbreakable word sets the floor: a
      // lone compound can overflow any width the search
      // would settle on, so the card never narrows below
      // the word it must carry
      let wordW = 0;
      {
        const probe = document.createElement("span");
        probe.style.cssText =
          "position:absolute;visibility:hidden;" +
          "white-space:nowrap";
        probe.style.fontFamily = lcs.fontFamily;
        probe.style.fontSize = lcs.fontSize;
        probe.style.fontWeight = lcs.fontWeight;
        probe.style.fontStyle = lcs.fontStyle;
        probe.style.letterSpacing = lcs.letterSpacing;
        for (const w of ct.textContent.split(/\s+/)) {
          probe.textContent = w;
          this.el.appendChild(probe);
          wordW = Math.max(wordW,
            probe.getBoundingClientRect().width);
        }
        probe.remove();
      }
      const floor = Math.min(wordW + padX, cap);
      const nMax = lines(cap);
      if (nMax > 1) {
        let lo = 0, hi = cap;
        while (hi - lo > 2) {
          const mid = (lo + hi) >> 1;
          if (lines(mid) <= nMax) hi = mid;
          else lo = mid;
        }
        // settle at the tightest width the lines and the
        // widest word both allow
        lines(Math.max(hi, floor));
      } else card.style.width = "";
    }
    const hr = this.el.getBoundingClientRect();
    const r = anchor.getBoundingClientRect();
    card.style.left = Math.max(14,
      Math.min(r.left - hr.left,
        this.el.clientWidth - card.offsetWidth - 14)) + "px";
    card.style.top = (r.bottom - hr.top + 10) + "px";
  },

  _tabCardKill() {
    if (this._tabCardTimer) {
      clearTimeout(this._tabCardTimer);
      this._tabCardTimer = null;
    }
    if (this._tabCard) this._tabCard.remove();
    this._tabCard = null;
  },

  /** the locate button's own hover card — the name-card's
   *  companion voice, for a button instead of a name: one
   *  short line in the app's own box, parked under the
   *  button, never under the cursor, never taking the
   *  pointer. It speaks only while the button is armed —
   *  a disabled control is silent, the platform's own
   *  language for "not now" */
  _locCard() {
    this._tabCardKill();
    const card = document.createElement("div");
    card.className = "lit-card lit-tabname";
    card.innerHTML =
      `<div class="lit-card-t">focus this tab's node</div>`;
    // the card rides the page's top layer, not the pane's own
    // stacking context: the sticky head and scrolling page
    // content sit in ranks the pane cannot lift the card above
    // when it is parked over them, so the card hangs from the
    // body on the app's fixed card layer like every hint card
    document.body.appendChild(card);
    this._tabCard = card;
    const r = this._locBtn.getBoundingClientRect();
    card.style.left = Math.max(14,
      Math.min(r.left,
        window.innerWidth - card.offsetWidth - 14)) + "px";
    card.style.top = (r.bottom + 10) + "px";
  },

  /* ---------------- the context menu ---------------- */

  _menu(anchor, id) {
    this._menuClose();
    // the menu supersedes the hover card: the badge's
    // underside speaks one voice at a time — a pending card
    // is laid down with any showing one, so the two never
    // share a position
    this._tabCardKill();
    const menu = document.createElement("div");
    menu.className = "ctx-menu";
    const item = document.createElement("button");
    item.textContent = "open in new tab";
    item.addEventListener("click", () => {
      this._menuClose();
      this._open(id, true);
    });
    menu.appendChild(item);
    // the link's WORLD, the same voice every "open in new tab"
    // menu speaks — offered only where a world exists: leaves
    // and the literature never carry one
    if (this.ctx.app.graphable(id)) {
      const gitem = document.createElement("button");
      gitem.textContent = "open graph";
      gitem.addEventListener("click", () => {
        this._menuClose();
        this.ctx.app.graphOpen(id);
      });
      menu.appendChild(gitem);
    }
    // the menu rides the pane's own coordinate space, never
    // the window's: under browser zoom (and Safari's pinch)
    // window-anchored fixed placement drifts away from the
    // click entirely. Anchor and pane measure in one space,
    // and the menu parks under its mark — the hover cards'
    // own language
    this.el.appendChild(menu);
    const ar = anchor.getBoundingClientRect();
    const pr = this.el.getBoundingClientRect();
    const r = menu.getBoundingClientRect();
    menu.style.left =
      Math.max(8, Math.min(ar.left - pr.left,
        this.el.clientWidth - r.width - 8)) + "px";
    menu.style.top =
      Math.max(8, Math.min(ar.bottom - pr.top + 8,
        this.el.clientHeight - r.height - 8)) + "px";
    this._menuEl = menu;
  },

  _menuClose() {
    if (this._menuEl) { this._menuEl.remove(); this._menuEl = null; }
  },

  /* ---------------- rendering ---------------- */

  _render(node) {
    this._killPdfViews();
    this._clearNoteThumbnails();
    // the pane's cards die with the turn — but the canvas's
    // own floats (the crown search's window among them) are
    // not this pane's to lay down
    for (const c of document.querySelectorAll(".lit-card"))
      if (!c.closest("#app-canvas")) c.remove();
    // a bundle's own chrome dies with the turn: the doors and
    // whatever search stood open never carry over to the page
    // that comes next — a record's page, a topic's, another
    // bundle's all start bare, and the bundle's own render
    // raises its doors fresh (the reader's chosen view rides
    // the modes map, never the DOM)
    this._unmountDoors();
    const { model } = this.ctx.getState();
    const kids = model.children(node.id);
    // a bundle's RECORD (a leaf — bundles have children) opens
    // as its own tab in the panel, not as the selected node
    const bm = kinds.get(node.kind);
    if (node.kind === "note" && node.noteFile) return this._renderNote(node);
    if (bm && bm.bundle && node.kind !== "note" && !(kids && kids.length)) {
      return node.kind === "video"
        ? this._renderVideo(node) : this._renderPaper(node);
    }
    this._shownId = node.id;
    const el = this.el;
    const title = el.querySelector(".detail-title");
    title.textContent = node.title;
    // a special bundle wears its kind's disc — the same dot
    // the canvas badges speak; every bundle kind tells its
    // tone through the registry, so the pane follows a new
    // kind for free
    for (const k of kinds.bundles())
      title.classList.toggle("t-" + k.tone, node.kind === k.name);
    // the node's special pages ride beneath its title: every
    // bundle kind the node owns, side by side, each a door to
    // its page in this tab. The list folds literature in prose
    // below; the badge is the way back to the graph
    {
      const stale = el.querySelector(".title-badges");
      if (stale) stale.remove();
      // a hover card speaking for a badge this page just
      // retired dies with it — its anchor is gone
      this._tabCardKill();
      const badges = document.createElement("span");
      badges.className = "title-badges";
      // the doors stand in the color wheel's order — the same
      // law the canvas dots ride, keyed by the very kind fill
      // each canvas dot carries, so a node names its special
      // pages in one left-to-right order on both surfaces
      const T = this.ctx.app.registry.resolve("Theme").tokens();
      const doors = [];
      for (const id of (kids || [])) {
        const k = model.get(id);
        const km = k && kinds.get(k.kind);
        // a page never badges a door to its own kind — a shelf's
        // sub-shelves are its content, not its siblings; every
        // other special kind keeps its door
        if (!km || !km.bundle || k.kind === node.kind ||
            !(model.children(id) || []).length) continue;
        const [h, l] = hueKey(T.kindColor(k.kind).fill);
        doors.push({ id, k, km, h, l });
      }
      doors.sort((a, b) => a.h - b.h || a.l - b.l);
      for (const { id, k, km } of doors) {
        const b = document.createElement("button");
        b.className = "title-badge t-" + km.tone;
        b.dataset.id = id;
        b.setAttribute("aria-label", km.label.toLowerCase());
        b.addEventListener("click", () => {
          this._tabCardKill();
          this._open(id, false);
        });
        // hovering tells whose page the mark opens — the
        // special node's own name, after the same breath
        // the tab card waits; a quick pass stays silent
        b.addEventListener("pointerenter", () => {
          this._tabCardKill();
          const name = (model.get(id) || {}).title || "";
          this._tabCardTimer = setTimeout(() => {
            this._tabCardTimer = null;
            // the menu's rise laid this card down; while a
            // menu speaks under the badge, the card stays
            // down — they never share a position
            if (!this._menuEl) this._nameCard(b, name, k.kind);
          }, 800);
        });
        b.addEventListener("pointerleave",
          () => this._tabCardKill());
        badges.appendChild(b);
      }
      if (badges.childElementCount)
        title.insertAdjacentElement("afterend", badges);
    }
    // a folder inside a notes shelf keeps the shelf's own title and
    // names its path beneath: the reader never loses which shelf
    // they came from, and every step back up is one click
    const trail = node.noteFolder ? this._noteTrail(node) : null;
    if (trail) title.textContent = trail[0].title;
    const abs = el.querySelector(".detail-summary");
    // the abstract renders its markdown — the pane speaks the
    // same .md language everywhere a reader meets the text
    abs.innerHTML = md(this._documentBody(node));
    abs.hidden = !abs.textContent;
    const au = el.querySelector(".detail-authors");
    au.textContent = "";
    au.hidden = true;
    if (trail) {
      au.hidden = false;
      // a long chain keeps its ends — the shelf, the parent, the
      // open folder — and folds the middle into one ellipsis whose
      // hover card names every step it skips
      const cut = trail.length > 4 ? trail.slice(1, -2) : [];
      const shown = trail.length > 4
        ? [trail[0], null, trail[trail.length - 2], trail[trail.length - 1]]
        : trail;
      shown.forEach((n, i) => {
        if (i) {
          const sep = document.createElement("span");
          sep.className = "note-crumb-sep";
          sep.textContent = " › ";
          au.appendChild(sep);
        }
        if (!n) {
          const more = document.createElement("span");
          more.className = "note-crumb-sep note-more";
          more.textContent = "…";
          more.setAttribute("aria-label",
            cut.map(x => x.title).join(", "));
          more.addEventListener("pointerenter", (ev) => {
            if (ev.pointerType === "touch") return;
            this._nameCard(more, cut.map(x => x.title).join(" › "));
          });
          more.addEventListener("pointerleave", () => {
            if (this._tabCard) this._tabCardKill();
          });
          au.appendChild(more);
          return;
        }
        if (n === trail[trail.length - 1]) {
          const cur = document.createElement("span");
          cur.className = "note-crumb cur";
          cur.textContent = n.title;
          au.appendChild(cur);
        } else {
          const b = document.createElement("button");
          b.type = "button";
          b.className = "note-crumb";
          b.textContent = n.title;
          b.addEventListener("click", () => this._open(n.id, false));
          au.appendChild(b);
        }
      });
    }
    // a bundle's page is its records' own view — THE graph, one
    // law for every special kind: a literature bundle's papers
    // and a videos bundle's recordings ride the same rings,
    // brackets, camera and search, each kind speaking only its
    // own dialect inside the one implementation. Rows are the
    // fallback — the watchlist for a shelf with no recordings,
    // plain rows for a bundle with no bib-backed records.
    // Connections never re-list the records: they are the
    // page's content, not its connections
    // the page keeps whichever view the reader last chose — the
    // graph (the first mode, always) or the plain list — and
    // remembers it per bundle, so a tab round-trip lands where
    // the reader left it
    let head = "";
    const isBundle = !!(bm && bm.bundle && (node.kind === "note" || (kids || []).length));
    const modes = this._bundleModes ||
      (this._bundleModes = new Map());
    // which of its two views the bundle shows — the graph the
    // first mode, always; the reader's choice rides the modes
    // map and survives every round trip. The binding below
    // reads this flag: the rows' own search wires only when
    // the rows are the view
    this._bundleView = isBundle
      ? (modes.get(node.id) === "list" ? "list" : "graph")
      : null;
    if (isBundle && node.kind === "note") {
      // the shelf's two views: the cards (grid, the first mode)
      // and the tree — the rail's own outline, in the pane
      this._bundleView = null;
      const noteModes = this._notesMode || (this._notesMode = new Map());
      head = noteModes.get(node.id) === "tree"
        ? this._noteTree(node) : this._notesGrid(node, kids);
    } else if (isBundle) {
      const rows = node.kind === "video" ? this._videoList(kids)
        : kids.map(id => this._litRow(id)).join("");
      head = this._bundleView === "list"
        ? rows : (this._bundleGraph(node) || rows);
    }
    this._sections.innerHTML = head + this._connections(node, false);
    this._restoreFolds();
    // the view doors stand before the graph binds: the glass
    // joins them from above, and the bar parks between them
    if (isBundle && node.kind !== "note") this._mountDoors(node);
    if (isBundle && node.kind === "note") {
      this._mountNoteMode(node);
      this._noteThumbs();
    }
    this._bindLinks();
    // the shelf's tree may stand on this page too (a topic's
    // notes section): its carets fold in place wherever it is
    this._bindNoteTree();
    this._bindTruncatedNames();
    this._inner.scrollTop = 0;
  },

  /** the special pages' view doors: at the head's right, in
   *  the crown's own row language — the search glass and, at
   *  its right, the graph/list switch, side by side on the
   *  title's own line. The switch wears the icon of the view
   *  it OPENS (never the one that stands), and its hover card
   *  names that view. The mode is stored per bundle, so tab
   *  round-trips keep the reader's choice */
  _mountDoors(node) {
    const head = this.el.querySelector(".detail-head");
    if (!head) return;
    let doors = head.querySelector(".detail-doors");
    if (!doors) {
      doors = document.createElement("div");
      doors.className = "detail-doors";
      head.appendChild(doors);
    }
    // the head outlives the sections' re-render: the old switch
    // dies with its closure, or a stale twin would answer clicks
    // with the previous page's mode
    const old = doors.querySelector(".detail-view-toggle");
    if (old) old.remove();
    const modes = this._bundleModes || (this._bundleModes = new Map());
    const listNow = modes.get(node.id) === "list";
    // the glyph of the DESTINATION view
    const listIco = `<svg width="12" height="12" viewBox="0 0 12 12">` +
      `<circle cx="2.2" cy="2.9" r=".9" fill="currentColor"/>` +
      `<circle cx="2.2" cy="6" r=".9" fill="currentColor"/>` +
      `<circle cx="2.2" cy="9.1" r=".9" fill="currentColor"/>` +
      `<path d="M4.6 2.9h6M4.6 6h6M4.6 9.1h6" stroke="currentColor"` +
      ` stroke-width="1.4" stroke-linecap="round" fill="none"/></svg>`;
    // the graph glyph is the graph's own face, the way the
    // pane draws it for us: the bundle's core at the middle,
    // records as dots riding a ring around it, and spokes
    // reaching out — potential connections between them
    const graphIco = `<svg width="12" height="12" viewBox="0 0 12 12">` +
      `<circle cx="6" cy="6.1" r="4.2" fill="none" stroke="currentColor"` +
      ` stroke-opacity=".38"/>` +
      `<path d="M6 3.1V4.7M9 6.1H7.5" stroke="currentColor"` +
      ` stroke-width="1.1" stroke-linecap="round" fill="none"/>` +
      `<circle cx="6" cy="1.9" r="1.05" fill="currentColor"/>` +
      `<circle cx="10.1" cy="6.1" r="1.05" fill="currentColor"/>` +
      `<circle cx="6" cy="10.3" r="1.05" fill="currentColor"/>` +
      `<circle cx="1.9" cy="6.1" r="1.05" fill="currentColor"/>` +
      `<circle cx="6" cy="6.1" r="1.4" fill="currentColor"/></svg>`;
    const b = document.createElement("button");
    b.className = "nav-btn detail-view-toggle";
    b.setAttribute("aria-label", listNow ? "graph view" : "list view");
    b.innerHTML = listNow ? graphIco : listIco;
    b.addEventListener("click", () => {
      modes.set(node.id, listNow ? "graph" : "list");
      this._render(node);
    });
    // the hover card names the offered view, the house's own
    // card — never the platform's grey tooltip
    let card = null;
    const kill = () => { if (card) { card.remove(); card = null; } };
    b.addEventListener("pointerenter", (ev) => {
      if (ev.pointerType === "touch") return;
      kill();
      card = document.createElement("div");
      card.className = "lit-card";
      card.innerHTML = `<div class="lit-card-t">` +
        `${listNow ? "graph view" : "list view"}</div>` +
        `<div class="lit-card-s">the same records, ` +
        `${listNow ? "drawn as a graph" : "listed as rows"}</div>`;
      const pr = this.el.getBoundingClientRect();
      card.style.maxWidth =
        "min(280px, " + Math.max(60, pr.width - 8) + "px)";
      document.body.appendChild(card);
      const r = b.getBoundingClientRect();
      card.style.left =
        Math.max(pr.left + 4, r.right - card.offsetWidth) + "px";
      card.style.top = (r.bottom + 10) + "px";
    });
    b.addEventListener("pointerleave", kill);
    b.addEventListener("click", kill);
    doors.appendChild(b);
    // the doors always CLOSE the head row: the glass prepends
    // above, the bar parks before them, the phone wraps below
    head.appendChild(doors);
  },

  /** the shelf's own switch, at the head's right where every
   *  bundle keeps its view toggle: the glyph of the view it
   *  OPENS, the reader's choice kept per shelf */
  _mountNoteMode(node) {
    const head = this.el.querySelector(".detail-head");
    if (!head) return;
    let doors = head.querySelector(".detail-doors");
    if (!doors) {
      doors = document.createElement("div");
      doors.className = "detail-doors";
      head.appendChild(doors);
    }
    const old = doors.querySelector(".detail-note-toggle");
    if (old) old.remove();
    const modes = this._notesMode || (this._notesMode = new Map());
    const treeNow = modes.get(node.id) === "tree";
    const gridIco = `<svg width="12" height="12" viewBox="0 0 12 12">` +
      `<rect x="1.2" y="1.2" width="4" height="4" rx="1" fill="currentColor"/>` +
      `<rect x="6.8" y="1.2" width="4" height="4" rx="1" fill="currentColor"/>` +
      `<rect x="1.2" y="6.8" width="4" height="4" rx="1" fill="currentColor"/>` +
      `<rect x="6.8" y="6.8" width="4" height="4" rx="1" fill="currentColor"/>` +
      `</svg>`;
    const treeIco = `<svg width="12" height="12" viewBox="0 0 12 12">` +
      `<path d="M2.4 1.8v8.4M2.4 3.3h2.4M2.4 6.3h2.4M2.4 9.3h2.4"` +
      ` stroke="currentColor" stroke-width="1.1" stroke-linecap="round"` +
      ` fill="none"/>` +
      `<circle cx="6.6" cy="3.3" r="1.1" fill="currentColor"/>` +
      `<circle cx="6.6" cy="6.3" r="1.1" fill="currentColor"/>` +
      `<circle cx="6.6" cy="9.3" r="1.1" fill="currentColor"/></svg>`;
    const b = document.createElement("button");
    b.className = "nav-btn detail-view-toggle detail-note-toggle";
    b.setAttribute("aria-label", treeNow ? "grid view" : "tree view");
    b.innerHTML = treeNow ? gridIco : treeIco;
    b.addEventListener("click", () => {
      modes.set(node.id, treeNow ? "grid" : "tree");
      this._render(node);
    });
    let card = null;
    const kill = () => { if (card) { card.remove(); card = null; } };
    b.addEventListener("pointerenter", (ev) => {
      if (ev.pointerType === "touch") return;
      kill();
      card = document.createElement("div");
      card.className = "lit-card";
      card.innerHTML = `<div class="lit-card-t">` +
        `${treeNow ? "grid view" : "tree view"}</div>` +
        `<div class="lit-card-s">${treeNow
          ? "the shelf as page cards"
          : "the shelf as the rail's outline"}</div>`;
      const pr = this.el.getBoundingClientRect();
      card.style.maxWidth =
        "min(280px, " + Math.max(60, pr.width - 8) + "px)";
      document.body.appendChild(card);
      const r = b.getBoundingClientRect();
      card.style.left =
        Math.max(pr.left + 4, r.right - card.offsetWidth) + "px";
      card.style.top = (r.bottom + 10) + "px";
    });
    b.addEventListener("pointerleave", kill);
    b.addEventListener("click", kill);
    doors.appendChild(b);
  },

  /** the doors' own end: leaving a bundle's page — for a
   *  topic's, a record's, any other — lays the column down
   *  with everything it carries. The glass and the switch die
   *  with the doors, and the search bar dies with them: a
   *  query the reader walked away from never lingers on a
   *  page it cannot serve, open or not. The find chord hands
   *  back to the crown with the pane's own focus gone */
  _unmountDoors() {
    this._bundleView = null;
    this.litFindFocus = null;
    const d = this.el.querySelector(".detail-doors");
    if (d) d.remove();
    const bar = this.el.querySelector(".lit-find");
    if (bar) bar.remove();
  },

  /** a paper's tab: the real title from the bib entry, the
   *  authors underneath it, and below that the summary — the
   *  note's text when one exists, else the fetched abstract */
  _renderPaper(node) {
    this._shownId = node.id;
    const el = this.el;
    this._clearTitleTones();
    // a node page's special-page row never rides a record's tab,
    // and neither does the hover card that spoke for it
    const stale = el.querySelector(".title-badges");
    if (stale) stale.remove();
    this._tabCardKill();
    el.querySelector(".detail-title").textContent =
      node.paperTitle || node.title;
    this._mountPdfDownload(node, null);
    const au = el.querySelector(".detail-authors");
    const who = [];
    if (node.authors && node.authors.length)
      who.push(node.authors.join(", "));
    const venue = [node.venue, node.year].filter(Boolean).join(", ");
    if (venue) who.push(venue);
    au.textContent = who.join(" — ");
    au.hidden = !who.length;
    const abs = el.querySelector(".detail-summary");
    // the paper's abstract renders its markdown — fat, italic,
    // the math — the same language as every other surface
    abs.innerHTML = md(node.abstract);
    abs.hidden = !abs.textContent;
    let html = this._pdfFold(node);    // every paper page carries it
    html += this._connections(node, true);
    this._sections.innerHTML = html;
    this._restoreFolds();
    this._bindLinks();
    if (node.pdf)
      this._probePdf(node);            // a claimed source: ask
    else
      this._pdfUnavailable(node);      // none claimed at all
    this._inner.scrollTop = 0;
  },

  /** every bundle kind's tone comes off the pane title — a
   *  record's page (a paper's, a video's) carries no disc, so
   *  whichever bundle the tab stood on before, its mark dies
   *  with the turn */
  _clearTitleTones() {
    const t = this.el.querySelector(".detail-title");
    for (const k of kinds.bundles())
      t.classList.remove("t-" + k.tone);
  },

  /** a video's tab: the real title from the curation entry, the
   *  speaker and the platform underneath it, below that the
   *  note's own summary — and above it all the built-in player:
   *  a local file plays in reach's own frame, a platform link
   *  embeds the platform's player inside the pane */
  _renderVideo(node) {
    this._shownId = node.id;
    const el = this.el;
    this._clearTitleTones();
    const stale = el.querySelector(".title-badges");
    if (stale) stale.remove();
    this._tabCardKill();
    el.querySelector(".detail-title").textContent =
      node.videoTitle || node.title;
    this._mountVideoActions(node);
    const au = el.querySelector(".detail-authors");
    const who = [];
    if (node.speaker) who.push(node.speaker);
    const where = [node.platform, node.year].filter(Boolean)
      .join(", ");
    if (where) who.push(where);
    au.textContent = who.join(" — ");
    au.hidden = !who.length;
    const abs = el.querySelector(".detail-summary");
    // the note renders its markdown — its own heading already
    // named what the title says above, so the leading headings
    // drop, exactly the way the hover card's hint does
    const body = (node.docText || "")
      .replace(/^(?:#[^\n]*\n+)+/, "");
    abs.innerHTML = md(body);
    abs.hidden = !abs.textContent;
    let html = this._videoFrame(node);
    html += this._connections(node, true);
    this._sections.innerHTML = html;
    this._restoreFolds();
    this._bindLinks();
    this._inner.scrollTop = 0;
  },

  /** the built-in player: a local file is reach's own frame —
   *  a plain video element, the browser's controls, nothing
   *  between the reader and the film; a platform link embeds
   *  the platform's player (its controls are its own). Where
   *  neither can play in-app, the source link is the door */
  _videoFrame(node) {
    if (node.videoFile)
      return `<div class="video-frame">` +
        `<video class="video-el" controls preload="metadata"` +
        ` src="${esc(node.videoFile)}"></video></div>`;
    const u = node.url || "";
    let m = u.match(
      /(?:youtube\.com\/watch\?[^#]*v=|youtu\.be\/)([A-Za-z0-9_-]{6,})/);
    if (m)
      return `<div class="video-frame">` +
        `<iframe class="video-el" src="https://www.youtube.com/embed/` +
        `${esc(m[1])}" title="${esc(node.videoTitle || node.title)}"` +
        ` allow="fullscreen" allowfullscreen></iframe></div>`;
    m = u.match(/vimeo\.com\/(\d+)/);
    if (m)
      return `<div class="video-frame">` +
        `<iframe class="video-el" src="https://player.vimeo.com/video/` +
        `${esc(m[1])}" title="${esc(node.videoTitle || node.title)}"` +
        ` allow="fullscreen" allowfullscreen></iframe></div>`;
    if (u)
      return `<div class="video-frame video-none">` +
        `<a class="video-src" href="${esc(u)}"` +
        ` target="_blank" rel="noopener">watch the source ↗</a></div>`;
    return "";
  },

  /** a videos bundle's own page: the watchlist — the curated
   *  recordings as rows in curation order, each a door to its
   *  player page, riding the same link language the
   *  connections rows speak */
  _videoList(kids) {
    const { model } = this.ctx.getState();
    const rows = (kids || []).map(id => {
      const v = model.get(id);
      if (!v) return "";
      const who = [v.speaker, v.year].filter(Boolean).join(", ");
      // the video ink rides inline for the same reason: a tone
      // class here would stamp the clapperboard disc ::before
      // beside the plain dot
      const vink = this.ctx.app.registry.resolve("Theme").tokens()
        .kindColor("video").fill;
      return `<div class="video-row edge-link" data-id="${esc(id)}">` +
        `<span class="row-dot" style="background:${esc(vink)}"` +
        ` aria-hidden="true"></span>` +
        `<span class="video-row-name">${esc(v.videoTitle || v.title)}</span>` +
        (who ? `<span class="video-row-who">${esc(who)}</span>` : "") +
        `</div>`;
    }).join("");
    return rows ? `<div class="video-list">${rows}</div>` : "";
  },


  /* ---------------- notes ---------------- */

  _clearNoteThumbnails() {
    if (this._thumbKill) { this._thumbKill(); this._thumbKill = null; }
  },

  /** a note's second line: what it is and when it was made */
  _noteLabel(node) {
    const when = (node.noteDate || "").slice(0, 10);
    return ["GoodNotes", when].filter(Boolean).join(" · ");
  },

  /** Show the GoodNotes attachment and its read-only PDF preview. */
  _renderNote(node) {
    this._shownId = node.id;
    const el = this.el;
    this._clearTitleTones();
    const stale = el.querySelector(".title-badges");
    if (stale) stale.remove();
    this._tabCardKill();
    el.querySelector(".detail-title").textContent = node.title;
    this._mountNoteActions(node);
    const au = el.querySelector(".detail-authors");
    au.textContent = this._noteLabel(node);
    au.hidden = !au.textContent;
    // a sibling `<key>.md` is the notebook's summary, exactly as a
    // paper's note or a recording's is — the leading heading drops
    // because the title above already says it
    const abs = el.querySelector(".detail-summary");
    const body = (node.docText || "")
      .replace(/^(?:#[^\n]*\n+)+/, "");
    abs.innerHTML = md(body);
    abs.hidden = !abs.textContent;
    this._sections.innerHTML =
      `<div class="note-view"></div>` + this._connections(node, true);
    this._restoreFolds();
    this._bindLinks();
    this._inner.scrollTop = 0;
    this._mountNoteView(node, this._sections.querySelector(".note-view"));
  },

  /** a head button's hover card, the pane's own — never the
   *  platform's grey tooltip */
  _navCard(btn, title, sub) {
    let card = null;
    const kill = () => { if (card) { card.remove(); card = null; } };
    btn.addEventListener("pointerenter", (ev) => {
      if (ev.pointerType === "touch") return;
      kill();
      card = document.createElement("div");
      card.className = "lit-card";
      card.innerHTML = `<div class="lit-card-t">${esc(title)}</div>` +
        `<div class="lit-card-s">${esc(sub)}</div>`;
      const pr = this.el.getBoundingClientRect();
      card.style.maxWidth =
        "min(280px, " + Math.max(60, pr.width - 8) + "px)";
      document.body.appendChild(card);
      const r = btn.getBoundingClientRect();
      card.style.left =
        Math.max(pr.left + 4, r.right - card.offsetWidth) + "px";
      card.style.top = (r.bottom + 10) + "px";
    });
    btn.addEventListener("pointerleave", kill);
    btn.addEventListener("click", kill);
  },

  /** a video's own chrome at the head's right, in the one order
   *  every attachment page speaks: the source page (or the file
   *  itself) in a browser tab, then the file where there is one.
   *  A platform recording has nothing to download, so its icon
   *  stands greyed. */
  _mountVideoActions(node) {
    const head = this.el.querySelector(".detail-head");
    if (!head) return;
    let doors = head.querySelector(".detail-doors");
    if (!doors) {
      doors = document.createElement("div");
      doors.className = "detail-doors";
      head.appendChild(doors);
    }
    doors.querySelectorAll(".detail-video-action")
      .forEach(el => el.remove());
    const icon = (body) =>
      `<svg width="13" height="13" viewBox="0 0 12 12" fill="none"` +
      ` stroke="currentColor" stroke-width="1.25"` +
      ` stroke-linecap="round" stroke-linejoin="round">${body}</svg>`;
    const url = node.videoFile || node.url;
    if (url) {
      const a = document.createElement("a");
      a.className = "nav-btn detail-video-action detail-video-browser";
      a.href = url;
      a.target = "_blank";
      a.rel = "noopener";
      a.setAttribute("aria-label", "open in browser");
      a.innerHTML = icon(`<path d="M5 2.5H2.6a1.1 1.1 0 0 0-1.1 1.1v5.8` +
        `a1.1 1.1 0 0 0 1.1 1.1h5.8a1.1 1.1 0 0 0 1.1-1.1V7"/>` +
        `<path d="M7.2 2h2.8v2.8"/><path d="M10 2 5.6 6.4"/>`);
      this._navCard(a, "Browser", "open the video in your browser");
      doors.appendChild(a);
    }
    const ext = node.videoFile
      ? "." + node.videoFile.split(".").pop() : null;
    let dl;
    if (node.videoFile) {
      dl = document.createElement("a");
      dl.href = node.videoFile;
      dl.download = node.id.split("/").pop() + ext;
    } else {
      dl = document.createElement("span");
      dl.setAttribute("aria-disabled", "true");
    }
    dl.className = "nav-btn detail-video-action detail-video-download" +
      (node.videoFile ? "" : " is-disabled");
    dl.setAttribute("aria-label",
      node.videoFile ? "download video" : "no video file available");
    dl.innerHTML = icon(`<path d="M6 1.6v5.6M3.7 5 6 7.3 8.3 5"/>` +
      `<path d="M2.2 9.6h7.6"/>`);
    this._navCard(dl, "Download", node.videoFile
      ? `download the ${ext} file` : "no video file available");
    doors.appendChild(dl);
  },

  /** a paper's pdf, offered beside its browser door: greyed where
   *  nothing can be fetched, live the moment a url answers */
  _mountPdfDownload(node, url) {
    const head = this.el.querySelector(".detail-head");
    if (!head) return;
    let doors = head.querySelector(".detail-doors");
    if (!doors) {
      doors = document.createElement("div");
      doors.className = "detail-doors";
      head.appendChild(doors);
    }
    doors.querySelectorAll(".detail-pdf-download")
      .forEach(el => el.remove());
    let el;
    if (url) {
      el = document.createElement("a");
      el.href = url;
      el.download = node.id.split("/").pop() + ".pdf";
      if (!url.startsWith("/")) {
        el.target = "_blank";
        el.rel = "noopener";
      }
    } else {
      el = document.createElement("span");
      el.setAttribute("aria-disabled", "true");
    }
    el.className = "nav-btn detail-pdf-download" + (url ? "" : " is-disabled");
    el.setAttribute("aria-label", url ? "download pdf" : "no pdf available");
    el.innerHTML =
      `<svg width="13" height="13" viewBox="0 0 12 12" fill="none"` +
      ` stroke="currentColor" stroke-width="1.25"` +
      ` stroke-linecap="round" stroke-linejoin="round">` +
      `<path d="M6 1.6v5.6M3.7 5 6 7.3 8.3 5"/>` +
      `<path d="M2.2 9.6h7.6"/></svg>`;
    this._navCard(el, "Download",
      url ? "download the pdf file" : "no pdf available");
    // the download is the row's rightmost mark on every page
    doors.appendChild(el);
  },

  _mountPdfAction(url, title, sub) {
    if (!url) return;
    const head = this.el.querySelector(".detail-head");
    if (!head) return;
    let doors = head.querySelector(".detail-doors");
    if (!doors) {
      doors = document.createElement("div");
      doors.className = "detail-doors";
      head.appendChild(doors);
    }
    doors.querySelectorAll(".detail-pdf-browser").forEach(el => el.remove());
    const a = document.createElement("a");
    a.className = "nav-btn detail-pdf-browser";
    a.href = url;
    a.target = "_blank";
    a.rel = "noopener";
    a.setAttribute("aria-label", title.toLowerCase());
    a.innerHTML =
      `<svg width="13" height="13" viewBox="0 0 12 12" fill="none"` +
      ` stroke="currentColor" stroke-width="1.25"` +
      ` stroke-linecap="round" stroke-linejoin="round">` +
      `<path d="M5 2.5H2.6a1.1 1.1 0 0 0-1.1 1.1v5.8` +
      `a1.1 1.1 0 0 0 1.1 1.1h5.8a1.1 1.1 0 0 0 1.1-1.1V7"/>` +
      `<path d="M7.2 2h2.8v2.8"/><path d="M10 2 5.6 6.4"/></svg>`;
    this._navCard(a, title, sub);
    // the same order as every attachment page: browser, download
    const dl = doors.querySelector(".detail-pdf-download");
    if (dl) doors.insertBefore(a, dl);
    else doors.appendChild(a);
  },

  /** the notebook's own chrome at the head's right: the preview in
   *  a browser tab (the paper page's browser door) and the archive
   *  itself — quiet icons, no line of text */
  _mountNoteActions(node) {
    const head = this.el.querySelector(".detail-head");
    if (!head) return;
    let doors = head.querySelector(".detail-doors");
    if (!doors) {
      doors = document.createElement("div");
      doors.className = "detail-doors";
      head.appendChild(doors);
    }
    doors.querySelectorAll(".detail-note-action").forEach(el => el.remove());
    const icon = (body) =>
      `<svg width="13" height="13" viewBox="0 0 12 12" fill="none"` +
      ` stroke="currentColor" stroke-width="1.25"` +
      ` stroke-linecap="round" stroke-linejoin="round">${body}</svg>`;
    if (node.notePreview) {
      const b = document.createElement("a");
      b.className = "nav-btn detail-note-action detail-note-browser";
      b.href = node.notePreview;
      b.target = "_blank";
      b.rel = "noopener";
      b.setAttribute("aria-label", "open in browser");
      b.innerHTML = icon(`<path d="M5 2.5H2.6a1.1 1.1 0 0 0-1.1 1.1v5.8` +
        `a1.1 1.1 0 0 0 1.1 1.1h5.8a1.1 1.1 0 0 0 1.1-1.1V7"/>` +
        `<path d="M7.2 2h2.8v2.8"/><path d="M10 2 5.6 6.4"/>`);
      this._navCard(b, "Browser", "open the pdf in your browser");
      doors.appendChild(b);
    }
    const a = document.createElement("a");
    a.className = "nav-btn detail-note-action detail-note-download";
    a.href = node.noteFile;
    a.download = node.files?.[0] || "notebook.goodnotes";
    a.setAttribute("aria-label", "download .goodnotes");
    a.innerHTML = icon(`<path d="M6 1.6v5.6M3.7 5 6 7.3 8.3 5"/>` +
      `<path d="M2.2 9.6h7.6"/>`);
    this._navCard(a, "Download", "download the .goodnotes file");
    doors.appendChild(a);
  },

  _mountNoteView(node, slot) {
    if (!slot) return;
    if (!node.notePreview) {
      slot.innerHTML = `<p class="note-missing">No preview. Place a PDF ` +
        `exported from GoodNotes beside the notebook with the same base ` +
        `name.</p>`;
      return;
    }
    slot.innerHTML = `<div class="note-pdf">` +
      `<div class="note-pdf-inner pdf-frame"></div></div>`;
    const v = createPdfView(slot.querySelector(".note-pdf-inner"));
    this._foldView = v;
    v.load(node.notePreview);
    v.show(true);
  },

  /** A topic's attached notebooks, newest first. */
  _notesGrid(node, kids) {
    const { model } = this.ctx.getState();
    const items = (kids || []).map(id => model.get(id)).filter(Boolean);
    const folders = items.filter(n => n.noteFolder);
    const notes = items.filter(n => n.noteFile);
    if (!folders.length && !notes.length)
      return `<p class="note-missing">No GoodNotes attachments.</p>`;
    const hue = this.ctx.app.registry.resolve("Theme").tokens()
      .kindColor("note").fill;
    const dot = `<span class="row-dot" style="background:${esc(hue)}"` +
      ` aria-hidden="true"></span>`;
    const card = (id, inner, kind = "") =>
      `<div class="note-card${kind} edge-link"` +
      ` data-id="${esc(id).replace(/"/g, "&quot;")}"` +
      ` role="button" tabindex="0">${inner}</div>`;
    folders.sort((a, b) => a.title.localeCompare(b.title));
    notes.sort((a, b) =>
      (b.noteDate || "").localeCompare(a.noteDate || "")
      || a.title.localeCompare(b.title));
    const folderCards = folders.map(f => {
      const n = model.subtree(f.id).filter(id => {
        const child = model.get(id);
        return child && child.noteFile;
      }).length;
      return card(f.id,
        `<span class="note-folder-thumb" aria-hidden="true">` +
        `${NOTE_FOLDER_GLYPH}</span>` +
        `<span class="note-card-title">` +
        `<span class="note-card-name">${esc(f.title)}</span></span>` +
        `<span class="note-card-meta">${n
          ? n + (n === 1 ? " note" : " notes") : "Empty"}</span>`, " note-folder");
    }).join("");
    const noteCards = notes.map(n => card(n.id,
      `<span class="note-card-thumb${n.notePreview ? "" : " note-no-preview"}"` +
      `${n.notePreview ? ` data-file="${esc(n.notePreview)}"` : ""}>` +
      `${n.notePreview ? "" : NOTE_FILE_GLYPH}</span>` +
      `<span class="note-card-title">${dot}` +
      `<span class="note-card-name">${esc(n.title)}</span></span>` +
      `<span class="note-card-meta">` +
      `${esc(this._noteLabel(n))}</span>`)).join("");
    // the two sections fold like every other lowered section:
    // the pane's one fold law, its state kept per page
    const section = (heading, cards, cls = "") =>
      `<div class="detail-fold notes-fold">` +
      `<button class="detail-fold-head" aria-expanded="true">` +
      `<svg class="detail-fold-chv" width="9" height="9" viewBox="0 0 8 8">` +
      `<path d="M2 1l4 3-4 3" fill="none" stroke="currentColor"` +
      ` stroke-width="1.4"/></svg><span>${heading}</span></button>` +
      `<div class="detail-fold-body"><div>` +
      `<div class="notes-grid${cls}">${cards}</div></div></div></div>`;
    return (folderCards ? section("Folders", folderCards, " notes-folders") : "") +
      (noteCards ? section("Notes", noteCards) : "");
  },

  /** the shelf as the rail's own outline: folders open like the
   *  tree's rows, leaves carry the note kind's dot */
  _noteTreeInner(node) {
    const { model } = this.ctx.getState();
    const hue = this.ctx.app.registry.resolve("Theme").tokens()
      .kindColor("note").fill;
    const closed = this._noteTreeClosed ||
      (this._noteTreeClosed = new Set());
    // the shelf's order at every level: the folders, then the
    // notebooks newest first — the grid's own law, in the outline
    const kidsOf = (id) => {
      const all = model.children(id).map(k => model.get(k)).filter(c =>
        c && (c.noteFolder || c.noteFile));
      return all.filter(c => c.noteFolder)
        .sort((a, b) => a.title.localeCompare(b.title))
        .concat(all.filter(c => c.noteFile).sort((a, b) =>
          (b.noteDate || "").localeCompare(a.noteDate || "")
          || a.title.localeCompare(b.title)));
    };
    const rows = [];
    const walk = (n, depth) => {
      const folder = !!n.noteFolder;
      const kids = folder ? kidsOf(n.id) : [];
      const open = folder && kids.length > 0 && !closed.has(n.id);
      const attr = esc(n.id).replace(/"/g, "&quot;");
      rows.push(
        `<div class="tree-row${folder && kids.length ? "" : " leaf"}"` +
        ` data-id="${attr}" style="--d:${depth}">` +
        (kids.length ? `<button class="tree-tw${open ? " open" : ""}"` +
          ` tabindex="-1" aria-label="fold" data-tw="${attr}">` +
          `&#9656;</button>` : "") +
        (folder ? "" : `<span class="tree-dot"` +
          ` style="background:${esc(hue)}" aria-hidden="true"></span>`) +
        `<span class="tree-name">${esc(n.title)}</span></div>`);
      if (open) kids.forEach(k => walk(k, depth + 1));
    };
    kidsOf(node.id).forEach(n => walk(n, 0));
    return rows.join("") ||
      `<p class="note-missing">No GoodNotes attachments.</p>`;
  },

  _noteTree(node) {
    return `<div class="notes-tree" data-owner="${esc(node.id)}">` +
      `${this._noteTreeInner(node)}</div>`;
  },

  /** the shelf-to-folder path of a notes folder, oldest first:
   *  the shelf node, its folders, and the folder itself */
  _noteTrail(node) {
    const { model } = this.ctx.getState();
    const trail = [];
    let cur = node;
    for (let i = 0; cur && i < 64; i++) {
      trail.unshift(cur);
      if (kinds.bundleOf(cur.id)) break;
      cur = model.get(model.parent(cur.id));
    }
    return trail;
  },

  /** a shelf name cut by its ellipsis speaks its whole self on
   *  hover, in the pane's own name card — never the platform's
   *  grey tooltip */
  _bindTruncatedNames() {
    this._sections
      .querySelectorAll(".note-card-name, .notes-tree .tree-name")
      .forEach(el => {
        el.addEventListener("pointerenter", (ev) => {
          if (ev.pointerType === "touch") return;
          if (el.scrollWidth <= el.clientWidth + 1) return;
          this._nameCard(el, el.textContent || "");
        });
        el.addEventListener("pointerleave", () => {
          if (this._tabCard) this._tabCardKill();
        });
      });
  },

  /** the tree's own clicks: a row opens, its caret only folds.
   *  The wrapper names its shelf, so the same tree folds in the
   *  shelf's own page and in a topic's notes section alike */
  _bindNoteTree() {
    const tree = this._sections.querySelector(".notes-tree");
    if (!tree) return;
    const owner = () => {
      const { model } = this.ctx.getState();
      return model.get(tree.dataset.owner);
    };
    const bind = () => {
      tree.querySelectorAll(".tree-row").forEach(row => {
        if (row.dataset.bound) return;
        row.dataset.bound = "1";
        row.addEventListener("click", () =>
          this._open(row.dataset.id, false));
      });
      tree.querySelectorAll(".tree-tw").forEach(btn => {
        if (btn.dataset.bound) return;
        btn.dataset.bound = "1";
        btn.addEventListener("click", (ev) => {
          ev.stopPropagation();
          const id = btn.dataset.tw;
          const closed = this._noteTreeClosed ||
            (this._noteTreeClosed = new Set());
          if (closed.has(id)) closed.delete(id);
          else closed.add(id);
          const top = this._inner.scrollTop;
          const n = owner();
          if (n) tree.innerHTML = this._noteTreeInner(n);
          bind();
          this._inner.scrollTop = top;
        });
      });
    };
    bind();
  },

  /** Render the first PDF page as a preview when its card comes into view. */
  _noteThumbs() {
    this._clearNoteThumbnails();
    const cards = [...this._sections
      .querySelectorAll(".note-card-thumb[data-file]")];
    if (!cards.length) return;
    const show = (el, url) => {
      if (!url || !el.isConnected) return;
      el.innerHTML = `<img class="note-card-img" src="${url}"` +
        ` alt="">`;
    };
    const paintThumb = async (el) => {
      if (el.dataset.busy) return;
      el.dataset.busy = "1";
      try {
        show(el, await pdfThumb(el.dataset.file, 420));
      } catch (e) { /* unavailable preview */ }
    };
    // the shelf may stand taller than the pane: render what is
    // in reach first, the rest as it scrolls close
    if (!("IntersectionObserver" in window)) {
      cards.forEach(paintThumb);
      return;
    }
    const io = new IntersectionObserver((rows) => {
      for (const row of rows) {
        if (!row.isIntersecting) continue;
        io.unobserve(row.target);
        paintThumb(row.target);
      }
    }, { root: this._inner || null, rootMargin: "360px 0px" });
    cards.forEach(el => io.observe(el));
    this._thumbKill = () => io.disconnect();
  },

  /** the pdf dropdown under the abstract: mounted greyed while
   *  the server is asked whether the paper is servable — a real
   *  viewer (and the way out to the browser) only appears on a
   *  200; a 404 greys it out with 'no pdf available', never a
   *  broken viewer */
  _pdfFold(node) {
    return `<div class="detail-fold pdf-wait">` +
      `<button class="detail-fold-head" aria-expanded="false">` +
      `<svg class="detail-fold-chv" width="9" height="9"` +
      ` viewBox="0 0 8 8"><path d="M2 1l4 3-4 3" fill="none"` +
      ` stroke="currentColor" stroke-width="1.4"/></svg>` +
      `<span>pdf</span></button>` +
      `<div class="detail-fold-body"><div class="pdf-slot"></div>` +
      `</div></div>`;
  },

  /** where a paper's pdf can be read: reach's own server route
   *  first (local files, cached arXiv copies); where that route
   *  does not exist, as on a static host, arXiv itself, which
   *  lets browsers fetch its pdfs from any site. Resolved once
   *  per paper; null when neither has it */
  _pdfSource(node) {
    this._pdfSrc = this._pdfSrc || new Map();
    if (this._pdfSrc.has(node.id)) return this._pdfSrc.get(node.id);
    const local = "pdf/" + encodeURIComponent(node.id);
    const remote = node.arxiv
      ? "https://arxiv.org/pdf/" + encodeURIComponent(node.arxiv) : null;
    const src = fetch(local, { method: "HEAD" })
      .then(r => (r.ok ? local : remote), () => remote);
    this._pdfSrc.set(node.id, src);
    return src;
  },

  _probePdf(node) {
    this._pdfSource(node)
      .then(url => {
        const fold = this._sections.querySelector(".pdf-wait");
        if (!fold || this._shownId !== node.id) return;
        if (!url)
          return this._pdfUnavailable(node);
        fold.classList.remove("pdf-wait");
        this._mountPdfDownload(node, url);
        this._mountPdfAction(url, "Browser", "open the pdf in your browser");
        // the in-app reader: zoom + text search, no iframe
        const slot = fold.querySelector(".pdf-slot");
        slot.innerHTML = `<div class="pdf-frame"></div>`;
        this._foldView = createPdfView(slot.firstChild);
        this._foldView.load(url);
        // it may still be hidden inside a closed fold — the
        // fold toggle tells it when it is on screen
        this._foldView.show(fold.classList.contains("open"));
      })
      .catch(() => this._pdfUnavailable(node));
  },

  /** grey the dropdown out with its reason — a paper with no
   *  claimed source lands here directly, a failed probe here
   *  after the ask */
  _pdfUnavailable(node) {
    const fold = this._sections.querySelector(".pdf-wait");
    if (!fold || this._shownId !== node.id) return;
    fold.classList.remove("pdf-wait");
    fold.classList.add("pdf-none");
    const note = document.createElement("span");
    note.className = "pdf-none-note";
    note.textContent = "— no pdf available";
    const head = fold.querySelector(".detail-fold-head");
    head.appendChild(note);
    this._mountPdfDownload(node, null);
    // the pdf can't be read here, but the paper still has a home:
    // its page at the publisher, or its DOI
    if (node.link)
      this._mountPdfAction(node.link, "Browser",
        "open the paper's page in your browser");
  },

  /** the previous render's reader is gone with its dom —
   *  tell it to stop observing before it's wiped */
  _killPdfViews() {
    if (this._foldView) { this._foldView.destroy(); this._foldView = null; }
  },

  /** a record row in a special fold: literature's voice — the
   *  green dot and the paper's own title. The one row language
   *  every literature fold speaks: the topic page's fold, the
   *  bundle page's plain rows, a paper's citations */
  _litRow(id) {
    const n = this.ctx.getState().model.get(id);
    // the kind's own registry ink, inline — NEVER a t-lit/t-vid
    // tone class: those classes paint the baked icon disc as
    // ::before on any element, so the row wore the plain dot AND
    // the disc (two marks, one with the book inside)
    const ink = this.ctx.app.registry.resolve("Theme").tokens()
      .kindColor("literature").fill;
    return `<div class="edge-row lit-row">` +
      `<span class="row-dot" style="background:${esc(ink)}"` +
      ` aria-hidden="true"></span>` +
      `<span class="edge-link" data-id="${id}">` +
      `${n ? (n.paperTitle || n.title) : id}</span></div>`;
  },

  /** connections html: a node's special bundles fold away into
   *  their own dropdowns, one fold per kind — a bundle never
   *  appears itself, its records are the entries — every
   *  special kind the same law: papers in the literature fold,
   *  recordings in the videos fold. On a topic page the folds
   *  stand beneath the connections, closed per default — the
   *  node's own content leads, the special shelves wait at
   *  the end — and in the color wheel's order, the same law
   *  the crown dots and the title doors ride. A record reached
   *  directly (a cite) is its own entry, and a record's own
   *  citations lead its page, open, as its content. A bundle's
   *  own parent and records never ride here: they are its
   *  page's frame, not connections */
  _connections(node, excludeParent) {
    const { model } = this.ctx.getState();
    // the world's door: a world is a closed graph, and every
    // edge to a node outside it is FORGOTTEN — never a row,
    // never a link, never a page. The hub's own parent falls
    // here too: in its world a node has no above
    const inW = (id) => this.ctx.app.inWorld(id);
    const outs = model.incident(node.id).filter(e => e.from === node.id);
    const ins = model.incident(node.id).filter(e => e.to === node.id);
    // the page node's own special kind, if any — the
    // registry's word, never a name
    const ownKm = kinds.get(node.kind);
    const bundle = !!(ownKm && ownKm.bundle) &&
      (model.children(node.id) || []).length > 0;
    // a page of a special kind — a shelf, a folder, a notebook —
    // hangs from its owner the way a record hangs from its
    // bundle: membership, never a connection. The registry's own
    // word, so every special kind gets it without being named
    const specialPage = !!(ownKm && ownKm.bundle);
    // the special edges, grouped by the kind they reach: one
    // fold per kind, its records the entries
    const special = new Map(), rest = [];
    for (const [e, dir] of [...outs.map(e => [e, "out"]),
                            ...ins.map(e => [e, "in"])]) {
      const oid = dir === "out" ? e.to : e.from;
      // a record's own bundle is its shelf, not a connection;
      // a bundle's parent is its core — the node its records
      // orbit — not a connection either
      if ((excludeParent || bundle || specialPage) && oid === node.parent)
        continue;
      // a bundle's own records are its page's content — the
      // citation graph, the watchlist — never a fold of rows
      if (bundle && model.parent(oid) === node.id) continue;
      if (!inW(oid)) continue;   // outside the world: forgotten
      const other = model.get(oid);
      const km = other && kinds.get(other.kind);
      // a special bundle is a shelf, never a connection: its
      // owner lists it under its kind's own name
      if (km && km.bundle) {
        if (!special.has(km.name)) special.set(km.name, []);
        special.get(km.name).push([e, dir]);
      } else rest.push([e, dir]);
    }
    // the records a kind's fold lists: the reached bundle's
    // kids (the bundle itself never appears), or the record
    // the edge names directly
    const entries = (kind) => {
      const seen = new Set(), ids = [];
      for (const [e, dir] of special.get(kind)) {
        const oid = dir === "out" ? e.to : e.from;
        const kids = model.children(oid);
        for (const id of (kids && kids.length) ? kids : [oid])
          if (!seen.has(id)) { seen.add(id); ids.push(id); }
      }
      return ids;
    };
    const fold = (label, rows) =>
      `<div class="detail-fold"><button class="detail-fold-head"` +
      ` aria-expanded="false"><svg class="detail-fold-chv" width="9"` +
      ` height="9" viewBox="0 0 8 8"><path d="M2 1l4 3-4 3"` +
      ` fill="none" stroke="currentColor" stroke-width="1.4"/></svg>` +
      `<span>${label}</span></button>` +
      `<div class="detail-fold-body"><div>${rows}</div></div></div>`;
    // a record's citations speak under that name; every other
    // fold wears its own kind's label
    const label = (km) =>
      node.kind === km.name && !bundle ? "citations"
        : km.label.toLowerCase();
    // each kind's rows speak the kind's own row language — the
    // tone is the registry's presentation hook, the same key
    // the CSS discs ride
    // each special kind's section is its own page's view: rows
    // for literature and videos, the shelf's tree for notes
    const rowsOf = {
      lit: (ids) => ids.map(id => this._litRow(id)).join(""),
      vid: (ids) => this._videoList(ids),
      note: (ids, reached) => reached.map(id => {
        const n = model.get(id);
        const shelf = n && (n.noteFolder || (model.children(id) || []).length);
        return shelf ? this._noteTree(n) : "";
      }).join(""),
    };
    // the nodes a kind's edges actually reach (the bundle itself)
    const reachedOf = (kind) => (special.get(kind) || [])
      .map(([e, dir]) => dir === "out" ? e.to : e.from);
    // the folds stand in the color wheel's order — the same
    // law every row of special kinds rides
    const T = this.ctx.app.registry.resolve("Theme").tokens();
    const order = [...special.keys()].sort((a, b) => {
      const [ha, la] = hueKey(T.kindColor(a).fill);
      const [hb, lb] = hueKey(T.kindColor(b).fill);
      return ha - hb || la - lb;
    });
    let specialHtml = "";
    for (const kind of order) {
      const ids = entries(kind);
      if (!ids.length) continue;
      const km = kinds.get(kind);
      specialHtml += fold(label(km),
        (rowsOf[km.tone] || rowsOf.lit)(ids, reachedOf(kind)));
    }
    // a RECORD's page leads with its own citations — they are
    // its content, and open per default; a topic page leads
    // with its own connections, and the special shelves wait
    // at the end, beneath them, closed per default
    const restHtml = rest.length
      ? fold("connections", this._connViz(rest, node.id)) : "";
    return excludeParent ? specialHtml + restHtml
      : restHtml + specialHtml;
  },

  /** a bundle's records as a SUBGRAPH, one implementation for
   *  every bundle kind — a literature bundle's papers, a
   *  videos bundle's recordings — grouped by what the records
   *  are ABOUT: the author's own bib keywords on a paper, the
   *  speaker on a recording — the channel's name, the artist
   *  (sharpest, weight 4) — then the titles (the claim, 2),
   *  plus the id's own slug (the identity, 2), tf-idf scored
   *  inside the bundle, so terms rare among THESE records weigh
   *  most. A record without a claim — a hand-added recording
   *  with no speaker and no shared title term — simply rides
   *  ungrouped; nothing is ever invented.
   *  Each group rides the rings as a run: its keyword hangs
   *  inside the head of a bracket spanning its records — the
   *  cluster structure, drawn, in the kind's own ink — with the
   *  records in year order; the runs flow around the node the
   *  bundle belongs to — drawn as its chip in the middle, the
   *  bundle's one connection — in one continuous spiral,
   *  ORDERED by topic affinity — related topics sit together —
   *  and a dotted strand ties each topic to its closest
   *  relative whenever the feeling is mutual, or when the
   *  spiral pulled a strongly related pair apart. Citations run
   *  dashed on top, wherever they land — statements, the canvas
   *  grammar — citer -> cited, an arrowhead at the cited dot.
   *  Hovering a keyword greys everything but its run — the
   *  canvas's ghost, with its timing. Every width is measured
   *  with the real fonts. */
  _bundleGraph(node) {
    const { model } = this.ctx.getState();
    // the bundle's records: bib-backed papers for literature,
    // crawled recordings for videos — the author's own .md
    // notes stay in the rows, out of the graph, either way
    const vid = node.kind === "video";
    const papers = (model.children(node.id) || []).filter(p => {
      const n = model.get(p);
      return n && (vid
        ? (n.videoTitle || n.speaker || n.url)
        : (n.paperTitle || n.pdf));
    });
    if (!papers.length) return "";
    const inside = new Set(papers);
    // the bundle's cross-citations (each edge lives at both
    // endpoints' incident lists — keep one copy)
    const seenE = new Set(), cites = [];
    for (const p of papers)
      for (const e of model.incident(p)) {
        if (e.type !== "cites" || !inside.has(e.from) ||
            !inside.has(e.to) || e.from === e.to) continue;
        const k = e.from + ">" + e.to;
        if (!seenE.has(k)) { seenE.add(k); cites.push([e.from, e.to]); }
      }
    // real-font measurement for true fits
    const css = getComputedStyle(document.documentElement);
    const mctx = document.createElement("canvas").getContext("2d");
    const ui = css.getPropertyValue("--ui") || "sans-serif";
    // the paper labels speak in the node-name font — the
    // shared token — and their measures must speak it too
    const nodeFace =
      css.getPropertyValue("--node-face") || "Georgia, serif";
    const nodeW =
      parseInt(css.getPropertyValue("--node-weight")) || 700;
    const yearOf = (p) => {
      const y = model.get(p).year;
      if (y) return +y;
      const m = p.split("/").pop().match(/[12]\d{3}/);
      return m ? +m[0] : 9999;
    };
    // ---- grouping: what the papers are about ----
    const STOP = new Set(("a an the of for and or to in on with " +
      "without via under over between within by from as at is are " +
      "be been we us our show shows showing that this these those " +
      "it its their there then than can could may might will would " +
      "shall should not no nor also using used use uses based both " +
      "each other more most such some any how what which who whom " +
      "when where while during through into onto about across per " +
      "but if thus hence however moreover furthermore finally " +
      "first second third new novel metadata provenance rebuild " +
      "fetched fetch litnote establishes companion verbatim " +
      "recorded placeholder captured far significant add yes them " +
      "part name typically descriptively nearly effort exist " +
      "needed title description wave analysis example study " +
      "approach framework survey overview introduction problem " +
      "result").split(" "));
    const fold = (w) => w.length > 3 && w.endsWith("s") &&
      !w.endsWith("ss") ? w.slice(0, -1) : w;
    // a recorded name beats a placeholder; placeholder marks
    // themselves never reach the terms. A recording's titles
    // carry their own placeholder cruft — the series marker
    // ("| Chapter 14, Essence of linear algebra", a lecture's
    // leading number) — scrubbed here the same way: the
    // channel keyword carries the series, the label keeps the
    // episode's own name
    const scrub = (t) => {
      const m = (t || "").match(/recorded as\s+"([^"]*)"/);
      if (m) return m[1];
      let s = (t || "").replace(/\[[^\]]*\]/g, " ")
        .replace(/\([^)]*(recorded|captured)[^)]*\)/gi, " ");
      if (vid) s = s
        .replace(/\s*[|·]\s*(?:chapter|part|episode)\s+\d+\s*,.*$/i, "")
        .replace(/^\s*(?:chapter|part|episode)\s+\d+\s*,\s*/i, "")
        .replace(/^\s*\d+[.:]\s*/, "")
        .replace(/\s*\.\s*$/, "").trim();
      return s;
    };
    // a record's name: a paper's bib title, a recording's own
    // title — one accessor for both dialects
    const titleOf = (n) => n.paperTitle || n.videoTitle || n.title;
    // the id's own slug is the paper's identity (author-year-slug
    // shape): its terms speak when the title is a placeholder
    const slug = (p) => p.split("/").pop().replace(/\.md$/, "")
      .split("-").filter(t => t && !/^[12]\d{3}$/.test(t));
    const words = (s) => (s.toLowerCase()
      .replace(/\$|\\[a-zA-Z]+|[{}_%*]/g, " ")
      .match(/[a-z][a-z-]{2,}/g) || [])
      .map(w => w.replace(/-+$/, ""))
      // the stop check covers the folded form too — a generic
      // plural ("examples") must not slip through as its stem
      .filter(w => !STOP.has(w) && !STOP.has(fold(w))).map(fold);
    const docs = new Map();          // paper -> term counts
    const titleW = new Map();        // paper -> its TITLE terms
    const kwPh = new Map();          // paper -> author keyword phrases
    for (const p of papers) {
      const n = model.get(p);
      const tw = words(scrub(titleOf(n)));
      titleW.set(p, tw.length >= 2 ? new Set(tw) : new Set());
      // the claimed keyword phrases: the author's own words on
      // a paper — and on a recording, its voice. The speaker
      // is the channel's name, the one keyword a crawled entry
      // always carries: recordings from the same channel group
      // under it, exactly the way shared bib keywords group
      // papers. A hand-added recording without one claims
      // nothing, and rides ungrouped
      const ph = (vid ? (n.speaker ? [n.speaker] : [])
        : (n.keywords || []))
        .map(k => k.toLowerCase().trim()).filter(Boolean);
      kwPh.set(p, ph);
      const tf = new Map();
      const bump = (w, k) => tf.set(w, (tf.get(w) || 0) + k);
      // the author's own keywords are the sharpest claim, then
      // the title; a placeholder title defers to the slug.
      // Abstracts were measured too noisy for the vectors —
      // they merged papers over boilerplate, not topics
      for (const k of ph) for (const w of words(k)) bump(w, 4);
      if (tw.length >= 2) for (const w of tw) bump(w, 2);
      for (const w of slug(p)) bump(w, 2);
      docs.set(p, tf);
    }
    const N = papers.length;
    const df = new Map();
    for (const [, tf] of docs)
      for (const w of tf.keys()) df.set(w, (df.get(w) || 0) + 1);
    const idf = (w) => Math.log(1 + N / (df.get(w) || 1));
    const vec = new Map();
    for (const [p, tf] of docs) {
      const v = new Map(); let n2 = 0;
      for (const [w, c] of tf) {
        const x = (1 + Math.log(c)) * idf(w);
        v.set(w, x); n2 += x * x;
      }
      vec.set(p, { v, n: Math.sqrt(n2) });
    }
    const simCache = new Map();
    const sim = (a, b) => {
      const k = a + "|" + b;
      if (simCache.has(k)) return simCache.get(k);
      const A = vec.get(a), B = vec.get(b);
      let s = 0;
      if (A.n && B.n) {
        const [sm, bg] = A.v.size <= B.v.size ? [A, B] : [B, A];
        for (const [w, x] of sm.v) {
          const y = bg.v.get(w); if (y) s += x * y;
        }
        s /= A.n * B.n;
      }
      simCache.set(k, s);
      return s;
    };
    // complete-link merge on cosine similarity: every paper in a
    // group resembles every other — no drifting chains
    const TAU = 0.08;
    let cl = papers.map(p => [p]);
    for (;;) {
      let bi = -1, bj = -1, bs = TAU;
      for (let i = 0; i < cl.length; i++)
        for (let j = i + 1; j < cl.length; j++) {
          let s = 1;
          for (const a of cl[i]) for (const b of cl[j])
            s = Math.min(s, sim(a, b));
          if (s > bs) { bs = s; bi = i; bj = j; }
        }
      if (bi < 0) break;
      cl[bi] = cl[bi].concat(cl[bj]);
      cl.splice(bj, 1);
    }
    // a group is named by its most characteristic term: common
    // inside the group, rare across the bundle. The author's
    // own keywords come first — when the group shares one, it
    // beats anything we could derive — then title terms; the
    // slug is identity, not topic
    const name = (ps) => {
      const ph = new Map();
      for (const p of ps)
        for (const k of kwPh.get(p) || []) {
          const ws = words(k);
          if (!ws.length) continue;
          const e = ph.get(k) || { k: 0, sc: 0 };
          e.k++; e.sc += ws.reduce((a, w) => a + idf(w), 0) / ws.length;
          ph.set(k, e);
        }
      let best = "", bw = -1;
      for (const [k, e] of ph) {
        if (e.k < 2 && ps.length >= 2) continue;
        const sc = (e.k / ps.length) * (e.sc / e.k);
        if (sc > bw) { bw = sc; best = k; }
      }
      if (best) return best;
      const cnt = new Map();
      for (const p of ps)
        for (const w of titleW.get(p))
          cnt.set(w, (cnt.get(w) || 0) + 1);
      bw = -1;
      for (const [w, k] of cnt) {
        const sc = (k / ps.length) * idf(w);
        if (sc > bw) { bw = sc; best = w; }
      }
      if (best) return best;
      // no shared title term: the group's slugs speak instead
      let fb = "", fw = -1;
      for (const p of ps)
        for (const w of slug(p)) {
          const sc = idf(w) || 0;
          if (sc > fw) { fw = sc; fb = w; }
        }
      return fb || (vid ? "videos" : "papers");
    };
    const groups = cl.filter(c => c.length >= 2)
      .map(c => ({ ps: c.slice()
        .sort((a, b) => yearOf(a) - yearOf(b) || (a < b ? -1 : 1)),
        kw: name(c) }))
      .sort((a, b) => b.ps.length - a.ps.length ||
        (a.kw < b.kw ? -1 : 1));
    const singles = cl.filter(c => c.length === 1).map(c => c[0])
      .sort((a, b) => yearOf(a) - yearOf(b) || (a < b ? -1 : 1));
    // ---- topics have relatives: the average resemblance
    // between the groups' papers. The runs ride the spiral
    // ordered by it — related topics sit together — and each
    // topic's closest relative, when the spiral keeps them
    // apart, is tied to it by a dotted strand
    const aff = (g, h) => {
      let s = 0;
      for (const a of g.ps) for (const b of h.ps) s += sim(a, b);
      return s / (g.ps.length * h.ps.length);
    };
    const chain = [];
    if (groups.length) {
      chain.push(groups[0]);
      const pool = groups.slice(1);
      while (pool.length) {
        const cur = chain[chain.length - 1];
        pool.sort((x, y) => aff(cur, y) - aff(cur, x) ||
          y.ps.length - x.ps.length || (x.kw < y.kw ? -1 : 1));
        chain.push(pool.shift());
      }
    }
    const posIn = new Map(chain.map((g, i) => [g, i]));
    const rel = [];
    {
      // each topic's closest relative earns a strand whenever
      // the feeling is mutual — or when the spiral pulled a
      // strongly related pair apart. No absolute bar: a
      // homogeneous bundle speaks softly throughout, its
      // strongest pairs still deserve their strands
      const bf = new Map(), bA = new Map();
      for (const g of chain) {
        let f = null, s = 0;
        for (const h of chain) {
          if (h === g) continue;
          const A = aff(g, h);
          if (A > s) { s = A; f = h; }
        }
        if (f) { bf.set(g, f); bA.set(g, s); }
      }
      let maxA = 0;
      for (const s of bA.values()) if (s > maxA) maxA = s;
      const seen = new Set();
      for (const g of bf.keys()) {
        const f = bf.get(g), A = bA.get(g);
        const mutual = bf.get(f) === g;
        const adjacent = Math.abs(posIn.get(g) - posIn.get(f)) <= 1;
        if (!(mutual || (!adjacent && A > .5 * maxA))) continue;
        const key = g.kw < f.kw ? g.kw + "|" + f.kw
          : f.kw + "|" + g.kw;
        if (seen.has(key)) continue;
        seen.add(key);
        rel.push([g, f]);
      }
    }
    // ---- the run: groups as inline section headers, their
    // papers in year order behind them, singletons trailing ----
    mctx.font = `${nodeW} ${LIT_FS}px ${nodeFace}`;
    // each paper's label: the opening of its title, cut to fit
    const TITLE_W = 136;
    const wordsOf = new Map();       // paper -> its full scrubbed
                                     // words: the zoom reveals them
    const shortTitle = (p) => {
      // the cut is measured in the label's own font, EVERY time
      // — the slot sized from this string must be the string
      // that renders (an ambient font here once cut a label one
      // word earlier than the slot it was measured for)
      mctx.font = `${nodeW} ${LIT_FS}px ${nodeFace}`;
      const n = model.get(p);
      const ws = scrub(titleOf(n))
        .replace(/\$|\\[a-zA-Z]+|[{}_%]/g, " ").trim()
        .split(/\s+/).filter(w => w && !/^(a|an|the)$/i.test(w));
      wordsOf.set(p, ws);
      let s = "";
      for (const w of ws) {
        const t = s ? s + " " + w : w;
        if (s && mctx.measureText(t).width > TITLE_W) return s + " …";
        s = t;
      }
      if (!s) s = slug(p).join(" ") || p.split("/").pop();
      return s;
    };
    const LW = new Map();
    for (const p of papers)
      LW.set(p, Math.max(30, mctx.measureText(shortTitle(p)).width + 4));
    mctx.font = `600 11px ${ui}`;
    const KW_GAP = 44;               // a section break before each
    const kwW = new Map();            // keyword
    for (const g of groups)
      kwW.set(g, Math.max(30, mctx.measureText(g.kw).width + 4));
    const GAP = 20;
    const seq = [];
    for (const g of chain) {
      seq.push({ g, w: kwW.get(g) + KW_GAP });
      for (const p of g.ps) seq.push({ p, w: LW.get(p) });
    }
    for (const p of singles) seq.push({ p, w: LW.get(p) });
    // the spiral: rings fill from the west clockwise, each one
    // CLOSING its circle — its seam meets the next ring's start,
    // the chain stepping outward at the west. Breathes with
    // air: the rings stand wide apart and the gaps are real,
    // the camera (below) closes in for the reading
    const R0 = 165, DR = 80, CAP = 2 * Math.PI - .12;
    const ringsIt = [];
    {
      let cur = [], rr = R0, used = 0;
      for (const it of seq) {
        const w = (it.w + GAP) / rr;
        if (cur.length && used + w > CAP) {
          ringsIt.push({ items: cur, r: rr });
          cur = []; rr += DR; used = 0;
        }
        cur.push(it);
        used += (it.w + GAP) / rr;
      }
      if (cur.length) ringsIt.push({ items: cur, r: rr });
    }
    const ang = new Map(), rad = new Map();
    // a bundle of bare records — no groups to head them — keeps
    // the CLOCK: the records stand at the clock's own marks,
    // counted from the TOP. One record rides the top itself,
    // two stand top and bottom, three take the triangle — the
    // reading order a scanning eye expects, never a lone
    // record parked sideways at the old west seam. With
    // groups, or past a single ring, the spiral keeps its own
    // law exactly: the chain steps outward at the west
    const bare = !groups.length && ringsIt.length === 1;
    for (const ring of ringsIt) {
      const n = ring.items.length;
      if (bare) {
        ring.items.forEach((it, i) => {
          ang.set(it.p || it.g, i * 2 * Math.PI / n);
          rad.set(it.p || it.g, ring.r);
        });
        continue;
      }
      // close the ring: the packing's leftover wedge spreads
      // into the gaps, so every ring completes its circle — no
      // corridor opens where the rings "don't go through". The
      // seam of each ring meets the next ring's start at the
      // west, the chain stepping outward there. The spread can
      // only widen gaps, never tighten them: the packing's CAP
      // keeps the base GAP a floor
      const packed = ring.items.reduce(
        (s, it) => s + (it.w + GAP) / ring.r, 0);
      const slack = n ? (2 * Math.PI - packed) / n : 0;
      let a = -Math.PI / 2;
      for (const it of ring.items) {
        const w = (it.w + GAP) / ring.r + slack;
        ang.set(it.p || it.g, a + w / 2);
        rad.set(it.p || it.g, ring.r);
        a += w;
      }
    }
    const pol = (a, r) => [r * Math.sin(a), -r * Math.cos(a)];
    const pos = (k) => pol(ang.get(k), rad.get(k));
    // each group's territory: a green bracket riding just inside
    // the ring, from its keyword to its last paper — the cluster
    // structure, drawn. A run that wraps the spiral continues on
    // the next ring; ungrouped papers claim no bracket
    const grpIx = new Map();
    for (const g of groups) grpIx.set(g, grpIx.size);
    const groupOf = new Map();
    for (const g of groups) for (const p of g.ps) groupOf.set(p, g);
    // the groups a paper TRULY belongs to: its own cluster, and
    // every group whose keyword the paper itself claims — one of
    // its author phrases, or a word from its title. A paper may
    // sit in one run and still speak several topics; the lens
    // hovering it lights these brackets
    const ownsOf = new Map();
    for (const p of papers) {
      const s = new Set();
      const own = groupOf.get(p);
      if (own) s.add(own);
      const claims = new Set(kwPh.get(p) || []);
      for (const w of titleW.get(p) || []) claims.add(w);
      for (const g of groups) if (claims.has(g.kw)) s.add(g);
      ownsOf.set(p, [...s].map(g => grpIx.get(g)).sort((a, b) => a - b));
    }
    const arcs = [];
    for (const ring of ringsIt) {
      const r = ring.r, ra = r - 11;
      let seg = null;               // { g, a0, aLast, wLast }
      // a keyword marker's shadow, as an angle from its slot
      // center: the marker's edges are STRAIGHT lines, so the
      // arc's circle cuts into them — the arc may only start
      // (or stop) where it has LEFT the marker's radial band.
      // A narrow marker needs no clearance at all: the arc
      // rides outside its outer edge by construction
      const kwEdge = (g) => {
        const a = ang.get(g), half = kwW.get(g) / 2 + 4;
        const bot = Math.cos(a) < 0;
        const ro = r - (bot ? 16.5 : 24);  // the marker's origin
        const O = ro + (bot ? 3.5 : 10.5); // its outer edge
        const I = ro - (bot ? 10.5 : 3.5); // its inner edge
        const qi = ra - .75;   // the stroke's innermost reach
        const aIn = Math.acos(Math.min(1, O / qi));
        const aOut = Math.acos(Math.max(-1, I / qi));
        const aT = Math.asin(Math.min(1, half / qi));
        const leave = Math.min(aT, aOut);
        // past the band exit — or, when the arc rides outside the
        // marker entirely, past its leading OUTER corner (the
        // corner sits at radius hypot(O, half), not O)
        const aC = Math.atan2(half, O);
        return (leave > aIn ? leave : aC) + 3 / qi;
      };
      const close = (aWrap, aLim) => {
        if (!seg) return;
        // no papers on this ring: the keyword's run wrapped —
        // stub the bracket to the ring's end, where the spiral
        // (and the run) continues on the next ring. A following
        // keyword clamps the end short of ITS marker's corner
        const a1 = seg.aLast != null
          ? Math.min(seg.aLast + (seg.wLast / 2 + 4) / r,
            aLim ?? Infinity)
          : aWrap;
        if (a1 != null && a1 - seg.a0 >= .02) {
          const [x0, y0] = pol(seg.a0, ra), [x1, y1] = pol(a1, ra);
          const large = a1 - seg.a0 > Math.PI ? 1 : 0;
          arcs.push(`<path class="lit-arc" data-grp="${grpIx.get(seg.g)}"` +
            ` d="M${x0.toFixed(1)},${y0.toFixed(1)}` +
            `A${ra.toFixed(1)} ${ra.toFixed(1)} 0 ${large} 1` +
            ` ${x1.toFixed(1)},${y1.toFixed(1)}"/>`);
        }
        seg = null;
      };
      for (const it of ring.items) {
        const a = ang.get(it.p || it.g);
        if (it.g) {                  // the head opens its bracket
          close(undefined, a - kwEdge(it.g));
          seg = { g: it.g, a0: a + kwEdge(it.g) };
          continue;
        }
        const g = groupOf.get(it.p) || null;
        if (g !== (seg && seg.g)) {  // a wrapped run continues, or
          close();                   // an ungrouped single passes
          if (g) seg = { g, a0: a - (LW.get(it.p) / 2 + 4) / r };
        }
        if (seg) { seg.aLast = a; seg.wLast = LW.get(it.p); }
      }
      // the ring's consumed end, for a wrapped run's stub
      const last = ring.items[ring.items.length - 1];
      close(ang.get(last.p || last.g) + (last.w + GAP) / (2 * r));
    }
    // a record's name reads along its own SPOKE: the title
    // hangs off its dot at the seat's own angle — FLAT at the
    // clock's zenith and nadir, where a lone record and the
    // standing pair sit (their names read fully horizontal),
    // and angled everywhere else, the radial voice the
    // distributed seats have always spoken. The bottom half
    // flips its glyphs upright; the hover rides the whole
    // thing — the name's line box, not just its glyph ink,
    // and the corridor down to the dot — one hoverable paper,
    // dot and name together
    const labelAt = (a, text, cls, inward) => {
      const bottom = Math.cos(a) < 0;
      const deg = ((bottom ? a - Math.PI : a) * 180 / Math.PI)
        .toFixed(1);
      const off = inward ? (bottom ? -14 : -20)
        : (bottom ? 26 : 19);
      const ox = Math.sin(a) * off, oy = -Math.cos(a) * off;
      const xf = `translate(${ox.toFixed(1)},${oy.toFixed(1)})` +
        ` rotate(${deg})`;
      mctx.font = `${nodeW} ${LIT_FS}px ${nodeFace}`;
      const w = mctx.measureText(text).width;
      const y0 = bottom ? -(off + 6) : -12.5;
      const y1 = bottom ? 4.5 : off + 7;
      return `<rect class="lit-hit" transform="${xf}"` +
        ` x="${(-w / 2 - 9).toFixed(1)}" y="${y0.toFixed(1)}"` +
        ` width="${(w + 18).toFixed(1)}"` +
        ` height="${(y1 - y0).toFixed(1)}"/>` +
        `<text class="${cls}" transform="${xf}"` +
        ` text-anchor="middle">${esc(text)}</text>`;
    };
    const strands = [];
    for (const [a, b] of cites) {
      const [x0, y0] = pos(a), [x1, y1] = pos(b);
      const cx = (x0 + x1) / 2 * .6, cy = (y0 + y1) / 2 * .6;
      // the strand stops just outside the cited dot, its
      // arrowhead landing there and pointing at it — the
      // direction citer -> cited reads without a legend
      const dx = x1 - cx, dy = y1 - cy, dl = Math.hypot(dx, dy) || 1;
      const ex = x1 - dx / dl * 7, ey = y1 - dy / dl * 7;
      strands.push(`<path class="lit-cite" data-a="${esc(a)}"` +
        ` data-b="${esc(b)}" marker-end="url(#lit-arrow)"` +
        ` d="M${x0.toFixed(1)},${y0.toFixed(1)}` +
        `Q${cx.toFixed(1)},${cy.toFixed(1)}` +
        ` ${ex.toFixed(1)},${ey.toFixed(1)}"/>`);
    }
    // the affinity strands: keyword to keyword, dotted green —
    // each attaches where its keyword pill rides, inside the
    // bands, disappearing under it
    const kwAt = (gr) => {
      const a = ang.get(gr);
      return pol(a, rad.get(gr) - 22);
    };
    const affs = [];
    for (const [g, h] of rel) {
      const [x0, y0] = kwAt(g), [x1, y1] = kwAt(h);
      affs.push(`<path class="lit-aff" data-ka="${esc(g.kw)}"` +
        ` data-kb="${esc(h.kw)}"` +
        ` d="M${x0.toFixed(1)},${y0.toFixed(1)}` +
        `Q${((x0 + x1) / 2 * .6).toFixed(1)},` +
        `${((y0 + y1) / 2 * .6).toFixed(1)}` +
        ` ${x1.toFixed(1)},${y1.toFixed(1)}"/>`);
    }
    const items = [];
    for (const it of seq) {
      const k = it.p || it.g, a = ang.get(k);
      const [x, y] = pos(k);
      if (it.g) {         // the group's keyword hangs inside
        // its bracket's head — green text on a rectangular
        // marker, a transparent hue of its own color, so the
        // topics pop against the ink. Top-half glyphs reach
        // OUTWARD from their baseline, bottom-half inward, so
        // the two offsets differ: the marker's outer edge must
        // clear the bracket line (ring - 11, stroke +- .75)
        // on both halves
        const w = kwW.get(it.g);
        const bottom = Math.cos(a) < 0;
        const deg = ((bottom ? a - Math.PI : a) * 180 / Math.PI)
          .toFixed(1);
        const off = bottom ? -16.5 : -24;
        const ox = (Math.sin(a) * off).toFixed(1),
              oy = (-Math.cos(a) * off).toFixed(1);
        items.push(`<g class="lit-kwg" data-grp="${grpIx.get(it.g)}"` +
          ` transform="translate(${x.toFixed(1)},` +
          `${y.toFixed(1)})">` +
          `<g transform="translate(${ox},${oy}) rotate(${deg})">` +
          `<rect class="lit-kwm" x="${(-w / 2 - 4).toFixed(1)}"` +
          ` y="-10.5" width="${(w + 8).toFixed(1)}" height="14"/>` +
          `<text class="lit-kw" text-anchor="middle">${esc(it.g.kw)}</text>` +
          `</g></g>`);
        continue;
      }
      const n = model.get(it.p);
      const gp = groupOf.get(it.p);
      // no <title> child: the native grey tooltip would speak
      // over the hover card. The full name rides as data and
      // the label instead
      const full = titleOf(n);
      items.push(`<g class="lit-g edge-link"` +
        ` data-grp="${gp ? grpIx.get(gp) : ""}" data-id="${esc(it.p)}"` +
        ` data-kws="${esc(ownsOf.get(it.p).join(","))}"` +
        ` data-lw="${LW.get(it.p)}"` +
        ` data-words="${esc(wordsOf.get(it.p).join(" "))}"` +
        ` data-title="${esc(full)}" aria-label="${esc(full)}"` +
        ` transform="translate(${x.toFixed(1)},${y.toFixed(1)})">` +
        `<circle r="5"/>` + labelAt(a, shortTitle(it.p), "lit-t") +
        `</g>`);
    }
    // the core: the node this bundle belongs to, drawn as a
    // node — the same rounded chip the connections speak, in
    // the fill it wears on the canvas. A bundle's one
    // connection, riding in the middle of its literature
    let core = "";
    const owner = model.parent(node.id);
    if (owner && model.get(owner)) {
      const { famTint, viewRoot } = this.ctx.getState();
      const fam = famTint && famTint.get(owner);
      // the CENTER's own chip — the goal's bundle at home, the
      // hub's in every opened world — speaks the very voice
      // its row wears in every connections section of any of
      // its children: the ink-mixed fill, the ink name, the
      // ink's dark hover. One voice, every surface — never a
      // strand fill, never the grey a strandless node falls to
      const isHub = owner === (viewRoot || model.rootId());
      // measure in the font the name will wear — the shared
      // node-name token, the same voice the chip's CSS speaks,
      // or the wrap lies
      const fat = css.getPropertyValue("--node-face")
        || "Georgia, serif";
      const fatW = parseInt(css.getPropertyValue("--node-weight"))
        || 700;
      mctx.font = `${fatW} 13px ${fat}`;
      const mw = (s) => mctx.measureText(s).width;
      // the chip stays COMPACT: a long name wraps to short
      // lines instead of one long bar across the middle — the
      // first ring sits far out now, but the chip keeps its
      // proven 105-unit wrap regardless
      const lineW = 105;
      const t = model.get(owner).title;
      const cut = (s) => {
        let x = s;
        while (mw(x + "…") > lineW && x.length > 1)
          x = x.slice(0, -1);
        return x === s ? s : x + "…";
      };
      // greedy word wrap at half the clear span; a word too
      // long for a line rides alone and takes the ellipsis.
      // Three lines is the ceiling — the rest is cut away
      let lines = [], cur = "";
      for (const wd of t.split(/\s+/)) {
        const nx = cur ? cur + " " + wd : wd;
        if (mw(nx) <= lineW || !cur) cur = nx;
        else { lines.push(cur); cur = wd; }
      }
      lines.push(cur);
      if (lines.length > 3)
        lines = [lines[0], lines[1],
          cut(lines.slice(2).join(" "))];
      lines = lines.map(l => mw(l) > lineW ? cut(l) : l);
      const w = Math.max(...lines.map(mw)) + 16;
      const lh = 18;
      const h = 30 + (lines.length - 1) * lh;
      // the VISIBLE ink centers in the rect: each line's real
      // glyph reach — ascenders up, descenders down — measured
      // from the font, and the whole ink block's middle lands
      // on the chip's middle
      const mid = (lines.length - 1) / 2;
      let top = 1 / 0, bot = -1 / 0;
      lines.forEach((l, i) => {
        const mt = mctx.measureText(l);
        const asc = mt.actualBoundingBoxAscent || 9;
        const desc = mt.actualBoundingBoxDescent || 3;
        top = Math.min(top, (i - mid) * lh - asc);
        bot = Math.max(bot, (i - mid) * lh + desc);
      });
      const base = -(top + bot) / 2;
      const dy = lines.map((_, i) => (i - mid) * lh + base);
      core = `<g class="lit-core edge-link" data-id="${esc(owner)}"` +
        ` style="--core-fill:${fam ? fam.fill :
          isHub ? "var(--ink-tint)" : "#555"}` +
        `${isHub ? ";--core-hi:var(--ink-link)" : ""}">` +
        `<rect class="lit-coreb" x="${(-w / 2).toFixed(1)}"` +
        ` y="${-h / 2}" width="${w.toFixed(1)}" height="${h}"` +
        ` rx="8"/>` +
        lines.map((l, i) =>
          `<text class="lit-core-t" text-anchor="middle"` +
          ` fill="${fam ? fam.text : "var(--fg)"}"` +
          ` y="${dy[i]}">${esc(l)}</text>`).join("") +
        `</g>`;
    }
    const rMax = ringsIt.length ? ringsIt[ringsIt.length - 1].r : R0;
    // the outer margin covers the labels riding outward — and
    // their stacked lines, when the camera goes deep
    const E = Math.ceil(rMax + 54);
    const defs = `<defs><marker id="lit-arrow" viewBox="0 0 10 10"` +
      ` refX="10" refY="5" markerWidth="6.5" markerHeight="6.5"` +
      ` orient="auto"><path d="M0,0L10,5L0,10z"` +
      ` fill="var(--ink-link)"/></marker></defs>`;
    // the graph speaks its kind's own ink — the same registry
    // color the kind wears everywhere — through one variable
    // the CSS reads: literature's green, a videos bundle's red
    const ink = this.ctx.app.registry.resolve("Theme")
      .tokens().kindColor(node.kind).fill;
    return `<svg class="lit-graph" style="--gink:${esc(ink)}"` +
      ` viewBox="${-E} ${-E} ${2 * E} ${2 * E}">` +
      `${defs}${strands.join("")}${affs.join("")}${arcs.join("")}` +
      `${items.join("")}${core}</svg>`;
  },

  /** the connections overview: a dot for the node we are on in
   *  the MIDDLE — wearing that node's own graph color — what it
   *  leads to on the right, what leads to it (parents, other
   *  nodes' edges pointing here) on the left — a sigmoid strand
   *  (the graph's own style) running to each connection's node,
   *  the strand wearing the color of the node it reaches and
   *  speaking the canvas's edge grammar: structure solid,
   *  semantic connections dashed like the graph's cross arcs.
   *  Each connection's node is a rounded rectangle in the fill
   *  it wears on the main graph, near edges aligned to face
   *  the dot. Every width is MEASURED with the real
   *  label font, so nothing ever overflows: a name wraps to a
   *  second line, and only when two lines still can't hold it
   *  does it cut off with an ellipsis; nodes stay inside the
   *  page on both sides, text stays inside its node. The
   *  viewBox is pinned at 620 so the type never shrinks. The
   *  whole node is one button — hover it, click it, anywhere
   *  on it; hover darkens the node's own color, nothing else */
  _connViz(rest, nid) {
    const { model, famTint, viewRoot } = this.ctx.getState();
    const PADX = 12, GAP = 12;      // side air, row gap
    const RH1 = 30, RH2 = 44, PITCH = 16;   // node heights, line pitch
    const W = 620, SIDE = 48, EDGE = 16;     // viewBox, strand run, margin
    const MARKR = 8;   // the reach mark's petal reach, from center
    const ROOM = W / 2 - SIDE - EDGE;       // a side's whole row budget
    const LINEW = ROOM - 2 * PADX;         // ... minus the node's air
    // measure with the real fonts, so the fits are true
    const css = getComputedStyle(document.documentElement);
    const mctx = document.createElement("canvas").getContext("2d");
    const fontOf = (v, size, w = 400) =>
      `${w} ${size}px ${css.getPropertyValue(v) || "Georgia, serif"}`;
    // the node-name voice: THE shared token — the same face
    // and weight every node rectangle speaks, canvas included
    const nodeW =
      parseInt(css.getPropertyValue("--node-weight")) || 700;
    const tw = (s) => (mctx.font = fontOf("--node-face", 13, nodeW),
      mctx.measureText(s).width);
    const twNote = (s) => (mctx.font = fontOf("--ui", 9.5),
      mctx.measureText(s).width);
    // wrap to one line, or two balanced lines; only when two
    // lines can't hold it, cut off with an ellipsis
    const greedyPx = (words, maxw) => {
      const out = [];
      let cur = "";
      for (const w of words) {
        const t = cur ? cur + " " + w : w;
        if (cur && tw(t) > maxw) { out.push(cur); cur = w; }
        else cur = t;
      }
      if (cur) out.push(cur);
      return out;
    };
    const wrap2 = (s) => {
      if (tw(s) <= LINEW) return [s];
      const words = s.split(/\s+/);
      let lo = tw(s) / 2, hi = LINEW;
      while (lo < hi) {
        const mid = (lo + hi) / 2;
        if (greedyPx(words, mid).length <= 2) hi = mid;
        else lo = mid + .5;
      }
      const two = greedyPx(words, lo);
      if (two.length <= 2) return two;
      // too long for two lines: fill the first, cut the second
      const l1 = greedyPx(words, LINEW)[0];
      let rest = s.slice(l1.length).trim();
      while (tw(rest + "…") > LINEW && rest.length > 1)
        rest = rest.slice(0, -1);
      return [l1, rest + "…"];
    };
    // nodes that ride no family hue (papers and other chips)
    // carry their kind color on the graph — take it from there
    const theme = this.ctx.app.registry.resolve("Theme").tokens();
    const kindColor = theme.kindColor;
    // the hover twin: the node's own pastel, DARKENED — the
    // Theme's emphasis voice, the same darker() the canvas's
    // selection rim speaks, so emphasis means one thing
    // everywhere
    const darker = theme.darker;
    // what we lead to goes right; what leads to us goes left
    const mk = ([e, dir]) => {
      const oid = dir === "out" ? e.to : e.from;
      const o = model.get(oid);
      const full = (o && o.title) || oid;
      const lines = wrap2(full);
      // an edge note rides inline only when the name took one
      // line by itself and the note truly fits beside it. The
      // TYPE stays dark everywhere: the agent still declares it
      // in the data, but the view speaks pure membership — an
      // also-in row never reads as an anonymous strand
      const note = e.note || "";
      const cap = note;
      const room = LINEW - tw(full) - 6;
      const inline = lines.length === 1 && cap &&
        twNote(cap) <= room;
      return { id: oid, dir, full, lines, cap: inline ? cap : "",
        note, cross: e.type !== "contains" };
    };
    const right = rest.filter(([, d]) => d === "out").map(mk);
    const left = rest.filter(([, d]) => d === "in").map(mk);
    // the rows follow the PICTURE: each stack reads in the
    // graph's own circular order, clockwise from the top of
    // the screen — the list and the ring are one sequence,
    // wherever the view stands. The layout's polar angles
    // give it without a re-derivation: the layout's own
    // convention is clockwise-from-top (x = r·sin a,
    // y = −r·cos a), so the screen angle is atan2 of the
    // offset, plus the camera's turn. The turn spoken is the
    // one the SCREEN will carry when this pane lands: the
    // pane builds inside select(), before the renderer's
    // pass turns the graph — so the pending turn is derived
    // here by the renderer's own law (renderer.js: the
    // selection sits east of the hub, root never turns, and
    // the turn is sticky otherwise), and on every later
    // rebuild the same formula returns the turn already
    // standing. A neighbor the camera never placed keeps
    // its data order, beneath the placed
    {
      const R = this.ctx.app.renderer;
      const P = R && R.layout && R.layout.nodes;
      let rot = (R && R.rot) || 0;
      const sp = P && P[nid];
      // only the SELECTION owns a pending turn; a record's or an
      // older tab's page renders beside a view that already
      // stands, and the standing turn is the one to speak
      const sel = this.ctx.getState().selection;
      if (nid === sel && sp && sp.a != null && sp.depth !== 0) {
        let t = Math.PI / 2 - sp.a;
        while (t <= -Math.PI) t += 2 * Math.PI;
        while (t > Math.PI) t -= 2 * Math.PI;
        rot = t;
      }
      if (P && P[nid]) {
        const c = P[nid];
        const key = (r) => {
          const p = P[r.id];
          if (!p) return Infinity;
          return (Math.atan2(p.x - c.x, -(p.y - c.y)) +
            rot + Math.PI * 4) % (Math.PI * 2);
        };
        const byRing = (a, b) => {
          const ka = key(a), kb = key(b);
          return ka === kb ? 0 : ka - kb;
        };
        right.sort(byRing);
        left.sort(byRing);
      }
    }
    const wOf = (r) => Math.max(...r.lines.map(tw)) +
      (r.cap ? twNote(r.cap) + 6 : 0) + 2 * PADX;
    const hOf = (r) => r.lines.length === 1 ? RH1 : RH2;
    // the middle dot's identity, decided before the geometry
    // needs it: the VIEW's root wears the reach mark — the
    // goal at home, a world's hub in its world
    const onode = model.get(nid);
    const isRootNid = nid === (viewRoot || model.rootId());
    // the ROOT's connections run one way — everything it
    // reaches, nothing reaching back — so at mid-fold its mark
    // would strand in a blank left half. The drawn assembly
    // centers instead: mark and rows slide left together.
    // Every other node keeps the dot mid-fold — its parent
    // always rides the left, the in/out symmetry is the picture
    let cx = W / 2;
    if (isRootNid && !left.length && right.length)
      cx = (W + MARKR - SIDE - Math.max(...right.map(wOf))) / 2;
    const stackH = (items) => items.reduce((s, r) => s + hOf(r), 0) +
      Math.max(0, items.length - 1) * GAP;
    const H = Math.max(stackH(left), stackH(right)) + 24;
    const cy = H / 2;
    // each side stacks its rows, centered on the dot's height
    const stack = (items) => {
      let y = cy - stackH(items) / 2;
      return items.map(r => { const ry = y + hOf(r) / 2;
        y += hOf(r) + GAP; return ry; });
    };
    const rysL = stack(left), rysR = stack(right);
    const own = isRootNid ? null
      : (famTint && famTint.get(nid))
      || (onode && kindColor(onode.kind));
    let inner;
    if (isRootNid) {
      // the reach mark (website/assets/reach-mark.svg): sixteen
      // petals about the center — big, small, medium, small...
      const PETALS = [
        "M0 0L49.93 3.25C63.79 4.16 85.55 7.65 100.69 14.87A16.48 16.48 0 0 0 107.78 16.48C114.12 16.48 118 10.22 118 0C118 -10.22 114.12 -16.48 107.78 -16.48A16.48 16.48 0 0 0 100.69 -14.87C85.55 -7.65 63.79 -4.16 49.93 -3.25Z",
        "M0 0L21.8 1.42C27.85 1.81 37.35 3.34 43.96 6.49A7.19 7.19 0 0 0 47.06 7.19C49.82 7.19 51.52 4.46 51.52 0C51.52 -4.46 49.82 -7.19 47.06 -7.19A7.19 7.19 0 0 0 43.96 -6.49C37.35 -3.34 27.85 -1.81 21.8 -1.42Z",
        "M0 0L34.69 2.26C44.33 2.89 59.45 5.32 69.97 10.34A11.45 11.45 0 0 0 74.9 11.45C79.3 11.45 82 7.1 82 0C82 -7.1 79.3 -11.45 74.9 -11.45A11.45 11.45 0 0 0 69.97 -10.34C59.45 -5.32 44.33 -2.89 34.69 -2.26Z",
      ];
      let petals = "";
      for (let k = 0; k < 16; k++)
        petals += `<path d="${PETALS[[0, 1, 2, 1][k % 4]]}"
          transform="rotate(${k * 22.5})"/>`;
      // the petals are mostly gaps, so the mark reads lighter
      // than a solid dot — it sits at twice the dot's girth
      const sc = MARKR / 118;
      inner = `<g class="conn-root"
        transform="translate(${cx},${cy}) scale(${sc})">${petals}</g>`;
    } else {
      inner = `<circle class="conn-root" cx="${cx}" cy="${cy}" r="4"` +
        `${own ? ` style="--own:${own.fill}"` : ""}/>`;
    }
    // strands ride their own layer UNDER the nodes — a strand
    // is the connection itself, a pure drawing: it never joins
    // its node's button (no hover, no click, no pointer at all)
    const strandLayer = [], blocks = [];
    // side "r": rows sit right of the dot and face left;
    // side "l": rows sit left of it and face right
    const emit = (r, ry, side) => {
      const w = wOf(r);
      const x = side === "r" ? cx + SIDE : cx - SIDE - w;
      const mx = side === "r" ? (cx + x) / 2 : (cx + x + w) / 2;
      const fam = famTint && famTint.get(r.id);
      // the CENTER's own row: the goal at home, and the hub of
      // the ACTIVE world in every opened graph — one and the
      // same voice everywhere, the ink the sidepane chevrons
      // and the search bars speak, never a family fill, never
      // a research kind color
      const isRoot = r.id === (viewRoot || model.rootId());
      const kc = !fam && !isRoot &&
        kindColor((model.get(r.id) || {}).kind);
      // the hub is the app's own chrome: the search bar's
      // light brownish at rest, the cross-edge dark on hover —
      // the same brown the sidepane chevrons and the search
      // bars' buttons speak, never a grey wash
      const hi = fam ? darker(fam.fill)
        : isRoot ? "var(--ink-link)"
        : darker(kc.fill);
      const frameStyle = fam
        ? `--frame:${fam.fill}`
        : isRoot
          ? `--frame:var(--ink-tint)`
          : `--frame:color-mix(in srgb, ${kc.fill} 15%, transparent)`;
      // the strand starts clear of whatever sits mid-fold: the
      // dot (radius 4) gets its 2 units of air, the mark's
      // petals (out to MARKR) get the same — no strand ever
      // strikes the flower
      const clear = (isRootNid ? MARKR : 4) + 2;
      const strand = side === "r"
        ? `M ${cx + clear},${cy} C ${mx},${cy} ${mx},${ry} ${x - 6},${ry}`
        : `M ${cx - clear},${cy} C ${mx},${cy} ${mx},${ry} ${x + w + 6},${ry}`;
      // the strand wears the very color its node wears on the
      // main graph — the canvas's own grammar: the tree's
      // strands carry the child's family fill, solid, so
      // crossings overpaint clean; semantic connections — the
      // canvas's dashed cross arcs — stay dashed here too,
      // structure stays solid
      const strandC = fam ? fam.fill : (kc ? kc.fill : null);
      strandLayer.push(`<path class="conn-strand${r.cross ? " conn-cross" : ""}"` +
        ` d="${strand}"${strandC ? ` style="--strand:${strandC}"` : ""}/>`);
      let g = `<rect class="conn-frame"` +
        ` x="${x}" y="${ry - hOf(r) / 2}" width="${w}"` +
        ` height="${hOf(r)}" rx="5" style="${frameStyle}"/>`;
      // every line centers in the node, both ways
      const dy = r.lines.length === 1 ? [0] : [-PITCH / 2, PITCH / 2];
      r.lines.forEach((line, j) => {
        g += `<text class="edge-link" data-id="${r.id}"` +
          ` x="${x + w / 2}" y="${ry + dy[j]}"` +
          ` text-anchor="middle" dominant-baseline="central">` +
          esc(line) +
          (j === 0 && r.cap
            ? `<tspan class="conn-note" dx="6">${esc(r.cap)}</tspan>`
            : "") +
          `</text>`;
      });
      blocks.push(`<g class="conn-block" data-id="${r.id}"` +
        ` style="--hi:${hi}">` +
        // no <title> child: the native grey tooltip is banned
        // app-wide — the row's own caption speaks
        `${g}</g>`);
    };
    left.forEach((r, i) => emit(r, rysL[i], "l"));
    right.forEach((r, i) => emit(r, rysR[i], "r"));
    const svg = [inner, ...strandLayer, ...blocks].join("");
    return `<svg class="conn-viz" viewBox="0 0 ${W} ${H}">${svg}</svg>`;
  },

  /** re-open the folds this node's view was left with — the
   *  dropdowns survive navigation instead of collapsing */
  _restoreFolds() {
    const s = this._foldState.get(this._shownId);
    // every fold of the shown node: the visitor's last say when
    // there is one, else the default — they all stand open
    const folds = [...this._sections.querySelectorAll(".detail-fold")];
    folds.forEach(f => {
      const label = f.querySelector(".detail-fold-head span").textContent;
      const open = s && s.has(label) ? s.get(label)
        : OPEN_BY_DEFAULT.has(label);
      f.classList.toggle("open", open);
      f.querySelector(".detail-fold-head")
        .setAttribute("aria-expanded", String(open));
    });
  },

  /** links route by what they lead to: a paper opens the next
   *  tab right here in the panel; anything else also selects */
  _bindLinks() {
    this._sections.querySelectorAll(".edge-link").forEach(s => {
      // a connection node is one button already — its text
      // doesn't need a binding of its own
      if (s.closest(".conn-viz")) return;
      s.addEventListener("click", () => this._open(s.dataset.id, false));
    });
    // the whole connection node navigates: rect, name, strand
    this._sections.querySelectorAll(".conn-block").forEach(b =>
      b.addEventListener("click", () => this._open(b.dataset.id, false)));
    // a connection node's hover crosses surfaces, exactly the
    // rail tree's own transfer: the pointer resting on a block
    // drives the canvas's hover — the spine, the greying, the
    // card — and leaving lays it down. The canvas echoes the
    // hover back to the tree rows, the pair's own language
    this._sections.querySelectorAll(".conn-block").forEach(b => {
      b.addEventListener("pointerenter", () =>
        this.ctx.bus.emit("pane:hover", { id: b.dataset.id }));
      b.addEventListener("pointerleave", () =>
        this.ctx.bus.emit("pane:hover", { id: null }));
    });
    // the lit subgraph's topic spine: hovering a keyword keeps
    // its run — papers, brackets, the citations touching it,
    // its affinity strands — at full strength while the rest
    // greys to a ghost, the same language the canvas hover
    // speaks, with its timing
    // a page's search door dies with the turn: only a page
    // that carries a bundle graph keeps one, so a stale glass
    // never lingers on a paper's or a topic's page — and with
    // it the find chord's handoff to the pane
    this.litFindFocus = null;
    const staleGlass = this.el.querySelector(".lit-find-glass");
    if (staleGlass) staleGlass.remove();
    const svg = this._sections.querySelector("svg.lit-graph");
    if (!svg) {
      // a bundle read as ROWS keeps its search: the same bar,
      // the same fields, the same walk, stepping the rows.
      // Every other page — a topic's, a record's — carries no
      // bar at all
      if (this._bundleView === "list") this._wireListFind();
      return;
    }
    // a graph without keyword groups (a single paper, or papers
    // that share no topic) still gets everything below: the
    // hover cards, the camera, the bundle search. Only the
    // keyword lens has nothing to light
    const kws = [...svg.querySelectorAll("g.lit-kwg")];
    const papers = [...svg.querySelectorAll("g.lit-g")];
    const arcs = [...svg.querySelectorAll("path.lit-arc")];
    const cites = [...svg.querySelectorAll("path.lit-cite")];
    const affs = [...svg.querySelectorAll("path.lit-aff")];
    const grpOf = new Map(papers.map(g => [g.dataset.id, g.dataset.grp]));
    const GHOST = .15;              // the canvas's dim
    // the bundle search repaints over the lens: a hover paints
    // its own spine, the leave wipes — the hook restamps the
    // search's rings and ghosts once the hover lets go
    let searchPaintHook = null;
    const spine = (kwg) => {
      // a live search owns the stage: the lens answers
      // nothing while the query lives — the search's own
      // ghosts and rings are the whole stage, and a hover
      // that repainted them would paint over the query
      if (searchPaintHook) return;
      const gi = kwg.dataset.grp;
      const kt = kwg.querySelector("text").textContent;
      // the strand partners stay readable — the close
      // relatives the hover is there to reveal
      const partners = new Set();
      for (const el of affs)
        if (el.dataset.ka === kt || el.dataset.kb === kt)
          partners.add(el.dataset.ka === kt ? el.dataset.kb
            : el.dataset.ka);
      // the run lights — and with it the papers that CLAIM this
      // keyword while sitting elsewhere: membership flows both
      // ways, the lens is the paper lens's mirror
      for (const el of papers)
        el.style.opacity = el.dataset.grp === gi ||
          (el.dataset.kws || "").split(",").includes(gi)
          ? "" : GHOST;
      for (const el of kws)
        el.style.opacity = el === kwg ? "" :
          partners.has(el.querySelector("text").textContent)
            ? .5 : GHOST;
      for (const el of arcs)
        el.style.opacity = el.dataset.grp === gi ? "" : GHOST;
      // only the citations INSIDE the run stay lit — a strand
      // leaving it would light the far side of the circle
      for (const el of cites)
        el.style.opacity =
          grpOf.get(el.dataset.a) === gi &&
          grpOf.get(el.dataset.b) === gi ? "" : GHOST;
      for (const el of affs)
        el.style.opacity =
          el.dataset.ka === kt || el.dataset.kb === kt ? "" : GHOST;
    };
    const clear = () => {
      for (const el of [...papers, ...kws, ...arcs, ...cites, ...affs])
        el.style.opacity = "";
      if (searchPaintHook) searchPaintHook();
    };
    for (const k of kws) {
      k.addEventListener("pointerenter", () => spine(k));
      k.addEventListener("pointerleave", clear);
    }
    // the paper lens: hovering a paper keeps itself, the papers
    // it cites and the ones citing it, and the keywords it
    // itself claims — their brackets drawn, their affinity
    // strands with them, close relatives at half — while
    // everything else greys to the ghost, run-mates included:
    // the lens answers where this paper sits and who it talks to
    const pspine = (pg) => {
      // the same law the canvas speaks: while a search lives
      // the hover voice is the card alone — the lens repaints
      // nothing, whatever it hovers
      if (searchPaintHook) return;
      const pid = pg.dataset.id;
      const mine = new Set((pg.dataset.kws || "")
        .split(",").filter(Boolean));
      const linked = new Set([pid]);
      for (const el of cites) {
        if (el.dataset.a === pid) linked.add(el.dataset.b);
        else if (el.dataset.b === pid) linked.add(el.dataset.a);
      }
      const myTexts = new Set(kws
        .filter(k => mine.has(k.dataset.grp))
        .map(k => k.querySelector("text").textContent));
      const partners = new Set();
      for (const el of affs)
        if (myTexts.has(el.dataset.ka)) partners.add(el.dataset.kb);
        else if (myTexts.has(el.dataset.kb)) partners.add(el.dataset.ka);
      for (const el of papers)
        el.style.opacity = linked.has(el.dataset.id) ? "" : GHOST;
      for (const el of kws)
        el.style.opacity = mine.has(el.dataset.grp) ? "" :
          partners.has(el.querySelector("text").textContent)
            ? .5 : GHOST;
      for (const el of arcs)
        el.style.opacity = mine.has(el.dataset.grp) ? "" : GHOST;
      for (const el of cites)
        el.style.opacity =
          el.dataset.a === pid || el.dataset.b === pid ? "" : GHOST;
      for (const el of affs)
        el.style.opacity = myTexts.has(el.dataset.ka) ||
          myTexts.has(el.dataset.kb) ? "" : GHOST;
    };
    for (const g of papers) {
      g.addEventListener("pointerenter", () => pspine(g));
      g.addEventListener("pointerleave", clear);
    }
    // the graphs grow — the wheel is the camera: a pinch
    // (ctrl+wheel on the trackpad) zooms around the pointer, a
    // plain scroll pans. The fit is home — a double-click
    // returns to it — and the floor sits a breath below: the
    // reader may zoom out a little past the fit, to see the
    // graph small; 4x the fit is the ceiling. The plain wheel
    // never dies over the graph: while the camera still has
    // travel — measured against the graph's own ink, not the
    // box it is drawn in — it pans, and at the end of its
    // travel it chains to the panel so the page scrolls, like
    // anywhere else
    const cam = {};                // the search flies this camera
    {
      const bv = svg.viewBox.baseVal;
      const base = { x: bv.x, y: bv.y, w: bv.width, h: bv.height };
      const cx0 = base.x + base.w / 2, cy0 = base.y + base.h / 2;
      const kFloor = .8;           // a little past the fit
      const M = 40;                 // the window may hang a bit
      let k = 1, px = 0, py = 0;    // scale, pan of the center
      // the pan's world is the graph's own INK, not the box it
      // is drawn in: the box is sized for the widest label, and
      // a small graph leaves most of it empty air. Panning by
      // the box let a zoomed window travel past the topmost
      // record and park where nothing shows — the reader could
      // never bring the outermost content cleanly into view.
      // The ink's bounds — every dot, label, pill, arc and the
      // core — are measured from what is actually drawn, and
      // measured LIVE: the reveal stacks more label lines as
      // the zoom deepens, and those lines ride past the bounds
      // the fit showed, so the ink is re-measured whenever the
      // zoom changes, after the labels speak their new depth
      let ink, icxP = 0, icyP = 0, inkK = -1;
      const measureInk = () => {
        inkK = k;
        const b = { x0: 1 / 0, y0: 1 / 0, x1: -1 / 0, y1: -1 / 0 };
        // getBBox speaks the element's OWN local space — the
        // transform that places it on the ring is not in it.
        // Map each box through the element's own screen matrix
        // into the graph's world space, corners and all, so a
        // rotated label's true extent is what counts
        const toWorld =
          svg.getScreenCTM().inverse();
        for (const el of svg.querySelectorAll(
            "g.lit-g, g.lit-kwg, g.lit-core, path.lit-arc, path.lit-aff")) {
          const g = el.getBBox();
          const m = toWorld.multiply(el.getScreenCTM());
          for (const [x, y] of [[g.x, g.y], [g.x + g.width, g.y],
              [g.x, g.y + g.height], [g.x + g.width, g.y + g.height]]) {
            const p = new DOMPoint(x, y).matrixTransform(m);
            b.x0 = Math.min(b.x0, p.x);
            b.y0 = Math.min(b.y0, p.y);
            b.x1 = Math.max(b.x1, p.x);
            b.y1 = Math.max(b.y1, p.y);
          }
        }
        ink = b;
        // px/py are offsets from the base center; the ink's
        // center is absolute — meet in the pan's own space
        icxP = (b.x0 + b.x1) / 2 - cx0;
        icyP = (b.y0 + b.y1) / 2 - cy0;
      };
      // how far the window's CENTER may sit from the ink's
      // center at this zoom. Two regimes, both centered on the
      // ink: while the window still holds the whole ink the
      // reader may slide it (the window's half less the ink's
      // half), and once the window is smaller than the ink it
      // may roam inside the ink plus the margin of air (the
      // ink's half plus the margin less the window's half).
      // The old box law caps only the SLIDE — it keeps the
      // fit's own breath of air EXACTLY as it was, so home
      // never shifts — but never the ROAM: zoomed in, the
      // reveal stacks label lines past the fit's box, and the
      // window must always reach the TRUE outermost ink
      const room = (kk) => {
        const half = {
          x: base.w / kk / 2, y: base.h / kk / 2 };
        const span = {
          x: (ink.x1 - ink.x0) / 2, y: (ink.y1 - ink.y0) / 2 };
        const cell = (halfW, spanW, icP, whole) => {
          const slide = Math.max(0, halfW - spanW);
          const roam = Math.max(0, spanW + M - halfW);
          const boxR = Math.max(0, whole / 2 - halfW + M);
          let lo = Math.max(icP - slide, -boxR);
          let hi = Math.min(icP + slide, boxR);
          if (roam > 0) {
            lo = Math.min(lo, icP - roam);
            hi = Math.max(hi, icP + roam);
          }
          return { lo, hi };
        };
        return {
          x: cell(half.x, span.x, icxP, base.w),
          y: cell(half.y, span.y, icyP, base.h)
        };
      };
      measureInk();   // the fit's own ink, before any move
      cam.k = () => k;
      // the camera's whole self, and a way to land without a
      // flight — a view brought back from the bundle's memory
      // returns exactly where it was left, not re-fitted and
      // flown in again
      cam.state = () => ({ k, px, py });
      cam.set = (k2, px2, py2) => {
        k = k2; px = px2; py = py2; apply();
      };
      // flyTo: the search's glide to a hit — the one animated
      // move the graph speaks, in the house's single timing
      // language: 460ms, in-out. Ticks on timeouts, not rAF
      // (the headless probe never fires a frame). The tick
      // callback rides along every step, the done lands
      cam.flyTo = (x, y, kk, done, tick) => {
        const k0 = k, px0 = px, py0 = py, t0 = performance.now();
        const step = () => {
          const t = (performance.now() - t0) / 460;
          if (t >= 1) {
            k = Math.max(kFloor, Math.min(4, kk));
            px = x; py = y; apply();
            if (tick) tick();
            if (done) done(); return;
          }
          const e = t < .5 ? 4 * t * t * t :
            1 - Math.pow(-2 * t + 2, 3) / 2;
          k = k0 + (Math.max(kFloor, Math.min(4, kk)) - k0) * e;
          px = px0 + (x - px0) * e;
          py = py0 + (y - py0) * e;
          apply();
          if (tick) tick();
          setTimeout(step, 16);
        };
        step();
      };
      // the labels reveal as the camera closes in: they shrink
      // in the graph's own units (their screen size holds) and
      // may then spend their own slot's worth of width on more
      // of their title — never past the slot, so neighbours
      // can never collide. At the fit the original cut returns
      const lFat = getComputedStyle(document.documentElement)
        .getPropertyValue("--node-face") || "Georgia, serif";
      const lW = parseInt(getComputedStyle(document.documentElement)
        .getPropertyValue("--node-weight")) || 700;
      const lmc = document.createElement("canvas").getContext("2d");
      const labels = [...svg.querySelectorAll("g.lit-g")].flatMap(g => {
        const t = g.querySelector("text");
        const lw = +g.dataset.lw;
        const words = (g.dataset.words || "").split(" ")
          .filter(Boolean);
        if (!t || !words.length) return [];
        // the lines stack AWAY from the dots: with horizontal
        // names the anchor rides above the dot on the top half
        // and below it on the bottom — the sign of the
        // translate's own y says which way the block must grow
        const m = t.getAttribute("transform").match(
          /translate\(([-\d.]+),([-\d.]+)\)/);
        const dir = m ? (Math.sign(+m[2]) || 1) : 1;
        return [{ t, lw, words, dir, orig: t.textContent }];
      });
      const reveal = () => {
        // the font counter-scales with the zoom so labels do
        // not swamp the graph — but never below a readable
        // floor; past the floor the line breaks do the
        // revealing instead
        const fs = Math.max(8, LIT_FS * Math.pow(k, -.7));
        svg.style.setProperty("--litz", fs.toFixed(2) + "px");
        if (k === 1) {
          for (const l of labels)
            if (l.t.textContent !== l.orig) l.t.textContent = l.orig;
          return;
        }
        // lines unlock in stages with the depth — one below
        // 1.6x, two below 2.6x, three past that. Every cut is
        // measured at the size that will render, every line
        // fits its slot, and a name too long for its lines
        // keeps its ellipsis
        const rows = k < 1.6 ? 1 : k < 2.6 ? 2 : 3;
        const lh = fs * 1.35;
        lmc.font = `${lW} ${fs.toFixed(2)}px ${lFat}`;
        for (const l of labels) {
          const out = [];
          let s = "", capped = false;
          for (const w of l.words) {
            if (s && lmc.measureText(s + " " + w).width > l.lw) {
              out.push(s);
              if (out.length === rows) { capped = true; break; }
              s = "";
            }
            // a word too wide for a line of its own breaks
            // mid-word, the way the fit cut does — and nothing
            // follows it
            if (lmc.measureText(w).width > l.lw) {
              let c = w;
              while (c.length > 1 &&
                  lmc.measureText(c + " …").width > l.lw)
                c = c.slice(0, -1);
              if (s) { out.push(s); s = ""; }
              if (out.length === rows) { capped = true; break; }
              out.push(c + " …");
              capped = true;
              break;
            }
            s = s ? s + " " + w : w;
          }
          if (!capped && s) out.push(s);
          if (capped && out.length &&
              !out[out.length - 1].endsWith("…")) {
            let last = out[out.length - 1];
            while (last &&
                lmc.measureText(last + " …").width > l.lw)
              last = last.split(" ").slice(0, -1).join(" ");
            out[out.length - 1] =
              last ? last + " …" : out[out.length - 1];
          }
          if (out.length === 1) {
            if (l.t.textContent !== out[0]) l.t.textContent = out[0];
          } else {
            // reading order steps down the label's local frame —
            // the first words always read first, top to bottom.
            // The block rides outward of the dot either way:
            // for the bottom half the first line sits at the
            // anchor, for the top half the LAST line does
            const d0 = l.dir < 0 ? -(out.length - 1) * lh : 0;
            const cur = l.t.querySelectorAll("tspan");
            const same2 = cur.length === out.length &&
              [...cur].every((ts, i) => ts.textContent === out[i] &&
                +ts.getAttribute("dy") === (i ? lh : d0));
            if (!same2)
              l.t.innerHTML = out.map((r, i) =>
                `<tspan x="0" dy="${i ? lh : d0}">` +
                `${esc(r)}</tspan>`).join("");
          }
        }
      };
      const apply = () => {
        const w = base.w / k, h = base.h / k;
        // the zoom changed: the labels speak their new depth
        // first, then the ink is measured from what they now
        // draw, so the clamp below holds the TRUE outermost
        // content — stacked lines included
        if (k !== inkK) { reveal(); measureInk(); }
        const rm = room(k);
        px = Math.max(Math.min(px, rm.x.hi), rm.x.lo);
        py = Math.max(Math.min(py, rm.y.hi), rm.y.lo);
        svg.setAttribute("viewBox",
          `${cx0 + px - w / 2} ${cy0 + py - h / 2} ${w} ${h}`);
        reveal();
        // the phone's finger owns the graph only while the
        // camera is away from home; at home the page scrolls
        // natively over it
        svg.style.touchAction =
          (k === 1 && !px && !py) ? "auto" : "none";
        // the search's memory rides the camera: wherever it
        // settles — a zoom, a pan, a flight's end — is where
        // a returning reader finds it
        if (cam.onChange) cam.onChange();
      };
      // the pinch, shared by the wheel ticks and Safari's
      // gesture stream: the anchor's pull on the center keeps
      // the point under the pointer under the pointer
      // the dblclick home speaks the canvas's own glide
      // language — the same 460ms ease the graph's home
      // rides — one continuous movement to the fit, never an
      // instant cut. Reader input (a wheel tick, a pinch)
      // cancels the flight and owns the camera again
      const flight = { gen: 0 };
      const killFlight = () => { flight.gen++; };
      const glideHome = () => {
        flight.gen++;
        const gen = flight.gen;
        const from = { k, px, py };
        const t0 = performance.now(), DUR = 460;
        const drive = (cb) => { let fired = false;
          const run = () => { if (fired || gen !== flight.gen) return;
            fired = true; cb(); };
          requestAnimationFrame(run);
          setTimeout(run, 32);   // headless has no frames
        };
        const step = () => {
          const u = Math.min(1, (performance.now() - t0) / DUR);
          const e = u < .5 ? 4 * u * u * u
            : 1 - Math.pow(-2 * u + 2, 3) / 2;
          k = from.k + (1 - from.k) * e;
          px = from.px * (1 - e);
          py = from.py * (1 - e);
          apply();
          if (u < 1) drive(step);
        };
        drive(step);
      };
      const zoomAt = (cx, cy, mult) => {
        killFlight();
        const A = new DOMPoint(cx, cy)
          .matrixTransform(svg.getScreenCTM().inverse());
        const k2 = Math.max(kFloor, Math.min(4, k * mult));
        if (k2 === k) return;
        const r = k / k2;          // the anchor's pull on the center
        px = A.x - cx0 - (A.x - cx0 - px) * r;
        py = A.y - cy0 - (A.y - cy0 - py) * r;
        k = k2;
        apply();
      };
      svg.addEventListener("wheel", (ev) => {
        if (ev.ctrlKey) {
          ev.preventDefault();
          zoomAt(ev.clientX, ev.clientY, Math.exp(-ev.deltaY * .01));
        } else {
          // a plain wheel pans at ANY zoom — the canvas's one
          // camera language. But the wheel never dies over the
          // graph: while the camera still has travel the wheel
          // pans, and at the end of its travel it chains to the
          // panel — the page scrolls, like anywhere else. The
          // travel is the ink's own span: the window stops
          // where the content ends, never in the empty air past
          // its outermost record
          const s = (base.w / k) / svg.getBoundingClientRect().width;
          const yr = room(k).y;
          const yRoom = ev.deltaY > 0 ? yr.hi - py : py - yr.lo;
          if (ev.deltaY && yRoom <= .5) return;
          ev.preventDefault();
          killFlight();
          px += ev.deltaX * s;
          py += ev.deltaY * s;
          apply();
        }
      }, { passive: false });
      // Safari's trackpad pinch speaks gesture events, never
      // ctrl+wheel: ride the scale ratios, keep its page zoom
      // out of the graph
      let gs = 1;
      svg.addEventListener("gesturestart", (ev) => {
        ev.preventDefault(); gs = ev.scale;
      });
      svg.addEventListener("gesturechange", (ev) => {
        ev.preventDefault();
        zoomAt(ev.clientX, ev.clientY, ev.scale / (gs || ev.scale || 1));
        gs = ev.scale;
      });
      // the phone has no wheel: one finger pans. The touch is
      // claimed only while the camera is away from home — at
      // the fit the page scrolls natively over the graph — and
      // a claimed drag CHAINS, the way the wheel does: while
      // the camera has travel the finger pans it, past its
      // travel the same drag scrolls the pane, so the swipe
      // always does something real
      const scroller = () => {
        let el = svg.parentElement;
        while (el && el.scrollHeight <= el.clientHeight + 2)
          el = el.parentElement;
        return el || document.scrollingElement;
      };
      let tp = null;
      svg.addEventListener("touchstart", (ev) => {
        tp = null;
        if (ev.touches.length !== 1) return;
        if (k === 1 && !px && !py) return;  // home: page scrolls
        killFlight();
        tp = { id: ev.touches[0].identifier,
          x: ev.touches[0].clientX, y: ev.touches[0].clientY };
      }, { passive: true });
      svg.addEventListener("touchmove", (ev) => {
        if (!tp || ev.touches.length !== 1 ||
            ev.touches[0].identifier !== tp.id) { tp = null; return; }
        const t = ev.touches[0];
        const dx = t.clientX - tp.x, dy = t.clientY - tp.y;
        if (Math.hypot(dx, dy) < 2) return;
        ev.preventDefault();
        tp.x = t.clientX; tp.y = t.clientY;
        // the finger drags the content: the window moves the
        // other way, and whatever travel the clamp eats, the
        // pane takes
        const s = svg.getBoundingClientRect().width / (base.w / k);
        const wx = dx / s, wy = dy / s;
        const rm = room(k);
        const pxT = Math.max(Math.min(px - wx, rm.x.hi), rm.x.lo);
        const pyT = Math.max(Math.min(py - wy, rm.y.hi), rm.y.lo);
        const usedX = Math.abs(pxT - px), usedY = Math.abs(pyT - py);
        px = pxT; py = pyT;
        apply();
        const loX = Math.abs(wx) - usedX, loY = Math.abs(wy) - usedY;
        if (loX > .01 || loY > .01) {
          const sc = scroller();
          if (sc) {
            if (loY > .01) sc.scrollTop -= Math.sign(wy) * loY * s;
            if (loX > .01) sc.scrollLeft -= Math.sign(wx) * loX * s;
          }
        }
      }, { passive: false });
      svg.addEventListener("touchend", () => { tp = null; });
      svg.addEventListener("touchcancel", () => { tp = null; });
      svg.addEventListener("dblclick", () => {
        glideHome();
      });
    }
    // the hover card: the paper's whole self, told plainly —
    // the full name in the family serif, who wrote it, where
    // and when underneath, the abstract clamped to a hint. It
    // never takes the pointer (the lens keeps it); a leave or
    // a re-render lays it down. The same card speaks a
    // recording's dialect — its speaker for the author, the
    // platform and the year for the venue
    const { model } = this.ctx.getState();
    const bnd = model.get(this._shownId);
    const vid = !!(bnd && bnd.kind === "video");
    // the pane's own floats die with the render — never the
    // canvas's: the crown's hit window belongs to the query's
    // stage, not to this page
    for (const el of document.querySelectorAll(
      ".lit-card, .lit-findwin, .lit-find-menu"))
      if (!el.closest("#app-canvas")) el.remove();
    let card = null, cardG = null;
    const cardKill = () => {
      if (card) { card.remove(); card = null; }
      cardG = null;
    };
    const cardShow = (g) => {
      // under a live search the one hover voice is the card,
      // and only a carrier may raise it — a node without a
      // hit answers nothing at all, the canvas's own law
      if (searchPaintHook && !hits.some(x => x.g === g)) return;
      if (cardG === g) return;
      cardKill();
      cardG = g;
      const n = model.get(g.dataset.id);
      if (!n) { cardG = null; return; }
      const who = [];
      if (n.authors && n.authors.length)
        who.push(n.authors.join(", "));
      else if (n.speaker) who.push(n.speaker);
      const venue =
        [vid ? n.platform : n.venue, n.year].filter(Boolean)
          .join(", ");
      if (venue) who.push(venue);
      // the abstract rides along clamped — a hint, three
      // lines small; the paper's own page keeps the whole. It
      // renders its markdown inline — a `**` never shows raw,
      // display math settles to inline so the clamp holds
      const abs = (n.abstract || "").replace(/\s+/g, " ")
        .trim();
      card = document.createElement("div");
      card.className = "lit-card";
      card.innerHTML = `<div class="lit-card-t">` +
        `${esc(n.paperTitle || n.videoTitle || n.title)}</div>` +
        (who.length
          ? `<div class="lit-card-a">` +
            `${esc(who.join(" — "))}</div>` : "") +
        (abs
          ? `<div class="lit-card-s">` +
            `${md(abs, { inline: true })}</div>` : "");
      document.body.appendChild(card);
      // the clamp's edge is measured, not assumed: the fit
      // sizes the card's clip to its real fifth line — math
      // paints below its box, engines stride lines their own
      // way, and a guessed edge half-cuts the last line
      fitClamp(card.querySelector(".lit-card-s"));
      // the card parks at the screen's bottom corner, on the
      // side — never under the cursor, where it would cover
      // the very papers the lens lights for this one. Its
      // spot never moves with the paper hovered: the margin
      // to the screen's bottom is the very margin it keeps
      // to the screen's right
      const band = svg.getBoundingClientRect();
      const cw = card.offsetWidth, ch = card.offsetHeight;
      const right =
        Math.min(band.right, window.innerWidth) - 14;
      const m = window.innerWidth - right;
      const top = Math.max(8, window.innerHeight - ch - m);
      card.style.left = (right - cw) + "px";
      card.style.top = top + "px";
    };
    for (const g of papers) {
      g.addEventListener("pointerenter", () => cardShow(g));
      g.addEventListener("pointerleave", cardKill);
    }
    // the camera moves the graph under a still pointer: the
    // card re-resolves whatever paper sits beneath it now —
    // laid down when the pointer lands on empty graph. It
    // runs after the camera's own wheel, so it resolves
    // against the moved graph
    svg.addEventListener("wheel", (ev) => {
      const el =
        document.elementFromPoint(ev.clientX, ev.clientY);
      const hit = el && el.closest("g.lit-g");
      if (hit) cardShow(hit); else cardKill();
    }, { passive: true });

    // ---- the bundle search: a bar over the graph. Type a word
    //      and the papers carrying it wear a yellow ring while
    //      the rest ghosts; the hits walk ‹ › like the pdf's
    //      find, each step gliding the camera to its paper
    //      and opening a window beside the dot that shows
    //      where the word was found. What is searched is a
    //      toggle: the titles, the abstracts, or the pdfs'
    //      full text ----
    const bar = document.createElement("div");
    bar.className = "lit-find";
    bar.innerHTML = findBarMarkup(vid);
    if (!this._findBarMount(bar)) return;
    const qEl = bar.querySelector(".lit-find-q");
    const cnt = bar.querySelector(".lit-find-n");
    // where the words are sought — a checkbox list, so any
    // combination of the record's bodies may be searched: a
    // paper's title, abstract, summary note, the pdf's full
    // text; a recording has only the two bodies it truly
    // carries, its title and its note. "all" ticks the lot.
    // At least one stays on
    const SCOPES = vid
      ? ["title", "summary"] : ["title", "abstract", "summary", "pdf"];
    const scopes = new Set(["title"]);
    let hits = [];                 // one entry per occurrence
    let hi = -1;                   // the walk's finger
    let stok = 0;                  // async runs: last one wins
    let fwin = null;               // the window beside the dot
    let restoring = false;         // a view rising from memory:
                                   // no flights, land where left

    const findIn = (text, q) => {
      const hay = text.toLowerCase(), res = [];
      let at = hay.indexOf(q);
      while (at >= 0) {
        res.push([at, at + q.length]);
        at = hay.indexOf(q, at + q.length);
      }
      return res;
    };
    // the rings and the ghosts — also re-stamped by the lens
    // whenever a hover lets go (searchPaintHook above)
    const paint = () => {
      const lit = new Set(hits.map(h => h.g));
      for (const g of papers)
        g.style.opacity = lit.has(g) ? "" : GHOST;
      for (const el of [...kws, ...arcs, ...cites, ...affs])
        el.style.opacity = hits.length ? GHOST : "";
      for (const g of papers) {
        const want = lit.has(g);
        const halo = g.querySelector(".lit-found");
        if (want && !halo) {
          // the halo: a white barrier behind the dot, the
          // ring drawn just past it — cream for a find,
          // rose for the walked hit
          const h = document.createElementNS(
            "http://www.w3.org/2000/svg", "g");
          h.setAttribute("class", "lit-found");
          const gap = document.createElementNS(
            "http://www.w3.org/2000/svg", "circle");
          gap.setAttribute("class", "lit-gap");
          gap.setAttribute("r", 8);
          const ring = document.createElementNS(
            "http://www.w3.org/2000/svg", "circle");
          ring.setAttribute("class", "lit-ring");
          ring.setAttribute("r", 9);
          h.appendChild(gap); h.appendChild(ring);
          g.insertBefore(h, g.firstChild);
        } else if (!want && halo) halo.remove();
      }
    };
    const findKill = () => {
      hits = []; hi = -1; stok++;
      searchPaintHook = null;       // no search: nothing to re-stamp
      // a search laid down by hand stays down — the x and
      // Escape end it for good, wandering does not
      litSearchMem.delete(this._shownId);
      cnt.textContent = "";
      for (const g of papers) {
        const ring = g.querySelector(".lit-found");
        if (ring) ring.remove();
      }
      for (const el of [...papers, ...kws, ...arcs,
        ...cites, ...affs]) el.style.opacity = "";
      if (fwin) { fwin.remove(); fwin = null; }
    };
    // whatever the search is right now goes into the bundle's
    // memory: the query in the field, the scopes ticked, where
    // the walk stands — and where the camera sits, for a view
    // brought back returns to the very place it was left
    const saveMem = () => {
      if (this._shownId == null) return;
      if (!qEl.value.trim()) return;   // nothing sought: nothing to hold
      litSearchMem.set(this._shownId,
        { q: qEl.value, scopes: [...scopes], hi,
          cam: cam.state() });
    };
    // the camera writes itself in as it moves — zooms, pans,
    // the ends of flights — so the memory always holds where
    // the reader is actually looking
    cam.onChange = saveMem;
    // the window beside the dot: which field, and the word in
    // its own sentence — the match keeps its true case. Built
    // the moment the walk steps, then placed — and re-placed
    // on every flight tick, so it rides the dot instead of
    // lingering on the hit before it
    const winPlace = (h) => {
      if (!fwin) return;
      const cw = fwin.offsetWidth, ch = fwin.offsetHeight;
      const dot = h.g.querySelector("circle")
        .getBoundingClientRect();
      // dot and pane measure in one space — the window never
      // drifts from its dot, whatever the zoom does to the
      // window's own coordinates
      const pr = this.el.getBoundingClientRect();
      let left = dot.right + 14 - pr.left;
      if (left + cw > this.el.clientWidth - 8)
        // neither side of the dot may fit: then the pane's
        // right edge — still beside the dot — beats its left
        left = Math.max(dot.left - cw - 14 - pr.left,
          this.el.clientWidth - cw - 8);
      // the open bar's pinned band owns its ground, wherever
      // the pane's scroll stands: the window never parks
      // beneath it — a folded bar keeps the pane's own 8px
      // floor
      let floor = 8;
      if (!bar.classList.contains("off")) {
        const fb = bar.getBoundingClientRect();
        if (fb.height) floor = Math.max(floor, fb.bottom - pr.top + 8);
      }
      const top = Math.max(floor, Math.min(dot.top - 24 - pr.top,
        this.el.clientHeight - ch - 8));
      fwin.style.left = Math.max(8, left) + "px";
      fwin.style.top = top + "px";
    };
    const winShow = (h) => {
      if (fwin) fwin.remove();
      fwin = document.createElement("div");
      fwin.className = "lit-card lit-findwin";
      // the paper's own tally at the top right — how many
      // hits this node carries, the number alone. The way
      // into the paper rides the window's foot, in the
      // reader's link language
      const mine = hits.filter(x => x.g === h.g).length;
      const pre = h.text.slice(Math.max(0, h.s - 60), h.s);
      const post = h.text.slice(h.e, h.e + 90);
      fwin.innerHTML =
        `<div class="lit-findwin-h">` +
        `<span class="lit-card-a">in ${esc(h.label)}</span>` +
        `<span class="lit-findwin-c">${mine} hit` +
        `${mine === 1 ? "" : "s"}</span>` +
        `</div>` +
        `<div class="lit-findwin-t">` +
        (h.s > 60 ? "… " : "") + esc(pre) +
        `<mark>${esc(h.text.slice(h.s, h.e))}</mark>` +
        esc(post) +
        (h.e + 90 < h.text.length ? " …" : "") +
        `</div>` +
        `<span class="lit-findwin-open">${vid ? "video" : "paper"} ↗</span>`;
      const lnk = fwin.querySelector(".lit-findwin-open");
      lnk.addEventListener("click", (ev) => {
        ev.stopPropagation();
        this._open(h.g.dataset.id, false);
      });
      // the link speaks the house right-click: the same menu
      // every other link in the panel raises, offering the
      // paper in a new tab — and the middle click that goes
      // straight there
      fwin.addEventListener("contextmenu", (ev) => {
        const open = ev.target.closest(".lit-findwin-open");
        if (!open) return;
        ev.preventDefault();
        this._menu(open, h.g.dataset.id);
      });
      fwin.addEventListener("auxclick", (ev) => {
        if (ev.button !== 1 ||
            !ev.target.closest(".lit-findwin-open")) return;
        ev.preventDefault();
        this._open(h.g.dataset.id, true);
      });
      // the window rides the pane's space with the menus and
      // the cards — window-anchored placement drifts under
      // browser zoom and Safari's pinch
      this.el.appendChild(fwin);
      winPlace(h);
    };
    const showHit = (fly = true) => {
      const h = hits[hi];
      if (!h) return;
      for (const g of papers) {
        const ring = g.querySelector(".lit-found");
        if (ring) ring.classList.toggle("cur", g === h.g);
      }
      // a clicked carrier skips the flight — the reader is
      // already looking at its dot; the window simply
      // appears beside it. A view rising from memory holds
      // the camera too: it landed where it was left
      if (!fly || restoring) { winShow(h); return; }
      // the window shows the stepped hit at once and rides
      // the dot through the glide — never lingering on the
      // hit before it
      const m = h.g.getAttribute("transform")
        .match(/translate\(([-\d.]+)[, ]+([-\d.]+)\)/);
      if (m) {
        winShow(h);
        cam.flyTo(+m[1], +m[2], Math.max(cam.k(), 2.4),
          () => winPlace(h), () => winPlace(h));
      } else winShow(h);
    };
    const runSearch = async () => {
      const q = qEl.value.trim().toLowerCase();
      const t = ++stok;
      if (!q) { findKill(); return; }
      const srcs = [];
      let pdfDone = 0;
      const wantsPdf = scopes.has("pdf");
      for (const g of papers) {
        const n = model.get(g.dataset.id);
        for (const sc of SCOPES) {
          if (!scopes.has(sc)) continue;
          if (sc === "title") {
            srcs.push({ g, label: "Title",
              texts: [(g.dataset.title || "")] });
          } else if (sc === "abstract") {
            srcs.push({ g, label: "Abstract",
              texts: [((n && n.abstract) || "")
                .replace(/\s+/g, " ")] });
          } else if (sc === "summary") {
            // the note as it reads: link labels stay, their
            // urls go — the search follows the visible words
            srcs.push({ g, label: "Summary",
              texts: [((n && n.docText) || "")
                .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
                .replace(/\s+/g, " ")] });
          } else {
            // the pdfs read whole, page by page — parsed once,
            // cached forever (the reader shares the cache)
            if (wantsPdf)
              cnt.textContent = "reading " + (++pdfDone) +
                "/" + papers.length + "…";
            const src = n && await this._pdfSource(n);
            if (t !== stok) return;
            if (!src) continue;
            const r = await pdfTextOf(src);
            if (t !== stok) return;
            srcs.push({ g, label: "PDF",
              texts: r.pages.map(p => p.replace(/\s+/g, " ")) });
          }
        }
      }
      hits = [];
      for (const src of srcs)
        src.texts.forEach((txt, pi) => {
          for (const [s, e] of findIn(txt, q))
            hits.push({ g: src.g,
              label: src.label === "PDF"
                ? `PDF p.${pi + 1}` : src.label,
              text: txt, s, e });
        });
      searchPaintHook = paint;      // armed while the query lives
      paint();
      hi = hits.length ? 0 : -1;
      cnt.textContent = hits.length
        ? (hi + 1) + "/" + hits.length : "none";
      saveMem();
      if (hits.length) showHit();
      else if (fwin) { fwin.remove(); fwin = null; }
    };
    let deb = null;
    qEl.addEventListener("input", () => {
      clearTimeout(deb);
      deb = setTimeout(runSearch, 250);
    });
    qEl.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter") {
        ev.preventDefault();
        walk(ev.shiftKey ? -1 : 1);
      } else if (ev.key === "Escape") {
        qEl.value = ""; findKill(); menuClose();
      }
    });
    const walk = (d) => {
      if (!hits.length) return;
      hi = (hi + d + hits.length) % hits.length;
      cnt.textContent = (hi + 1) + "/" + hits.length;
      saveMem();
      showHit();
    };
    bar.querySelector(".lit-find-prev")
      .addEventListener("click", () => walk(-1));
    bar.querySelector(".lit-find-next")
      .addEventListener("click", () => walk(1));
    // while a search lives the graph's click law is the lit
    // search's own: only a carrier answers — clicking it lands
    // the walk there, the index jumps to its first hit, the
    // rose ring and the window move, the camera holding (the
    // reader is already looking at it) — and a paper without a
    // hit answers NOTHING at all: no page opens while the
    // query lives, the way into a paper being the window's
    // own link alone. Capture takes the click before the
    // node's own binding can navigate
    svg.addEventListener("click", (ev) => {
      if (!searchPaintHook) return;
      const g = ev.target.closest("g.lit-g");
      if (!g || !papers.includes(g)) return;
      ev.stopPropagation();
      const k = hits.findIndex(h => h.g === g);
      if (k < 0) return;
      hi = k;
      cnt.textContent = (hi + 1) + "/" + hits.length;
      saveMem();
      showHit(false);
    }, true);
    // the x lays the whole search down and hands the keyboard
    // back — the fastest way to a clean graph
    bar.querySelector(".lit-find-x")
      .addEventListener("click", () => {
        qEl.value = ""; findKill(); qEl.focus();
      });
    // ---- the page's own search door: the same mechanism the
    //      canvas crown speaks, and the same glass for the
    //      rows' view — one mount, one icon, one hover card.
    //      The click opens the bar and hands it the keyboard
    //      in the same touch; the glass speaks the collapse
    //      once the bar stands, and closing kills the search
    //      ----
    bar.classList.add("off");
    const { glass, setIcon: glassSet } = this._findGlassMount(vid);
    const barSet = (open, focus = true) => {
      bar.classList.toggle("off", !open);
      glassSet(open);
      if (open) { if (focus) qEl.focus(); }
      else { qEl.value = ""; findKill(); }
    };
    glass.addEventListener("click", () =>
      barSet(bar.classList.contains("off")));
    // the find chord reaches the page that stands open: the
    // pane's own search answers while the pane shows it
    this.litFindFocus = () => barSet(true);
    // the ONE scope voice, shared by the canvas crown's bar and
    // the rows' own alike: the ▾ pill, the card that says the
    // fields, the menu that changes them — one component,
    // never a second hand per view
    const sBtn = bar.querySelector(".lit-find-scope");
    const { setScope, menuClose } =
      this._scopeMenuMount(sBtn, scopes, SCOPES,
        () => { if (qEl.value.trim()) runSearch(); });
    // the camera moves under the window too: it stays beside
    // its dot through pinches, pans and re-fits
    const rewin = () => {
      if (fwin && hits[hi]) winPlace(hits[hi]);
    };
    svg.addEventListener("wheel", rewin, { passive: true });
    svg.addEventListener("dblclick", rewin);

    // and what was left behind rises again: a search the
    // reader wandered away from comes back with the view —
    // its query in the field, its scopes ticked, its walked
    // hit and its window — and the camera returns in one
    // step, landing exactly where it was left instead of
    // re-fitting and flying in. Only the x and Escape end a
    // search for good
    {
      const mem = litSearchMem.get(this._shownId);
      if (mem && mem.q) {
        // a search left standing rises with its door OPEN — the
        // remembered rings and walk meet the reader, the glass
        // speaking the collapse; the keyboard keeps its peace
        barSet(true, false);
        qEl.value = mem.q;
        scopes.clear();
        mem.scopes.forEach(s => scopes.add(s));
        setScope(scopeWording(scopes, SCOPES));
        const wantHi = mem.hi;
        if (mem.cam) cam.set(mem.cam.k, mem.cam.px, mem.cam.py);
        // the remembered view lands as remembered: the
        // ghosting takes no slow fade while it rises — the
        // class comes off the moment the state is down
        svg.classList.add("lit-instant");
        restoring = true;
        runSearch().then(() => {
          restoring = false;
          svg.classList.remove("lit-instant");
          // a query typed over the rising one wins — the
          // memory does not drag the walk back
          if (qEl.value.trim() !== mem.q) return;
          if (wantHi >= 0 && wantHi < hits.length) {
            hi = wantHi;
            cnt.textContent = (hi + 1) + "/" + hits.length;
            // a memory the GRAPH saved carries its camera and
            // lands exactly as left; a memory the ROWS saved
            // has none — the graph rises AT ITS FIT, settled,
            // no flight: a view toggle is a still landing, and
            // the walk's window rides beside its dot (clamped
            // into view) — the ‹ › walk alone speaks flights
            showHit(false);
            saveMem();
          }
        });
      }
    }
  },

  /** the opened bar rides the HEAD, at the title's right and
   *  LEFT of the doors: open, it never covers the view switch
   *  beneath the glass, and its own width leaves the title its
   *  room. The graph's bar and the rows' own ride the same
   *  spot, byte for byte */
  _findBarMount(bar) {
    const head = this.el.querySelector(".detail-head");
    if (!head) return false;
    const doors = head.querySelector(".detail-doors");
    head.insertBefore(bar, doors || null);
    return true;
  },

  /** the page's own search door: the glass riding the doors'
   *  top, above the view switch — the same icon, the same
   *  hover card, the same place, for the graph and the rows
   *  alike. Returns the glass with the setter that speaks its
   *  two faces, the glass and the ✕ */
  _findGlassMount(vid) {
    const glass = document.createElement("button");
    glass.className = "nav-btn lit-find-glass";
    glass.setAttribute("aria-expanded", "false");
    glass.setAttribute("aria-label",
      "search the " + (vid ? "videos" : "papers"));
    const magSvg = `<svg width="12" height="12" viewBox="0 0 18 18">` +
      `<circle cx="7.5" cy="7.5" r="5.2" fill="none" stroke="currentColor"` +
      ` stroke-width="2"/><path d="M11.5 11.5l4.2 4.2" stroke="currentColor"` +
      ` stroke-width="2" stroke-linecap="round"/></svg>`;
    const xSvg = `<svg width="12" height="12" viewBox="0 0 18 18">` +
      `<path d="M4 4l10 10M14 4L4 14" stroke="currentColor"` +
      ` stroke-width="2" stroke-linecap="round"/></svg>`;
    glass.innerHTML = magSvg;
    const head = this.el.querySelector(".detail-head");
    const doorsEl = head && head.querySelector(".detail-doors");
    if (doorsEl) doorsEl.insertBefore(glass, doorsEl.firstChild);
    else if (head) head.appendChild(glass);
    // the glass speaks its name on hover — the app's own card,
    // the crown glass's own words, never the platform's grey
    // tooltip. It parks under the glass, right-hugging its
    // icon, clamped inside the pane's own column
    let glassCard = null;
    const glassKill = () => {
      if (glassCard) { glassCard.remove(); glassCard = null; }
    };
    glass.addEventListener("pointerenter", (ev) => {
      if (ev.pointerType === "touch") return;
      glassKill();
      const card = document.createElement("div");
      card.className = "lit-card";
      card.innerHTML = `<div class="lit-card-t">search the ` +
        `${vid ? "videos" : "papers"}</div>` +
        `<div class="lit-card-s">click, or \u2318F / Ctrl+F</div>`;
      const pr = this.el.getBoundingClientRect();
      card.style.maxWidth =
        "min(280px, " + Math.max(60, pr.width - 8) + "px)";
      document.body.appendChild(card);
      const r = glass.getBoundingClientRect();
      card.style.left =
        Math.max(pr.left + 4, r.right - card.offsetWidth) + "px";
      card.style.top = (r.bottom + 10) + "px";
      glassCard = card;
    });
    glass.addEventListener("pointerleave", glassKill);
    glass.addEventListener("click", glassKill);
    const setIcon = (open) => {
      glass.setAttribute("aria-expanded", String(open));
      glass.innerHTML = open ? xSvg : magSvg;
    };
    return { glass, setIcon };
  },

  /** the ONE scope menu, spoken by the graph's bar and the
   *  rows' own alike: the record's bodies as a checkbox list,
   *  "all" ticking the lot, the last box never coming off,
   *  any change re-running the live query. Owns the pill's
   *  hover card too — the card says the fields, the menu
   *  changes them, one hand for both. Returns the wording's
   *  setter and the menu's close, for Escape and teardown */
  _scopeMenuMount(sBtn, scopes, SCOPES, rerun) {
    const setScope = scopeMount(sBtn,
      scopeWording(scopes, SCOPES));
    let smenu = null;
    const scopeCardKill = scopeCard(sBtn, this.el, () => !!smenu);
    const menuClose = () => {
      if (smenu) { smenu.remove(); smenu = null; }
    };
    const menuPaint = () => {
      const mk = (key, name, on) => {
        const b = document.createElement("button");
        b.className = "lit-find-opt";
        b.dataset.scope = key;
        b.innerHTML = `<span class="lit-find-cb` +
          (on ? " on" : "") + `"></span>` + name;
        b.addEventListener("click", () => {
          if (key === "all") {
            if (scopes.size === SCOPES.length) {
              scopes.clear(); scopes.add("title");
            } else SCOPES.forEach(s => scopes.add(s));
          } else if (scopes.has(key)) {
            if (scopes.size > 1) scopes.delete(key);
          } else scopes.add(key);
          setScope(scopeWording(scopes, SCOPES));
          menuPaint();
          rerun();
        });
        return b;
      };
      smenu.replaceChildren(
        mk("all", "all", scopes.size === SCOPES.length),
        ...SCOPES.map(s => mk(s, s, scopes.has(s))));
    };
    const menuOpen = () => {
      menuClose();
      smenu = document.createElement("div");
      smenu.className = "ctx-menu lit-find-menu";
      menuPaint();
      // the scope menu rides the pane's space with every other
      // popover — window-anchored placement drifts under
      // browser zoom and Safari's pinch
      this.el.appendChild(smenu);
      const r = sBtn.getBoundingClientRect();
      const pr = this.el.getBoundingClientRect();
      smenu.style.left = Math.max(8, Math.min(r.left - pr.left,
        this.el.clientWidth - smenu.offsetWidth - 8)) + "px";
      smenu.style.top = Math.min(r.bottom + 6 - pr.top,
        this.el.clientHeight - smenu.offsetHeight - 8) + "px";
    };
    sBtn.addEventListener("click", () => {
      scopeCardKill();   // the menu replaces the card
      smenu ? menuClose() : menuOpen();
    });
    document.addEventListener("pointerdown", (ev) => {
      if (smenu && !smenu.contains(ev.target) &&
        !sBtn.contains(ev.target)) menuClose();
    });
    return { setScope, menuClose };
  },

  /** a bundle read as ROWS keeps the whole search: the same
   *  bar at the head's right, the same fields (a record's
   *  title, its note, its abstract, the pdf whole), the same
   *  walk. The rows that carry the word keep their ink while
   *  the rest ghosts — the graph's own dim language — every
   *  carrier's dot wears the find's cream ring and the walked
   *  one the rose, ‹ › steps the occurrences with the window
   *  beside the row saying where the word was found */
  _wireListFind() {
    const rows = [...this._sections.querySelectorAll(
      ".lit-row, .video-row")];
    if (!rows.length) return;
    const { model } = this.ctx.getState();
    const bnd = model.get(this._shownId);
    const vid = !!(bnd && bnd.kind === "video");
    const bar = document.createElement("div");
    bar.className = "lit-find";
    bar.innerHTML = findBarMarkup(vid);
    if (!this._findBarMount(bar)) return;
    const qEl = bar.querySelector(".lit-find-q");
    const cnt = bar.querySelector(".lit-find-n");
    const SCOPES = vid
      ? ["title", "summary"] : ["title", "abstract", "summary", "pdf"];
    const scopes = new Set(["title"]);
    let hits = [];                 // one entry per occurrence
    let hi = -1;                   // the walk's finger
    let stok = 0;                  // async runs: last one wins
    let fwin = null;               // the window beside the row
    const GHOST = .15;             // the canvas's dim
    const rowId = (row) => {
      if (row.dataset.id) return row.dataset.id;
      const l = row.querySelector(".edge-link");
      return l ? l.dataset.id : null;
    };
    const findIn = (text, q) => {
      const hay = text.toLowerCase(), res = [];
      let at = hay.indexOf(q);
      while (at >= 0) {
        res.push([at, at + q.length]);
        at = hay.indexOf(q, at + q.length);
      }
      return res;
    };
    // the rings and the ghosts — the rows' own dialect of the
    // graph's paint
    const paint = () => {
      const lit = new Set(hits.map(h => h.row));
      for (const row of rows) {
        row.style.opacity = lit.has(row) ? "" : GHOST;
        const dot = row.querySelector(".row-dot");
        if (dot) dot.classList.toggle("found", lit.has(row));
      }
    };
    const findKill = () => {
      hits = []; hi = -1; stok++;
      // a search laid down by hand stays down — the x and
      // Escape end it for good, wandering does not
      litSearchMem.delete(this._shownId);
      cnt.textContent = "";
      for (const row of rows) {
        row.style.opacity = "";
        row.classList.remove("cur");
        const dot = row.querySelector(".row-dot");
        if (dot) dot.classList.remove("found");
      }
      if (fwin) { fwin.remove(); fwin = null; }
    };
    const saveMem = () => {
      if (this._shownId == null) return;
      if (!qEl.value.trim()) return;
      // the same memory the graph's view keeps, minus the
      // camera the rows never had: query, fields, the walk's
      // own place
      litSearchMem.set(this._shownId,
        { q: qEl.value, scopes: [...scopes], hi });
    };
    // the window beside the row: the same card the graph's
    // walk speaks, placed by the row's own box — the sticky
    // head's band is the floor it never parks beneath
    const winPlace = (h) => {
      if (!fwin) return;
      const cw = fwin.offsetWidth, ch = fwin.offsetHeight;
      const rr = h.row.getBoundingClientRect();
      const pr = this.el.getBoundingClientRect();
      const hb = this.el.querySelector(".detail-head");
      const hbr = hb && hb.getBoundingClientRect();
      const floor = hbr
        ? Math.max(8, hbr.bottom - pr.top + 8) : 8;
      let left = rr.right + 14 - pr.left;
      if (left + cw > this.el.clientWidth - 8)
        left = Math.max(8, this.el.clientWidth - cw - 8);
      const top = Math.max(floor, Math.min(rr.top - 24 - pr.top,
        this.el.clientHeight - ch - 8));
      fwin.style.left = Math.max(8, left) + "px";
      fwin.style.top = top + "px";
    };
    const winShow = (h) => {
      if (fwin) fwin.remove();
      fwin = document.createElement("div");
      fwin.className = "lit-card lit-findwin";
      const mine = hits.filter(x => x.row === h.row).length;
      const pre = h.text.slice(Math.max(0, h.s - 60), h.s);
      const post = h.text.slice(h.e, h.e + 90);
      fwin.innerHTML =
        `<div class="lit-findwin-h">` +
        `<span class="lit-card-a">in ${esc(h.label)}</span>` +
        `<span class="lit-findwin-c">${mine} hit` +
        `${mine === 1 ? "" : "s"}</span>` +
        `</div>` +
        `<div class="lit-findwin-t">` +
        (h.s > 60 ? "… " : "") + esc(pre) +
        `<mark>${esc(h.text.slice(h.s, h.e))}</mark>` +
        esc(post) +
        (h.e + 90 < h.text.length ? " …" : "") +
        `</div>` +
        `<span class="lit-findwin-open">${vid ? "video" : "paper"} ↗</span>`;
      const lnk = fwin.querySelector(".lit-findwin-open");
      lnk.addEventListener("click", (ev) => {
        ev.stopPropagation();
        this._open(h.id, false);
      });
      // the link speaks the house right-click and middle click,
      // the same language every other way into a record speaks
      fwin.addEventListener("contextmenu", (ev) => {
        const open = ev.target.closest(".lit-findwin-open");
        if (!open) return;
        ev.preventDefault();
        this._menu(open, h.id);
      });
      fwin.addEventListener("auxclick", (ev) => {
        if (ev.button !== 1 ||
            !ev.target.closest(".lit-findwin-open")) return;
        ev.preventDefault();
        this._open(h.id, true);
      });
      this.el.appendChild(fwin);
      winPlace(h);
    };
    const showHit = () => {
      const h = hits[hi];
      if (!h) return;
      for (const row of rows) {
        const cur = row === h.row;
        row.classList.toggle("cur", cur);
        if (cur) row.scrollIntoView({ block: "center" });
      }
      winShow(h);
    };
    const runSearch = async () => {
      const q = qEl.value.trim().toLowerCase();
      const t = ++stok;
      if (!q) { findKill(); return; }
      const srcs = [];
      let pdfDone = 0;
      const wantsPdf = scopes.has("pdf");
      for (const row of rows) {
        const id = rowId(row);
        const n = id && model.get(id);
        if (!n) continue;
        for (const sc of SCOPES) {
          if (!scopes.has(sc)) continue;
          if (sc === "title") {
            srcs.push({ row, id, label: "Title",
              texts: [n.paperTitle || n.videoTitle ||
                n.title || ""] });
          } else if (sc === "abstract") {
            srcs.push({ row, id, label: "Abstract",
              texts: [((n && n.abstract) || "")
                .replace(/\s+/g, " ")] });
          } else if (sc === "summary") {
            // the note as it reads: link labels stay, their
            // urls go — the search follows the visible words
            srcs.push({ row, id, label: "Summary",
              texts: [((n && n.docText) || "")
                .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
                .replace(/\s+/g, " ")] });
          } else {
            // the pdfs read whole, page by page — parsed once,
            // cached forever (the reader shares the cache)
            if (wantsPdf)
              cnt.textContent = "reading " + (++pdfDone) +
                "/" + rows.length + "…";
            const src = await this._pdfSource(n);
            if (t !== stok) return;
            if (!src) continue;
            const r = await pdfTextOf(src);
            if (t !== stok) return;
            srcs.push({ row, id, label: "PDF",
              texts: r.pages.map(p => p.replace(/\s+/g, " ")) });
          }
        }
      }
      hits = [];
      for (const src of srcs)
        src.texts.forEach((txt, pi) => {
          for (const [s, e] of findIn(txt, q))
            hits.push({ row: src.row, id: src.id,
              label: src.label === "PDF"
                ? `PDF p.${pi + 1}` : src.label,
              text: txt, s, e });
        });
      paint();
      hi = hits.length ? 0 : -1;
      cnt.textContent = hits.length
        ? (hi + 1) + "/" + hits.length : "none";
      saveMem();
      if (hits.length) showHit();
      else if (fwin) { fwin.remove(); fwin = null; }
    };
    let deb = null;
    qEl.addEventListener("input", () => {
      clearTimeout(deb);
      deb = setTimeout(runSearch, 250);
    });
    qEl.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter") {
        ev.preventDefault();
        walk(ev.shiftKey ? -1 : 1);
      } else if (ev.key === "Escape") {
        qEl.value = ""; findKill(); menuClose();
      }
    });
    const walk = (d) => {
      if (!hits.length) return;
      hi = (hi + d + hits.length) % hits.length;
      cnt.textContent = (hi + 1) + "/" + hits.length;
      saveMem();
      showHit();
    };
    bar.querySelector(".lit-find-prev")
      .addEventListener("click", () => walk(-1));
    bar.querySelector(".lit-find-next")
      .addEventListener("click", () => walk(1));
    // while a search lives, a row is more than a jump: a
    // carrier's click lands the walk on that row's first
    // hit — the index moves, the count tells it, the rose
    // ring and the window move there, the row scrolling
    // into view — and a row without a hit answers nothing
    // at all while the query lives: the way into a record
    // during a search is the window's own link alone, the
    // graph's own law. Capture takes the click before the
    // row's own bindings can navigate
    this._sections.addEventListener("click", (ev) => {
      if (!hits.length) return;
      const row = ev.target.closest(".lit-row, .video-row");
      if (!row || !rows.includes(row)) return;
      ev.stopPropagation();
      const k = hits.findIndex(h => h.row === row);
      if (k < 0) return;
      hi = k;
      cnt.textContent = (hi + 1) + "/" + hits.length;
      saveMem();
      showHit();
    }, true);
    // the x lays the whole search down and hands the keyboard
    // back — the fastest way to a clean list
    bar.querySelector(".lit-find-x")
      .addEventListener("click", () => {
        qEl.value = ""; findKill(); qEl.focus();
      });
    bar.classList.add("off");
    const { glass, setIcon: glassSet } = this._findGlassMount(vid);
    const barSet = (open, focus = true) => {
      bar.classList.toggle("off", !open);
      glassSet(open);
      if (open) { if (focus) qEl.focus(); }
      else { qEl.value = ""; findKill(); }
    };
    glass.addEventListener("click", () =>
      barSet(bar.classList.contains("off")));
    this.litFindFocus = () => barSet(true);
    const sBtn = bar.querySelector(".lit-find-scope");
    const { setScope, menuClose } =
      this._scopeMenuMount(sBtn, scopes, SCOPES,
        () => { if (qEl.value.trim()) runSearch(); });
    // and what was left behind rises again: the reader's query
    // in the field, the fields ticked, the walk's own place —
    // landing on the row that was left, not the list's top
    {
      const mem = litSearchMem.get(this._shownId);
      if (mem && mem.q) {
        barSet(true, false);
        qEl.value = mem.q;
        scopes.clear();
        mem.scopes.forEach(s => scopes.add(s));
        setScope(scopeWording(scopes, SCOPES));
        const wantHi = mem.hi;
        runSearch().then(() => {
          if (qEl.value.trim() !== mem.q) return;
          if (wantHi >= 0 && wantHi < hits.length) {
            hi = wantHi;
            cnt.textContent = (hi + 1) + "/" + hits.length;
            showHit();
            saveMem();
          }
        });
      }
    }
  },

  /** The detail pane reads the whole node document. Only the
   *  leading title is redundant; section headings and everything
   *  after them remain part of the authored content. */
  _documentBody(node) {
    return (node.docText || "")
      .replace(/^#[^\n]*\n+/, "").trim();
  },
};
