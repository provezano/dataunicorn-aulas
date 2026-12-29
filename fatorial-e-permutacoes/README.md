# Fatorial e Permutações (n!): quando a ordenação muda o resultado em ML, LLMs e Pesquisa Operacional

Aula prática sobre fatorial (n!) e permutações para iniciantes, com simulador de código passo a passo, prova completa do viés do shuffle ingênuo vs. Fisher–Yates, experimento real de SGD 1D (Random Reshuffling), roteamento de veículos em São Paulo, Regra de Johnson e sensibilidade à ordenação em LLMs.

**[Ler a aula](https://dataunicorn.com.br/matematica/fatorial-e-permutacoes/)** · **[Abrir o notebook no Colab](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/fatorial-e-permutacoes/notebook.ipynb)**

## Rodar no seu computador

Instale o [uv](https://docs.astral.sh/uv/getting-started/installation/) e, na pasta principal do repositório, rode:

```bash
uv run fatorial-e-permutacoes/codigo/01_onde_a_ordenacao_aparece_na_pratica.py
```

Usa `scikit-learn`, que o uv instala sozinho. Todos os programas juntos rodam em cerca de 1 segundo no nosso Mac, sem placa de vídeo e sem custo.

## Arquivos

| Código | Parte da aula | O que deve aparecer |
|---|---|---|
| [`01_onde_a_ordenacao_aparece_na_pratica.py`](codigo/01_onde_a_ordenacao_aparece_na_pratica.py) | Onde a ordenação aparece na prática | [saída](resultados/01_onde_a_ordenacao_aparece_na_pratica.txt) |
| [`02_onde_a_ordenacao_aparece_na_pratica.py`](codigo/02_onde_a_ordenacao_aparece_na_pratica.py) | Onde a ordenação aparece na prática | [saída](resultados/02_onde_a_ordenacao_aparece_na_pratica.txt) |
| [`03_onde_a_ordenacao_aparece_na_pratica.py`](codigo/03_onde_a_ordenacao_aparece_na_pratica.py) | Onde a ordenação aparece na prática | nada: só define funções ou valores |
| [`04_propriedades_do_fatorial_que_aparecem.py`](codigo/04_propriedades_do_fatorial_que_aparecem.py) | Propriedades do fatorial que aparecem o tempo todo | [saída](resultados/04_propriedades_do_fatorial_que_aparecem.txt) |
| [`05_como_embaralhar_dados_sem_vies.py`](codigo/05_como_embaralhar_dados_sem_vies.py) | 3. Como embaralhar dados sem viés: o problema do loop ingênuo e Fisher–Yates | nada: só define funções ou valores |
| [`06_como_embaralhar_dados_sem_vies.py`](codigo/06_como_embaralhar_dados_sem_vies.py) | 3. Como embaralhar dados sem viés: o problema do loop ingênuo e Fisher–Yates | [saída](resultados/06_como_embaralhar_dados_sem_vies.txt) |
| [`07_a_solucao_correta_algoritmo_de_fisheryates.py`](codigo/07_a_solucao_correta_algoritmo_de_fisheryates.py) | A solução correta: algoritmo de Fisher–Yates | nada: só define funções ou valores |
| [`08_por_que_embaralhamos_dados_no_treino.py`](codigo/08_por_que_embaralhamos_dados_no_treino.py) | 4. Por que embaralhamos dados no treino? (Tabela ordenada + SGD real) | [saída](resultados/08_por_que_embaralhamos_dados_no_treino.txt) |
| [`09_pesquisa_operacional_na_pratica_escalonamento.py`](codigo/09_pesquisa_operacional_na_pratica_escalonamento.py) | 5. Pesquisa Operacional na prática: escalonamento em 2 máquinas (Regra de Johnson) | [saída](resultados/09_pesquisa_operacional_na_pratica_escalonamento.txt) |
| [`10_do_encadeamento_logico_ao_rag.py`](codigo/10_do_encadeamento_logico_ao_rag.py) | Do encadeamento lógico ao RAG: o efeito Lost in the Middle | [saída](resultados/10_do_encadeamento_logico_ao_rag.txt) |
| [`11_por_que_171_ultrapassa_um_float.py`](codigo/11_por_que_171_ultrapassa_um_float.py) | 7. Por que 171! ultrapassa um float, mas não os inteiros do Python? | [saída](resultados/11_por_que_171_ultrapassa_um_float.txt) |
| [`12_por_que_171_ultrapassa_um_float.py`](codigo/12_por_que_171_ultrapassa_um_float.py) | 7. Por que 171! ultrapassa um float, mas não os inteiros do Python? | [saída](resultados/12_por_que_171_ultrapassa_um_float.txt) |
