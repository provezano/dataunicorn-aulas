"""Confere se os links dos README e dos notebooks respondem. Uso: uv run scripts/confere_links.py"""

import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).parent.parent


def responde(url: str) -> str | None:
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (link check)"})
    for _ in range(3):
        try:
            with urllib.request.urlopen(pedido, timeout=20):
                return None
        except urllib.error.HTTPError as e:
            erro = f"{e.code} {url}"
        except (urllib.error.URLError, TimeoutError) as e:
            erro = f"{e} {url}"
    return erro


def main() -> int:
    arquivos = [*RAIZ.glob("*.md"), *RAIZ.glob("*/README.md"), *RAIZ.glob("*/notebook.ipynb")]
    textos = {a: a.read_text(encoding="utf-8") for a in arquivos}
    urls = sorted({u for t in textos.values() for u in re.findall(r'https://[^\s)"\\\]]+', t)})
    locais = [
        (a, m) for a, t in textos.items() if a.suffix == ".md" for m in re.findall(r"\]\((?!https?:|#)([^)#]+)", t)
    ]
    erros = [f"não existe: {m} em {a.relative_to(RAIZ)}" for a, m in locais if not (a.parent / m).exists()]
    with ThreadPoolExecutor(8) as p:
        erros += [e for e in p.map(responde, urls) if e]
    print("\n".join(erros) or f"{len(urls)} endereços e {len(locais)} links locais respondem")
    return bool(erros)


if __name__ == "__main__":
    sys.exit(main())
