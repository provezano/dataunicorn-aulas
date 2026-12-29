"""Triagem de perguntas sobre a garantia de peças em conversas fictícias.

python3 triagem.py triagem-primeiro-lote.csv                 # usa as posições gravadas
python3 triagem.py triagem-primeiro-lote.csv --limite 8      # altera o corte dos embeddings
python3 triagem.py triagem-primeiro-lote.csv --modelo pasta  # recalcula no computador
python3 triagem.py triagem-primeiro-lote.csv --modelo pasta --grupos 6  # inclui agrupamento

O CSV inclui os textos, uma marca de inclusão pelo SQL, o gabarito do
assunto da pergunta atual e três posições. Cada linha representa uma
conversa com uma única resposta em análise. Não medimos satisfação.

Para refazer as posições (opcional), usamos Python 3.12, numpy 2.6.0,
onnxruntime 1.32.0 e tokenizers 0.22.2. Salve tokenizer.json e
onnx/model_quantized.onnx na mesma pasta, sem a subpasta onnx.
https://huggingface.co/Xenova/multilingual-e5-small/tree/761b726dd34fb83930e26aab4e9ac3899aa1fa78
O script trabalha offline. A opção --modelo usa CPU.
"""

import argparse
import csv
import hashlib
import re
from pathlib import Path

# Verifique os dois arquivos da revisão do E5 indicada acima.
SHA256_VOCABULARIO = "0b44a9d7b51c3c62626640cda0e2c2f70fdacdc25bbbd68038369d14ebdf4c39"
SHA256_MODELO = "f80102d3f2a1229f387d3c81909990d8945513e347b0eab049f7de3c6f98c193"

COLUNAS = ("ordem_ultima", "ordem_cliente", "ordem_com_resposta")
EXEMPLOS = (
    "Quanto tempo dura a garantia da peça?",
    "Se der defeito, a loja troca sem cobrar?",
    "A garantia cobre esse uso do carro?",
)
PADRAO = re.compile(r"\b(?:garantias?|cobre|cobertura|defeitos?|troca|trocar|trocam)\b", re.I)
ARQUIVOS = {
    "tokenizer.json": SHA256_VOCABULARIO,
    "model_quantized.onnx": SHA256_MODELO,
}


def textos(r):
    ultima = r["cliente_agora"]
    cliente = (r["cliente_antes"] + " " + ultima).strip()
    return ultima, cliente, cliente + " " + r["resposta_enviada"]


def codificador(pasta):
    import numpy as np
    import onnxruntime as ort
    from tokenizers import Tokenizer

    for nome, sha in ARQUIVOS.items():
        if hashlib.sha256((pasta / nome).read_bytes()).hexdigest() != sha:
            raise ValueError(f"Confira a versão do arquivo {nome}.")
    tokenizer = Tokenizer.from_file(str(pasta / "tokenizer.json"))
    opcoes = ort.SessionOptions()
    opcoes.intra_op_num_threads = 1
    sessao = ort.InferenceSession(str(pasta / "model_quantized.onnx"), opcoes, providers=["CPUExecutionProvider"])

    def vetor(texto):
        # Comparamos perguntas por similaridade. O E5 recebe o mesmo prefixo nos dois lados.
        ids = np.array([tokenizer.encode("query: " + texto).ids], dtype=np.int64)
        if ids.size > 512:
            raise ValueError("O exemplo só trata mensagens curtas.")
        entradas = {"input_ids": ids, "attention_mask": np.ones_like(ids), "token_type_ids": np.zeros_like(ids)}
        dados = {s.name: entradas[s.name] for s in sessao.get_inputs()}
        v = sessao.run(None, dados)[0][0].mean(axis=0)
        return v / np.linalg.norm(v)

    return vetor


def classificar(fila, pasta):
    import numpy as np

    vetor = codificador(pasta)
    exemplos = np.array([vetor(p) for p in EXEMPLOS])
    for i, coluna in enumerate(COLUNAS):
        # Usamos a maior similaridade de cosseno com as três perguntas.
        # Empates seguem a ordem do arquivo. O gabarito só entra na avaliação.
        ordem = sorted(fila, key=lambda r: -max(exemplos @ vetor(textos(r)[i])))
        for pos, r in enumerate(ordem, start=1):
            r[coluna] = str(pos)


def agrupar(fila, pasta, quantidade):
    """Junte os grupos com maior média de similaridade entre pares de mensagens."""
    import numpy as np

    if not 1 <= quantidade <= len(fila):
        raise ValueError(f"Escolha entre 1 e {len(fila)} grupos.")
    vetor = codificador(pasta)
    for i, coluna in enumerate(COLUNAS):
        v = np.stack([vetor(textos(r)[i]) for r in fila])
        s = v @ v.T
        grupos = [[j] for j in range(len(fila))]

        def media(par, grupos=grupos, s=s):
            a, b = par
            return float(s[np.ix_(grupos[a], grupos[b])].mean())

        while len(grupos) > quantidade:
            pares = ((a, b) for a in range(len(grupos)) for b in range(a + 1, len(grupos)))
            a, b = max(pares, key=media)
            grupos[a] += grupos.pop(b)

        marca = ["*" if r["pergunta_sobre_garantia"] == "1" else "" for r in fila]
        quantos = sum(any(marca[j] for j in g) for g in grupos)
        print(f"{coluna}: dúvidas de garantia em {quantos} de {quantidade} grupos.")
        for g in grupos:
            print("  " + " ".join(fila[j]["conversa"] + marca[j] for j in sorted(g)))


def comparar(fila, limite=None):
    ids = {r["conversa"] for r in fila}
    if len(ids) != len(fila):
        raise ValueError("Use uma linha por conversa.")
    alvo = {r["conversa"] for r in fila if r["pergunta_sobre_garantia"] == "1"}
    palavras = {r["conversa"] for r in fila if PADRAO.search(textos(r)[1])}
    if limite is None:
        limite = len(palavras)
    if not 0 <= limite <= len(fila):
        raise ValueError(f"O limite deve estar entre 0 e {len(fila)}.")
    print(f"{len(fila)} conversas fora do SQL, {len(alvo)} sobre garantia.")
    print(f"A regra de palavras seleciona todas as ocorrências. O corte por similaridade é de {limite} conversas.")
    listas = {"palavras": palavras}
    for coluna in COLUNAS:
        if sorted(int(r[coluna]) for r in fila) != list(range(1, len(fila) + 1)):
            raise ValueError(f"Posições inválidas em {coluna}.")
        listas[coluna] = {r["conversa"] for r in fila if int(r[coluna]) <= limite}
    listas["palavras ou última mensagem"] = palavras | listas["ordem_ultima"]
    for nome, selecao in listas.items():
        faltam = ", ".join(sorted(alvo - selecao)) or "nenhuma"
        print(f"{nome}: ler {len(selecao)}, achar {len(alvo & selecao)}, faltam {faltam}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("csv", type=Path)
    parser.add_argument("--limite", type=int, help="Corte das listas por similaridade.")
    parser.add_argument("--modelo", type=Path, help="Pasta do modelo E5 em ONNX.")
    parser.add_argument("--grupos", type=int, help="Explore grupos. * sinaliza garantia.")
    args = parser.parse_args()
    if args.grupos is not None and not args.modelo:
        parser.error("--grupos precisa de --modelo com os arquivos do E5.")
    with args.csv.open(encoding="utf-8-sig", newline="") as f:
        fila = [r for r in csv.DictReader(f, delimiter=";") if r["separada_pelo_sql"] == "0"]
    if args.modelo:
        classificar(fila, args.modelo)
    comparar(fila, args.limite)
    if args.grupos is not None:
        agrupar(fila, args.modelo, args.grupos)
