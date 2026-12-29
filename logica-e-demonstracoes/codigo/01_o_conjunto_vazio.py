vocab_treino = {"o", "modelo", "aprende", "com", "dados"}
frase_teste = "o modelo aprende com exemplos novos".split()   # .split() quebra a frase em palavras

print({"o", "modelo"} <= vocab_treino)          # ⊆ (issubset)
print(set(frase_teste) <= vocab_treino)
print(sorted(set(frase_teste) - vocab_treino))  # diferença: palavras fora do vocabulário
