"""Serve a small local browser interface for the analyzer."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from .pipeline import SarcasmAnalyzer

_PACKAGE_PAGE = Path(__file__).resolve().parent / "web" / "index.html"
_PAGE = _PACKAGE_PAGE if _PACKAGE_PAGE.exists() else Path(__file__).resolve().parents[2] / "web" / "index.html"
_MAX_BODY = 1_000_000

class _Handler(BaseHTTPRequestHandler):
    """Handle the static interface and JSON analysis endpoint."""
    analyzer = SarcasmAnalyzer()

    def _send(self, status, payload, content_type):
        """Write a response with a fixed content type and length."""
        body = payload if isinstance(payload, bytes) else payload.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        """Return the interface at the root route."""
        if self.path in ("/", "/index.html"):
            try:
                self._send(200, _PAGE.read_bytes(), "text/html; charset=utf-8")
            except OSError:
                self._send(500, "Interface file is missing.", "text/plain; charset=utf-8")
        elif self.path == "/favicon.ico":
            self.send_response(204); self.end_headers()
        else:
            self._send(404, "Not found.", "text/plain; charset=utf-8")

    def do_POST(self):
        """Analyze JSON text and optional prior messages."""
        if self.path != "/api/analyze":
            self._send(404, "Not found.", "text/plain; charset=utf-8"); return
        try:
            size = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._send(400, "Invalid content length.", "text/plain; charset=utf-8"); return
        if size < 0 or size > _MAX_BODY:
            self._send(413, "Request is too large.", "text/plain; charset=utf-8"); return
        try:
            data = json.loads(self.rfile.read(size).decode("utf-8"))
            if not isinstance(data, dict): raise ValueError("Expected a JSON object.")
            text = data.get("text", "")
            if not isinstance(text, str): raise TypeError("text must be a string")
            raw_context = data.get("context", [])
            if not isinstance(raw_context, list) or any(not isinstance(line, str) for line in raw_context):
                raise TypeError("context must be a list of strings")
            context = [{"speaker": "Previous message", "text": line} for line in raw_context if line.strip()]
            result = self.analyzer.analyze(text, context)
            self._send(200, json.dumps(result.to_dict(), ensure_ascii=False), "application/json; charset=utf-8")
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError, TypeError) as exc:
            self._send(400, json.dumps({"error": str(exc)}, ensure_ascii=False), "application/json; charset=utf-8")
        except Exception as exc:  # Return a useful server error without a traceback to the browser.
            self.log_error("analysis failed: %s", exc)
            self._send(500, json.dumps({"error": "Analysis failed."}), "application/json; charset=utf-8")

    def log_message(self, format, *args):
        """Keep the local server log concise."""
        super().log_message(format, *args)

def main():
    """Start the local browser interface."""
    parser = argparse.ArgumentParser(description="Open the local sarcasm analysis interface.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind address (default: localhost only).")
    parser.add_argument("--port", type=int, default=8765, help="Port (default: 8765).")
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), _Handler)
    print(f"Sarcasm detector ready at http://{args.host}:{args.port} (press Ctrl+C to stop)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
