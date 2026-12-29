keyword = ["t1", "t2", "t3", "t4"]   # chunks do retriever de keyword search (BM25)
vector = ["t3", "t4", "t5", "t6"]    # chunks do retriever de vector search (embeddings)

prompt_ingenuo = keyword + vector    # lista: guarda ordem e repetições
print(len(prompt_ingenuo), prompt_ingenuo)

uniao = set(keyword) | set(vector)   # conjunto: cada chunk uma vez só
print(len(uniao), sorted(uniao))
