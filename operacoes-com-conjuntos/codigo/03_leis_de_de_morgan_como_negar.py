menor = [True, False, False, True, False]       # uma posição por linha da tabela (5 pessoas)
sem_renda = [False, False, True, True, False]
linhas = list(zip(menor, sem_renda))            # zip junta as duas listas: (menor, sem_renda) de cada pessoa

# Quem NÃO é (menor de idade OU sem renda)?   Em pandas: ~(menor | sem_renda)
nao_uniao = [not (a or b) for a, b in linhas]
de_morgan = [(not a) and (not b) for a, b in linhas]   # ~menor & ~sem_renda
print(nao_uniao)
print(nao_uniao == de_morgan)

# Erro comum: distribuir o "não" sem trocar o "ou" pelo "e"   (~menor | ~sem_renda)
errado = [(not a) or (not b) for a, b in linhas]
print(errado)
print(nao_uniao == errado)
