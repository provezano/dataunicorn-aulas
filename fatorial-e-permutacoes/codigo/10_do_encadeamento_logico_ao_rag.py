def reordenar_bordas(trechos_ranqueados):
    """
    Recebe trechos do mais relevante (#1) ao menos relevante (#k) e posiciona
    os de maior relevância no início e no fim do contexto, evitando o meio.
    """
    inicio, fim = [], []
    for pos, trecho in enumerate(trechos_ranqueados):
        (inicio if pos % 2 == 0 else fim).append(trecho)
    return inicio + fim[::-1]

print(reordenar_bordas(["#1", "#2", "#3", "#4", "#5", "#6"]))
# ['#1', '#3', '#5', '#6', '#4', '#2'] -> #1 no topo, #2 no final, #5/#6 no meio
