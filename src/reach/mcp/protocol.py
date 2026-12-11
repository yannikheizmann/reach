"""The MCP wire protocol for reach: JSON-RPC 2.0. The protocol
itself is transport-free — `handle` is one message in, one
response object out — and the transports sit on top: stdio
(newline-delimited, the MCP stdio transport) and HTTP
(single-shot POSTs, the streamable HTTP transport). Stdlib
only — same discipline as the rest of reach.

Implemented surface: initialize / notifications/initialized /
ping / tools/list / tools/call (plus the empty resources/list
and prompts/list). Notifications are consumed silently; unknown
methods answer the standard -32601. A tool exception becomes an
isError reply — the server never dies on a bad project path or
a crawling error.
"""
import json
import sys
import traceback

PROTOCOL = "2025-06-18"
SERVER_INFO = {"name": "reach", "version": "0.1.0"}


def _response(req_id, result=None, error=None):
    """The JSON-RPC 2.0 envelope: always an id, exactly one of
    result/error."""
    resp = {"jsonrpc": "2.0", "id": req_id}
    if error is not None:
        resp["error"] = error
    else:
        resp["result"] = result
    return resp


def _tool_result(text, is_error=False):
    return {"content": [{"type": "text", "text": text}],
            "isError": is_error}


def handle(msg, tools):
    """One JSON-RPC message in, its response object out. None
    means notification: consumed, no reply ever. Pure — the
    transports do the reading and the writing."""
    if not isinstance(msg, dict) or "id" not in msg:
        return None
    rid = msg["id"]
    method = msg.get("method")
    params = msg.get("params") or {}
    if method == "initialize":
        return _response(rid, {
            "protocolVersion": params.get(
                "protocolVersion", PROTOCOL),
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": SERVER_INFO,
        })
    if method == "ping":
        return _response(rid, {})
    if method == "tools/list":
        return _response(rid, {"tools": [
            {"name": t["name"], "description": t["description"],
             "inputSchema": t["inputSchema"]} for t in tools]})
    if method == "tools/call":
        name = params.get("name")
        t = next((x for x in tools if x["name"] == name), None)
        if not t:
            return _response(rid, error={
                "code": -32602, "message": "unknown tool: %r" % name})
        args = params.get("arguments") or {}
        unknown = set(args) - set(t["inputSchema"]["properties"])
        if unknown:
            return _response(rid, _tool_result(
                "unknown argument(s): %s — schema: %s"
                % (", ".join(sorted(unknown)),
                   json.dumps(t["inputSchema"])), True))
        try:
            res = t["fn"](**args)
        except SystemExit as e:
            return _response(rid, _tool_result(str(e), True))
        except Exception:
            return _response(rid, _tool_result(
                "%s\n%s" % (traceback.format_exc(),
                            "the project may not match the "
                            "reach format"), True))
        # a tool may answer with an image beside its words (a
        # note's page, for an image-capable model): the markdown
        # text plus one image content block, the MCP's own shape
        if isinstance(res, dict) and "image" in res:
            return _response(rid, {
                "content": [
                    {"type": "text", "text": res.get("text") or ""},
                    {"type": "image", **res["image"]}],
                "isError": False})
        return _response(rid, _tool_result(res))
    if method == "resources/list":
        return _response(rid, {"resources": []})
    if method == "prompts/list":
        return _response(rid, {"prompts": []})
    return _response(rid, error={
        "code": -32601, "message": "method not found: %r" % method})


def _write(resp):
    sys.stdout.write(json.dumps(resp) + "\n")
    sys.stdout.flush()


def serve_stdio(tools):
    """The stdio transport: newline-delimited JSON-RPC over the
    process's stdin/stdout. `tools` is the registry's TOOLS list
    (already loaded)."""
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            _write(_response(None, error={
                "code": -32700, "message": "parse error"}))
            continue
        resp = handle(msg, tools)
        if resp is not None:
            _write(resp)
