"""Confira as posições dos prazos em uma tabela de garantia. Python 3.11+.

    python3 conferir_colunas.py tabelas.pdf
    python3 conferir_colunas.py tabelas.pdf --csv > linhas.csv
    python3 conferir_colunas.py tabelas.pdf --json
    python3 conferir_colunas.py base.json

PDF: requer pdftotext (Poppler). O modelo de página está descrito abaixo.
Só usa o PDF. Compara leituras, sem poder certificar a resposta.
JSON: usa a base da aula, com nomes, cabeçalhos e gabarito, sem o Poppler.
O programa não chama serviços externos.
"""

import argparse
import csv
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from itertools import pairwise
from pathlib import Path


def unica(linhas, descricao):
    if len(linhas) != 1:
        raise ValueError(f"Esperava uma ocorrência de {descricao}, encontrei {len(linhas)}.")
    return linhas[0]


def ler_sequencia(texto, nomes):
    """Experimente ler os números isolados depois de cada nome, até a próxima peça."""
    linhas = [v.strip() for v in texto.splitlines() if v.strip()]
    inicios = [unica([i for i, v in enumerate(linhas) if v == nome], nome) for nome in nomes]
    if inicios != sorted(inicios):
        raise ValueError("Os nomes já não estão na ordem do catálogo.")
    for i, fim in pairwise([*inicios, len(linhas)]):
        yield [v for v in linhas[i + 1 : fim] if v.isdecimal()]


def ler_colunas(texto, nomes, cabecalhos):
    """Aproxime a posição de cada coluna pelo centro do seu cabeçalho."""
    linhas = texto.splitlines()
    cab = unica([v for v in linhas if all(c in v for c in cabecalhos)], "cabeçalho")
    centros = [cab.index(c) + len(c) / 2 for c in cabecalhos]
    for nome in nomes:
        linha = unica([v for v in linhas if v.lstrip().startswith(nome + " ")], nome)
        inicio = linha.index(nome) + len(nome)  # Ignora o 60 em "Bateria 60 Ah".
        valores = [""] * len(centros)
        for numero in re.compile(r"[0-9]+").finditer(linha, inicio):
            meio = (numero.start() + numero.end()) / 2
            distancias = [abs(meio - centro) for centro in centros]
            i = distancias.index(min(distancias))
            if distancias.count(distancias[i]) > 1 or valores[i]:
                raise ValueError(f"Posição ambígua na linha de {nome}.")
            valores[i] = numero.group()
        yield valores


def auditar(base):
    for p in base["paginas"]:
        if p["formato"] != "vazias":
            continue
        tabela = unica(p["tabelas"], f"tabela na página {p['pagina']}")
        nomes = [linha[0]["t"] for linha in tabela["lin"]]
        colunas = [c["t"] for c in tabela["cab"][0][1:]]
        if len(colunas) != 4 or len(set(nomes)) != len(nomes):
            raise ValueError("Confira o desenho da tabela e os nomes das peças.")
        sequencias = list(ler_sequencia(p["textos"]["pdftotext"], nomes))
        alinhadas = list(ler_colunas(p["textos"]["layout"], nomes, colunas))
        for i, nome in enumerate(nomes):
            alvo = [c["t"] for c in tabela["lin"][i][1:]]
            if len(alvo) != len(colunas):
                raise ValueError(f"Gabarito incompleto para {nome}.")
            yield p["pagina"], nome, sequencias[i], alinhadas[i], alvo


def resumo(linhas):
    completas = [r for r in linhas if len(r[2]) == 4]
    divergentes = sum(seq != alvo for _, _, seq, _, alvo in completas)
    certas = sum(v == a for _, _, _, valores, alvo in linhas for v, a in zip(valores, alvo, strict=True))
    vazias = sum(alvo.count("") for _, _, _, _, alvo in linhas)
    total = sum(len(alvo) for _, _, _, _, alvo in linhas)
    print(f"{len(set(r[0] for r in linhas))} páginas, {len(linhas)} linhas de peças.")
    print(f"Leitura em sequência: {len(completas)} linhas com quatro números, {divergentes} delas incorretas.")
    print(f"Leitura por posição: {certas} de {total} células iguais ao gabarito, que inclui {vazias} vazias.")


# Modelo das tabelas de garantia desta loja. Estes são os únicos títulos esperados.
# A lista de peças, os prazos, as lacunas e os números de página vêm do próprio PDF.
USOS = ("Uso particular", "Táxi e aplicativo", "Frota de empresa", "Transporte de carga")
CABECALHO = ("Garantia em meses", *USOS)
LEGENDA = "Quadro sem número: a garantia não cobre esse uso."
RODAPE = "Peça com sinal de batida"


def agrupar(pagina):
    """Agrupe as palavras de uma mesma altura e ordene da esquerda para a direita."""
    por_altura = {}
    for w in pagina.findall(".//{*}word"):
        y = round(float(w.get("yMin")), 1)
        por_altura.setdefault(y, []).append((float(w.get("xMin")), float(w.get("xMax")), w.text or ""))
    return [(y, sorted(palavras)) for y, palavras in sorted(por_altura.items())]


def localizar_numeros(pagina, comum, linhas):
    """Ligue cada ocorrência do texto à sua posição, sem confundir números iguais."""
    palavras = pagina.findall(".//{*}word")
    if [w.text for w in palavras] != comum.split():
        raise ValueError("as duas saídas do pdftotext têm ordens diferentes")
    origem = {(r["y"], x): (r["peca"], USOS[i]) for r in linhas for i, x in enumerate(r["x"]) if x is not None}
    por_nome = {r["peca"]: r for r in linhas}
    atual, indice = None, 0
    for trecho in comum.splitlines():
        texto = trecho.strip()
        if texto in por_nome:
            atual = por_nome[texto]
            atual["origens"] = []
        elif atual is not None and texto.isdecimal():
            w = palavras[indice]
            y = round(float(w.get("yMin")), 1)
            x = round((float(w.get("xMin")) + float(w.get("xMax"))) / 2, 1)
            if (y, x) not in origem:
                raise ValueError("número isolado fora das células reconhecidas")
            peca, uso = origem[y, x]
            atual["origens"].append(dict(peca=peca, uso=uso, x=x, y=y))
        indice += len(trecho.split())


def conferir_pagina(pagina, comum, alinhado):
    grupos = agrupar(pagina)
    frases = [" ".join(t for _, _, t in palavras) for _, palavras in grupos]
    if not frases:
        raise ValueError("sem texto extraível")
    titulo = " ".join(CABECALHO)
    if frases.count(titulo) != 1:
        raise ValueError("cabeçalho ausente, diferente ou repetido")
    cab = frases.index(titulo)
    if LEGENDA not in frases[:cab]:
        raise ValueError("convenção para células vazias não confirmada")
    fim = unica([i for i, f in enumerate(frases) if i > cab and f.startswith(RODAPE)], "rodapé")
    palavras = grupos[cab][1]
    inicio = len(CABECALHO[0].split())
    limite_nome = palavras[inicio][0]
    centros = []
    for uso in USOS:
        fim_uso = inicio + len(uso.split())
        centros.append((palavras[inicio][0] + palavras[fim_uso - 1][1]) / 2)
        inicio = fim_uso
    # Só este padrão: prazos inteiros centralizados e uma linha por peça.
    tolerancia = min(b - a for a, b in pairwise(centros)) / 4
    linhas = []
    for y, palavras in grupos[cab + 1 : fim]:
        nome = " ".join(t for _, b, t in palavras if b <= limite_nome)
        valores = [""] * len(USOS)
        pontos = [None] * len(USOS)
        for a, b, palavra in palavras:
            if b <= limite_nome:
                continue
            x = (a + b) / 2
            i = min(range(len(centros)), key=lambda j: abs(x - centros[j]))
            if not palavra.isdecimal() or valores[i] or abs(x - centros[i]) > tolerancia:
                raise ValueError(f"posição ou conteúdo ambíguo perto de {nome!r}")
            valores[i] = palavra
            pontos[i] = round(x, 1)
        if not nome or not any(valores):
            raise ValueError("linha incompleta ou nome quebrado")
        linhas.append(dict(peca=nome, y=y, x=pontos, coordenadas=valores))
    nomes = [r["peca"] for r in linhas]
    if not nomes or len(nomes) != len(set(nomes)):
        raise ValueError("linhas ausentes ou nomes repetidos")
    sequencias = list(ler_sequencia(comum, nomes))
    posicoes = list(ler_colunas(alinhado, nomes, USOS))
    for r, seq, pos in zip(linhas, sequencias, posicoes, strict=True):
        r.update(sequencia=seq, layout=pos)
    localizar_numeros(pagina, comum, linhas)
    return dict(centros=[round(x, 1) for x in centros], linhas=linhas)


def ler_pdf(arquivo, *, incluir_texto=False):
    """Leia apenas o PDF usando três saídas do mesmo programa. Não há gabarito."""

    def extrair(*opcoes):
        return subprocess.run(
            ["pdftotext", *opcoes, "-enc", "UTF-8", str(arquivo.resolve()), "-"],
            check=True,
            capture_output=True,
            timeout=90,
        ).stdout

    paginas = ET.fromstring(extrair("-bbox")).findall(".//{*}page")
    comum = extrair().decode().split("\f")
    layout = extrair("-layout").decode().split("\f")
    if not paginas or len(comum) != len(paginas) + 1 or len(layout) != len(comum):
        raise ValueError("A paginação das extrações não confere. Revise o PDF.")
    resultado = []
    for n, pagina in enumerate(paginas, 1):
        try:
            dados = conferir_pagina(pagina, comum[n - 1], layout[n - 1])
            if incluir_texto:
                dados["texto"] = layout[n - 1] + "\f"
        except ValueError as exc:
            dados = dict(revisar=str(exc))
        resultado.append(dict(pagina=n, **dados))
    return resultado


def relatorio_pdf(paginas, args):
    if args.json:
        print(json.dumps(paginas, ensure_ascii=False, indent=2))
        return
    linhas = [(p["pagina"], r) for p in paginas for r in p.get("linhas", [])]
    if args.csv:
        out = csv.writer(sys.stdout, delimiter=";")
        out.writerow(["pagina", "peca", "sequencia", *USOS, "comparacao"])
        for p in paginas:
            if "revisar" in p:
                out.writerow([p["pagina"], "", "", "", "", "", "", "Revisar página: " + p["revisar"]])
            for r in p.get("linhas", []):
                estado = "Leituras divergem" if r["layout"] != r["coordenadas"] else "Leituras coincidem"
                if "" in r["layout"]:
                    estado += ". Conferir vazios no PDF"
                # Planilhas podem interpretar nomes iniciados por estes sinais como fórmulas.
                nome = r["peca"]
                if nome.lstrip().startswith(("=", "+", "-", "@")):
                    nome = "'" + nome
                out.writerow([p["pagina"], nome, " ".join(r["sequencia"]), *r["layout"], estado])
        return
    ok = [p["pagina"] for p in paginas if "linhas" in p]
    divergencias = sum(r["layout"] != r["coordenadas"] for _, r in linhas)
    vazias = sum(r["layout"].count("") for _, r in linhas)
    print(f"Páginas no padrão: {ok}. Outras para revisão: {len(paginas) - len(ok)}.")
    print(
        f"{len(linhas)} linhas, {vazias} posições sem número. Linhas com divergência entre -layout e -bbox: {divergencias}."
    )
    print("Sem gabarito. Confira vazios, divergências e uma amostra das concordâncias no PDF.")
    for n, r in linhas:
        if len(r["sequencia"]) == len(USOS) and r["sequencia"] != r["layout"]:
            print(f"Página {n}, {r['peca']}: sequência {r['sequencia']} / por posição {r['layout']}")
            for valor, origem in zip(r["sequencia"], r["origens"], strict=True):
                if origem["peca"] != r["peca"]:
                    print(f"  {valor} pertence a {origem['peca']}, {origem['uso']} (x={origem['x']}, y={origem['y']}).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", nargs="?", type=Path, default=Path("base.json"))
    saida = parser.add_mutually_exclusive_group()
    saida.add_argument("--csv", action="store_true", help="Imprime uma linha por peça e página.")
    saida.add_argument("--json", action="store_true", help="Exibe as coordenadas extraídas do PDF.")
    args = parser.parse_args()
    if args.arquivo.suffix.lower() == ".pdf":
        if not args.arquivo.is_file():
            parser.error("Não encontrei esse PDF.")
        try:
            relatorio_pdf(ler_pdf(args.arquivo), args)
        except FileNotFoundError:
            parser.error("Instale o pdftotext, do pacote Poppler.")
        except (OSError, ValueError, ET.ParseError, subprocess.SubprocessError) as erro:
            parser.error(f"Não consegui ler este PDF. Confira o arquivo e o Poppler. {erro}")
        return
    if args.json:
        parser.error("--json é uma opção de leitura do PDF.")
    linhas = list(auditar(json.loads(args.arquivo.read_text(encoding="utf-8"))))
    if not linhas:
        parser.error("Nenhuma tabela do formato esperado.")
    if args.csv:
        out = csv.writer(sys.stdout, delimiter=";")
        out.writerow(["pagina", "peca", "sequencia", "por_posicao", "gabarito"])
        for n, nome, seq, valores, alvo in linhas:
            out.writerow([n, nome, " ".join(seq), json.dumps(valores), json.dumps(alvo)])
    else:
        resumo(linhas)


if __name__ == "__main__":
    main()
