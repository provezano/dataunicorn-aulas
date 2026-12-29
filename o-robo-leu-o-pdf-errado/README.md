# Garantias em tabelas de PDF

Um chatbot prometeu 20 meses de garantia para uma bandeja de suspensão de um carro de frota. O número estava na página certa, na coluna de carga. Os exemplos mostram como conferir a coluna, o catálogo e a resposta enviada.

A loja, os prazos e as conversas são fictícios. As medições vêm de testes com essas tabelas. Os programas usam respostas salvas. Você pode refazer as contas sem chamar um LLM.

## Confira a primeira conta

Com Python 3.11 ou mais recente, entre na pasta [programas](programas/). Se clonou o repositório, parta da raiz.

```bash
cd o-robo-leu-o-pdf-errado/programas
python3 baixar_dados.py perguntas.csv base.json
python3 medir.py
python3 conferir.py
```

O primeiro programa baixa os dois arquivos da [versão usada na aula](https://huggingface.co/datasets/provezano/dataunicorn-garantias-pdf/tree/d4e24394a2f7ba7e2e92feee4bbf0eed07a654ab), confere o SHA-256 e preserva arquivos que você tiver alterado. O segundo compara cada resposta com o gabarito. O terceiro verifica se os números estavam na página.

| Extração | Erros em 120 | Números errados | Falsos vazios | “Não encontrei” |
|---|---:|---:|---:|---:|
| pdftotext | 26 | 19 | 4 | 3 |
| pdftotext -layout | 1 | 1 | 0 | 0 |
| Docling | 3 | 0 | 0 | 3 |

A saída de `conferir.py` é `112 112 19`. Com o texto corrido, as 112 respostas numéricas apareciam na página. Dezenove estavam erradas. O modelo recebeu a página de origem nos três testes. Aqui medimos a leitura da tabela. A busca é outro teste.

## Reproduza a investigação

Na mesma pasta, execute `python3 baixar_dados.py` para completar os 13 arquivos do [conjunto de dados](https://huggingface.co/datasets/provezano/dataunicorn-garantias-pdf). Só a transferência precisa de internet. Os exemplos de leitura direta do PDF precisam do `pdftotext` do Poppler. Testamos com Poppler 26.11.0.

| O que conferir | Comando | Resultado esperado |
|---|---|---|
| Conversas a revisar, com SQLite | `sqlite3 :memory: < conversas.sql` | Quatro respostas selecionadas, três erradas e dois clientes com erro. |
| Efeito de contar trechos em vez de respostas | `cat conversas.sql exercicio_join.sql \| sqlite3 :memory:` | Última linha com as contagens 5, 3 e 3. |
| Primeiro lote de conversas | `python3 triagem.py triagem-primeiro-lote.csv` | Das 28 que ficaram fora do SQL, oito tratam de garantia. |
| Catálogo pelo código da peça | `python3 filtrar_catalogo.py base.json --sku BJA-104` | Página 27. Com `BJA-208`, página 21. |
| Importação no SQLite | `python3 contar_frota.py` | A contagem cai de 12 para 6 quando o campo sem valor vira NULL. |
| Posições e gabarito | `python3 conferir_colunas.py base.json` | 240 células, 60 vazias. |
| Posições lidas diretamente do PDF | `python3 conferir_colunas.py tabelas.pdf` | Cinco páginas reconhecidas e 25 para revisão. |
| Linha com os usos e os vazios | `python3 escrever_linhas.py tabelas.pdf 27` | Na bandeja, frota vazia e carga com 20 meses. |
| Páginas sem texto pesquisável | `python3 paginas_sem_texto.py catalogo.pdf` | Página 2 com zero palavras. |
| Troca de cadastro e pausa da resposta | `python3 -I -B testar_fluxo_garantia.py` | Com as páginas trocadas, o filtro deixa passar 12 meses para a BJA-104. |

Para verificar o prazo sugerido pelo chatbot, rode os dois comandos separadamente.

```bash
python3 consultar_garantia.py tabelas.pdf 9 "Qual é a garantia do coxim do motor para um carro de frota?" --resposta 15
python3 consultar_garantia.py tabelas.pdf 9 "Qual é a garantia do coxim do motor para um táxi?" --resposta 15
```

A primeira consulta bloqueia os 15 meses porque a tabela diz 10. Nesse caso o programa termina com código 1. A segunda aceita 15 meses e termina com 0. Se o programa não reconhecer a pergunta ou a tabela, encaminha para revisão com código 2.

## Busca e triagem com embeddings

Para conferir as posições já calculadas, abra `busca_paginas.csv` e `triagem-primeiro-lote.csv`. Para recalcular, use Python 3.12 e os arquivos `tokenizer.json` e `onnx/model_quantized.onnx` [desta revisão do E5](https://huggingface.co/Xenova/multilingual-e5-small/tree/761b726dd34fb83930e26aab4e9ac3899aa1fa78). Coloque os dois diretamente em `programas/e5-small/`. Os programas verificam os dois arquivos antes de usar a CPU.

Na pasta `programas`, com o [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado, rode um comando por vez.

```bash
uv run --no-project --python 3.12 --with-requirements busca.txt buscar_paginas.py base.json --modelo e5-small --csv minha_busca.csv
uv run --no-project --python 3.12 --with-requirements busca.txt triagem.py triagem-primeiro-lote.csv --modelo e5-small --grupos 6
```

Compare `minha_busca.csv` com `busca_paginas.csv`. Com o texto corrido, a página de origem aparece em primeiro lugar em 33 casos com BM25, 27 com E5 e 39 com a combinação dos dois. O modelo de busca só recebe o enunciado. Ele não tem acesso ao produto selecionado no pedido.

## Testes

Na raiz do repositório, `make ci` verifica o código e os exemplos locais. Com internet e Poppler instalado, `make garantias` baixa a versão da aula em uma pasta temporária e confere os resultados. A busca com E5 é opcional e roda à parte.

## Limites

Estes programas cobrem os exemplos da aula. O vínculo entre o produto e a página é simulado. As leituras podem concordar mesmo com a página errada. Para avaliar um atendimento real, separe novos casos, confira os cadastros e verifique as respostas com quem conhece a política da loja.

Código sob a [licença MIT](../LICENSE). Dados e textos de Felipe Coutinho sob [CC BY 4.0](../LICENSE-dados.md).
