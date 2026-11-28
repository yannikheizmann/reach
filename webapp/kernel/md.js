/** kernel/md — the app's one markdown voice. The pane's folds,
 *  the papers' abstracts, the hover cards' breaths: every
 *  research text is .md, and every surface renders it the way
 *  VS Code's preview would — marked for the structure (fat,
 *  italic, code, lists, tables, images), KaTeX for the math
 *  ($...$ inline, $$...$$ display), and nothing raw ever
 *  reaches a reader's eyes.
 *
 *  Inline mode is for the cards' hints: the block structures
 *  are meaningless in a clamped breath, so only the inline
 *  marks render — fat, italic, code, links, math — and
 *  display math settles down to inline so a card never breaks
 *  its clamp on a block.
 *
 *  No dependencies of its own: marked and katex arrive as
 *  vendor globals, and if either is missing the text degrades
 *  to escaped plain words — never markup, never broken. */

const escH = (s) => String(s).replace(/[&<>"]/g,
  c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

/** Pull the math and the code out of the source: fenced code
 *  and code spans first (a `$` inside backticks is money, not
 *  math), then the math delimiters on what remains. Code comes
 *  back before marked parses (it must render the code); math
 *  rides through as a placeholder and becomes KaTeX after. */
function _extract(src) {
  const code = [];
  const math = [];
  let text = src.replace(
    /```[\s\S]*?(?:```|$)|~~~[\s\S]*?(?:~~~|$)|`+[^`\n]*?`+/g,
    (m) => `%%C${code.push(m) - 1}%%`);
  const take = (tex, display) => {
    const t = tex.trim();
    if (!t) return " ";
    return `%%M${math.push({ tex: t, display }) - 1}%%`;
  };
  text = text
    .replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => take(t, true))
    .replace(/\\\[([\s\S]+?)\\\]/g, (_, t) => take(t, true))
    .replace(/\\\(([\s\S]+?)\\\)/g, (_, t) => take(t, false))
    .replace(/\$([^\s$][^$\n]*?)\$/g, (_, t) => take(t, false));
  text = text.replace(/%%C(\d+)%%/g,
    (_, i) => code[+i]);
  return { text, math };
}

/** Render markdown to HTML. opts.inline: only the inline marks
 *  (cards' hints); opts.mode passthrough none — keep it two. */
export function md(src, opts) {
  const inline = !!(opts && opts.inline);
  if (src == null || src === "") return "";
  const s = String(src);
  if (!window.marked) return inline ? escH(s) : `<p>${escH(s)}</p>`;
  const { text, math } = _extract(s);
  let html = inline ? window.marked.parseInline(text)
    : window.marked.parse(text);
  if (math.length)
    html = html.replace(/%%M(\d+)%%/g, (m, i) => {
      const mm = math[+i];
      if (!window.katex) return escH(mm.tex);
      try {
        return window.katex.renderToString(mm.tex, {
          // a card's breath never carries a block: display
          // math settles to inline under the inline mode
          displayMode: mm.display && !inline,
          throwOnError: false,
        });
      } catch (e) { return escH(mm.tex); }
    });
  return html;
}
