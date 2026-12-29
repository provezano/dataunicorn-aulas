"""Reconte os erros de leitura com as respostas salvas em perguntas.csv."""

import csv
from collections import Counter
from pathlib import Path


def contar(linhas, coluna):
    contagem = Counter()
    for linha in linhas:
        resposta = linha[coluna]
        if resposta == linha["gabarito"]:
            contagem["acerto"] += 1
        elif resposta.isdecimal():
            contagem["numero_errado"] += 1
        elif resposta in ("quadro_vazio", "nao_encontrei"):
            contagem[resposta] += 1
        else:
            raise ValueError(f"Resposta inesperada em {coluna} na página {linha['pagina']}")
    return contagem


def main():
    with Path("perguntas.csv").open(encoding="utf-8-sig", newline="") as arquivo:
        linhas = list(csv.DictReader(arquivo, delimiter=";"))
    pares = {(r["pagina"], r["ordem"]) for r in linhas}
    esperado = {(str(p), str(i)) for p in range(1, 31) for i in range(1, 5)}
    if pares != esperado or len(linhas) != len(esperado):
        raise ValueError("Confira a planilha. Esperávamos quatro perguntas por página nas 30 páginas.")
    print(len(pares), "pares de página e pergunta,", len({r["pergunta"] for r in linhas}), "enunciados.")
    print("Extração | Erros | Números errados | Falsos vazios | Não encontrei")
    for coluna in ("pdftotext", "layout", "docling"):
        c = contar(linhas, coluna)
        print(coluna, len(pares) - c["acerto"], c["numero_errado"], c["quadro_vazio"], c["nao_encontrei"], sep=" | ")


if __name__ == "__main__":
    main()
