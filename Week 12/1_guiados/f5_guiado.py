"""FILTRO 5 · GUIADO — Columna nueva, elegir columnas y ordenar

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Cree la columna "Saldo": nacimientos menos defunciones.
  3. saldo_bajo: con loc, filas con Saldo menor que 30000 y solo las columnas "Año" y "Saldo".
  4. ordenados: datos ordenados por "Saldo" de menor a mayor.
  5. Muestre saldo_bajo y las primeras 5 filas de ordenados.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g5
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd
import numpy as np
from pathlib import Path

# Aqui se lee el archivo CSV y se guarda en la variable datos

def cargadatos(archivo = "nacimientos_defunciones.csv"):    #Asi se transforma las 4 lineas de arriba en una funcion
  RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
  df = pd.read_csv(RUTA)

  return df
#Filtro simple de filas con pandas
datos = cargadatos()
datos["Saldo"] = datos["Nacimientos"] - datos["Defunciones"]
print(datos.head())

#Filtro simple de filas con pandas: sirve para filtras y seleccionar columnas
filtro = datos["Saldo"] < 30000
columnas = ["Año", "Saldo"]
saldo_bajo = datos.loc[filtro, columnas]
ordenados = datos.sort_values("Saldo", ascending=True) #Ascendente 

print("Nacimientos menores a 3,000: \n", saldo_bajo)
print("Nacimientos de datos ordenados por Saldo mas bajo: \n", ordenados.head())

ordenados = datos.sort_values("Saldo", ascending=False)
print("Nacimientos de datos ordenados por Saldo mas alto: \n", ordenados.head())

filtro = datos["Saldo"].idxmin() #Para obtener el saldo menor
anio_min = datos.loc[filtro] 

print(f"El año con menor saldo es: {anio_min['Año']} con un saldo de {anio_min['Saldo']:,.0f}")

filtro = datos["Saldo"].idxmax() #Para obtener el saldo mayor
anio_max = datos.loc[filtro]

print(f"El año con mayor saldo es: {anio_max['Año']} con un saldo de {anio_max['Saldo']:,.0f}")

datos["Cambio_anual"] = datos['Saldo'].diff()

#Definir condiciones para cada columna nueva
condiciones = [
  datos['Cambio_anual'] > 0,
  datos['Cambio_anual'] < 0,
  datos['Cambio_anual'] == 0
]

#definir las etiquetas para cada condicion
etiquetas =[
  "Crecimiento positivo",
  "Decrecimeinto",
  "Crecimiento nulo"
]

datos['Indicador'] = np.select(condiciones, etiquetas, default='Sin datos')
print(datos.head())
