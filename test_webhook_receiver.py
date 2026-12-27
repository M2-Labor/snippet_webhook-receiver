"""Testes offline do servidor de webhook (stdlib, porta efêmera)."""

import json
import threading
import urllib.error
import urllib.request
from http.server import HTTPServer

import webhook_receiver


def _subir_servidor() -> HTTPServer:
    servidor = HTTPServer(("127.0.0.1", 0), webhook_receiver.WebhookHandler)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    return servidor


def _post(porta: int, corpo: bytes) -> tuple[int, bytes]:
    req = urllib.request.Request(
        f"http://127.0.0.1:{porta}/webhook",
        data=corpo,
        method="POST",
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def test_post_json_valido_responde_200() -> None:
    servidor = _subir_servidor()
    try:
        porta = servidor.server_address[1]
        status, corpo = _post(porta, json.dumps({"evento": "teste"}).encode())
        assert status == 200
        assert json.loads(corpo) == {"ok": True}
    finally:
        servidor.shutdown()
        servidor.server_close()


def test_post_payload_invalido_nao_quebra() -> None:
    servidor = _subir_servidor()
    try:
        porta = servidor.server_address[1]
        status, corpo = _post(porta, b"nao-e-json")
        assert status == 200
        assert json.loads(corpo) == {"ok": True}
    finally:
        servidor.shutdown()
        servidor.server_close()


def test_post_corpo_vazio_responde_200() -> None:
    servidor = _subir_servidor()
    try:
        porta = servidor.server_address[1]
        status, corpo = _post(porta, b"")
        assert status == 200
        assert json.loads(corpo) == {"ok": True}
    finally:
        servidor.shutdown()
        servidor.server_close()
