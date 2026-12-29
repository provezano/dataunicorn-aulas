"""Marque as células vazias do catálogo da aula. Python 3.11+ e Poppler.

Salve conferir_colunas.py na mesma pasta e rode, por exemplo:
    python3 escrever_linhas.py tabelas.pdf 9

Lê apenas o PDF. Confira o resultado no original antes de usar a tabela.
"""

import argparse
import subprocess
from pathlib import Path
from runpy import run_path
from xml.etree.ElementTree import ParseError

leitor = run_path(str(Path(__file__).with_name("conferir_colunas.py")))


def escrever(pagina):
    """Substitua só a tabela. Mantenha as condições acima e abaixo dela."""
    if "revisar" in pagina:
        raise ValueError(pagina["revisar"])
    texto = pagina["texto"]
    cabecalho, usos = leitor["CABECALHO"], leitor["USOS"]
    inicio = texto.index(cabecalho[0])
    fim = texto.index(leitor["RODAPE"], inicio)
    if leitor["LEGENDA"] not in texto[:inicio]:
        raise ValueError("aviso sobre os vazios ausente")
    linhas = [" | ".join(cabecalho)]
    for linha in pagina["linhas"]:
        prazos = linha["coordenadas"]
        if len(prazos) != len(usos) or prazos != linha["layout"]:
            raise ValueError(f"confira as colunas de {linha['peca']}")
        pares = [f"{uso}={prazo or 'VAZIO'}" for uso, prazo in zip(usos, prazos, strict=True)]
        linhas.append(" | ".join([linha["peca"], *pares]))
    return texto[:inicio].rstrip() + "\n\n" + "\n".join(linhas) + "\n\n" + texto[fim:]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("pagina", type=int, help="Número da página, contado a partir de 1.")
    args = parser.parse_args()
    if not args.pdf.is_file():
        parser.error("Não encontrei o PDF.")
    try:
        paginas = leitor["ler_pdf"](args.pdf, incluir_texto=True)
        if not 1 <= args.pagina <= len(paginas):
            parser.error(f"Escolha uma página de 1 a {len(paginas)}.")
        print(escrever(paginas[args.pagina - 1]), end="")
    except FileNotFoundError:
        parser.error("Instale o pdftotext, do pacote Poppler.")
    except (OSError, ValueError, ParseError, subprocess.SubprocessError) as erro:
        parser.error(f"Revise a página {args.pagina} no PDF. Motivo: {erro}.")


if __name__ == "__main__":
    main()
