# A turma inteira tirou 10. O que os conjuntos revelam sobre a prova?

Aprenda a ler e escrever conjuntos, encontre as questões que se repetiram na prova e use a mesma ideia para conferir um teste de inteligência artificial.

**[Ler a aula](https://dataunicorn.com.br/matematica/conjuntos-e-logica/)** · **[Abrir no Colab](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/conjuntos-e-logica/notebook.ipynb)**

## Rodar no seu computador

Os exemplos usam apenas o que já vem no Python. Na pasta principal do repositório, execute o primeiro exemplo com Python 3.11 ou mais recente.

```bash
python3 conjuntos-e-logica/codigo/01_clientes_em_comum.py
```

Se você já usa [uv](https://docs.astral.sh/uv/getting-started/installation/), também pode trocar `python3` por `uv run`.

## Exemplos na ordem da aula

| Código | Parte da aula | O que deve aparecer |
|---|---|---|
| [`01_clientes_em_comum.py`](codigo/01_clientes_em_comum.py) | A divisão por pedido | [saída](resultados/01_clientes_em_comum.txt) |
| [`02_divisao_por_cliente.py`](codigo/02_divisao_por_cliente.py) | A divisão por cliente | [saída](resultados/02_divisao_por_cliente.txt) |
| [`03_lista_tupla_conjunto.py`](codigo/03_lista_tupla_conjunto.py) | Quando a ordem importa | [saída](resultados/03_lista_tupla_conjunto.txt) |
| [`04_poltronas_pares.py`](codigo/04_poltronas_pares.py) | As poltronas pares | [saída](resultados/04_poltronas_pares.txt) |
| [`05_entrada_e_resposta.py`](codigo/05_entrada_e_resposta.py) | Os dados de uma entrega | [saída](resultados/05_entrada_e_resposta.txt) |
| [`06_tres_grupos.py`](codigo/06_tres_grupos.py) | Treino, validação e teste | [saída](resultados/06_tres_grupos.txt) |
| [`07_erro_na_validacao.py`](codigo/07_erro_na_validacao.py) | Um cliente repetido na validação | [saída](resultados/07_erro_na_validacao.txt) |

## A consulta em SQL

O arquivo [`pedidos.sql`](pedidos.sql) inclui os oito pedidos de exemplo. Execute o arquivo inteiro em GoogleSQL no BigQuery. A consulta monta a tabela durante a execução e devolve uma única linha com `cli_004`, a pessoa que fez os pedidos 4 e 6.
