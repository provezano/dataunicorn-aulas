import itertools

# Matriz real de distâncias (km) entre Barra Funda (D0), Pinheiros (A), V. Mariana (B), Tatuapé (C) e Santana (D)
dist = {
    ("D0","A"): 6.5,  ("D0","B"): 9.6,  ("D0","C"): 13.0, ("D0","D"): 8.5,
    ("A","D0"): 7.4,  ("A","B"): 8.1,   ("A","C"): 14.5,  ("A","D"): 13.8,
    ("B","D0"): 8.6,  ("B","A"): 8.8,   ("B","C"): 11.0,  ("B","D"): 11.1,
    ("C","D0"): 13.1, ("C","A"): 14.6,  ("C","B"): 11.5,  ("C","D"): 9.5,
    ("D","D0"): 7.1,  ("D","A"): 12.5,  ("D","B"): 11.4,  ("D","C"): 9.4,
}

rotas = []
for seq in itertools.permutations(["A", "B", "C", "D"]):
    caminho = ("D0",) + seq + ("D0",)
    km = round(sum(dist[(caminho[i], caminho[i + 1])] for i in range(5)), 1)
    rotas.append((km, seq))

rotas.sort()
print("Melhor entre 24:", rotas[0])   # (42.2, ('A', 'B', 'C', 'D'))
print("Pior entre 24:  ", rotas[-1])  # (61.4, ('C', 'A', 'D', 'B'))
