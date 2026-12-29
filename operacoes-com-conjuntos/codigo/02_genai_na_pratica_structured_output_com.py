# Um passo da geração: o modelo deu uma nota a cada token possível (aqui, só 6 deles)
notas = {"Olá": 0.41, "Claro": 0.22, "{": 0.15, "Segue": 0.12, "[": 0.06, "Ok": 0.04}

top3 = set(sorted(notas, key=notas.get, reverse=True)[:3])   # ordena da maior para a menor nota e fica com os 3 primeiros
permitidos = {"{", "["}        # pelo formato JSON, a resposta só pode começar com { ou [

print(sorted(top3))
print(sorted(top3 & permitidos))              # o que o modelo quer E o formato aceita
print(sorted(set(notas) - permitidos))        # tokens bloqueados neste passo
print(max(permitidos, key=notas.get))         # o token permitido de nota mais alta
