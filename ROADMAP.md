# reach — MVP finalization roadmap

**Checkpoint (done, `132d669`)**: the `.meta` field law landed.
reach now is what it wants to be: **graph visualization for notes** —
a folder tree of markdown, compiled into a traversable graph webapp,
intuitive for a human and for an agent. This state serves its
purpose; everything below builds on it toward release.

## 1. Documentation

- [ ] **Authoring guide for humans**: how to write the `.md` files
      by hand so they work with the framework — layout, `.meta`
      (front matter `id`/`hide` only, first `#` line = title, the
      body = the summary), folder slugs, `_literature/`,
      `.edges`, `GRAPH.json`, and the compile loop with its
      warnings as the conformance gate.
- [ ] **Agent instructions**: the same protocol, written as
      agent-facing instructions — the `reach-author` SKILL;
      verify it is complete against the human guide (they are the
      same protocol, two voices).
- [ ] **Webapp user guide**: where to click for what — rings and
      strands, hover cards, the pane and its tabs, search and its
      scopes, the rail, collapse/expand, cross-links, literature
      pages and pdf reading.
- [ ] **Skill description + README capture the true idea**: reach
      shows topics summarized and visualized — folders of `.md`
      (written by the user or by an agent summarizing a field),
      the structure, and its literature.

## 2. Traversal MCP tools

- [ ] survey existing work on representing (code)bases as graphs
      for agents to traverse — there are many repos out there;
      reuse the good ideas.
- [ ] build the tool set an agent needs to walk the graph and
      retrieve knowledge: children/parents/neighborhood, subtree
      reads, node search, `@id` resolution, edge following, a
      node's full voice (its document), literature access
      (abstracts, notes, pdfs).

## 3. Repo cleanup — release ready

- [ ] no unnecessary files in the repo.
- [ ] git history cleanup.
- [ ] draw the website out of this repo into its own repo
      (`reach-website` or so); adjust/update that page to the
      current MVP.

## 4. Release & advertising

- [ ] once clean, documented, website up: a plan for how to
      advertise — online forums on note apps, Studysmarter (de),
      LinkedIn posts, maybe a strategy of running an agent live
      to create a small project from scratch (and asking readers
      to star the repo).
