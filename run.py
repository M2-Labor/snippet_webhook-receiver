"""Executa o snippet webhook-receiver em um único comando.

Não há dependências externas: o servidor sobe usando apenas a stdlib.

Uso::

    python run.py
"""

from __future__ import annotations

import subprocess  # nosec B404 - bootstrap local roda o alvo
import sys
from pathlib import Path

TARGET_SCRIPT = Path(__file__).resolve().parent / "webhook_receiver.py"


def main() -> int:
    """Executa ``webhook_receiver.py`` com o interpretador atual.

    Returns:
        Código de saída do script alvo.
    """
    return subprocess.call([sys.executable, "-u", str(TARGET_SCRIPT)])  # nosec B603 - args fixos


if __name__ == "__main__":
    sys.exit(main())
