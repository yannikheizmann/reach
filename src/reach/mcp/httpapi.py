"""The streamable HTTP transport for the reach MCP server.

The same JSON-RPC 2.0 protocol as the stdio transport, served
as single-shot request/response over HTTP POST — this is what a
hosted chat needs: it cannot launch a local process, but it can
POST to a URL. Stateless by design: no sessions are assigned,
no server-push channel is opened (a stateless server has
nothing to push), so GET answers the spec's 405.

Stdlib only, like the rest of reach. Binds the loopback only:
pair it with a tunnel (cloudflared, ngrok) to let a remote
client in — the tunnel carries the exposure, reach stays on
127.0.0.1, and `--token` can demand a bearer key on top.
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import protocol

#: the one endpoint a client POSTs to ("/mcp/" tolerated)
_PATHS = ("/mcp", "/mcp/")


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "reach-mcp"

    def _deny(self, code, reason, allow=None):
        body = reason.encode("utf-8")
        self.send_response(code)
        if allow:
            self.send_header("Allow", allow)
        self.send_header("Content-Type",
                         "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        # GET is the SSE server-push channel; stateless reach has
        # nothing to push, so the spec's honest answer is 405
        self._deny(405, "MCP over HTTP is request/response: "
                        "POST /mcp", allow="POST")

    do_DELETE = do_GET      # session termination: none to end

    def do_POST(self):
        # the body is drained FIRST, before any check answers:
        # an early-exit reply that leaves bytes unread desyncs a
        # keep-alive connection (the next request line would
        # ride behind the stale body)
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = 0
        raw = self.rfile.read(n) if n else b""
        if self.path.split("?")[0] not in _PATHS:
            self._deny(404, "the endpoint is /mcp")
            return
        token = getattr(self.server, "token", None)
        if token and self.headers.get("Authorization") \
                != "Bearer " + token:
            self._deny(401, "a bearer token is required "
                            "(--token)")
            return
        try:
            msg = json.loads(raw.decode("utf-8"))
            if not isinstance(msg, dict):
                raise ValueError("one JSON-RPC message per POST")
        except (ValueError, UnicodeDecodeError):
            self._json(None, 400, error={
                "code": -32700, "message": "parse error"})
            return
        resp = protocol.handle(msg, self.server.tools)
        if resp is None:            # a notification: consumed
            self.send_response(202)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        self._json(resp, 200)

    def _json(self, resp, status, error=None):
        if resp is None:            # the parse-error envelope
            resp = {"jsonrpc": "2.0", "id": None, "error": error}
        data = json.dumps(resp).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        # keep the console readable: one short line per request
        sys.stderr.write("[reach-mcp] %s %s\n"
                         % (self.command, self.path))


def serve_http(tools, port, token=None):
    """The HTTP transport: reach-mcp --http [PORT]. Serves on
    127.0.0.1 forever (Ctrl+C to stop)."""
    httpd = ThreadingHTTPServer(("127.0.0.1", port), _Handler)
    httpd.tools = tools
    httpd.token = token
    print("reach MCP server listening on "
          "http://127.0.0.1:%d/mcp" % port, flush=True)
    print("(loopback only — a remote client reaches it through "
          "a tunnel)", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
