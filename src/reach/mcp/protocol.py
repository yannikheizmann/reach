"""The MCP wire protocol for reach: JSON-RPC 2.0, newline-
delimited, over stdio (the current MCP stdio transport).
Stdlib only — same discipline as the rest of reach.

Implemented surface: initialize / notifications/initialized /
ping / tools/list / tools/call. Notifications are consumed
silently; unknown methods answer the standard -32601. A tool
exception becomes an isError reply — the server never dies on a
bad project path or a crawling error.
"""
import json
import sys
import traceback

PROTOCOL = "2025-06-18"
SERVER_INFO = {"name": "reach", "version": "0.1.0"}


def _result(req_id, result):
    sys.stdout.write(json.dumps(
        {"jsonrpc": "2.0", "id": req_id, "result": result}) + "\n")
    sys.stdout.flush()


def _error(req_id, code, message):
    sys.stdout.write(json.dumps(
        {"jsonrpc": "2.0", "id": req_id,
         "error": {"code": code, "message": message}}) + "\n")
    sys.stdout.flush()


def _tool_result(text, is_error=False):
    return {"content": [{"type": "text", "text": text}],
            "isError": is_error}


def serve_stdio(tools):
    """The server loop. `tools` is the registry's TOOLS list
    (already loaded)."""
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            _error(None, -32700, "parse error")
            continue
        if "id" not in msg:            # a notification — consume it
            continue
        method = msg.get("method")
        params = msg.get("params") or {}
        rid = msg["id"]
        if method == "initialize":
            _result(rid, {
                "protocolVersion": params.get(
                    "protocolVersion", PROTOCOL),
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": SERVER_INFO,
            })
        elif method == "ping":
            _result(rid, {})
        elif method == "tools/list":
            _result(rid, {"tools": [
                {"name": t["name"], "description": t["description"],
                 "inputSchema": t["inputSchema"]} for t in tools]})
        elif method == "tools/call":
            name = params.get("name")
            t = next((x for x in tools if x["name"] == name), None)
            if not t:
                _error(rid, -32602, "unknown tool: %r" % name)
                continue
            args = params.get("arguments") or {}
            unknown = set(args) - set(
                t["inputSchema"]["properties"])
            if unknown:
                _result(rid, _tool_result(
                    "unknown argument(s): %s — schema: %s"
                    % (", ".join(sorted(unknown)),
                       json.dumps(t["inputSchema"])), True))
                continue
            try:
                _result(rid, _tool_result(t["fn"](**args)))
            except SystemExit as e:
                _result(rid, _tool_result(str(e), True))
            except Exception:
                _result(rid, _tool_result(
                    "%s\n%s" % (traceback.format_exc(),
                                "the project may not match the "
                                "reach format"), True))
        elif method == "resources/list":
            _result(rid, {"resources": []})
        elif method == "prompts/list":
            _result(rid, {"prompts": []})
        else:
            _error(rid, -32601, "method not found: %r" % method)
