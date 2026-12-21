"Menu para ver los datos"

import pandas as pd
from pathlib import Path
from datos import cargadatos
from analisis import metodos,filtrar_periodo, sumar_montos, informe_metodo, informe_procesadores, top_procesadores, informe_razones
import matplotlib.pyplot as plt
from graficar import (graficar_razones, graficar_procesadores)

def main():
    df = cargadatos()
    if df is None:
        input("No se pudieron cargar los datos... Enter para salir")
        return

    while True:
        print("\n---- Proyecto Transacciones No Reconocidas entre 2023 y 2026 ----")
        print("1 - Resumen general") #Datos basicos # Transacciones , #Procesadores y $Montos
        print("2 - Ver un periodo") #Segun el periodo vemos Motivos, #Tracciones y el Monto
        print("3 - Informe por Metodo de Pago")
        print("4 - Informe por Procesador ")
        print("5 - Procesadores con mas transacciones no reconocidas y su monto")
        print("6 - Razones con mas transacciones no reconocidas y su monto")
        print("7 - Gráfico de razones con mas transacciones")
        print("8 - Gráfico de razones con mas montos")
        print("0 - Salir")
        opcion = input("\nIngrese una opción: ")

        if opcion == "1":
            print(f"\nDatos a analizar: {len(df):,} | Procesadores: {df['Procesador'].nunique():,} | Metodos: {df['Metodo'].nunique():,} | Monto de las Trasacciones: ₡ {sumar_montos(df.to_dict(orient='records')):,.2f}")
        elif opcion == "2":
            try:
                inicio = int(input("Ingrese el año inicial: "))
                fin = int(input("Ingrese el año final: "))
            except ValueError:
                print("\nPor favor, ingrese un número válido para los años.")
                continue
            resultado = filtrar_periodo(df, inicio, fin)
            total_monto = sumar_montos(resultado.to_dict(orient="records"))
            print(f"\nPeriodo {inicio}-{fin} | Transacciones: {len(resultado):,} | Procesadores: {resultado['Procesador'].nunique():,} | Monto total: ${total_monto:,.2f}")
        elif opcion == "3":
            informe = informe_metodo(df)
            print("\nInforme por Metodo de Pago:\n")
            for metodos, fila in informe.iterrows():
                print(
                    f"\n- {metodos}: {int(fila['Transacciones']):,} transacciones | "
                    f"Monto: ${fila['Monto_Total']:,.2f} ({fila['%']:.2f}%)"
                )
        elif opcion == "4":
            informe = informe_procesadores(df)
            print("\nInforme de Procesadores:\n")
            for procesador, fila in informe.iterrows():
                print(
                    f"\n- {procesador}: {int(fila['Transacciones']):,} transacciones | "
                    f"Monto: ${fila['Monto_Total']:,.2f} ({fila['%']:.2f}%)"
                ) 
        elif opcion == "5":
            top5 = top_procesadores(df, 5)
            print("\nProcesadores con más transacciones:\n")
            for procesador, fila in top5.iterrows():
                print(
                    f"\n- {procesador}: {int(fila['Transacciones']):,} transacciones | "
                    f"Monto: ${fila['Monto_Total']:,.2f} ({fila['%']:.2f}%)"
                )
        elif opcion == "6":
            top5 = informe_razones(df).head(5)
            print("\nRazones con más transacciones:\n")
            for razon, fila in top5.iterrows():
                print(
                    f"\n- {razon}: {int(fila['Transacciones']):,} transacciones | "
                    f"Monto: ${fila['Monto_Total']:,.2f} ({fila['%']:.2f}%)"
                )
        elif opcion == "7":
            graficar_razones(df)
            plt.show()
            pass
        elif opcion == "8":
            graficar_procesadores(df)
            plt.show()
            pass
        elif opcion == "0":
            print("\nSaliendo del sistema...")
            break
if __name__ == "__main__":
    main()