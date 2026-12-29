from collections import defaultdict

exames = [f"P{p}·{e}" for p in range(1, 5) for e in range(1, 4)]   # P1·1, P1·2, …, P4·3 (paciente·exame)

classes = defaultdict(list)                 # dicionário que começa uma lista vazia para cada paciente novo
for ex in exames:
    paciente = ex.split("·")[0]             # "P1·2" -> "P1"
    classes[paciente].append(ex)            # [x] = exames do mesmo paciente
print(dict(classes))

dobras = [classes["P1"], classes["P2"], classes["P3"] + classes["P4"]]
todos = [ex for d in dobras for ex in d]   # junta as dobras numa lista só (para cada dobra, cada exame dela)
print(all(len(d) > 0 for d in dobras),      # all(...): True se a condição vale para todas  |  1) nenhum bloco vazio
      len(todos) == len(set(todos)),        # 2) disjuntos: nenhum exame aparece em duas dobras
      set(todos) == set(exames))            # 3) cobrem todos os exames

# 4) A condição que realmente importa: pacientes do teste ∩ pacientes do treino = ∅?
def pacientes(dobra):                       # def cria uma função; return diz o que ela devolve: o conjunto de pacientes da dobra
    return {ex.split("·")[0] for ex in dobra}

linha_a_linha = [["P1·1", "P2·1", "P3·2", "P4·3"], ["P1·2", "P3·1", "P4·1", "P2·3"], ["P1·3", "P2·2", "P3·3", "P4·2"]]
for nome, divisao in [("linha a linha", linha_a_linha), ("por paciente", dobras)]:
    teste = pacientes(divisao[0])                              # dobra 1 como teste
    treino = pacientes(divisao[1]) | pacientes(divisao[2])     # as outras duas como treino
    print(nome, "-> pacientes vazados:", sorted(teste & treino))
