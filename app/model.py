import pandas as pd
from sklearn.neural_network import MLPRegressor
import joblib

# Cargar datos
data = pd.read_csv("data/dataset.csv")

# Entradas y salidas
X = data[["nivel_rival", "goles_favor", "goles_contra"]]
y = data["resultado"]

# Crear modelo (red neuronal simple)
model = MLPRegressor(
    hidden_layer_sizes=(8,4),
    max_iter=500
)

# Entrenar
model.fit(X, y)

# Guardar modelo
joblib.dump(model, "app/modelo_futbol.pkl")

print("Modelo entrenado correctamente")