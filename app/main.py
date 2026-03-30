from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.predictor import predecir_partido

app = FastAPI()

# 🔥 CONFIGURACIÓN CORS (ESTO ES LO QUE TE FALTABA)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # o pon tu IP: http://192.168.1.8:5500
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/predict")
def predict(equipo_a: str, equipo_b: str):
    return predecir_partido(equipo_a, equipo_b)