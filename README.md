# Código das aulas do Data Unicorn

Código, dados e notebooks das aulas de [dataunicorn.com.br](https://dataunicorn.com.br/matematica/), de Felipe Coutinho. Cada pasta tem o mesmo nome do endereço da aula.

## LLMs em produção

[Garantias em tabelas de PDF](o-robo-leu-o-pdf-errado/) · [Dados no Hugging Face](https://huggingface.co/datasets/provezano/dataunicorn-garantias-pdf)

Confira de onde vieram os 26 erros com o texto corrido e o único erro com as colunas alinhadas. As respostas estão salvas. Você pode refazer as contas sem uma chave de API.

## Matemática

| Aula | Pasta | Colab |
|---|---|---|
| [Fatorial e Permutações (n!): quando a ordenação muda o resultado em ML, LLMs e Pesquisa Operacional](https://dataunicorn.com.br/matematica/fatorial-e-permutacoes/) | [`fatorial-e-permutacoes`](fatorial-e-permutacoes/) | [abrir](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/fatorial-e-permutacoes/notebook.ipynb) |
| [Conjuntos: como descobrir se o modelo já tinha visto as respostas da prova](https://dataunicorn.com.br/matematica/conjuntos-e-logica/) | [`conjuntos-e-logica`](conjuntos-e-logica/) | [abrir](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/conjuntos-e-logica/notebook.ipynb) |
| [Lógica e demonstrações: como ter certeza sem testar todos os casos](https://dataunicorn.com.br/matematica/logica-e-demonstracoes/) | [`logica-e-demonstracoes`](logica-e-demonstracoes/) | [abrir](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/logica-e-demonstracoes/notebook.ipynb) |
| [Operações com conjuntos: como juntar duas buscas sem repetir resultados](https://dataunicorn.com.br/matematica/operacoes-com-conjuntos/) | [`operacoes-com-conjuntos`](operacoes-com-conjuntos/) | [abrir](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/operacoes-com-conjuntos/notebook.ipynb) |
| [Combinações e cobertura: quantas bases de ambulância bastam para São Paulo](https://dataunicorn.com.br/matematica/combinacoes-e-cobertura/) | [`combinacoes-e-cobertura`](combinacoes-e-cobertura/) | [abrir](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/combinacoes-e-cobertura/notebook.ipynb) |
| [Partições e validação: como dividir os pacientes sem vazar nada](https://dataunicorn.com.br/matematica/particoes-e-validacao/) | [`particoes-e-validacao`](particoes-e-validacao/) | [abrir](https://colab.research.google.com/github/provezano/dataunicorn-aulas/blob/main/particoes-e-validacao/notebook.ipynb) |

## Como rodar os exemplos de matemática

**No navegador:** clique em “abrir” na coluna Colab. É preciso ter uma conta Google.

**No seu computador:** instale o [uv](https://docs.astral.sh/uv/getting-started/installation/), que cuida do Python e das bibliotecas. Depois:

```bash
git clone https://github.com/provezano/dataunicorn-aulas
cd dataunicorn-aulas
uv run conjuntos-e-logica/codigo/01_data_leakage_entre_treino_e_teste.py
```

Compare o que apareceu com o arquivo de mesmo nome na pasta `resultados`. A cada mudança, um teste automático roda todos os programas de matemática e confere se a saída é a mesma da aula.

## Achou um erro?

Abra uma [issue](https://github.com/provezano/dataunicorn-aulas/issues) com o nome da aula, o que você rodou e o que apareceu.

## Licenças

O código usa a licença [MIT](LICENSE). Os textos e os dados nossos usam a [CC BY 4.0](LICENSE-dados.md): pode usar e adaptar, com crédito a Felipe Coutinho e link para a aula.
