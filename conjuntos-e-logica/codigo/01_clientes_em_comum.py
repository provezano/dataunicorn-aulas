treino = {"cli_001", "cli_002", "cli_003", "cli_004", "cli_005"}
teste = {"cli_004", "cli_006", "cli_007"}

em_comum = treino & teste         # clientes nos dois grupos
print(em_comum)
print(treino.isdisjoint(teste))  # True se ninguém estiver nos dois
