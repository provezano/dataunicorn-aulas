"""Busque a página nas 30 tabelas, usando somente o texto de cada pergunta.

python3 buscar_paginas.py base.json --modelo e5-small --csv busca_paginas.csv
python3 buscar_paginas.py base.json --modelo e5-small --extracao layout

Exemplo offline, em CPU. Versões usadas com Python 3.12
    numpy 2.6.0, onnxruntime 1.32.0, tokenizers 0.22.2
Guarde tokenizer.json e onnx/model_quantized.onnx juntos na pasta e5-small.
https://huggingface.co/Xenova/multilingual-e5-small/tree/761b726dd34fb83930e26aab4e9ac3899aa1fa78

Uma linha por par de página e pergunta. A posição indica onde ficou a página
de origem. Nenhum método recebe o gabarito, o pedido ou o número da página.
O acerto da busca não diz qual resposta o LLM daria.
"""

import argparse
import collections
import csv
import functools
import hashlib
import json
import math
import random
import re
from pathlib import Path

# Verifique os dois arquivos da revisão do E5 indicada acima.
SHA256_VOCABULARIO = "0b44a9d7b51c3c62626640cda0e2c2f70fdacdc25bbbd68038369d14ebdf4c39"
SHA256_MODELO = "f80102d3f2a1229f387d3c81909990d8945513e347b0eab049f7de3c6f98c193"


def palavras(texto):
    return re.findall(r"\w+", texto.casefold())


def indice_bm25(textos):
    documentos = [collections.Counter(palavras(t)) for t in textos]
    n = len(documentos)
    df = collections.Counter(termo for d in documentos for termo in d)
    tamanhos = [sum(d.values()) for d in documentos]
    media = sum(tamanhos) / n

    def pontuar(pergunta):
        termos = sorted(set(palavras(pergunta)))
        idf = {p: math.log(1 + (n - df[p] + 0.5) / (df[p] + 0.5)) for p in termos}
        return [
            sum(idf[p] * d[p] * 2.2 / (d[p] + 1.2 * (0.25 + 0.75 * t / media)) for p in termos)
            for d, t in zip(documentos, tamanhos, strict=True)
        ]

    return pontuar


def indice_e5(textos, pasta):
    import numpy as np
    import onnxruntime as ort
    from tokenizers import Tokenizer

    for arquivo, sha in (
        ("tokenizer.json", SHA256_VOCABULARIO),
        ("model_quantized.onnx", SHA256_MODELO),
    ):
        if hashlib.sha256((pasta / arquivo).read_bytes()).hexdigest() != sha:
            raise ValueError(f"Confira a versão de {arquivo}.")
    tokenizer = Tokenizer.from_file(str(pasta / "tokenizer.json"))
    opcoes = ort.SessionOptions()
    opcoes.intra_op_num_threads = 1
    sessao = ort.InferenceSession(str(pasta / "model_quantized.onnx"), opcoes, providers=["CPUExecutionProvider"])

    def vetor(texto):
        ids = np.array([tokenizer.encode(texto).ids], dtype=np.int64)
        if ids.size > 512:
            raise ValueError("O exemplo exige que o texto inteiro caiba no modelo.")
        dados = {"input_ids": ids, "attention_mask": np.ones_like(ids), "token_type_ids": np.zeros_like(ids)}
        h = sessao.run(None, {x.name: dados[x.name] for x in sessao.get_inputs()})[0]
        v = h[0].mean(axis=0)
        return v / np.linalg.norm(v)

    base = np.stack([vetor("passage: " + t) for t in textos])
    return lambda q: base @ vetor("query: " + q)


def buscador(textos, pasta):
    bm25, e5 = indice_bm25(textos), indice_e5(textos, pasta)
    desempate = list(range(len(textos)))
    random.Random(7).shuffle(desempate)

    def ordem(notas):
        return sorted(desempate, key=lambda i: -notas[i])

    @functools.cache
    def buscar(pergunta):
        a, b = bm25(pergunta), e5(pergunta)
        x, y = ordem(a), ordem(b)
        # RRF soma o inverso das posições, a partir de 1, com constante 60.
        rrf = [0.0] * len(textos)
        for lista in (x, y):
            for pos, i in enumerate(lista, start=1):
                rrf[i] += 1 / (60 + pos)
        z = ordem(rrf)
        return {"bm25": (x, a), "e5": (y, b), "hibrida": (z, rrf)}

    return buscar


def avaliar(paginas, modelo, extracao):
    buscar = buscador([p["textos"][extracao] for p in paginas], modelo)
    linhas = []
    for i, p in enumerate(paginas):
        for q in p["perguntas"]:
            resultado = buscar(q["pergunta"])
            r = dict(pagina_origem=p["pagina"], ordem=q["ordem"], pergunta=q["pergunta"])
            for nome, (indices, pontos) in resultado.items():
                r[nome + "_posicao"] = indices.index(i) + 1
                r[nome + "_tres"] = " ".join(str(paginas[j]["pagina"]) for j in indices[:3])
                r[nome + "_empate_no_topo"] = int(pontos[indices[0]] == pontos[indices[1]])
            linhas.append(r)
    return linhas


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    cli.add_argument("base", type=Path)
    cli.add_argument("--modelo", type=Path, required=True)
    cli.add_argument("--extracao", choices=("pdftotext", "layout"), default="pdftotext")
    cli.add_argument("--csv", type=Path, help="Gravar as posições, sem substituir outro arquivo.")
    args = cli.parse_args()
    base = json.loads(args.base.read_text(encoding="utf-8-sig"))
    linhas = avaliar(base["paginas"], args.modelo, args.extracao)
    print(args.extracao, len(linhas), "pares", len(set(r["pergunta"] for r in linhas)), "enunciados")
    for nome in ("bm25", "e5", "hibrida"):
        pos = [r[nome + "_posicao"] for r in linhas]
        print(
            nome,
            pos.count(1),
            "em 1º,",
            sum(p <= 3 for p in pos),
            "entre as 3 primeiras,",
            sum(r[nome + "_empate_no_topo"] for r in linhas),
            "empates no topo",
        )
    if args.csv:
        with args.csv.open("x", encoding="utf-8-sig", newline="") as f:
            escritor = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter=";", lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(linhas)
