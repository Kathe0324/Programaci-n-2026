'Limpieza de datos y Validacion de columnas'

import pandas as pd
from pathlib import Path

COLUMNAS_REQUERIDAS = ["Cliente", "Monto", "Razon"]

def validar_columnas(df):
    faltantes = [col for col in COLUMNAS_REQUERIDAS if col not in df.columns]
    if faltantes:
        raise ValueError(f"Faltan columnas en el CSV: {', '.join(faltantes)}")
    
def limpiar_montos(df):  # Limpiamos el monto para poder tener un mismo formato y que sea compatible
    if isinstance(df, list):
        df = pd.DataFrame(df)

    df = df.copy()
    if df.empty or "Monto" not in df.columns:
        df["Monto"] = pd.Series(dtype="float64")
        return df

    df["Monto"] = (
        df["Monto"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    df["Monto"] = pd.to_numeric(df["Monto"], errors="coerce").fillna(0.0)
    return df

def cargadatos(archivo="Proyecto"):  #Limpiamos el proyecto, unificando las razones y homogeneizando el contenido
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
