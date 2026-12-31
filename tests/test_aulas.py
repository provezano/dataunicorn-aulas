"""Cada programa precisa imprimir o que a aula mostra, e o notebook precisa ter o mesmo código."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).parent.parent
PROGRAMAS = sorted(RAIZ.glob("*/codigo/*.py"))
AULAS = sorted(p.parent for p in RAIZ.glob("*/notebook.ipynb"))


def test_existem_aulas():
    assert PROGRAMAS
    assert AULAS


@pytest.mark.parametrize("programa", PROGRAMAS, ids=lambda p: f"{p.parts[-3]}/{p.stem}")
def test_saida_igual_a_da_aula(programa):
    esperado = programa.parent.parent / "resultados" / f"{programa.stem}.txt"
    feito = subprocess.run([sys.executable, programa], capture_output=True, text=True, encoding="utf-8", timeout=60)
    assert feito.returncode == 0, feito.stderr
    assert feito.stdout == esperado.read_text(encoding="utf-8")


@pytest.mark.parametrize("aula", AULAS, ids=lambda p: p.name)
def test_notebook_igual_aos_programas(aula):
    celulas = json.loads((aula / "notebook.ipynb").read_text(encoding="utf-8"))["cells"]
    # Um programa longo vira várias células. As linhas em branco entre elas não contam.
    codigo = [
        linha for c in celulas if c["cell_type"] == "code" for linha in "".join(c["source"]).splitlines() if linha
    ]
    programas = sorted((aula / "codigo").glob("*.py"))
    assert codigo == [linha for p in programas for linha in p.read_text(encoding="utf-8").splitlines() if linha]


@pytest.mark.parametrize("aula", AULAS, ids=lambda p: p.name)
def test_aula_esta_na_lista(aula):
    assert f"]({aula.name}/)" in (RAIZ / "README.md").read_text(encoding="utf-8")
    assert f"dataunicorn.com.br/matematica/{aula.name}/" in (aula / "README.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("nome", ["conjuntos-e-logica", "logica-e-demonstracoes"])
def test_saidas_salvas_de_cada_celula(nome):
    pasta = RAIZ / nome
    celulas = json.loads((pasta / "notebook.ipynb").read_text(encoding="utf-8"))["cells"]
    exemplo = [c for c in celulas if c["cell_type"] == "code"]
    arquivos = sorted((pasta / "codigo").glob("*.py"))
    assert len(exemplo) == len(arquivos) > 0
    for c, arquivo in zip(exemplo, arquivos, strict=True):
        assert "".join(c["source"]) == arquivo.read_text(encoding="utf-8")
        esperado = (pasta / "resultados" / f"{arquivo.stem}.txt").read_text(encoding="utf-8")
        assert c["outputs"] == [{"name": "stdout", "output_type": "stream", "text": esperado.splitlines(True)}]
