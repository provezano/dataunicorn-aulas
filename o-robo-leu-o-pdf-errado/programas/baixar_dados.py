"""Baixe os exemplos da aula nesta pasta, sem substituir arquivos alterados."""

import argparse
import hashlib
from pathlib import Path
from urllib.request import urlopen

REVISAO = "d4e24394a2f7ba7e2e92feee4bbf0eed07a654ab"
BASE = f"https://huggingface.co/datasets/provezano/dataunicorn-garantias-pdf/resolve/{REVISAO}"
ARQUIVOS = {
    "catalogo.pdf": "132f5124cd669b2d5544bc9e12d93146e62a18cf384d4e27af007237b43b7917",
    "tabelas.pdf": "6ddf78f3011a3ed91715c540a8e26d2a2d7cdf55b61a84e272101fa4b5698325",
    "bomba-boa.jpg": "7c70de99cc58c623a011e04e2b00dc742327c2c3630e415fbda8cb247cfea2eb",
    "bomba-borrada.jpg": "2d042f32994a302970b018afc99612f344346874cdf7bcfc458384587e32afcc",
    "base.json": "34a2b3bfdade21037064189f7cc9adcadb2f0ebf1c851354a7798f291fba5ef6",
    "coxim.json": "b981931f4f0f643a60d1dc9a859554ec86af5e02a000b42226593ba92a62b716",
    "formatos.json": "c27466625dd2f57d5ad9c035af01ede1e7ea5ac51e23239c55d408539e1bba2b",
    "busca_paginas.csv": "d2153fd5e159c0f4c7bfaaed142510918fcdee644465e9bb0df0f4fb6f8a3ac9",
    "concordancia.csv": "5fccca666ae7f03ae6f7de3c1f84efce155cb3cc9399baaf538a05e29d80e596",
    "coxim.csv": "3e6b38c7e7e8f637b95a63c952da570450f5f0bb729979da41cd798397ef9d5c",
    "fotos.csv": "908569d3a87c9b19dcd6d6e388b85a203838ae38ad07161141ae24f83b67f9b4",
    "perguntas.csv": "c70c9a1ccae88b6d8302b3b2cac67b0ff1bc8d57eedc3201a94190ea592a2ca1",
    "triagem-primeiro-lote.csv": "fe66bb7f3050769c906a9f01fcb3d40a9746e1f090823e278d1f0b9197a18b81",
}


def baixar(pasta, nome):
    esperado = ARQUIVOS[nome]
    destino = pasta / nome
    if destino.exists():
        if hashlib.sha256(destino.read_bytes()).hexdigest() != esperado:
            raise ValueError(f"{nome} tem outro conteúdo. Guarde sua cópia antes de baixar.")
        return "já conferido"

    with urlopen(f"{BASE}/{nome}", timeout=60) as resposta:
        dados = resposta.read()
    if hashlib.sha256(dados).hexdigest() != esperado:
        raise ValueError(f"A cópia baixada de {nome} diverge da versão da aula.")
    with destino.open("xb") as arquivo:
        arquivo.write(dados)
    return "baixado e conferido"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nomes", nargs="*", help="Arquivos desejados. Sem argumentos, baixa todos.")
    args = parser.parse_args()
    for nome in args.nomes:
        if nome not in ARQUIVOS:
            parser.error(f"Arquivo desconhecido. Escolha entre {', '.join(ARQUIVOS)}.")
    for nome in args.nomes or ARQUIVOS:
        try:
            print(nome, baixar(Path(__file__).resolve().parent, nome))
        except (OSError, ValueError) as erro:
            parser.exit(1, f"Falha ao baixar {nome}. {erro}\n")


if __name__ == "__main__":
    main()
