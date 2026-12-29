"""Consulte um prazo na tabela da aula. Python 3.11+, Poppler e conferir_colunas.py.

python3 consultar_garantia.py tabelas.pdf 9 "Quantos meses de garantia tem coxim do motor em carro de frota de empresa?" --resposta 15
python3 consultar_garantia.py tabelas.pdf 27 "Qual é a garantia da bandeja de suspensão para um veículo de carga?"

Informe a página que corresponde à peça, ao fornecedor e à edição.
A demonstração só consulta a célula. Não decide se a loja deve fazer a troca.
Usa um único modelo de tabela e duas formas de perguntar. Não lê gabaritos.
"""

import argparse
import re
import subprocess
import unicodedata
from pathlib import Path
from runpy import run_path
from xml.etree.ElementTree import ParseError

# Carrega o leitor da mesma pasta, inclusive com python3 -I.
leitor = run_path(str(Path(__file__).with_name("conferir_colunas.py")))

# Só aceitamos usos explícitos que correspondam a uma coluna conhecida.
USOS = {
    "Uso particular": ("carro de uso particular", "carro particular", "uso particular"),
    "Táxi e aplicativo": ("táxi ou carro de aplicativo", "táxi", "carro de aplicativo"),
    "Frota de empresa": ("carro de frota de empresa", "carro de frota", "frota de empresa"),
    "Transporte de carga": ("veículo de transporte de carga", "veículo de carga"),
}


def normalizar(texto):
    texto = unicodedata.normalize("NFD", texto.casefold())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return " ".join(texto.split())


def consultar(paginas, pagina, pergunta):
    """Devolve peça, uso e meses (None se a célula está vazia). Em dúvida, recusa a consulta."""
    if not 1 <= pagina <= len(paginas):
        raise ValueError("Página fora do PDF.")
    dados = paginas[pagina - 1]
    if dados["pagina"] != pagina or "revisar" in dados:
        raise ValueError("Confira o modelo da tabela e a legenda no PDF.")

    # A pergunta inteira precisa bater. Não ignore condições como “sem nota”.
    texto = normalizar(pergunta).removesuffix("?").strip()
    pedido = re.fullmatch(r"quantos meses de garantia tem (?:[oa] )?(.+?) em (.+)", texto) or re.fullmatch(
        r"qual e a garantia d[ao] (.+?) para (?:um )?(.+)", texto
    )
    if not pedido:
        raise ValueError("Confira a pergunta com um atendente.")
    peca, uso = pedido.groups()
    linhas = [r for r in dados["linhas"] if normalizar(r["peca"]) == peca]
    colunas = [c for c, nomes in USOS.items() if uso in map(normalizar, nomes)]
    if len(linhas) != 1 or len(colunas) != 1:
        raise ValueError("Confirme a peça e o uso do veículo.")

    linha, coluna = linhas[0], colunas[0]
    if linha["layout"] != linha["coordenadas"] or len(linha["layout"]) != len(USOS):
        raise ValueError("Confira a posição dos prazos no PDF.")
    valor = linha["layout"][leitor["USOS"].index(coluna)]
    return linha["peca"], coluna, int(valor) if valor else None


def main():
    parser = argparse.ArgumentParser(description="Consulte a tabela pelo nome da peça e pelo uso.")
    parser.add_argument("pdf", type=Path)
    parser.add_argument("pagina", type=int)
    parser.add_argument("pergunta")
    parser.add_argument("--resposta", type=int, help="Prazo em meses sugerido pelo chatbot.")
    args = parser.parse_args()
    try:
        paginas = leitor["ler_pdf"](args.pdf)
        peca, coluna, meses = consultar(paginas, args.pagina, args.pergunta)
    except (ValueError, OSError, ParseError, subprocess.SubprocessError) as erro:
        parser.exit(2, f"Encaminhe para revisão. {erro}\n")

    print(f"Página {args.pagina} · {peca} · {coluna}")
    if meses is None:
        print("Célula vazia. Confira a página e o aviso antes de negar a garantia.")
    else:
        print(f"Prazo na tabela: {meses} meses.")
    if args.resposta is not None:
        if args.resposta != meses:
            print(f"Bloqueie a resposta de {args.resposta} meses.")
            return 1
        print("O número confere com a célula.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
