y_real = [1, 0, 1, 1, 0, 1]   # 1 = cliente cancelou, 0 = ficou
y_prev = [1, 0, 0, 1, 1, 1]

acerto = [1 if r == p else 0 for r, p in zip(y_real, y_prev)]   # "1 if cond else 0": vale 1 se a condição é verdadeira, 0 se não; é a indicadora de "acertou"
print(acerto)
print(sum(acerto), "acertos ->", round(sum(acerto) / len(acerto), 3), "de acurácia")   # sum soma os itens da lista; round(x, 3) arredonda para 3 casas
