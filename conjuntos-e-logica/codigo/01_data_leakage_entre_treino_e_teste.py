treino = {"cli_001", "cli_002", "cli_003", "cli_004", "cli_005"}
teste = {"cli_004", "cli_006", "cli_007"}

vazados = treino & teste          # interseção: quem está nos dois
print(vazados)
print(treino.isdisjoint(teste))   # pergunta: nenhum cliente em comum? (True = sim, False = não)
