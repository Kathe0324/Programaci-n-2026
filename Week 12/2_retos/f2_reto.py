"""FILTRO 2 · RETO — Las defunciones
Cargue el CSV en datos y cree:

  tabla_defunciones      tabla con las columnas "Año" y "Defunciones"
  total_defunciones      suma de todas las defunciones
  promedio_defunciones   promedio
  max_defunciones        valor más alto
  min_defunciones        valor más bajo

Muestre los resultados con un mensaje claro para cada uno.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r2
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA) # Aqui se lee el archivo CSV y se guarda en la variable datos

defunciones = datos['Defunciones']
promedio_defunciones = defunciones.mean()
max_defunciones = defunciones.max()
min_defunciones = defunciones.min()
total_defunciones = defunciones.sum()

filtro = ["Año", "Defunciones"]
tabla = datos[filtro]

#datos[["Año","Nacimientos"]] Es posible asi pero se entiende mejor usando filtro
print("Tabla Filtrada:\n", tabla.head())
print(f"Promedio de defunciones: {promedio_defunciones:.2f}")
print(f"Total de defunciones: {total_defunciones:.2f}")
print(f"Cantidad maxima de defunciones: {max_defunciones:.2f}")
print(f"Cantidad minima de defunciones: {min_defunciones:.2f}")

