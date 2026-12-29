import random

random.seed(42)
n, rodadas = 100, 20_000
# Metade inicial (0..49) = Aprovados; metade final (50..99) = Negados
aprovados_no_teste = 0

for _ in range(rodadas):
    a = list(range(n))
    for i in range(n):
        j = random.randint(0, n - 1)  # sorteia em toda a lista (gera viés)
        a[i], a[j] = a[j], a[i]
    aprovados_no_teste += sum(1 for x in a[:30] if x < 50)

pct = aprovados_no_teste / (rodadas * 30) * 100
print(f"Aprovados no Teste (ideal = 50,0%): {pct:.1f}%")  # ~54,6%
