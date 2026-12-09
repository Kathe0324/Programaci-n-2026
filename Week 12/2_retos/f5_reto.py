"""FILTRO 5 · RETO — Preguntas sobre la población
Cargue el CSV en datos y cree:

  columna "Razon"   nacimientos divididos entre defunciones
  pocos             filas con Razon menor que 2, solo columnas "Año" y "Razon"
  top5              los 5 años con MÁS nacimientos, solo "Año" y "Nacimientos",
                    del mayor al menor
  anio_menor_saldo  el año donde (nacimientos - defunciones) fue más pequeño

Pista para el último: investigue idxmin.
RESULTADO ESPERADO: pocos tiene 4 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r5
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

datos = cargadatos()
datos["Razon"] = datos["Nacimientos"] / datos["Defunciones"]
print(datos.head())

filtro = datos["Razon"] < 2
columnas = ["Año", "Razon"]
pocos = datos.loc[filtro, columnas]

print("Nacimientos menores a 2: \n", pocos)

filtro = datos["Nacimientos"].idxmax() #Para obtener el saldo mayor
mas_nacimientos = datos.loc[filtro]
ordenados = datos.sort_values("Nacimientos", ascending=False) #Ascendente

print(f"Los años con mas nacimientos es: \n", ordenados.head())

filtro = (datos['Nacimientos'] - datos["Defunciones"]).idxmin()
anio_menor_saldo = datos.loc[filtro]

print("El año donde la diferencia es mas notoria es: \n", anio_menor_saldo)