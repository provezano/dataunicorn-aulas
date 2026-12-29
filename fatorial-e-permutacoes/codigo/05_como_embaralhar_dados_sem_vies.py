import random

def shuffle_ingenuo(itens):
    a = list(itens)
    n = len(a)
    for i in range(n):
        # Atenção: o código roda sem erro, mas sortear em TODA a lista [0, n - 1]
        # a cada passo introduz viés estatístico (provado abaixo)
        j = random.randint(0, n - 1)
        a[i], a[j] = a[j], a[i]
    return a
