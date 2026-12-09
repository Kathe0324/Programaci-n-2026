#Limpieza de datos 
            
import pandas as pd
from pathlib import Path

def cargadatos(archivo = "Proyecto"):    #Asi se transforma las 4 lineas de arriba en una funcion
    RUTA = Path(__file__).parent / "Proyecto.csv"
    df = pd.read_csv(RUTA)

    equivalencias = {
    "Cargo Duplicado" : "Cargo Duplicado",
    "Fondos insuficientes" : "Fondos Insuficientes",
    "Fraude" : "Fraude",
    "monto incorrecto" : "Monto Incorrecto",
    "No reconocio descripcion de cargo" : "No Reconocido",
    "no reconocio trasaccion" : "No Reconocido",
    "Robo de tarjeta" : "Robo de Tarjeta"
}

    df["Razon"] = df["Razon"].str.strip().replace(equivalencias)
    return df

#print("--- EJECUTANDO LIMPIEZA ---")