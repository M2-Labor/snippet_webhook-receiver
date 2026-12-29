# webhook-receiver

![Banner](assets/banner.svg)

[![CI](https://github.com/M2-Labor/snippet_webhook-receiver/actions/workflows/ci.yml/badge.svg)](https://github.com/M2-Labor/snippet_webhook-receiver/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) ![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Tests](https://img.shields.io/badge/tests-3%20passed-brightgreen)

Servidor HTTP mínimo que recebe POST de webhook, imprime o payload e responde 200.

## Como rodar

```bash
python run.py
```

O `run.py` executa `webhook_receiver.py` com o interpretador atual (stdlib only,
sem venv). Equivale a:

```bash
python webhook_receiver.py
```

## Testar (em outro terminal)

curl -X POST <http://localhost:8000> \
  -H "Content-Type: application/json" \
  -d '{"event":"payment.success","amount":100,"customer":"abc123"}'

## O que prova

- Entendo que webhook é um POST do servidor externo para o meu
- Sei receber, ler `Content-Length`, parsear JSON e responder 200
- Trato payload inválido sem quebrar o servidor
- Sei testar localmente com `curl` sem depender de serviço externo

## Output real

Servidor ouvindo em <http://localhost:8000> (Ctrl+C para parar)

WEBHOOK RECEBIDO:
{
  "event": "payment.success",
  "amount": 100,
  "customer": "abc123"
}

## Limitação

Não valida assinatura (HMAC) nem autentica origem.
Não persiste payload — apenas imprime no stdout.
Próximo passo: validar `X-Signature` antes de processar (ver `webhook-hmac-validator`).
