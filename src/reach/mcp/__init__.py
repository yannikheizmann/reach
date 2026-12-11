"""The reach MCP server.

`reach-mcp` speaks MCP (JSON-RPC 2.0) and exposes the reach
tool registry: the reading tools that traverse a compiled
graph, and the authoring tools that write one from scratch
(scaffold, node, compile, serve, deep link). Tools take the
project root as a per-call argument, so one server can serve
any number of projects.

    reach-mcp                  # serve MCP on stdio
    reach-mcp --http [PORT]    # serve MCP over HTTP (a chat's
                               # tunnel connects here)
    reach-mcp --list-tools     # print the tool overview

Adding a tool: one module in reach/mcp/tools/ decorated with
@register, plus its import in tools/__init__.py — the registry,
tools/list, and reach_tools_overview all pick it up.
"""
import argparse

from . import httpapi, protocol, registry


def main():
    ap = argparse.ArgumentParser(
        prog="reach-mcp",
        description="The reach MCP server. Serves MCP over stdio "
                    "(the transport of clients that launch a "
                    "process: Claude Desktop, OpenCode) or "
                    "streamable HTTP (--http, the transport of "
                    "clients that connect to a URL: ChatGPT's "
                    "custom MCP server, reached through a "
                    "tunnel).")
    ap.add_argument("--list-tools", action="store_true",
                    help="print every registered tool and exit")
    ap.add_argument("--http", nargs="?", const=8790, type=int,
                    metavar="PORT",
                    help="serve MCP over HTTP on 127.0.0.1 "
                         "(default port 8790) instead of stdio; "
                         "the endpoint is /mcp")
    ap.add_argument("--token", metavar="SECRET",
                    help="with --http: require Authorization: "
                         "Bearer <secret> on every request")
    a = ap.parse_args()
    tools = registry.load_tools()
    if not tools:
        raise SystemExit("no tools registered — tools/ is empty")
    if a.list_tools:
        print(registry.overview())
        return
    if a.http:
        httpapi.serve_http(tools, a.http, a.token)
    else:
        protocol.serve_stdio(tools)


if __name__ == "__main__":
    main()
