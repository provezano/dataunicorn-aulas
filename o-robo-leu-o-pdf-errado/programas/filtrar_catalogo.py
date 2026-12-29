"""Reproduz o exemplo da bandeja com Python 3.11+ e base.json, sem chamadas à rede.

python3 filtrar_catalogo.py base.json
python3 filtrar_catalogo.py base.json --sku BJA-104

Os filtros usam os campos e cabeçalhos das tabelas fictícias de base.json.
O cadastro e os SKUs abaixo simulam uma conferência externa ao PDF.
O programa identifica uma página. Não lê as perguntas, as respostas nem o gabarito.
"""

import argparse
import json
from pathlib import Path
from typing import NamedTuple


class Vinculo(NamedTuple):
    sku: str
    fornecedor: str
    edicao: int
    arquivo: str
    pagina: int
    peca: str


# Dois produtos com o mesmo nome. Estes códigos não constam nas páginas do PDF.
# Na loja esse vínculo viria do cadastro revisado de cada edição do catálogo.
CADASTRO = (
    Vinculo("BJA-104", "Autopeças Serra Azul", 2024, "tabelas.pdf", 27, "Bandeja de suspensão"),
    Vinculo("BJA-208", "Autopeças Serra Azul", 2024, "tabelas.pdf", 21, "Bandeja de suspensão"),
)


def filtrar(base, peca, fornecedor, edicao, coluna):
    """Mantenha só as páginas com a peça e a coluna na mesma tabela."""

    def tem_peca(t):
        return any(linha[0]["t"] == peca for linha in t["lin"] if linha)

    def tem_coluna(t):
        return any(c["t"] == coluna for linha in t["cab"] for c in linha)

    nome = [p for p in base["paginas"] if any(tem_peca(t) for t in p["tabelas"])]
    marca = [p for p in nome if p["fornecedor"] == fornecedor]
    vigentes = [p for p in marca if p["ano"] == edicao]
    uso = [p for p in vigentes if any(tem_peca(t) and tem_coluna(t) for t in p["tabelas"])]
    return [[p["pagina"] for p in etapa] for etapa in (nome, marca, vigentes, uso)]


def localizar(base, candidatas, sku, fornecedor, edicao, peca, cadastro=CADASTRO):
    """Procure o vínculo conferido, inclusive se o filtro deixou uma única página."""
    if not sku:
        raise ValueError("Selecione o item do pedido ou informe o código da peça.")
    registros = [v for v in cadastro if (v.sku, v.fornecedor, v.edicao) == (sku, fornecedor, edicao)]
    if len(registros) != 1:
        raise ValueError("Não há um vínculo único no cadastro. Encaminhe para conferência.")
    v = registros[0]
    if v.arquivo != base["pdf"] or v.peca != peca or candidatas.count(v.pagina) != 1:
        raise ValueError("Cadastro e tabela não conferem. Encaminhe para conferência.")
    return v.pagina


def main():
    cli = argparse.ArgumentParser(description="Localize a tabela da bandeja de suspensão.")
    cli.add_argument("base", type=Path)
    cli.add_argument("--sku", help="Código fictício da peça selecionada no pedido")
    args = cli.parse_args()
    base = json.loads(args.base.read_text(encoding="utf-8-sig"))
    peca, fornecedor, edicao, coluna = "Bandeja de suspensão", "Autopeças Serra Azul", 2024, "Frota de empresa"
    etapas = filtrar(base, peca, fornecedor, edicao, coluna)
    for criterio, numeros in zip((peca, fornecedor, edicao, coluna), etapas, strict=True):
        print(criterio, "·", len(numeros), "páginas ·", ", ".join(map(str, numeros)))
    try:
        pagina = localizar(base, etapas[-1], args.sku, fornecedor, edicao, peca)
    except ValueError as e:
        print(e)
        return 2 if args.sku else 0
    print(f"Vínculo simulado de {args.sku} · {base['pdf']} · página {pagina}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
