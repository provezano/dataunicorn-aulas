import random

def fisher_yates(itens):
    a = list(itens)
    n = len(a)
    for i in range(n - 1):
        # Intervalo encolhe: n, n-1, ..., 2 opções -> exatamente n! caminhos
        j = random.randint(i, n - 1)
        a[i], a[j] = a[j], a[i]
    return a
