"""Local HTTP server (127.0.0.1 only, stdlib)."""
from __future__ import annotations
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import DEMO, atlas
from .web import PAGE

PORTA = 18620


def to_payload(data: dict, r: dict) -> dict:
    return {
        "summary": [
            {"k": "routes", "v": str(len(r["items"]))},
            {"k": "track", "v": f"{r['total_km']:.0f} km"},
            {"k": "highest", "v": f"{r['highest_m']:.0f} m"},
            {"k": "bestNow", "v": r["best_now"]},
            {"k": "month", "v": r["month_name"]},
        ],
        "items": [{
            "name": i["name"], "tag": i["tag"],
            "metrics": [
                {"k": "length", "v": f"{i['length_km']:.0f} km"},
                {"k": "gradient", "v": f"{i['gradient']:.1f}‰"},
                {"k": "structures", "v": f"{i['structures']:.1f}"},
                {"k": "altitude", "v": f"{i['max_altitude_m']:.0f} m"},
                {"k": "booking", "v": f"{i['booking_lead_days']} d"},
                {"k": "score", "v": f"{i['score']:.2f}"},
            ],
        } for i in r["items"]],
        "warnings": r["warnings"], "input": data,
    }


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # quiet
        pass

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/":
            self._send(200, PAGE.encode(), "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1862", "porta": PORTA}).encode(), "application/json")
        elif self.path == "/api/demo":
            self._send(200, json.dumps(to_payload(DEMO, atlas(DEMO))).encode(), "application/json")
        else:
            self._send(404, b"not found", "text/plain")

    def do_POST(self) -> None:
        if self.path != "/api/atlas":
            self._send(404, b"not found", "text/plain")
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, json.dumps(to_payload(data, atlas(data))).encode(), "application/json")
        except Exception as exc:  # noqa: BLE001 - report to client
            self._send(400, str(exc).encode(), "text/plain")


def make_server(port: int = PORTA) -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(port: int = PORTA) -> None:
    print(f"ARA 1862 Scenic Railway Atlas at http://127.0.0.1:{port}")
    make_server(port).serve_forever()
