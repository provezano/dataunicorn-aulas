# Prova por casos exaustivos: as 4 combinações de pertinência
for a in (0, 1):
    for b in (0, 1):
        print(a, b, "| A∩B:", a * b, " A∪B:", a + b - a * b, " Aᶜ:", 1 - a, " A△B:", abs(a - b))   # abs = valor absoluto
