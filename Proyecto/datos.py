#Limpieza de datos 
            
import pandas as pd
from pathlib import Path

def limpiar_montos(df):
    if isinstance(df, list):
        df = pd.DataFrame(df)

    df = df.copy()
    df["Monto"] = (df["Monto"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False).str.strip())
    df["Monto"] = pd.to_numeric(df["Monto"], errors="coerce").fillna(0.0)
    return df


def cargadatos(archivo="Proyecto"):
    RUTA = Path(__file__).parent / f"{archivo}.csv"
    df = pd.read_csv(RUTA)

    equivalencias = {
        "Cargo Duplicado": "Cargo Duplicado",
        "Fondos insuficientes": "Fondos Insuficientes",
        "Fraude": "Fraude",
        "monto incorrecto": "Monto Incorrecto",
        "No reconocio descripcion de cargo": "No Reconocido",
        "no reconocio trasaccion": "No Reconocido",
        "Robo de tarjeta": "Robo de Tarjeta",
    }

    df["Razon"] = df["Razon"].str.strip().replace(equivalencias)
    df = limpiar_montos(df)
    return df

#print("--- EJECUTANDO LIMPIEZA ---")
