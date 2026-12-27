# Contribuindo

## Desenvolvimento local

Requer Python 3.12+.

```bash
python -m venv .venv
. .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt   # quando existir
pip install ruff pytest pytest-cov bandit
```

## Antes de abrir PR

```bash
ruff check .
bandit -q $(ls *.py | grep -vE '^(test|tests)')
pyright
npx --yes markdownlint-cli2 README.md
pytest -q                    # ou: python tests.py
```

O CI roda os mesmos passos em `ubuntu-latest` e `windows-latest`.

## Commits e PRs

- Commits pequenos e focados; mensagem no padrão `tipo(escopo): descrição`
  (`fix`, `feat`, `docs`, `test`, `ci`, `chore`).
- PR preenche o template, com "Como testei" executado de fato.
