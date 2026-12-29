from itertools import permutations, product

A = ["a", "b", "c"]
B = ["x", "y"]

bijecoes = list(permutations(A))          # bijeções de A em A = permutações
print(len(bijecoes), bijecoes[:2])        # ('a', 'c', 'b') quer dizer f(a) = a, f(b) = c, f(c) = b

funcoes = list(product(B, repeat=len(A)))  # B × B × B: cada elemento de A escolhe uma saída em B
print(len(funcoes))
