# Operações com conjuntos: como juntar duas buscas sem repetir resultados

União, interseção, diferença, leis de De Morgan e inclusão–exclusão, aplicadas a hybrid search em RAG, structured output em LLMs, filtros em pandas, precisão, recall e IoU.

**[Ler a aula](https://dataunicorn.com.br/matematica/operacoes-com-conjuntos/)** · **[Abrir no Colab](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/operacoes-com-conjuntos/notebook.ipynb)**

## Rodar no seu computador

Instale o [uv](https://docs.astral.sh/uv/getting-started/installation/) e, na pasta principal do repositório, rode:

```bash
uv run operacoes-com-conjuntos/codigo/01_o_problema_juntar_os_resultados.py
```

Só usa o que já vem no Python. Roda em menos de um segundo, em qualquer computador, sem placa de vídeo e sem custo.

## Arquivos

| Código | Parte da aula | O que deve aparecer |
|---|---|---|
| [`01_o_problema_juntar_os_resultados.py`](codigo/01_o_problema_juntar_os_resultados.py) | O problema: juntar os resultados de duas buscas | [saída](resultados/01_o_problema_juntar_os_resultados.txt) |
| [`02_genai_na_pratica_structured_output_com.py`](codigo/02_genai_na_pratica_structured_output_com.py) | GenAI na prática: structured output com uma interseção | [saída](resultados/02_genai_na_pratica_structured_output_com.txt) |
| [`03_leis_de_de_morgan_como_negar.py`](codigo/03_leis_de_de_morgan_como_negar.py) | 2. Leis de De Morgan: como negar um "ou" e um "e" | [saída](resultados/03_leis_de_de_morgan_como_negar.txt) |
| [`04_precisao_recall_e_iou_metricas.py`](codigo/04_precisao_recall_e_iou_metricas.py) | Precisão, recall e IoU: métricas que são razões entre conjuntos | [saída](resultados/04_precisao_recall_e_iou_metricas.txt) |
