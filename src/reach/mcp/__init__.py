"""The reach MCP server.

`reach-mcp` speaks MCP (JSON-RPC 2.0, newline-delimited, over
stdio) and exposes the reach tool registry: the conformance
tools an agent uses to keep itself honest against the protocol
while working on a project. Tools take the project root as a
per-call argument, so one server can serve any number of
projects.

    reach-mcp                  # serve MCP on stdio
    reach-mcp --list-tools     # print the tool overview

Adding a tool: one module in reach/mcp/tools/ decorated with
@register, plus its import in tools/__init__.py — the registry,
tools/list, and reach_tools_overview all pick it up.
"""
import argparse

from . import protocol, registry


def main():
    ap = argparse.ArgumentParser(
        prog="reach-mcp",
        description="The reach MCP server (stdio). Point an MCP "
                    "client at it, or --list-tools for the "
                    "overview.")
    ap.add_argument("--list-tools", action="store_true",
                    help="print every registered tool and exit")
    a = ap.parse_args()
    tools = registry.load_tools()
    if not tools:
        raise SystemExit("no tools registered — tools/ is empty")
    if a.list_tools:
        print(registry.overview())
        return
    protocol.serve_stdio(tools)


if __name__ == "__main__":
    main()
