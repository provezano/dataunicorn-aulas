"""Testes sem rede por padrão. Use make garantias para conferir também os arquivos públicos."""

import os
import runpy
import shutil
import sqlite3
import subprocess
import sys
from contextlib import closing
from pathlib import Path

import pytest

AULA = Path(__file__).resolve().parents[1] / "o-robo-leu-o-pdf-errado"
PROGRAMAS = AULA / "programas"


def rodar(pasta, programa, *args, codigo=0):
    feito = subprocess.run(
        [sys.executable, "-I", "-B", programa, *args],
        cwd=pasta,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=180,
    )
    assert feito.returncode == codigo, feito.stderr or feito.stdout
    return feito.stdout


def test_conversas_clientes_e_pedidos():
    with closing(sqlite3.connect(":memory:")) as db:
        codigo = (PROGRAMAS / "conversas.sql").read_text(encoding="utf-8")
        inicio, consulta = codigo.rsplit("SELECT COUNT(*)", 1)
        db.executescript(inicio)
        assert db.execute("SELECT COUNT(*)" + consulta).fetchone() == (4, 0, 3, 3, 2, 1)
        assert db.execute("SELECT conversa FROM para_conferir ORDER BY conversa").fetchall() == [
            ("A",),
            ("B",),
            ("C",),
            ("D",),
        ]
        consulta = (PROGRAMAS / "exercicio_join.sql").read_text(encoding="utf-8")
        assert db.execute(consulta).fetchone() == (5, 3, 3)


def test_baixar_preserva_arquivo_editado(tmp_path):
    baixar = runpy.run_path(str(PROGRAMAS / "baixar_dados.py"))["baixar"]
    nome = "perguntas.csv"
    arquivo = tmp_path / nome
    arquivo.write_bytes(b"minhas alteracoes")
    with pytest.raises(ValueError, match="outro conteúdo"):
        baixar(tmp_path, nome)
    assert arquivo.read_bytes() == b"minhas alteracoes"


def test_distingue_tres_erros_de_um_vazio_correto():
    contar = runpy.run_path(str(PROGRAMAS / "medir.py"))["contar"]
    linhas = [
        {"gabarito": "quadro_vazio", "resposta": "20"},
        {"gabarito": "14", "resposta": "quadro_vazio"},
        {"gabarito": "14", "resposta": "nao_encontrei"},
        {"gabarito": "quadro_vazio", "resposta": "quadro_vazio"},
    ]
    assert contar(linhas, "resposta") == {"acerto": 1, "numero_errado": 1, "quadro_vazio": 1, "nao_encontrei": 1}
    with pytest.raises(ValueError, match="Resposta inesperada"):
        contar([{"pagina": "27", "gabarito": "20", "resposta": ""}], "resposta")


def test_sku_precisa_de_vinculo():
    filtro = runpy.run_path(str(PROGRAMAS / "filtrar_catalogo.py"))
    localizar = filtro["localizar"]
    base = {"pdf": "tabelas.pdf"}
    dados = ("Autopeças Serra Azul", 2024, "Bandeja de suspensão")
    assert localizar(base, [21, 27], "BJA-104", *dados) == 27
    assert localizar(base, [21, 27], "BJA-208", *dados) == 21
    with pytest.raises(ValueError, match="Selecione"):
        localizar(base, [27], None, *dados)
    with pytest.raises(ValueError, match="não conferem"):
        localizar(base, [21], "BJA-104", *dados)


def test_nao_completa_colunas_que_a_extracao_perdeu():
    leitor = runpy.run_path(str(PROGRAMAS / "escrever_linhas.py"))
    with pytest.raises(ValueError, match="tabela desconhecida"):
        leitor["escrever"]({"revisar": "tabela desconhecida"})


@pytest.mark.skipif(os.getenv("CONFERIR_GARANTIAS") != "1", reason="make garantias baixa os dados da aula")
def test_resultados_dos_arquivos_publicos(tmp_path):
    # Comece apenas com os programas, sem aproveitar downloads da máquina de quem publicou.
    for arquivo in PROGRAMAS.glob("*.py"):
        shutil.copyfile(arquivo, tmp_path / arquivo.name)
    rodar(tmp_path, "baixar_dados.py")
    assert "já conferido" in rodar(tmp_path, "baixar_dados.py", "perguntas.csv")
    assert rodar(tmp_path, "medir.py").splitlines()[2:] == [
        "pdftotext | 26 | 19 | 4 | 3",
        "layout | 1 | 1 | 0 | 0",
        "docling | 3 | 0 | 0 | 3",
    ]
    assert rodar(tmp_path, "conferir.py") == "112 112 19\n"
    assert rodar(tmp_path, "contar_frota.py") == "Com texto vazio 12\nCom NULL 6\n"
    assert "ler 18, achar 8" in rodar(tmp_path, "triagem.py", "triagem-primeiro-lote.csv")
    assert "240 de 240" in rodar(tmp_path, "conferir_colunas.py", "base.json")
    assert "página 27" in rodar(tmp_path, "filtrar_catalogo.py", "base.json", "--sku", "BJA-104")
    assert "página 2: 0 palavras <- conferir página" in rodar(tmp_path, "paginas_sem_texto.py", "catalogo.pdf")
    pdf = "tabelas.pdf"
    assert "Frota de empresa=VAZIO | Transporte de carga=20" in rodar(tmp_path, "escrever_linhas.py", pdf, "27")
    for uso, codigo in [("carro de frota", 1), ("táxi", 0)]:
        pergunta = f"Qual é a garantia do coxim do motor para um {uso}?"
        saida = rodar(tmp_path, "consultar_garantia.py", pdf, "9", pergunta, "--resposta", "15", codigo=codigo)
        assert ("Bloqueie" in saida) == (codigo == 1)
    assert "Troca de cadastro." in rodar(tmp_path, "testar_fluxo_garantia.py")
