import pandas as pd
import numpy as np
import joblib

model = joblib.load("app/modelo_futbol.pkl")

# Cargar equipos
equipos = pd.read_csv("data/equipos.csv")

def obtener_equipo(nombre):
    return equipos[equipos["equipo"] == nombre].iloc[0]

def predecir_partido(equipo_a, equipo_b):
    eq_a = obtener_equipo(equipo_a)
    eq_b = obtener_equipo(equipo_b)

    nivel_rival = eq_b["nivel"]

    # Simulación básica
    goles_favor = 1
    goles_contra = 1

    entrada = pd.DataFrame([{
    "nivel_rival": nivel_rival,
    "goles_favor": goles_favor,
    "goles_contra": goles_contra
    }])
    pred = model.predict(entrada)[0]

    if pred > 0.7:
        resultado = f"Gana {equipo_a}"
    elif pred > 0.4:
        resultado = "Empate"
    else:
        resultado = f"Gana {equipo_b}"

    return {
        "resultado": resultado,
        "probabilidad": float(pred),
        "equipo_a": equipo_a,
        "equipo_b": equipo_b,
        "ultimos_a": eq_a["ultimos_partidos"],
        "ultimos_b": eq_b["ultimos_partidos"]
    }