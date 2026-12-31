treino = {"cli_001", "cli_004"}
validacao = {"cli_002", "cli_003", "cli_004"}
teste = {"cli_005", "cli_006", "cli_007"}

print(treino & validacao & teste)
print(sorted(treino & validacao))
