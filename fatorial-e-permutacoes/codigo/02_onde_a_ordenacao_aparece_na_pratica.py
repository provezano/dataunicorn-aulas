import math, random

rng_data = random.Random(42)
# 60 clientes ordenados pelo resultado: 30 Aprovados (1) seguidos de 30 Negados (0)
dados = [(round(rng_data.gauss(7.5, 1.4), 1), 1) for _ in range(30)] + \
        [(round(rng_data.gauss(3.5, 1.4), 1), 0) for _ in range(30)]

sig = lambda z: 1.0 / (1.0 + math.exp(-max(-20, min(20, z))))

def treinar_1_epoca(embaralhar, bs=5, lr=1.0):
    rng = random.Random(7)
    w, b, accs = 0.0, 0.0, []
    idx = list(range(len(dados)))
    if embaralhar:
        rng.shuffle(idx)
    for s in range(0, len(dados), bs):
        lote = [dados[i] for i in idx[s:s + bs]]
        gw = sum((sig(w * ((x - 5.5) / 2.5) + b) - y) * ((x - 5.5) / 2.5) for x, y in lote) / bs
        gb = sum((sig(w * ((x - 5.5) / 2.5) + b) - y) for x, y in lote) / bs
        w, b = w - lr * gw, b - lr * gb
        acc = sum(1 for x, y in dados if (sig(w * ((x - 5.5) / 2.5) + b) >= 0.5) == bool(y)) / len(dados)
        accs.append(round(acc * 100, 1))
    return accs

print("Sem shuffle:", treinar_1_epoca(False))
print("Com shuffle:", treinar_1_epoca(True))
