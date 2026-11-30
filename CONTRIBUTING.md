# contributing to reach

reach compiles a folder tree of markdown into a traversable
knowledge-graph webapp — for the human who wants to *see* a field,
and for the AI agents that work in it (MCP tools).

## the ground rules

- **`FORMAT.md` is the authority** on the project protocol. If a
  change touches the format (`.meta` fields, `.edges`, `GRAPH.json`,
  folder law), `FORMAT.md` changes with it — and the docs
  (`docs/authoring.md`, the SKILL, the protocol page in [reach-website](https://github.com/yannikheizmann/reach-website)) follow,
  because they are the same protocol in different voices.
- **The crawl warnings are the conformance gate.** A structural
  change is done when `uv run reach <project>` reports no warnings
  (or `reach_check` says clean), not when the code runs.
- Don't break the toy corpus: `projects/toy-crossrefs` exists to be
  the minimal example — changes to the crawler must keep it
  compiling silent and its webapp rendering correct.

## dev setup

```sh
uv sync                     # or: uv run reach ... (uv manages it)
uv run reach projects/toy-crossrefs --tree
uv run reach projects/toy-crossrefs -o /tmp/reach-demo --serve 8735
```

No build step for the webapp — plain JS modules served from
`webapp/`. The crawler re-stamps import-map hashes on every compile.

## where things live

| path | role |
|---|---|
| `src/reach/crawler.py` | the folder law, the field law, the compile |
| `src/reach/cli.py` | `reach` — crawl, `--tree`, `--serve` |
| `src/reach/mcp/` | the 8 MCP tools (`check`, `traverse`, …) |
| `webapp/` | the viewer (codex + classic stylepacks) |
| `docs/` | the guides, served by GitHub Pages |
| `FORMAT.md` | the protocol spec |
| `projects/` | example projects (gitignored, local) |

## pull requests

- Small and described: what changes, why, and how you verified it
  (the crawl you ran, the page you checked).
- Commit messages: short, lowercase, declarative — "the field law:
  front matter is id + hide" rather than "updates".
- New MCP tool = one module in `src/reach/mcp/tools/` + one import
  in `tools/__init__.py`. Narrow tools that answer one question
  cheaply beat big configurable ones.
- Breaking protocol changes need a FORMAT.md version note.

## license

MIT — see `LICENSE`. By contributing you agree your contributions
are licensed under it.
