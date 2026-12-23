'Funciones para el Proyecto Transacciones No Reconocidas'
from lector_proyecto_csv import cargar_proyecto
from datos import cargadatos, limpiar_montos

#Cargamos los datos limpios
proyecto = cargar_proyecto()

def top_clientes(df, n=5):
    return (
        df.groupby("Cliente")["Monto"]
        .agg(Transacciones="count", Monto_Total="sum")
        .sort_values("Monto_Total", ascending=False)
        .head(n)
    )
    
def metodos(df, columna="Metodo"):
    if columna not in df.columns:
        return "No disponible"

    conteo = df[columna].dropna().astype(str).str.strip().value_counts()
    if conteo.empty:
        return "0"

    detalle = ", ".join(f"{metodo}: {total:,}" for metodo, total in conteo.items())
    return f"{len(conteo)} ({detalle})"

def sumar_montos(proyecto):
    df = limpiar_montos(proyecto)
    total = 0.0
    for monto in df["Monto"]:
        total += monto
    return total

def contar_procesadores(proyecto):
    conteo = {}
    for fila in proyecto:
        procesador = fila["Procesador"]
        if procesador in conteo:
            conteo[procesador] += 1
        else:
            conteo[procesador] = 1

    print("Procesadores", conteo)
    return conteo

def filtrar_periodo(df, inicio, fin):
    filtro = (df["Año"] >= inicio) & (df["Año"] <= fin)
    return df.loc[filtro]

def informe_metodo(df):
    informe = df.groupby("Metodo").agg(Transacciones=("Metodo", "count"),Monto_Total=("Monto", "sum"),)
    informe["%"] = (informe["Transacciones"] / len(df)) * 100
    informe = informe.sort_values(by="Transacciones", ascending=False)
    return informe

def informe_procesadores(df):
    informe = df.groupby("Procesador").agg(Transacciones=("Procesador", "count"),Monto_Total=("Monto", "sum"),)
    informe["%"] = (informe["Transacciones"] / len(df)) * 100
    informe = informe.sort_values(by="Transacciones", ascending=False)
    return informe

def top_procesadores(df, n=5):
    informe = informe_procesadores(df)
    return informe.head(n)

def informe_razones(df):
    informe = df.groupby("Razon").agg(Transacciones=("Razon", "count"),Monto_Total=("Monto", "sum"),)
    informe["%"] = (informe["Transacciones"] / len(df)) * 100
    return informe.sort_values(by="Transacciones", ascending=False)

def contar_metodos(proyecto):
    conteo = {}
    for fila in proyecto:
        metodo = fila["Metodo"]
        if metodo in conteo:
            conteo[metodo] += 1
        else:
            conteo[metodo] = 1

    print("Metodos de Pago", conteo)
    return conteo

if __name__ == "__main__":
    print(f"Monto total de las transacciones no reconocidas: {sumar_montos(proyecto):,.2f}")
    contar_procesadores(proyecto)
    contar_metodos(proyecto)