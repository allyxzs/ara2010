"""Local-only HTTP server: binds 127.0.0.1, JSON API + page."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import AGENT, PORT, result
from .web import PAGE_HTML


def handle(method, path, body=b""):
    """Pure request handler, returns (status, content_type, bytes)."""
    if path == "/" and method == "GET":
        return 200, "text/html; charset=utf-8", PAGE_HTML.encode()
    if path == "/api/health":
        return 200, "application/json", json.dumps({"ok": True, "agente": AGENT, "porta": PORT}).encode()
    if path == "/api/demo":
        return 200, "application/json", json.dumps(result()).encode()
    if path == "/api/simulate" and method == "POST":
        try:
            data = json.loads(body or b"{}")
            if not isinstance(data, dict):
                raise ValueError
        except Exception:
            return 400, "application/json", b'{"error":"invalid JSON"}'
        return 200, "application/json", json.dumps(result(data)).encode()
    return 404, "text/plain", b"not found"


class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = min(int(self.headers.get("Content-Length") or 0), 65536)
        status, ctype, payload = handle(method, self.path, self.rfile.read(length) if length else b"")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self): self._reply("GET")
    def do_POST(self): self._reply("POST")
    def log_message(self, *args): pass


def serve():
    print(f"ARA 2010 Swarm Robotics Simulator at http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
