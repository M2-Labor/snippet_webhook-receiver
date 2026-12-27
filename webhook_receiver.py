"""Servidor mínimo que recebe POST de webhook, imprime o payload e responde 200."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class WebhookHandler(BaseHTTPRequestHandler):
    """Handler que aceita apenas POST em qualquer rota e loga o payload."""

    def do_POST(self) -> None:
        """Lê o corpo, tenta parsear como JSON, loga e responde 200."""
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length else b""

        try:
            payload = json.loads(raw.decode("utf-8"))
            print("WEBHOOK RECEBIDO:")
            print(json.dumps(payload, indent=2, ensure_ascii=False))
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            print(f"[AVISO] payload não é JSON válido: {e}")
            print(f"[RAW] {raw!r}")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"ok": true}')

    def log_message(self, format: str, *args) -> None:
        """Silencia o log padrão do http.server para deixar o output limpo."""
        pass


if __name__ == "__main__":
    port = 8000
    print(f"Servidor ouvindo em http://localhost:{port} (Ctrl+C para parar)\n")
    HTTPServer(("", port), WebhookHandler).serve_forever()