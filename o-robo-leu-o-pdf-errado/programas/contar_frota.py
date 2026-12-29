"""Compare NULL e texto vazio na mesma coluna da página 27."""

import json
import sqlite3
from contextlib import closing
from pathlib import Path

with Path("base.json").open(encoding="utf-8") as arquivo:
    paginas = json.load(arquivo)["paginas"]
pagina = next(p for p in paginas if p["pagina"] == 27)
(tabela,) = pagina["tabelas"]
(cabecalho,) = tabela["cab"]
indice = [c["t"] for c in cabecalho].index("Frota de empresa")
prazos = [linha[indice]["t"] for linha in tabela["lin"]]

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE garantias (frota INTEGER)")
    db.executemany("INSERT INTO garantias VALUES (?)", [(prazo,) for prazo in prazos])
    consulta = "SELECT COUNT(frota) FROM garantias;"
    print("Com texto vazio", db.execute(consulta).fetchone()[0])
    db.execute("UPDATE garantias SET frota = NULL WHERE frota = ''")
    print("Com NULL", db.execute(consulta).fetchone()[0])
