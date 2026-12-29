import random, statistics

xs = [1, 2, 3, 7, 8, 9]  # ótimo w* = média = 5.0
lr, epocas = 0.18, 15

def treinar_sgd(seed, com_reposicao):
    rng = random.Random(seed)
    w = 0.0
    for _ in range(epocas):
        ordem = xs[:]
        if not com_reposicao:
            rng.shuffle(ordem)  # permutação sem reposição (Random Reshuffling)
        for k in range(len(xs)):
            x = rng.choice(xs) if com_reposicao else ordem[k]
            w -= lr * (w - x)   # gradiente de 0.5 * (w - x)^2
    return 0.5 * (w - 5.0) ** 2 # perda excedente final

rep = [treinar_sgd(s, True)  for s in range(50)]
rr  = [treinar_sgd(s, False) for s in range(50)]
print("Perda média (com reposição):", round(statistics.mean(rep), 4))
print("Perda média (permutação):   ", round(statistics.mean(rr), 4))
