# Partições e validação: como dividir os pacientes sem vazar nada

Relações de equivalência, partições, GroupKFold e cross-validation sem leakage, índice de Rand para comparar clusterings e funções indicadoras, com provas e Python.

**[Ler a aula](https://dataunicorn.com.br/matematica/particoes-e-validacao/)** · **[Abrir no Colab](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/particoes-e-validacao/notebook.ipynb)**

## Rodar no seu computador

Instale o [uv](https://docs.astral.sh/uv/getting-started/installation/) e, na pasta principal do repositório, rode:

```bash
uv run particoes-e-validacao/codigo/01_relacoes_de_equivalencia_e_particoes_cross.py
```

Só usa o que já vem no Python. Roda em menos de um segundo, em qualquer computador, sem placa de vídeo e sem custo.

## Arquivos

| Código | Parte da aula | O que deve aparecer |
|---|---|---|
| [`01_relacoes_de_equivalencia_e_particoes_cross.py`](codigo/01_relacoes_de_equivalencia_e_particoes_cross.py) | 1. Relações de equivalência e partições: cross-validation sem leakage | [saída](resultados/01_relacoes_de_equivalencia_e_particoes_cross.txt) |
| [`02_clustering_tambem_e_particao_como_comparar.py`](codigo/02_clustering_tambem_e_particao_como_comparar.py) | Clustering também é partição: como comparar dois resultados de clustering | [saída](resultados/02_clustering_tambem_e_particao_como_comparar.txt) |
| [`03_funcoes_indicadoras_de_conjuntos_para_numeros.py`](codigo/03_funcoes_indicadoras_de_conjuntos_para_numeros.py) | 2. Funções indicadoras: de conjuntos para números | [saída](resultados/03_funcoes_indicadoras_de_conjuntos_para_numeros.txt) |
| [`04_funcoes_indicadoras_de_conjuntos_para_numeros.py`](codigo/04_funcoes_indicadoras_de_conjuntos_para_numeros.py) | 2. Funções indicadoras: de conjuntos para números | [saída](resultados/04_funcoes_indicadoras_de_conjuntos_para_numeros.txt) |
