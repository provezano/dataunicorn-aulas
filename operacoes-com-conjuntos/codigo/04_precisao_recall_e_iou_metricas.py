relevantes = {"t1", "t3", "t4", "t7"}               # o que deveria ser encontrado
devolvidos = {"t1", "t2", "t3", "t4", "t5", "t6"}   # o que o buscador devolveu

acertos = relevantes & devolvidos
precisao = len(acertos) / len(devolvidos)
recall = len(acertos) / len(relevantes)
jaccard = len(acertos) / len(relevantes | devolvidos)   # IoU

print(sorted(acertos))
print(f"precisão = {precisao:.2f}  recall = {recall:.2f}  Jaccard/IoU = {jaccard:.2f}")   # :.2f = 2 casas decimais
print(len(relevantes | devolvidos) == len(relevantes) + len(devolvidos) - len(acertos))
