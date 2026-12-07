# Working on reach

Read `DEVELOPMENT.md` for the current architecture, checks, and related projects.
`FORMAT.md` defines the project format; `CONTRIBUTING.md` explains contribution
and licensing rules. Use `.opencode/skill/reach-author/SKILL.md` when authoring a
knowledge project, not when merely changing the application.

## Preserve these boundaries

- `reach` is the compiler, MCP server, and viewer. The ML encyclopedia is a
  separate sibling repository, `reach-machine-learning`, not application code.
- Both bundled examples stay: Transformers is the public demo; Deep Learning
  is used by the trailer and recordings.
- Do not stage local ML builds from `webapp/data/` or their data-version change
  in `webapp/index.html` when committing application work. Inspect every diff.
- Do not reset, delete, or overwrite unrelated working-tree changes.
- Capture/recording tools and personal release plans stay outside the public
  repository. App visuals must come from the actual app, not mock diagrams.
- Documentation and README prose should be clear and avoid em dashes.
- The license is source-available, not OSI open source. Preserve third-party
  notices and do not silently change licensing.

## Before calling a viewer change complete

- Run the Python and JavaScript checks in `DEVELOPMENT.md`.
- Exercise the browser `?selftest=1` checks on Transformers and a dense graph.
- Test WebKit for rendering/camera changes; Chrome-only results missed a severe
  long-dashed-curve rendering cost in Safari.
- Re-stamp generated module/style hashes after editing shipped assets. Do not
  leave a newer module behind an old import-map URL.
- Preserve graph membership, content, search results, and interaction semantics
  unless the user explicitly asks to change them.
- For layout changes, check spacing, actual label geometry, parent/fan
  centering, overlap diagnostics, and one/two-strand graph worlds.

## Release discipline

Stage explicit files. When asked to commit/push, do so and report the commit.
Never claim a deployment is live solely because a push succeeded: check Pages.
Making a repository public does not retroactively fix or rerun a failed build.
