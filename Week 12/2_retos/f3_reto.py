"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_mi_anio        el registro del año 2020

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea
#Mi anio = 1997
from pathlib import Path

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA) # Aqui se lee el archivo CSV y se guarda en la variable datos
mi_anio = 1997

filtro = datos["Año"] >= mi_anio
desde_mi_anio = datos[filtro]

filtro = datos["Defunciones"] >= 25000
muchas_defunciones = datos[filtro]

filtro = datos["Año"] == mi_anio
registro_mi_anio = datos[filtro]

print("Mi año de nacimiento:\n", mi_anio)
print("Registros de 1997 en adelante:\n", desde_mi_anio)
print("Registros con mas defunciones:\n", muchas_defunciones)
print("Registro de nacimientos en 1997:\n", registro_mi_anio)

