---
title: Documentation
---

# Documentation

reach compiles a folder tree of Markdown files into an interactive
graph of a topic: its subtopics, its literature, and the relations
between them. People read the graph in a browser; AI agents query it
through MCP tools.

![The reach webapp showing the example project on deep learning.](assets/demo/graph.png)

The example shown is [`examples/deep-learning`](https://github.com/yannikheizmann/reach/tree/main/examples/deep-learning)
in the repository. It also runs as a [live demo](demo/) in the
browser; the only feature missing there is the built-in PDF reader,
which needs reach's local server.

## Guides

- [Authoring a project](authoring.md): the folder structure, `.meta`
  files, literature, relations, and the compile's warnings.
- [Reading the graph](webapp.md): the canvas, search, the rail, the
  pane, and deep links.

## Reference

- [FORMAT.md](https://github.com/yannikheizmann/reach/blob/main/FORMAT.md):
  the format specification.
- [README](https://github.com/yannikheizmann/reach#readme):
  installation and the MCP tools.
