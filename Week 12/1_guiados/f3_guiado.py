"""FILTRO 3 · GUIADO — Filtrar con UNA condición

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Muestre la condición datos["Año"] >= 2010 sola. Observe: salen True y False.
  3. Use esa condición dentro de datos[...] y guárdela en desde_2010.
  4. Guarde en muchos_nacimientos los años con más de 80000 nacimientos.
  5. Muestre ambas tablas y cuántas filas tiene cada una.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g3
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA) # Aqui se lee el archivo CSV y se guarda en la variable datos

filtro = datos["Año"] >= 2010 #Creo un vector de true/false para filtrar cuales se cumplen
desde_2010 = datos[filtro]

#muchos_nacimientos = datos[datos["Nacimientos"]] > 80000 esta es mas complicada
muchos_nacimientos = datos[filtro]

print("Tabla Filtrada:\n")
print("Datos del 2010 en adelante:\n", desde_2010)
print("Cantidad de filas desde 2010: \n",len(desde_2010))
print("Datos con mas de 80,000 nacimientos:\n", muchos_nacimientos)
print("Cantidad de dilas con mas de 80,000 nacimientos:\n", len(muchos_nacimientos))


