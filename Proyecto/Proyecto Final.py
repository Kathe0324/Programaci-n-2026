"Proyecto Final"

import pandas as pd
from pathlib import Path
from Limpiar_datos import cargadatos

#Datos originales
RUTA = Path(__file__).parent / "Proyecto.csv"
datos = pd.read_csv(RUTA)
#Datos limpios
motivo = cargadatos()

print("Datos a analizar: \n", len(datos))
print("Motivos por lo que las trasaciones fueron rechazadas: \n", datos["Razon"].value_counts())
#Cantidad de Trasacciones por procesador
conteo_procesador = datos["Procesador"].value_counts()
#Procesador / suma de totas las transacciones
proporcion = conteo_procesador / conteo_procesador.sum()
#% por procesador
porcentaje = proporcion * 100

print("Cantidad de Transacciones por procesador:")

for procesador in conteo_procesador.index:
    cantidad = conteo_procesador[procesador]
    porcen = porcentaje[procesador]
    print(f"- {procesador}: {cantidad} transaciones ({porcen:.2f}%)")

# Monto por Trasaccion en cada metodo de pago
monto = datos["Monto"]
