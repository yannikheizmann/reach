"""reach_tools_overview — the registry, answerable live.

The one place an agent can always ask "what reach tools exist
right now?" — the same overview `reach-mcp --list-tools`
prints. New tools register themselves (reach/mcp/registry.py)
and appear here automatically.
"""

from ..registry import overview as _overview, register


@register(
    "reach_tools_overview",
    """List every registered reach MCP tool with its arguments —
    the living overview of the toolbox. Ask this first in a
    session to see what reach can do for you.""",
    [])
def reach_tools_overview():
    return _overview()
