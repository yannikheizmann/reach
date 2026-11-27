"""reach MCP tools — one module per tool; this package import
is what makes every @register decorator run (see
reach/mcp/registry.py)."""
from . import check, graph, literature, overview  # noqa: F401
