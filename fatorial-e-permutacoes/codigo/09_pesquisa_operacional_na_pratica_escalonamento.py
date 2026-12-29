def regra_de_johnson(lotes):
    """
    lotes: lista de tuplas (nome, t_cpu, t_gpu)
    Encontra a permutação ótima para 2 máquinas em O(n log n), sem testar n! ordens.
    """
    inicio = sorted([l for l in lotes if l[1] <= l[2]], key=lambda l: l[1])
    fim    = sorted([l for l in lotes if l[1] >  l[2]], key=lambda l: l[2], reverse=True)
    return inicio + fim

lotes_llm = [
    ("J1 (PDFs)",    8, 5),
    ("J2 (Tickets)", 2, 8),
    ("J3 (Wikis)",   4, 6),
    ("J4 (CSVs)",    6, 2),
]
print([l[0] for l in regra_de_johnson(lotes_llm)])
# ['J2 (Tickets)', 'J3 (Wikis)', 'J1 (PDFs)', 'J4 (CSVs)'] -> makespan mínimo = 23 min
