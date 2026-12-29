from itertools import combinations

# Bairros que cada base candidata alcança em até 6,5 km (distâncias em linha reta; Figura 2)
cobre = {
    "Sé":           {"Sé", "Barra Funda", "Casa Verde", "Ibirapuera", "Ipiranga", "Itaim Bibi",
                     "Mooca", "Paulista", "Pinheiros", "Santana", "Tatuapé", "Vila Mariana"},
    "Barra Funda":  {"Barra Funda", "Casa Verde", "Lapa", "Paulista", "Pinheiros", "Santana", "Sé"},
    "Pinheiros":    {"Pinheiros", "Barra Funda", "Butantã", "Ibirapuera", "Itaim Bibi", "Lapa", "Paulista", "Sé"},
    "Vila Mariana": {"Vila Mariana", "Ibirapuera", "Ipiranga", "Itaim Bibi", "Jabaquara", "Mooca", "Paulista", "Sé"},
    "Tatuapé":      {"Tatuapé", "Ipiranga", "Mooca", "Penha", "Santana", "Sé"},
    "Santana":      {"Santana", "Barra Funda", "Casa Verde", "Mooca", "Sé", "Tatuapé"},
    "Butantã":      {"Butantã", "Ibirapuera", "Itaim Bibi", "Lapa", "Paulista", "Pinheiros"},
    "Lapa":         {"Lapa", "Barra Funda", "Butantã", "Casa Verde", "Paulista", "Pinheiros"},
}
U = set().union(*cobre.values())          # universo: a união de todos os conjuntos (os 16 bairros)
                                          # (o * entrega cada conjunto separado para union, como vários argumentos)
print(len(U), "bairros,", len(cobre), "bases candidatas")

# Estratégia gulosa: a cada passo, a base que cobre mais bairros AINDA descobertos
coberto, gulosa = set(), []
while coberto != U:                       # repete enquanto faltar algum bairro
    base = max(cobre, key=lambda b: len(cobre[b] - coberto))   # lambda: função de uma linha que dá a cada base o nº de bairros novos
    gulosa.append(base)
    coberto |= cobre[base]                # coberto = coberto ∪ S_base
print("gulosa:", gulosa)

# Força bruta: percorre os subconjuntos de bases do menor tamanho para o maior e para no primeiro
# tamanho que funciona (no pior caso, seriam os 256)
for k in range(1, len(cobre) + 1):
    solucoes = [c for c in combinations(cobre, k) if set().union(*(cobre[b] for b in c)) == U]
    if solucoes:
        print("ótimo:", k, "bases ->", solucoes)
        break   # sai do laço: não precisa testar tamanhos maiores
