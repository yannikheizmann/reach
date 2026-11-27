"""The reach MCP tool registry.

Every MCP tool registers itself here exactly once, via the
@register decorator, and the registry is the single source of
truth for what exists: `reach-mcp --list-tools` prints the
overview, and the `reach_tools_overview` tool answers it live
inside a session. Adding a tool = one module in tools/ plus one
import line in tools/__init__.py — nothing else.
"""
import importlib

TOOLS = []          # in registration order


def register(name, description, params=None):
    """Declare an MCP tool. The decorated function receives the
    JSON `arguments` object's keys as keyword arguments and
    returns a markdown string (or raises — the protocol turns
    any exception into an isError reply, never a dead server).

    params: list of (name, type, description, required) tuples
    describing the input schema — keep it small; every tool
    takes `project` (the project root) unless it is global.
    """
    def deco(fn):
        TOOLS.append({
            "name": name,
            "description": description.strip(),
            "inputSchema": {
                "type": "object",
                "properties": {
                    p[0]: {"type": p[1], "description": p[2]}
                    for p in (params or [])
                },
                "required": [p[0] for p in (params or []) if p[3]],
            },
            "fn": fn,
        })
        return fn
    return deco


def by_name(name):
    for t in TOOLS:
        if t["name"] == name:
            return t
    return None


def overview():
    """The living overview of every registered tool — one line
    each, the same text the server advertises in tools/list."""
    lines = ["reach MCP tools (%d):" % len(TOOLS)]
    for t in TOOLS:
        req = ", ".join(p for p in t["inputSchema"]["properties"]
                        if p in t["inputSchema"]["required"]) or "-"
        lines.append("  %s (%s)\n    %s"
                     % (t["name"], req,
                        " ".join(t["description"].split())))
    return "\n".join(lines)


def load_tools():
    """Import the tool modules so their @register decorators run.
    Idempotent; called by the server before serving."""
    importlib.import_module("reach.mcp.tools")
    return TOOLS
