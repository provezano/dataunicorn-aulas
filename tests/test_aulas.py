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
    codigo = ["".join(c["source"]) for c in celulas if c["cell_type"] == "code"]
    assert codigo == [p.read_text(encoding="utf-8").rstrip("\n") for p in sorted((aula / "codigo").glob("*.py"))]


@pytest.mark.parametrize("aula", AULAS, ids=lambda p: p.name)
def test_aula_esta_na_lista(aula):
    assert f"]({aula.name}/)" in (RAIZ / "README.md").read_text(encoding="utf-8")
    assert f"dataunicorn.com.br/matematica/{aula.name}/" in (aula / "README.md").read_text(encoding="utf-8")
