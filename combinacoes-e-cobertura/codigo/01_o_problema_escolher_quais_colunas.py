from itertools import combinations   # combinations(lista, k): todas as combinações de k itens (a ordem não importa)

features = ["idade", "renda", "cidade", "historico"]
subconjuntos = []
for k in range(0, 5):                            # tamanhos 0, 1, 2, 3 e 4
    for escolha in combinations(features, k):    # cada escolha de k features
        subconjuntos.append(escolha)   # guarda a escolha no fim da lista
print(len(subconjuntos))
print(subconjuntos[:6])                          # só as 6 primeiras

for n in [10, 20, 30]:
    print(n, "features ->", 2**n, "subconjuntos")   # 2**n é 2 elevado a n
