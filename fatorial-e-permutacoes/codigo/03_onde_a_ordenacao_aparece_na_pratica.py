from sklearn.linear_model import SGDClassifier

modelo_ordenado   = SGDClassifier(loss="log_loss", shuffle=False, random_state=7)
modelo_embaralhado = SGDClassifier(loss="log_loss", shuffle=True,  random_state=7)
