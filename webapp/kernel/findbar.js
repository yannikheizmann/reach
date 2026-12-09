/**
 * kernel/findbar — the ONE scope button, shared by every search
 * bar the app carries: the canvas crown's graph bar and the
 * pane's own papers/videos bar. One DOM — the ▾ alone, a DRAWN
 * triangle, so every platform renders the same mark — and one
 * wording of what is selected, kept for the hover card that
 * alone says it: no label ever rides the bar itself, so the
 * pill keeps one fixed compact box wherever it stands and the
 * field's margins to its neighbours never move. Wherever a
 * bar stands, this is its voice.
 */

// the wording of what is selected: all, all but the one body
// missing, or the chain of what is on — the same three words
// every bar speaks, said by the pill's hover card alone
export const scopeWording = (set, scopes) =>
  set.size === scopes.length ? "all"
  : set.size === scopes.length - 1
    ? "all but " + scopes.find((s) => !set.has(s))
    : [...set].join("+");

// the button's own DOM: the ▾ alone — the marker that opens
// the menu. The selected fields never ride the bar again; the
// card says them. Returns the wording's setter — the only hand
// that ever writes what the card will say
export const scopeMount = (btn, text) => {
  btn.innerHTML = `<span class="lit-find-c" aria-hidden="true">` +
    `</span>`;
  btn._scopeWords = text || "";
  return (t) => { btn._scopeWords = t; };
};

// the hover card: the fields the search reads — the words the
// bar itself no longer carries — said by the app's own card,
// never the platform's grey tooltip (banned app-wide). It parks
// under the button, clamped inside the view the bar lives in,
// and never rises while its own menu stands (the menu replaces
// the card) or under a finger. Returns the card's kill
export const scopeCard = (btn, clampEl, busy) => {
  let card = null;
  const kill = () => {
    if (card) { card.remove(); card = null; }
  };
  btn.addEventListener("pointerenter", (ev) => {
    if (ev.pointerType === "touch") return;
    kill();
    if (busy && busy()) return;
    card = document.createElement("div");
    card.className = "lit-card";
    card.innerHTML =
      `<div class="lit-card-t">${btn._scopeWords}</div>` +
      `<div class="lit-card-s">click to choose the fields the ` +
      `search reads</div>`;
    const cr = clampEl && clampEl.getBoundingClientRect();
    if (cr && cr.width > 0)
      card.style.maxWidth =
        "min(280px, " + Math.max(60, cr.width - 8) + "px)";
    document.body.appendChild(card);
    const r = btn.getBoundingClientRect();
    card.style.left = (cr && cr.width > 0
      ? Math.max(cr.left + 4,
          Math.min(r.left, cr.right - card.offsetWidth - 4))
      : r.left) + "px";
    card.style.top = (r.bottom + 10) + "px";
  });
  btn.addEventListener("pointerleave", kill);
  return kill;
};
