# contributing to reach

reach compiles a folder tree of markdown into a traversable
knowledge-graph webapp: for the human who wants to *see* a field,
and for the AI agents that work in it (MCP tools).

## the ground rules

- **`FORMAT.md` is the authority** on the project protocol. If a
  change touches the format (`.meta` fields, `.edges`, `GRAPH.json`,
  folder law), `FORMAT.md` changes with it, and so do the docs
  (`docs/authoring.md`, the SKILL, the protocol page in [reach-website](https://github.com/yannikheizmann/reach-website)),
  because they are the same protocol in different voices.
- **The crawl warnings are the conformance gate.** A structural
  change is done when `uv run reach <project>` reports no warnings
  (or `reach_check` says clean), not when the code runs.
- Changes to the crawler must keep existing projects compiling
  without new warnings, and their webapp rendering correctly.

## dev setup

```sh
uv sync
uv run reach examples/transformers --tree
cp -r webapp /tmp/reach-demo
uv run reach examples/transformers -o /tmp/reach-demo --serve 8735
```

`--tree` prints the compiled graph as an outline. The last two
commands compile into a scratch copy of the webapp and serve it, so
the repository's own `webapp/data` stays untouched. The webapp
has no build step: plain JS modules served from `webapp/`. The
crawler re-stamps the import-map hashes on every compile.

## where things live

| path | role |
|---|---|
| `src/reach/crawler.py` | the folder law, the field law, the compile |
| `src/reach/cli.py` | `reach`: crawl, `--tree`, `--serve` |
| `src/reach/mcp/` | the MCP tools (`check`, `traverse`, `viewer`, …) |
| `webapp/` | the viewer |
| `docs/` | the guides, served by GitHub Pages |
| `examples/transformers/` | the default example; `webapp/data` and the live demo are compiled from it |
| `examples/deep-learning/` | the example used in the trailer and documentation recordings |
| `docs/assets/demo/` | the trailer, documentation clips and screenshots, captured from the webapp running the Deep Learning example |
| `FORMAT.md` | the protocol spec |
| `projects/` | example projects (gitignored, local) |

The webapp is a small kernel plus one active set of modules:
`webapp/kernel/contracts.js` defines the interfaces (`DataSource`,
`Renderer`, `Layouter`, `DetailPanel`, `Theme`, `Widget`), the
implementations live in `webapp/ui/` and `webapp/layouts/`, and
`webapp/config.js` registers them. Open `webapp/index.html?selftest=1`
to run its end-to-end checks; the report lands in
`#selftest-result`.

## pull requests

- Small and described: what changes, why, and how you verified it
  (the crawl you ran, the page you checked).
- Commit messages: short, lowercase, declarative, such as "the field law:
  front matter is id + hide" rather than "updates".
- New MCP tool = one module in `src/reach/mcp/tools/` + one import
  in `tools/__init__.py`. Narrow tools that answer one question
  cheaply beat big configurable ones.
- Breaking protocol changes need a FORMAT.md version note.

## license

See [LICENSE](LICENSE), the reach Noncommercial Sharing and Internal Use
License. This is a source-available license, not an open-source license.

Contributions intentionally submitted for inclusion are subject to
Section 6. You retain copyright, and grant the owner permission to use,
sublicense, and commercialize the contribution under different terms.
Submit only material you have authority to license, and identify any
third-party material or restrictions. Private projects and modifications
are not contributions merely because they were created with reach.
