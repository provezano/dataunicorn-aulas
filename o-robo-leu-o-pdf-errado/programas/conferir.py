import json
import re

with open("base.json", encoding="utf-8") as arquivo:
    paginas = json.load(arquivo)["paginas"]

inteiro = re.compile(r"[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+")
numericas = presentes = erradas_presentes = 0
for pagina in paginas:
    texto = pagina["textos"]["pdftotext"]
    valores = {int(v.replace(".", "")) for v in texto.split() if inteiro.fullmatch(v)}
    for pergunta in pagina["perguntas"]:
        numero = pergunta["pdftotext"]["numero"]
        if numero is None:
            continue
        numericas += 1
        if numero in valores:
            presentes += 1
            if numero != pergunta["gabarito"]["numero"]:
                erradas_presentes += 1

print(numericas, presentes, erradas_presentes)
