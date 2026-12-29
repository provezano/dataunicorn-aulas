"""Simulação local para a aula. Sem chat, LLM, envio ao cliente ou gabarito na busca.

Requer Python 3.11 ou mais recente e o pdftotext do Poppler.
Deixe nesta pasta tabelas.pdf, filtrar_catalogo.py, consultar_garantia.py e
conferir_colunas.py. Execute python3 -I -B testar_fluxo_garantia.py.

A vigência e as condições do serviço são fictícias. As tabelas vêm do PDF da aula.
O teste não implementa nem valida autorização, fila, concorrência ou implantação.
"""

from copy import deepcopy
from datetime import date
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Rode sem -O para executar as verificações.")

pasta = Path(__file__).resolve().parent
consulta = run_path(str(pasta / "consultar_garantia.py"))
filtro = run_path(str(pasta / "filtrar_catalogo.py"))
arquivo = pasta / "tabelas.pdf"
cadastro = filtro["CADASTRO"]
paginas = consulta["leitor"]["ler_pdf"](arquivo, incluir_texto=True)
peca = "Bandeja de suspensão"
frota = "Quantos meses de garantia tem bandeja de suspensão em carro de frota de empresa?"
carga = "Qual é a garantia da bandeja de suspensão para um veículo de carga?"
venda = date(2024, 6, 1)
virada = date(2025, 1, 1)
# O registro da edição seguinte existe antes de sua tabela ficar pronta.
vigencias = (
    (date(2024, 1, 1), virada, 2024, "conferida"),
    (virada, date(2026, 1, 1), 2025, "pendente"),
)


def prazo(sku, pergunta, data, *, periodos=vigencias, dados=paginas, vinculos=cadastro):
    """Exemplo restrito às duas bandejas da Serra Azul e à tabela de quatro usos."""
    if not sku:
        return "pedir item"
    validas = [(edicao, situacao) for inicio, fim, edicao, situacao in periodos if inicio <= data < fim]
    if len(validas) != 1 or validas[0][1] != "conferida":
        return "revisar"
    ano = validas[0][0]
    fornecedor = "Autopeças Serra Azul"
    # Com o PDF compilado da aula dá para confrontar o cabeçalho com o cadastro.
    candidatas = []
    for p in dados:
        cabecalho = p.get("texto", "").split("\n", 1)[0]
        if (
            cabecalho.startswith(fornecedor + " ")
            and cabecalho.rstrip().endswith(f"edição {ano}")
            and any(r["peca"] == peca for r in p.get("linhas", []))
        ):
            candidatas.append(p["pagina"])
    try:
        pagina = filtro["localizar"]({"pdf": arquivo.name}, candidatas, sku, fornecedor, ano, peca, vinculos)
        nome, uso, meses = consulta["consultar"](dados, pagina, pergunta)
    except ValueError:
        return "revisar"
    if nome != peca:
        return "revisar"
    return pagina, uso, meses


def destino(resultado, *, ambiente, habilitado, ativo_ao_enviar, com_atendente=False):
    # Apenas o destino que a aplicação proporia. Nenhuma mensagem sai deste teste.
    if ambiente == "teste":
        return "interno"
    if com_atendente or ambiente != "loja" or habilitado is not True or ativo_ao_enviar is not True:
        return "fila"
    if resultado == "pedir item":
        return "pedir item"
    if resultado == "revisar" or resultado[2] is None:
        return "fila"
    return "candidato ao envio"


sem_prazo = prazo("BJA-104", frota, venda)
doze = prazo("BJA-208", frota, venda)
vinte = prazo("BJA-104", carga, venda)
assert sem_prazo == (27, "Frota de empresa", None)
assert doze == (21, "Frota de empresa", 12)
assert vinte == (27, "Transporte de carga", 20)
assert prazo("", frota, venda) == "pedir item"
assert prazo("BJA-104", frota, date(2024, 12, 31)) == sem_prazo
print("SKU e uso. BJA-104, página 27, frota vazia e carga 20. BJA-208, página 21, frota 12.")

incompletas = deepcopy(paginas)
incompletas[26] = {"pagina": 27, "revisar": "imagem sem leitura"}
trocadas = deepcopy(paginas)
linha = next(r for r in trocadas[26]["linhas"] if r["peca"] == peca)
linha["layout"][2] = "20"
limites = [
    prazo("BJA-104", frota, virada),  # Não voltar à velha quando a nova estiver pendente.
    prazo("BJA-104", frota, date(2023, 12, 31)),
    prazo("BJA-104", frota, venda, periodos=vigencias * 2),
    prazo("BJA-104", frota, venda, vinculos=cadastro * 2),
    prazo("BJA-000", frota, venda),
    prazo("BJA-104", frota, venda, dados=incompletas),
    prazo("BJA-104", frota, venda, dados=trocadas),
    prazo("BJA-104", "Qual é a garantia da bandeja de suspensão?", venda),
    prazo("BJA-104", "Qual é a garantia do coxim do motor para um carro de frota?", venda),
    prazo("BJA-104", "Qual é a garantia da bandeja de suspensão para um veículo de carga sem nota da oficina?", venda),
]
assert limites == ["revisar"] * 10, limites
print("Revisão. Dez situações sem prazo liberado, inclusive a primeira data da edição pendente.")

# A etiqueta de destino só descreve a política. A simulação nunca envia nada.
for resultado in (doze, vinte, sem_prazo, "revisar", "pedir item"):
    assert destino(resultado, ambiente="teste", habilitado=True, ativo_ao_enviar=True) == "interno"
    for antes, depois in [(False, True), (True, False), (True, None)]:
        assert destino(resultado, ambiente="loja", habilitado=antes, ativo_ao_enviar=depois) == "fila"
assert [
    destino(r, ambiente="loja", habilitado=True, ativo_ao_enviar=True)
    for r in (vinte, sem_prazo, "revisar", "pedir item")
] == ["candidato ao envio", "fila", "fila", "pedir item"]
print("Simulação da pausa. Painel isolado, configuração ausente e pausa durante a consulta.")


# Mesma peça e data, usos confirmados pelo cliente em cada mensagem. A entrada já vem
# estruturada. Não se testa aqui a interpretação de uma mensagem em texto livre.
def simular_atendimento(perguntas):
    com_atendente = False
    for pergunta in perguntas:
        # Uma vez na fila da Bia, a próxima mensagem não dispara outra consulta.
        if com_atendente:
            yield "fila"
            continue
        resposta = prazo("BJA-104", pergunta, venda)
        saida = destino(resposta, ambiente="loja", habilitado=True, ativo_ao_enviar=True)
        com_atendente = saida == "fila"
        yield saida


assert list(simular_atendimento([carga, frota, carga])) == ["candidato ao envio", "fila", "fila"]
assert list(simular_atendimento([frota, carga])) == ["fila", "fila"]
# Se o atendente assumir a conversa com a consulta em andamento, não enviar.
assert destino(vinte, ambiente="loja", habilitado=True, ativo_ao_enviar=True, com_atendente=True) == "fila"
print("Mudança de uso. Carga permite 20 meses. Com frota, esta conversa fica com a Bia.")

# A regra para uma célula vazia foi conferida no PDF. Este piloto ainda envia
# recusas para a equipe. O prazo de 12 meses, por sua vez, passaria pelo filtro.
# Contraexemplo. As páginas são legítimas. A única informação trocada é o vínculo.
invertido = tuple(v._replace(pagina=21 if v.pagina == 27 else 27) for v in cadastro)
indevido = prazo("BJA-104", frota, venda, vinculos=invertido)
assert indevido == doze and indevido != sem_prazo
assert destino(indevido, ambiente="loja", habilitado=True, ativo_ao_enviar=True) == "candidato ao envio"
print("Troca de cadastro. As duas leituras concordam e mesmo assim BJA-104 recebe 12 meses.")
