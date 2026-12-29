"""Local console and self-contained replay generator for fictional cases."""
import json
import sys
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from billing import INVOICES
from demo import investigate

CASES = {
    "support": ["VPN disconnected for the whole team", "My account is locked", "Printer shows a paper jam",
                "My email is stuck in the outbox", "It stopped working", "Office wifi is slow"],
    "billing": list(INVOICES)
}
PAGE = Path(__file__).with_name("console.html").read_text(encoding="utf-8")


def page(offline):
    samples = {key: {q: investigate(key, q) if offline else None for q in queries}
               for key, queries in CASES.items()}
    return PAGE.replace("/*SAMPLES*/null", json.dumps(samples).replace("<", r"\u003c"))


class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body, mime="application/json"):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path != "/":
            return self.reply(404, "{}")
        self.reply(200, page(False), "text/html")

    def do_POST(self):
        if self.path != "/run" or self.headers.get_content_type() != "application/json":
            return self.reply(400, "{}")
        if self.headers.get("Origin") not in (None, "http://127.0.0.1:8765", "http://localhost:8765"):
            return self.reply(403, "{}")
        try:
            n = int(self.headers.get("Content-Length", "0"))
            if not 0 < n <= 4096:
                raise ValueError
            payload = json.loads(self.rfile.read(n))
            if not isinstance(payload, dict):
                raise ValueError
            result = investigate(payload["agent"], payload["query"], payload.get("model") is True)
        except (ValueError, KeyError, TypeError):
            return self.reply(400, '{"error":"Choose a listed invoice or enter a valid support ticket."}')
        self.reply(200, json.dumps(result))


if __name__ == "__main__":
    if "--export" in sys.argv:
        Path("Agent-Demo.html").write_text(page(True), encoding="utf-8")
    else:
        print("Open http://127.0.0.1:8765", flush=True)
        ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
