from itertools import product   # product(A, B, C): todas as combinações, ou seja, A × B × C

taxas_aprendizado = [0.1, 0.01, 0.001]
profundidades = [3, 5, 7, 9]
regularizacao = [0, 1]

grade = list(product(taxas_aprendizado, profundidades, regularizacao))   # A × B × C
print(len(grade))
print(grade[:3])   # as 3 primeiras combinações
