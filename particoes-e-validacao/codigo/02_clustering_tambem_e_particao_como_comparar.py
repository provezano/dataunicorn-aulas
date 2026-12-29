from itertools import combinations

clientes = ["c1", "c2", "c3", "c4", "c5", "c6"]
grupo_real = {"c1": 0, "c2": 0, "c3": 0, "c4": 1, "c5": 1, "c6": 1}    # segmentos definidos pela equipe
grupo_algo = {"c1": 7, "c2": 7, "c3": 2, "c4": 2, "c5": 2, "c6": 2}    # rótulos devolvidos pelo algoritmo

pares = list(combinations(clientes, 2))   # todos os subconjuntos de 2 clientes
concordam = 0
for a, b in pares:
    juntos_real = grupo_real[a] == grupo_real[b]
    juntos_algo = grupo_algo[a] == grupo_algo[b]
    if juntos_real == juntos_algo:        # os dois dizem "juntos" ou os dois dizem "separados"
        concordam += 1

print(len(pares), "pares;", concordam, "concordâncias")
print("índice de Rand =", round(concordam / len(pares), 3))   # round(x, 3): arredonda para 3 casas

# Trocar os nomes dos grupos não muda a partição: 7 vira "A" e 2 vira "B"
# (.items() percorre os pares chave/valor do dicionário)
renomeado = {c: {7: "A", 2: "B"}[g] for c, g in grupo_algo.items()}
print(all((grupo_algo[a] == grupo_algo[b]) == (renomeado[a] == renomeado[b]) for a, b in pares))
